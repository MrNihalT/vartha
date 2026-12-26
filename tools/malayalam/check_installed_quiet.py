"""Network-denied installed bundle replay of the low-volume public control."""
from mixed_eval import pairs, scores, sys, Counter, ROOT
from pathlib import Path
from check_mixed_parity import run
import numpy as np

if __name__ == '__main__':
    audio,ref=next(pairs())
    pcm=np.rint(audio*(72/np.max(np.abs(audio)))).astype('<i2')
    for version in (4,5):
        app=Path.home()/f'Applications/Vartha Mixed {version}.app'
        rows=run(app,'single',pcm.tobytes())
        result=scores(ref,' '.join(r['text'] for r in rows))
        print(version,dict(result),len(rows),sum(bool(r.get('checkAudio')) for r in rows),flush=True)
