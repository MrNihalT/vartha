#!/usr/bin/env python3
"""Run real local binaries against owner-authorized fixtures; keep all outputs private."""

import argparse
import datetime
import hashlib
import json
import platform
import re
import subprocess
import time
from pathlib import Path

from evaluation import accuracy

ROOT = Path(__file__).resolve().parent.parent


def validate_fixtures(manifest, parent):
    fixtures = manifest["fixtures"]
    if {fixture["language"] for fixture in fixtures} != {"en", "ml", "mixed"}:
        raise ValueError("comparison needs English, Malayalam and naturally mixed authorized fixtures")
    for fixture in fixtures:
        if fixture.get("authorization_status") != "confirmed" or not fixture.get("authorization_basis"):
            raise ValueError("fixture authorization/consent or license is not confirmed by owner")
        if fixture["language"] == "mixed" and fixture.get("naturally_code_switched") is not True:
            raise ValueError("mixed fixture must be naturally code-switched, not synthesized")
        path = (parent / fixture["audio_path"]).resolve()
        if not path.is_file():
            raise FileNotFoundError("authorized local fixture is missing")
        fixture["resolved_audio"] = path
    ids = [fixture["id"] for fixture in fixtures]
    if len(ids) != len(set(ids)) or any(not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", item) for item in ids):
        raise ValueError("fixture IDs must be unique anonymous safe identifiers")
    return fixtures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixtures", type=Path, required=True)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--backend", choices=["cpu", "metal"], required=True)
    parser.add_argument("--model-directory", type=Path, default=ROOT / "models/weights")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--offline-mode", choices=["macos-deny-network", "not-verified"], default="macos-deny-network")
    args = parser.parse_args()
    if not 1 <= args.repeats <= 10 or not 1 <= args.threads <= 16:
        raise ValueError("repeats/threads outside the bounded comparison limits")
    fixtures = validate_fixtures(json.loads(args.fixtures.read_text(encoding="utf-8")), args.fixtures.resolve().parent)
    lockfile = ROOT / "Cargo.lock"
    if not lockfile.is_file():
        raise ValueError("a generated/reviewed Cargo.lock is required before benchmark evidence")
    binary = args.binary.resolve(strict=True)
    if args.offline_mode == "macos-deny-network" and platform.system() != "Darwin":
        raise ValueError("this OS network-denial mode is macOS-only; use a separately evidenced disconnected test elsewhere")
    stamp = datetime.datetime.now().strftime("%Y%m%dT%H%M%S%f")
    private = ROOT / "private/phase-01" / stamp
    private.mkdir(parents=True, mode=0o700)
    records = []
    models = json.loads((ROOT / "models/manifest.json").read_text(encoding="utf-8"))["models"]
    for model in models:
        for fixture in fixtures:
            audio = fixture["resolved_audio"]
            reference_path = fixture.get("reference_path")
            reference = (args.fixtures.resolve().parent / reference_path).read_text(encoding="utf-8") if reference_path else None
            for trial in range(args.repeats + 1):
                # Each fresh process includes model load. First process is a warm-up,
                # not counted as a steady-state repeat or claimed cold-cache result.
                stem = f"{model['id']}-{fixture['id']}-{trial}"
                command = [str(binary), "--model", model["id"], "--model-path", str(args.model_directory.resolve() / model["file"]),
                           "--audio", str(audio), "--backend", args.backend, "--language", "auto", "--threads", str(args.threads)]
                if args.offline_mode == "macos-deny-network":
                    command = ["/usr/bin/sandbox-exec", "-p", "(version 1)(allow default)(deny network*)"] + command
                if platform.system() == "Darwin":
                    command = ["/usr/bin/time", "-l"] + command
                started = time.perf_counter()
                completed = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", timeout=1800)
                elapsed = time.perf_counter() - started
                (private / f"{stem}.stdout.txt").write_text(completed.stdout, encoding="utf-8")
                (private / f"{stem}.stderr.txt").write_text(completed.stderr, encoding="utf-8")
                if completed.returncode != 0:
                    raise RuntimeError(f"real inference failed (exit {completed.returncode}); private logs at {private}")
                result = json.loads(completed.stdout)
                hypothesis = " ".join(segment["text"] for segment in result["segments"])
                rss = re.search(r"^\s*(\d+)\s+maximum resident set size", completed.stderr, re.MULTILINE)
                records.append({"fixture_id": fixture["id"], "language": fixture["language"],
                    "audio_sha256": hashlib.sha256(audio.read_bytes()).hexdigest(),
                    "reference_sha256": hashlib.sha256(reference.encode()).hexdigest() if reference is not None else None,
                    "engine_version": result["engine_version"],
                    "model_id": model["id"], "model_bytes": result["model_bytes"], "model_sha256": result["model_sha256"],
                    "backend_requested": args.backend, "acceleration_verified": False,
                    "offline_mode": args.offline_mode, "trial": trial, "warmup": trial == 0,
                    "wall_seconds": elapsed, "rtf_including_process": elapsed / (result["audio_duration_ms"] / 1000),
                    "audio_duration_ms": result["audio_duration_ms"], "model_load_ms": result["model_load_ms"],
                    "decode_ms": result["decode_ms"], "decode_rtf": result["decode_rtf"],
                    "peak_rss_bytes": int(rss.group(1)) if rss else None,
                    "memory_method": "macOS time -l process high-water RSS in bytes" if rss else "unavailable",
                    "accuracy": accuracy(reference, hypothesis)})
                (private / "measurements.json").write_text(json.dumps({"binary_sha256": hashlib.sha256(binary.read_bytes()).hexdigest(),
                    "cargo_lock_sha256": hashlib.sha256(lockfile.read_bytes()).hexdigest(),
                    "host_os": platform.platform(), "architecture": platform.machine(), "threads": args.threads,
                    "records": records}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Real results saved privately: {private}. Review/redact before any public evidence export.")


if __name__ == "__main__":
    main()
