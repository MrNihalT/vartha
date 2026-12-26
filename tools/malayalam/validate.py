"""Compare feature paths on held-out public training sentences (no test use)."""
from features import *
sys.path.insert(0,str(ROOT/'tools/live-test'))
sys.path.insert(0,str(ROOT/'scripts'))
from evaluation import normalize,accuracy
from server import recognizer
import re


def collect():
    engine=recognizer()
    summary={}
    for i,(samples,ref) in enumerate(rows(TRAIN)):
        if i>=1400:break
        ref=normalize(ref)
        if not re.fullmatch('[ഀ-ൿ ]+',ref) or int(hashlib.sha256(ref.encode()).hexdigest()[:8],16)%10:continue
        p=CACHE/f'{i:05}.npz'
        if not p.exists():continue
        stream=engine.create_stream()
        stream.accept_waveform(16000,samples)
        engine.decode_stream(stream)
        with np.load(p) as z:
            for name,text in [('sherpa',stream.result.text),('fbank',str(z['raw']))]:
                sc=accuracy(ref,text)
                counts=summary.setdefault(name,np.zeros(5,dtype=int))
                counts+=np.array([1,sc['word_errors'],sc['reference_words'],sc['character_errors'],sc['reference_characters']])
    print(summary)


if __name__=='__main__':collect()
