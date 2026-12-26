"""Check mixed speech under attenuation and silence without keeping waveforms."""
from mixed_eval import pairs,scores,sys,Counter
from worker import transcribe
import numpy as np
import json

if __name__ == '__main__':
    audio,ref=next(pairs())
    weak=np.rint(audio*(72/np.max(np.abs(audio)))).astype('<i2').astype('float32')/32768
    assert np.max(np.abs(weak))<.003
    rows=list(transcribe(weak,'both',False,True))
    result=scores(ref,' '.join(r['text'] for r in rows))
    print(json.dumps(dict(old=scores(ref,''),new=result,sections=len(rows),
                          empty=sum(not r['text'] for r in rows))))
