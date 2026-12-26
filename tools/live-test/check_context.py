"""Collect local hypotheses once for comparisons with the lab's five-second cuts."""
from check_languages import Bilingual, clips, recognizer, PRIVATE
from review import review
import numpy as np
import json
import sys
import wave


def windows(audio):
    while len(audio)>96000:
        end=min(range(56000,79201,320),
                key=lambda i:(np.sum(audio[i-800:i+800].astype(float)**2),-i))
        yield audio[:end]
        audio=audio[end:]
    yield audio


def fixtures(offset, count):
    if offset < 0:
        from server import SAMPLES
        for i,path in enumerate(SAMPLES):
            with wave.open(str(path)) as f:
                yield str(i+1), np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('float32')/32768, None
        return
    for i,(ml,en) in enumerate(zip(clips("ml_in",count,offset),clips("en_us",count,offset))):
        first,second=(ml,en) if i%2==0 else (en,ml)
        yield 'ml',*ml
        yield 'en',*en
        yield 'pair',np.concatenate([first[0],np.zeros(4000,'float32'),second[0]]),first[1]+' '+second[1]


def collect(offset,count):
    from context_review import readings
    engine=Bilingual(recognizer())
    path=PRIVATE/f"context-{offset}.jsonl"
    with path.open('x') as f:
        for i,(lang,audio,ref) in enumerate(fixtures(offset,count)):
            sections=list(windows(audio))
            groups=[]
            for start in range(0,len(sections),2):
                pair=sections[start:start+2]
                drafts=[engine.transcribe(x) for x in pair]
                prior=[review(engine,x,d) for x,d in zip(pair,drafts)]
                groups.append(dict(paired=len(pair)==2,draft=" ".join(drafts), prior=" ".join(prior),
                                   **readings(engine,np.concatenate(pair))))
            print(json.dumps(dict(lang=lang,ref=ref,groups=groups)),file=f,flush=True)
            print(i+1,flush=True)


if __name__=='__main__':
    import os
    os.umask(0o077)
    collect(int(sys.argv[1]),10)
