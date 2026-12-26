"""Offline mixed-language omission probe. No transcript logging."""
from spacing_eval import DATA, TRAIN, ROOT, rows, normalize, pq, sys, json, Counter, recognizer
import numpy as np
import time
from bilingual import Bilingual
from worker import sections
from orthography import correct


def scores(ref, draft):
    # Minimum word edit cost, then minimum indels. Count D and I separately.
    a, b = normalize(ref).split(), normalize(draft).split()
    prev = [(i,i,0,i) for i in range(len(b)+1)]
    for i, x in enumerate(a, 1):
        row = [(i,i,i,0)]
        for j, y in enumerate(b, 1):
            c,k,d,n = prev[j-1]
            sub = (c+(x != y),k,d,n)
            c,k,d,n = prev[j]
            delete = (c+1,k+1,d+1,n)
            c,k,d,n = row[-1]
            row.append(min(sub, delete, (c+1,k+1,d,n+1)))
        prev = row
    cost,_,d,n = prev[-1]
    return Counter(words=len(a), errors=cost, deletions=d, insertions=n, substitutions=cost-d-n)


def eligible(english):
    paths = [DATA/'fleurs-en_us.parquet'] if english else [DATA/'fleurs-ml_in.parquet', DATA/'ml-validation-new.parquet']
    known = set()
    if not english:
        known.update(map(normalize, pq.read_table(TRAIN, columns=['transcription'])['transcription'].to_pylist()))
    for path in paths:
        for r in pq.read_table(path,columns=['transcription','num_samples']).to_pylist():
            if r['num_samples'] <= (9 if english else 16)*16000:
                known.add(normalize(r['transcription']))
    for path in paths:
        for audio, text in rows(path):
            key = normalize(text)
            if key and key not in known and len(audio) <= 25*16000:
                known.add(key)
                yield audio,text


def pairs():
    for i,(ml,en) in enumerate(zip(eligible(False),eligible(True))):
        (a,x),(b,y) = (ml,en) if i%2 == 0 else (en,ml)
        audio = np.concatenate([a,np.zeros([0,1920,4000][i%3],np.float32),b])
        yield np.clip(audio*32768,-32768,32767).astype('<i2').astype(np.float32)/32768, x+' '+y


def run(name, offset, count):
    model = Bilingual(recognizer())
    table = json.loads((ROOT/'models/weights/indic-adapted/ml-v1/spelling.json').read_text())
    total = Counter()
    t = time.monotonic()
    for i,(audio,ref) in enumerate(pairs()):
        if i < offset:
            continue
        if name == 'original':
            draft = ' '.join(correct(model.transcribe(audio[a:b]),table) for a,b in sections(audio)
                             if np.max(np.abs(audio[a:b]))>=0.003)
        else:
            from coverage_ml import decode
            draft = ' '.join(s['text'] for s in decode(model,audio,table))
        result = scores(ref,draft)
        print(i,dict(result),flush=True)
        total.update(result)
        total.update(clips=1,samples=len(audio))
        if total['clips']==count:
            break
    assert total['clips']==count
    print(json.dumps(dict(total,seconds=time.monotonic()-t)),flush=True)


if __name__ == '__main__':
    run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
