"""Small local reference probe. Keep all raw audio and text out of reports."""
from collections import defaultdict
from io import BytesIO
import json
import sys

import numpy as np
import pyarrow.parquet as pq
import soundfile as sf

from bilingual import Bilingual, recognize
from server import PRIVATE, ROOT, decode, recognizer
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation import accuracy


def clips(lang, count, skip):
    table = pq.ParquetFile(PRIVATE / f"fleurs-{lang}.parquet")
    for batch in table.iter_batches(batch_size=16):
        for row in batch.to_pylist():
            samples, rate = sf.read(BytesIO(row["audio"]["bytes"]), dtype="float32")
            assert rate == 16000 and samples.ndim == 1
            if 2 <= len(samples)/rate <= 9:
                if skip:
                    skip -= 1
                    continue
                yield samples, row["transcription"]
                count -= 1
                if not count:
                    return


def run(count, dest, skip):
    engine = recognizer()
    model = Bilingual(engine)
    scores = defaultdict(list)

    def evaluate(name, ref, text):
        scores[name].append(accuracy(ref, text))

    for i, ((ml, mr), (en, er)) in enumerate(zip(clips("ml_in", count, skip), clips("en_us", count, skip))):
        for lang, samples, ref in [("ml", ml, mr), ("en", en, er)]:
            evaluate(lang+"_ml", ref, model.transcribe(samples, "gama"))
            evaluate(lang+"_both", ref, model.transcribe(samples))
            if lang == "en":
                evaluate("en_parakeet", ref, recognize(model.english, samples))
            if lang == "ml":
                evaluate("ml_indic", ref, decode(engine, "indic", (samples*32767).astype("<i2").tobytes())["text"])
        parts = [(ml, mr), (en, er)][::1 if i%2==0 else -1]
        both = np.concatenate((parts[0][0], np.zeros(4000, dtype="float32"), parts[1][0]))
        reference = " ".join(t for _, t in parts)
        evaluate("pair_ml", reference, model.transcribe(both, "gama"))
        evaluate("pair_both", reference, model.transcribe(both))
        if skip >= 30:
            previous = decode(None, "mixed", np.clip(both*32768, -32768, 32767).astype("<i2").tobytes())
            evaluate("pair_manglish", reference, previous["text"])
        if i == 0:
            print({k:round(v[0]["cer"],3) for k,v in scores.items()},flush=True)
    report = {}
    for k, values in scores.items():
        def ratio(num, den):
            return sum(x[num] for x in values)/sum(x[den] for x in values)
        report[k] = dict(count=len(values),wer=ratio("word_errors","reference_words"),
                         cer=ratio("character_errors","reference_characters"))
    print(report)
    with dest.open("x") as f:
        json.dump(report, f, indent=2)


if __name__ == "__main__":
    skip = int(sys.argv[1])
    run(10, PRIVATE / f"bilingual-{skip}.json", skip)
