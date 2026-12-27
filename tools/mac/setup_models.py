"""Provision only pinned public dependencies in the per-user preview directory."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

MANIFEST = Path(__file__).with_name("downloads.json")
SEGMENT_SHA = "220ad67ca923bef2fa91f2390c786097bf305bceb5e261d4af67b38e938e1079"


def digest(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def valid(path, item):
    return path.is_file() and path.stat().st_size == item["size"] and digest(path) == item["sha256"]


def fetch(root, item):
    target = root / item["path"]
    if valid(target, item):
        return target
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_suffix(target.suffix + ".part")
    for attempt in range(2):
        if partial.exists() and (attempt or partial.stat().st_size >= item["size"]):
            partial.unlink()
        command = ["/usr/bin/curl", "-q", "--silent", "--fail", "--location",
                   "--proto", "=https", "--proto-redir", "=https", "--retry", "3",
                   "--connect-timeout", "25", "--speed-limit", "1024", "--speed-time", "90",
                   "--max-filesize", str(item["size"]), "--output", str(partial)]
        if partial.exists():
            command.extend(["--continue-at", "-"])
        result = subprocess.run([*command, item["url"]])
        if result.returncode in (22, 33, 36, 63) and not attempt and "--continue-at" in command:
            continue  # This server needs a new transfer.
        result.check_returncode()
        if valid(partial, item):
            partial.replace(target)
            return target
    raise ValueError("Downloaded file failed verification")


def extract_segmentation(archive):
    output = archive.with_name("model.onnx")
    with tarfile.open(archive, "r:bz2") as package:
        entry = package.getmember("sherpa-onnx-pyannote-segmentation-3-0/model.onnx")
        if not entry.isfile():
            raise ValueError("Incorrect speaker package")
        with package.extractfile(entry) as src, tempfile.NamedTemporaryFile(
                dir=output.parent, delete=False) as tmp:
            shutil.copyfileobj(src, tmp)
        staged = Path(tmp.name)
        if digest(staged) != SEGMENT_SHA:
            staged.unlink()
            raise ValueError("Speaker segmentation failed verification")
        staged.replace(output)


def install(root, stage):
    data = json.loads(MANIFEST.read_bytes())
    wheels = []
    for index, item in enumerate(data["wheels"], 1):
        print(f"Preparing speech libraries · {index} of {len(data['wheels'])}")
        wheels.append(fetch(root, item))
    print("Installing verified speech libraries…")
    python = [sys.executable, "-IB"]
    subprocess.run([*python, "-m", "pip", "--isolated", "install", "--disable-pip-version-check",
                    "--quiet", "--no-cache-dir", "--no-index", "--no-deps", "--no-compile",
                    *wheels], check=True)
    subprocess.run([*python, "-c", "import numpy, sherpa_onnx, torch, sentencepiece"], check=True)
    names = {"gama": "Mixed speech", "indic-ml": "Malayalam", "zip-en": "English review",
             "parakeet": "English", "speakers": "Speaker labels"}
    for index, item in enumerate(data["models"], 1):
        label = names[Path(item["path"]).parent.name]
        print(f"{label} · {index} of {len(data['models'])} · {max(1, round(item['size']/1e6))} MB")
        path = fetch(root, item)
        if path.name == "segmentation.tar.bz2":
            extract_segmentation(path)
    print("Finishing offline setup…")
    ready = root / ".ready"
    ready.unlink(missing_ok=True)
    if (root / "python").exists():
        (root / "python").rename(stage / "old-python")
    (stage / "python").rename(root / "python")
    ready.write_text(digest(MANIFEST))


if __name__ == "__main__":
    directory, build = map(Path, sys.argv[1:])
    with (directory / ".setup.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        install(directory, build)
