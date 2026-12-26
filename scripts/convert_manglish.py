"""Convert pinned Whisper Small Manglish weights without loading any model code."""
import hashlib
import json
import math
from pathlib import Path
import struct
import tempfile

ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = ROOT / "models/weights"
SOURCE = WEIGHTS / "manglish/model.safetensors"
BASE = WEIGHTS / "ggml-small.bin"
OUTPUT = WEIGHTS / "ggml-small-manglish.bin"
SOURCE_SHA = "4bb0d5be7534f72d09866f798f9bfd4d51085954b41be70badde98458e966de8"
BASE_SHA = "1be3a9b2063867b937e64e2ec7483364a79917e157fa98c5d94b5c1fffea987b"


def digest(path):
    with path.open("rb") as f:
        h = hashlib.sha256()
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
        return h.hexdigest()


def ggml_name(key):
    name = key.removeprefix("model.")
    for src, dst in [
        ("embed_positions.weight", "positional_embedding"),
        ("embed_tokens", "token_embedding"), ("layers.", "blocks."),
        ("encoder_attn_layer_norm", "cross_attn_ln"),
        ("self_attn_layer_norm", "attn_ln"), ("final_layer_norm", "mlp_ln"),
        ("encoder.layer_norm", "encoder.ln_post"), ("decoder.layer_norm", "decoder.ln"),
        ("encoder_attn", "cross_attn"), ("self_attn", "attn"),
        ("fc1", "mlp.0"), ("fc2", "mlp.2"), ("k_proj", "key"),
        ("q_proj", "query"), ("v_proj", "value"), ("out_proj", "out"),
    ]:
        name = name.replace(src, dst)
    return name


def convert(base, src, out):
    header_len, = struct.unpack("<Q", src.read(8))
    header = json.loads(src.read(header_len))
    header.pop("__metadata__", None)
    tensors = {ggml_name(key): value for key, value in header.items()}
    if len(tensors) != len(header) or len(tensors) != 479:
        raise ValueError("Unexpected tensor set")
    # The verified multilingual Small file supplies the common mel filters,
    # vocabulary and tensor layout. Copy no learned parameters from the base.
    out.write(base.read(572465))
    while prefix := base.read(12):
        rank, length, kind = struct.unpack("<iii", prefix)
        dims = base.read(rank * 4)
        shape = list(reversed(struct.unpack(f"<{rank}i", dims)))
        name = base.read(length)
        tensor = tensors.pop(name.decode())
        start, end = tensor["data_offsets"]
        count = math.prod(shape)
        if name.startswith(b"encoder.conv") and name.endswith(b".bias"):
            shape = [count]  # GGML stores a trailing singleton dimension
        if (tensor["dtype"] != "F32" or tensor["shape"] != shape
                or end - start != count * 4 or kind not in (0, 1)):
            raise ValueError(f"Tensor mismatch: {name!r}")
        base.seek(count * (2 if kind else 4), 1)
        src.seek(8 + header_len + start)
        out.write(prefix + dims + name)
        for i in range(0, count, 65536):
            n = min(count - i, 65536)
            block = src.read(4 * n)
            if kind:
                block = struct.pack(f"<{n}e", *struct.unpack(f"<{n}f", block))
            out.write(block)
    if tensors or out.tell() != BASE.stat().st_size:
        raise ValueError("Incomplete model")


if __name__ == "__main__":
    if digest(BASE) != BASE_SHA or digest(SOURCE) != SOURCE_SHA:
        raise ValueError("Unexpected input hash")
    with tempfile.NamedTemporaryFile(dir=WEIGHTS) as temp:
        with BASE.open("rb") as base, SOURCE.open("rb") as src:
            convert(base, src, temp)
        temp.flush()
        path = Path(temp.name)
        print(digest(path))
        OUTPUT.hardlink_to(path)  # Atomic, never overwrite an existing model
