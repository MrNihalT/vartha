"""Compare actual bundled workers on the same public PCM without logging text."""
import json
from pathlib import Path
import subprocess
import wave


def run(bundle, flag, pcm):
    base = bundle/'Contents/Resources'
    command = [base/'python/bin/python3.12','-I','-B',base/'tools/mac/worker.py',
               'both','base','spell',flag]
    out = subprocess.run(command, input=pcm, stdout=subprocess.PIPE, check=True, cwd=base)
    return [json.loads(s) for s in out.stdout.splitlines()]


if __name__ == '__main__':
    with wave.open('private/phase-01/control-both.wav','rb') as source:
        assert (source.getnchannels(), source.getframerate(), source.getsampwidth()) == (1,16000,2)
        pcm = source.readframes(source.getnframes())
    apps = Path.home()/'Applications'
    old = apps/'Vartha Mixed.app'
    new = apps/'Vartha Mixed 2.app'
    baseline = run(old,'single',pcm)
    assert baseline and any(row['text'] for row in baseline)
    for flag in ('single','compare'):
        rows = run(new,flag,pcm)
        assert [{k:r[k] for k in ('start','end','text')} for r in rows] == baseline
        assert not any(r.get('reviewFailed') for r in rows)
        print(flag,'identical sections',len(rows),'alternates',sum(bool(r.get('alternate')) for r in rows),flush=True)
