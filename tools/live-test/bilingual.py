"""Local Malayalam/English speech lab. Keep independent decoders available for review."""
import hashlib
import os
from difflib import SequenceMatcher
from itertools import groupby
from pathlib import Path
import re

import numpy as np
import sherpa_onnx

from gama import Gama

EN = Path(os.environ.get("VARTHA_DATA", Path(__file__).resolve().parents[2])) / "models/weights/parakeet"


def english_model(verifier=False):
    directory = EN.parent / "zip-en" if verifier else EN
    hashes = {
        "decoder-epoch-99-avg-1.int8.onnx": "f462ab9189ba6f9b2658774e6bf3d651913de54a3833655dc5e093e2f5e4c2b6",
        "encoder-epoch-99-avg-1.int8.onnx": "3a6ac78a31cc2c60ca8c1e2e2f43c878fbbcaf051ada4900e0a42ef8ba53d375",
        "joiner-epoch-99-avg-1.int8.onnx": "6b183b6ec656e4d3ca6b86d0aeca992dac14df80aae6b416d7c068d0ff2bd4d7",
        "tokens.txt": "49e3c2646595fd907228b3c6787069658f67b17377c60aeb8619c4551b2316fb",
    } if verifier else {
        "decoder.int8.onnx": "4d097bae3bac5c96018d5293ba39f1b657296102b142affda40378f38b020f41",
        "encoder.int8.onnx": "928beda4b0aeebed5f577a60d7047a798228073fc3d32782ed3e7526f5760353",
        "joiner.int8.onnx": "77a29f3e5ac7d37074e0af465391b80f314015d5b97f0f90c6c7767f1d56f428",
        "tokens.txt": "ec182b70dd42113aff6c5372c75cac58c952443eb22322f57bbd7f53977d497d",
    }
    for name, expected in hashes.items():
        with (directory / name).open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != expected:
                raise ValueError("English model integrity check failed")
    suffix = "-epoch-99-avg-1.int8.onnx" if verifier else ".int8.onnx"
    return sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=str(directory / ("encoder"+suffix)), decoder=str(directory / ("decoder"+suffix)),
        joiner=str(directory / ("joiner"+suffix)), tokens=str(directory / "tokens.txt"),
        model_type="transducer" if verifier else "nemo_transducer", num_threads=4)


def recognize(engine, samples):
    stream = engine.create_stream()
    stream.accept_waveform(16000, samples)
    engine.decode_stream(stream)
    return stream.result.text.strip()


def is_ml(word):
    return bool(re.search("[ഀ-ൿ]", word[0]))


class Bilingual:
    def __init__(self, indic):
        self.indic = indic
        self.english = english_model()
        self.verifier = english_model(True)
        self.joint = Gama()

    def transcribe(self, samples, mode="both"):
        if mode == "plus":
            from refined import refined
            return refined(self, samples)
        if mode == "parakeet":
            return recognize(self.english, samples)
        if mode == "both":
            return " ".join(filter(None, (self.phrase(x) for x in phrases(samples))))
        return self.joint.transcribe(samples)

    def phrase(self, samples, evidence=None):
        en = recognize(self.english, samples)
        letters = re.sub("[^a-z]", "", en.lower())
        check = re.sub("[^a-z]", "", recognize(self.verifier, samples).lower())
        agreement = SequenceMatcher(None, letters, check, autojunk=False).ratio()
        words = self.joint.words(samples)
        if evidence is not None:
            evidence.extend(words)
        groups = [(ml, list(ws)) for ml, ws in groupby(words, is_ml)]
        english = set(re.findall("[a-z]+", en.lower()))
        switches = [w for word, _, _ in words for w in re.findall("[a-z]+", word.lower())]
        confirmed = {w for w in switches if len(w) >= 2 and w in english}
        # Full English requires independent agreement or a predominantly
        # English joint transcript backed by the specialist.
        if (len(letters) >= 10 and agreement >= 0.68) or (
                len(switches) >= 0.75 * len(words) and (confirmed or agreement > 0.5) and letters):
            return en
        if not words:
            return en if letters and agreement >= 0.45 else recognize(self.indic, samples)
        if len(groups) == 1:
            return recognize(self.indic, samples) if groups[0][0] else en
        if all(ml or len(span) < 3 for ml, span in groups):
            return self.borrowed(samples, words)
        if not confirmed:
            return " ".join(w[0] for w in words)
        # Boundaries are estimates from the transducer's emission times. Avoid
        # re-decoding isolated borrowed words with too little context.
        cuts = [0]
        for (_, left), (_, right) in zip(groups, groups[1:]):
            near = int((left[-1][2] + right[0][1]) * 8000)
            lo = max(cuts[-1], near - 2400)
            hi = min(len(samples), near + 1600)
            cut = min(range(lo, hi, 160),
                      key=lambda i: np.mean(samples[i:i+480]**2), default=lo)
            cuts.append(cut)
        cuts.append(len(samples))
        out = []
        for (ml, span), start, end in zip(groups, cuts, cuts[1:]):
            text = " ".join(w[0] for w in span)
            if end - start >= 24000 and len(span) >= 3:
                clip = samples[max(0, start-640):end+640]
                alt = recognize(self.indic if ml else self.english, clip)
                if alt and len(alt.split()) >= len(span)*0.5:
                    text = alt
            out.append(text)
        return " ".join(out)


    def borrowed(self, samples, words):
        # Keep Malayalam throughout. Anchor isolated English insertions to
        # the nearest Malayalam word using the two token time sequences.
        stream = self.indic.create_stream()
        stream.accept_waveform(16000, samples)
        self.indic.decode_stream(stream)
        result = stream.result
        timed = []
        for token, t in zip(result.tokens, result.timestamps):
            if not timed or token.startswith(" "):
                timed.append(["", t, t])
            timed[-1][0] += token.strip()
            timed[-1][2] = t
        if not timed:
            return " ".join(w[0] for w in words)
        used = set()
        for word, first, last in words:
            if re.search("[ഀ-ൿ]", word) or not re.search("[a-zA-Z]", word):
                continue
            center = (first + last)/2
            gap, index = min((abs(center - (a+b)/2), i) for i, (_, a, b) in enumerate(timed))
            if gap > 0.32 or index in used:
                # Never discard English because its alignment is ambiguous.
                return " ".join(w[0] for w in words)
            else:
                timed[index][0] = word
                used.add(index)
        return " ".join(w[0] for w in timed)


def phrases(samples):
    """Split once at a sustained interior pause, preserving both sides."""
    size = 320
    bins = len(samples)//size
    if bins > 300:
        rms = np.sqrt(np.mean(samples[:bins*size].reshape(-1, size)**2, axis=1))
        active = np.flatnonzero(rms > max(0.001, np.percentile(rms, 95) * 0.04))
        gaps = [(b-a, (a+b+1)//2*size) for a, b in zip(active, active[1:])
                if b-a >= 24 and a >= 65 and bins-b >= 65]
        if gaps:
            _, cut = max(gaps)
            yield samples[:cut]
            yield samples[cut:]
            return
    yield samples
