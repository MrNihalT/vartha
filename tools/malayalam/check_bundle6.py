"""Offline comparisons of whole app workers. Log aggregate counts only."""
import argparse
import json
from pathlib import Path
import subprocess
import time

from mixed_eval import pairs, scores, np, ROOT
from seams import dangling

OLD = Path.home()/'Applications/Vartha Mixed 5.app'


def run(bundle, pcm, mode='both', labels=False, compare=False):
    base = bundle/'Contents/Resources'
    command = [base/'python/bin/python3.12','-I','-B',base/'tools/mac/worker.py',
               mode,'base','spell','compare' if compare else 'single']
    if labels:
        command.append('speakers')
    start = time.monotonic()
    process = subprocess.run(command,input=pcm,cwd=base,capture_output=True,timeout=420)
    if process.returncode:
        raise RuntimeError(f'Worker failed ({process.returncode})')
    rows = [json.loads(line) for line in process.stdout.splitlines()]
    assert rows[0]['start']==0 and rows[-1]['end']==len(pcm)/32000
    assert all(r['start']<r['end'] and not r.get('speakerFailed') for r in rows)
    assert all(a['end']==b['start'] for a,b in zip(rows,rows[1:]))
    print(bundle.stem,mode,round(len(pcm)/32000,3),'s,',len(rows),'sections,',
          sum(dangling(r['text']) for r in rows),'leading marks,',
          sum(bool(r.get('joinsNext')) for r in rows),'joins,',
          len({r['speaker'] for r in rows if r.get('speaker')}),'groups,',
          round(time.monotonic()-start,2),'s wall',flush=True)
    return rows


def check_edge(app, audio):
    pcm = subprocess.check_output([ROOT/'.cache/readtake',audio],stderr=subprocess.DEVNULL)
    baseline = run(OLD,pcm)
    revised = run(app,pcm)
    assert len(revised)==len(baseline)
    for old,new in zip(baseline,revised):
        assert (old['start'],old['end'])==(new['start'],new['end'])
        if new.get('beforeJoin'):
            assert old['text']==new['beforeJoin']
    assert not any(dangling(r['text']) for r in revised)
    assert any(r.get('joinsNext') for r in revised)
    for mode in ('ml','en'):
        assert run(OLD,pcm,mode,compare=True)==run(app,pcm,mode,compare=True)
        print(mode,'identical',flush=True)


def public(app):
    samples = pairs()
    a,x = next(samples)
    b,y = next(samples)
    quiet = np.rint(a*(72/np.max(np.abs(a)))).astype('<i2')
    quiet[len(quiet)//2] = 32000
    for bundle in (OLD,app):
        rows = run(bundle,quiet.tobytes())
        print('Quiet with impulse',dict(scores(x,' '.join(r['text'] for r in rows))),flush=True)
    audio = np.concatenate([a,b,a,b,a])
    pcm = (audio*32768).astype('<i2').tobytes()
    rows = run(app,pcm,labels=True)
    assert len({r['speaker'] for r in rows if r.get('speaker')})>=2
    assert all(r.get('speaker') or r.get('overlap') for r in rows if r['text'])
    ref = ' '.join([x,y,x,y,x])
    print('Constructed',dict(scores(ref,' '.join(r['text'] for r in rows))),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--edge',type=Path,help='Authorized local boundary control only')
    parser.add_argument('--public',action='store_true')
    parser.add_argument('--app',type=Path,default=Path.home()/'Applications/Vartha Mixed 6.app')
    args=parser.parse_args()
    if args.edge: check_edge(args.app.resolve(),args.edge)
    if args.public: public(args.app.resolve())
