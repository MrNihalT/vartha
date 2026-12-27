"""Shared Malayalam recognizer without the lab server or sample paths."""
import hashlib
import os
from pathlib import Path

import sherpa_onnx

ROOT = Path(__file__).resolve().parents[2]
ML = Path(os.environ.get("VARTHA_DATA", ROOT)) / "models/weights/indic-ml"


def recognizer():
    for name, expected in [
        ("model.int8.onnx", "390b8f9e7092324d9da586829114db62f792e917d59e86e57771f058ff0d6733"),
        ("tokens.txt", "6b025c3055708763a952d21b73556ed02c9abd88cc706ff42e3cb94a984bdb88"),
    ]:
        if hashlib.sha256((ML / name).read_bytes()).hexdigest() != expected:
            raise ValueError("Malayalam model integrity check failed")
    return sherpa_onnx.OfflineRecognizer.from_nemo_ctc(
        model=str(ML / "model.int8.onnx"), tokens=str(ML / "tokens.txt"), num_threads=4)
