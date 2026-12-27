"""Offline mixed-mode regression on reused public FLEURS pairs. Print only counts."""
from mixed_eval import pairs, scores, Bilingual, recognizer, sys, Counter, json
from unittest.mock import patch
from worker import transcribe
from seams import dangling
import importlib.util
from pathlib import Path


def load_old(name):
    path=Path.home()/'Applications/Vartha Mixed 5.app/Contents/Resources/tools/mac'/f'{name}.py'
    spec=importlib.util.spec_from_file_location('baseline_'+name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(start,count):
    # Share the expensive recognizers, but isolate the two changed modules.
    with patch.dict(sys.modules,{'recover':load_old('recover')}):
        baseline=load_old('worker')
    model=Bilingual(recognizer())
    totals=[Counter(),Counter()]
    changes=Counter()
    with patch('bilingual.Bilingual',return_value=model), patch('worker.engine'),patch.object(baseline,'engine'):
        for i,(audio,ref) in enumerate(pairs()):
            if i<start: continue
            texts=[]
            for fn,total in zip([baseline.transcribe,transcribe],totals):
                rows=list(fn(audio,'both',False,True))
                assert rows[0]['start']==0 and rows[-1]['end']==len(audio)/16000
                assert all(a['end']==b['start'] for a,b in zip(rows,rows[1:]))
                text=' '.join(r['text'] for r in rows)
                texts.append(text)
                total.update(scores(ref,text))
                total.update(leading_marks=sum(dangling(r['text']) for r in rows))
            delta=scores(ref,texts[1])['errors']-scores(ref,texts[0])['errors']
            changes.update(clips=1,changed=int(texts[0]!=texts[1]),better=int(delta<0),worse=int(delta>0))
            print(i,delta,flush=True)
            if changes['clips']==count: break
    assert changes['clips']==count
    print(json.dumps(dict(original=totals[0],updated=totals[1],comparison=changes)))


if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]))
