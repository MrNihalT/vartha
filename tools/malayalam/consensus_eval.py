"""Fresh FLEURS validation split, exclude all local train and test sentences."""
from spacing_eval import DATA, ROOT, TRAIN, pq, rows, normalize, accuracy, recognizer, Counter, json
from consensus import compare
import hashlib
import sys
skip = 64 if "--replicate" in sys.argv else 0
import time

path = DATA/'ml-validation-new.parquet'
known = set()
for source in (TRAIN, DATA/'fleurs-ml_in.parquet'):
    known.update(map(normalize, pq.read_table(source, columns=['transcription'])['transcription'].to_pylist()))
table = json.loads((ROOT/'models/weights/indic-adapted/ml-v1/spelling.json').read_text())
model = recognizer()
counts = Counter()
start = time.monotonic()
for audio, ref in rows(path):
    key = normalize(ref)
    if not 3*16000 <= len(audio) <= 16*16000 or not key or key in known:
        continue
    known.add(key)
    if skip:
        skip -= 1
        continue
    original, candidate = compare(model, audio, table)
    a, b = [accuracy(ref, x) for x in (original, candidate)]
    delta = b['word_errors'] - a['word_errors']
    counts.update(clips=1, changed=int(original != candidate), improved=int(delta < 0),
                  regressed=int(delta > 0), words=a['reference_words'],
                  base_spell_errors=a['word_errors'], consensus_errors=b['word_errors'],
                  characters=a['reference_characters'], base_character_errors=a['character_errors'],
                  consensus_character_errors=b['character_errors'], samples=len(audio))
    if counts['clips'] == 64:
        break
print(json.dumps(dict(counts, seconds=time.monotonic()-start, sha256=hashlib.sha256(path.read_bytes()).hexdigest()), indent=2))
