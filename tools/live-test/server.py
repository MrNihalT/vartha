"""Local developer workbench. No uploads, directory serving or request logs."""
import argparse
import hashlib
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import secrets
import subprocess
import tempfile
import threading
import os
import wave
import webbrowser

import numpy as np
import sherpa_onnx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WEIGHTS = ROOT / "models/weights"
ML = WEIGHTS / "indic-ml"
PRIVATE = ROOT / "private/phase-01"
SAMPLES = [PRIVATE / name for name in (
    "single-audio/sample-001-16k-mono.wav", "pair/sample-002-16k-mono.wav",
    "sample-003/sample-003-16k-mono.wav")]
LOCK = threading.Lock()


def recognizer():
    for name, expected in [
        ("model.int8.onnx", "390b8f9e7092324d9da586829114db62f792e917d59e86e57771f058ff0d6733"),
        ("tokens.txt", "6b025c3055708763a952d21b73556ed02c9abd88cc706ff42e3cb94a984bdb88"),
    ]:
        if hashlib.sha256((ML / name).read_bytes()).hexdigest() != expected:
            raise ValueError("Malayalam model integrity check failed")
    return sherpa_onnx.OfflineRecognizer.from_nemo_ctc(
        model=str(ML / "model.int8.onnx"), tokens=str(ML / "tokens.txt"), num_threads=4)


def decode(engine, model, pcm):
    samples = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768
    if np.max(np.abs(samples)) < 0.003:
        return {"text": "", "warning": "Very quiet audio"}
    if model in {"plus", "both", "gama", "parakeet"}:
        if len(samples) < 1600:
            return {"text": "", "warning": "Very short audio"}
        return {"text": engine.transcribe(samples, model)}
    if model == "indic":
        stream = engine.create_stream()
        stream.accept_waveform(16000, samples)
        engine.decode_stream(stream)
        return {"text": stream.result.text.strip()}
    name, language = {"mixed": ("small-manglish", "ml"), "english": ("small", "en")}[model]
    with tempfile.TemporaryDirectory(dir=PRIVATE) as tmp:
        audio = Path(tmp) / "input.wav"
        with wave.open(str(audio), "wb") as f:
            f.setparams((1, 2, 16000, 0, "NONE", "NONE"))
            f.writeframes(pcm)
        run = subprocess.run([
            str(ROOT / "target/manglish/release/vartha-asr"), "--model", name,
            "--model-path", str(WEIGHTS / ("ggml-" + name + ".bin")),
            "--audio", str(audio), "--language", language, "--timing", "windows",
            "--threads", "4", "--backend", "cpu"
        ], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=90, check=True)
    result = json.loads(run.stdout)
    return {"text": " ".join(w["text"].strip() for w in result["windows"]),
            "warning": "Incomplete text" if result["transcript_had_invalid_utf8"] else ""}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(15)

    def reply(self, data=b"", mime="text/plain", code=200):
        try:
            self.send_payload(data, mime, code)
        except (BrokenPipeError, ConnectionResetError):
            # Clear or a new take can abort the request during local decoding.
            self.close_connection = True

    def send_payload(self, data, mime, code):
        self.send_response(code)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'; media-src blob:; object-src 'none'; base-uri 'none'")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        routes = {"/": ("index.html", "text/html; charset=utf-8"), "/app.js": ("app.js", "text/javascript"),
                  "/style.css": ("style.css", "text/css"), "/capture.js": ("capture.js", "text/javascript")}
        if self.path not in routes or self.headers.get("Host") != self.server.host:
            return self.reply(code=404)
        file, mime = routes[self.path]
        self.reply((HERE / file).read_bytes(), mime)

    def do_POST(self):
        if (self.headers.get("Host") != self.server.host or
                self.headers.get("Origin") != "http://" + self.server.host or
                not secrets.compare_digest(self.headers.get("X-Vartha", "").encode(), self.server.key.encode())):
            return self.reply(code=403)
        if self.path in ("/sample/0", "/sample/1", "/sample/2"):
            path = SAMPLES[int(self.path[-1])]
            if path.is_file() and not path.is_symlink():
                return self.reply(path.read_bytes(), "audio/wav")
            return self.reply(code=404)
        if self.path not in ("/decode/context", "/decode/review", "/decode/plus", "/decode/both", "/decode/gama", "/decode/parakeet", "/decode/indic", "/decode/mixed", "/decode/english"):
            return self.reply(code=404)
        length = self.headers.get("Content-Length", "")
        limit = 600000 if self.path == "/decode/context" else 320000
        if not length.isdecimal() or len(length) > 6 or not 2 <= int(length) <= limit or int(length) % 2:
            return self.reply(code=400)
        data = self.rfile.read(int(length))
        if len(data) != int(length):
            return self.reply(code=400)
        if self.path in ("/decode/review", "/decode/context"):
            # Four-byte little-endian UTF-8 byte count, even-aligned PCM.
            size = int.from_bytes(data[:4], "little")
            offset = 4 + size + size % 2
            if not 1 <= size <= 8192 or len(data)-offset < 3200:
                return self.reply(code=400)
            try:
                draft = data[4:4+size].decode("utf8")
            except UnicodeDecodeError:
                return self.reply(code=400)
            data = data[offset:]
        try:
            with LOCK:
                model = self.path.split("/")[-1]
                engine = self.server.bilingual if model in {"plus", "both", "gama", "parakeet"} else self.server.engine
                if model == "context":
                    from context_review import readings, suggest
                    samples = np.frombuffer(data, dtype="<i2").astype(np.float32) / 32768
                    result = suggest(draft, **readings(self.server.bilingual, samples))
                elif model == "review":
                    from review import review
                    samples = np.frombuffer(data, dtype="<i2").astype(np.float32) / 32768
                    result = {"text": review(self.server.bilingual, samples, draft)}
                else:
                    result = decode(engine, model, data)
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
            return self.reply(code=500)
        self.reply(json.dumps(result).encode(), "application/json")


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--no-browser", action="store_true")
    opts = args.parse_args()
    os.umask(0o077)
    from bilingual import Bilingual
    engine = recognizer()
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        server.engine = engine
        server.bilingual = Bilingual(engine)
        server.host = "127.0.0.1:%d" % server.server_port
        server.key = secrets.token_urlsafe(32)
        url = "http://" + server.host + "/#" + server.key
        print("Vartha is running locally. Press Control-C here to stop.", flush=True)
        if opts.no_browser:
            (PRIVATE / "live-test.url").write_text(url)
        else:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
