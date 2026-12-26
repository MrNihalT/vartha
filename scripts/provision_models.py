#!/usr/bin/env python3
"""Explicit developer-only provisioning. Verify bytes; never infer or upload audio."""

import argparse
import hashlib
import json
import os
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def verify_file(path, model):
    path = Path(path)
    if path.stat().st_size != model["size_bytes"]:
        raise ValueError("model byte count differs from trusted manifest")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != model["sha256"]:
        raise ValueError("model SHA-256 differs from trusted manifest")
    return {"id": model["id"], "bytes": path.stat().st_size,
            "sha256": digest.hexdigest(), "integrity": "verified-local-bytes"}


def provision(model, directory, download=False):
    directory = Path(directory)
    destination = directory / model["file"]
    if destination.exists():
        return verify_file(destination, model)
    if not download:
        raise FileNotFoundError("model missing; --download is required for network provisioning")
    directory.mkdir(parents=True, exist_ok=True)
    descriptor, name = tempfile.mkstemp(prefix="model-", suffix=".part", dir=directory)
    temporary = Path(name)
    try:
        request = urllib.request.Request(model["download_url"], headers={"User-Agent": "Vartha-Phase01/0.1"})
        with os.fdopen(descriptor, "wb") as output:
            with urllib.request.urlopen(request, timeout=30) as response:
                received = 0
                while chunk := response.read(1024 * 1024):
                    received += len(chunk)
                    if received > model["size_bytes"]:
                        raise ValueError("download exceeds expected model size")
                    output.write(chunk)
            output.flush()
            os.fsync(output.fileno())
        result = verify_file(temporary, model)
        # Atomic installation within the same directory; never installs partial bytes.
        os.replace(temporary, destination)
        return result
    finally:
        temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, choices=["small", "large-v3-turbo-q5_0"])
    parser.add_argument("--directory", type=Path, default=ROOT / "models/weights")
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    models = json.loads((ROOT / "models/manifest.json").read_text(encoding="utf-8"))["models"]
    model = next(model for model in models if model["id"] == args.model)
    print(json.dumps(provision(model, args.directory, args.download), indent=2))


if __name__ == "__main__":
    main()
