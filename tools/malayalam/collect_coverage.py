"""Private replays of public speech for diagnosing coverage. No audio is written."""
from mixed_eval import Bilingual,recognizer,ROOT,json,pairs,sections,np,correct,Counter,scores,sys
from mixed_context import mixed
from bilingual import recognize
from consensus import compare
from recover import prepare, uncertain, select
from coverage_ml import decode
import os

def run(start,n):
    os.umask(0o077)
    model=Bilingual(recognizer())
    table=json.loads((ROOT/'models/weights/indic-adapted/ml-v1/spelling.json').read_text())
    dest=ROOT/'private/phase-01/mixed-coverage'
    dest.mkdir(exist_ok=True)
    for i,(audio,ref) in enumerate(pairs()):
        if i<start:continue
        if i>=start+n:break
        data=[]
        for a,b in sections(audio):
            part=prepare(audio[a:b])
            if np.max(np.abs(part))<.003:continue
            _,text,joint=mixed(model,part)
            ml=compare(model.indic,part,table)[1]
            en=recognize(model.english,part)
            short=' '.join(x['text'] for x in decode(model,part,table))
            data.append(dict(text=correct(text,table),ml=ml,en=en,joint=joint,short=short))
        with (dest/f'{i}.json').open('x') as f:json.dump(dict(ref=ref,rows=data),f)
        print(i,flush=True)


def replay(start,n):
    totals = [Counter(),Counter()]
    changes = Counter()
    for i in range(start,start+n):
        data = json.loads((ROOT/f'private/phase-01/mixed-coverage/{i}.json').read_text())
        original = ' '.join(r['text'] for r in data['rows'])
        updated = ' '.join(select(**r) if uncertain(r['text'],r['ml'],r['en'],r['joint'])
                           else r['text'] for r in data['rows'])
        results = [scores(data['ref'],t) for t in (original,updated)]
        for count,result in zip(totals,results):
            count.update(result)
        delta = results[1]['errors']-results[0]['errors']
        changes.update(clips=1,changed=int(original!=updated), better=int(delta<0), worse=int(delta>0))
    print(json.dumps(dict(original=totals[0],updated=totals[1],comparison=changes)))


if __name__=='__main__':
    (replay if '--replay' in sys.argv else run)(int(sys.argv[1]),int(sys.argv[2]))
