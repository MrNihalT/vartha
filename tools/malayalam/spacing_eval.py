"""Paired evaluation on remaining distinct 9–16s FLEURS Malayalam sentences."""
from collections import Counter
import json
from features import DATA, ROOT, TRAIN, pq, rows, sys

for folder in ('tools/mac', 'tools/live-test', 'scripts'):
    sys.path.insert(0, str(ROOT/folder))
from evaluation import normalize, accuracy
from orthography import correct, respace
from server import recognizer


def remaining():
    test = DATA/'fleurs-ml_in.parquet'
    known = set(map(normalize, pq.read_table(TRAIN, columns=['transcription'])['transcription'].to_pylist()))
    for row in pq.read_table(test, columns=['transcription', 'num_samples']).to_pylist():
        if row['num_samples'] <= 9*16000:
            known.add(normalize(row['transcription']))
    skipped = 0
    for audio, ref in rows(test):
        key = normalize(ref)
        if not 9*16000 < len(audio) <= 16*16000 or key in known:
            continue
        known.add(key)
        if skipped < 120:
            skipped += 1
            continue
        yield audio, ref


if __name__ == '__main__':
    model = recognizer()
    table = json.loads((ROOT/'models/weights/indic-adapted/ml-v1/spelling.json').read_text())
    counts = Counter()
    for audio, ref in remaining():
        stream = model.create_stream()
        stream.accept_waveform(16000, audio)
        model.decode_stream(stream)
        original = correct(stream.result.text, table)
        candidate = respace(original, table)
        assert original.replace(' ', '') == candidate.replace(' ', '')
        before, after = [accuracy(ref, x) for x in (original, candidate)]
        delta = after['word_errors'] - before['word_errors']
        counts.update(clips=1, changed=int(original != candidate), improved=int(delta < 0),
                      regressed=int(delta > 0), words=before['reference_words'],
                      base_spell_errors=before['word_errors'], spacing_errors=after['word_errors'],
                      characters=before['reference_characters'], character_errors=before['character_errors'])
    assert counts['clips'] == 71
    print(json.dumps(counts, indent=2))
