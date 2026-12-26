"""Same audio for each route. Save aggregate counts only."""
from collections import Counter, defaultdict
import json
import sys
import numpy as np
from check_languages import Bilingual, clips, recognizer, accuracy, PRIVATE
from evaluation import normalize
from review import review


def compare(skip, count=10):
    engine = Bilingual(recognizer())
    totals = defaultdict(Counter)
    for i, (ml, en) in enumerate(zip(clips("ml_in", count, skip), clips("en_us", count, skip))):
        first, second = (ml, en) if i%2 == 0 else (en, ml)
        pair = np.concatenate([first[0], np.zeros(4000, dtype="float32"), second[0]])
        for label, (samples, ref) in (("ml", ml), ("en", en), ("pair", (pair, first[1]+" "+second[1]))):
            draft = engine.transcribe(samples, "both")
            checked = review(engine, samples, draft)
            before = accuracy(ref, draft)["word_errors"]
            for mode, hyp in (("both", draft), ("review", checked)):
                score = accuracy(ref, hyp)
                row = totals[label+"_"+mode]
                row.update({k:score[k] for k in ("word_errors","reference_words",
                                                 "character_errors","reference_characters")})
                row["count"] += 1
                if mode == "review":
                    row["changed"] += int(draft != checked)
                    row["better"] += int(score["word_errors"] < before)
                    row["worse"] += int(score["word_errors"] > before)
                if label == "pair":
                    # Exact adjacent words, including the Malayalam ending.
                    edge = normalize(first[1]).split()[-1]+" "+normalize(second[1]).split()[0]
                    row["exact_join"] += int(" "+edge+" " in " "+normalize(hyp)+" ")
                if label == "ml":
                    row["last_two_codepoints"] += int(normalize(ref)[-2:] == normalize(hyp)[-2:])
        print(i+1, flush=True)
    for name, row in totals.items():
        assert row["count"] == count
        row["wer"] = row["word_errors"]/row["reference_words"]
        row["cer"] = row["character_errors"]/row["reference_characters"]
        print(name, round(row["wer"],3), round(row["cer"],3),row.get("exact_join"),row.get("last_two_codepoints"))
    with (PRIVATE / f"review-{skip}.json").open("x") as f:
        json.dump(dict(skip=skip, results=totals), f, indent=2)


if __name__ == "__main__":
    compare(int(sys.argv[1]))
