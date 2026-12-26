"""Paired Mixed 4 versus gap recovery on public data. Report only counts."""
from mixed_eval import Bilingual,recognizer,ROOT,json,pairs,sections,np,correct,Counter,scores,sys
from mixed_context import mixed
from bilingual import recognize
from consensus import compare
from recover import select,prepare,uncertain
from coverage_ml import decode


def evaluate(offset,count):
    model=Bilingual(recognizer())
    table=json.loads((ROOT/'models/weights/indic-adapted/ml-v1/spelling.json').read_text())
    totals=[Counter(),Counter()]
    changes=Counter()
    for i,(audio,ref) in enumerate(pairs()):
        if i<offset: continue
        readings=[]
        for a,b in sections(audio):
            raw=audio[a:b]
            part=prepare(raw)
            if np.max(np.abs(part))<.003:continue
            _,text,joint=mixed(model,part)
            text=correct(text,table)
            ml=compare(model.indic,part,table)[1]
            en=recognize(model.english,part)
            recovered=text
            if uncertain(text,ml,en,joint):
                short=' '.join(r['text'] for r in decode(model,part,table) if r['text'])
                recovered=select(text,joint,ml,en,short)
            readings.append((text if np.max(np.abs(raw))>=.003 else '',recovered))
        texts=[' '.join(x[n] for x in readings) for n in (0,1)]
        results=[scores(ref,t) for t in texts]
        for total,result in zip(totals,results):
            total.update(result)
        delta=results[1]['errors']-results[0]['errors']
        changes.update(clips=1,changed=int(texts[0]!=texts[1]),better=int(delta<0),worse=int(delta>0))
        if changes['clips']==count:break
    assert changes['clips']==count
    print(json.dumps(dict(original=totals[0],updated=totals[1],comparison=changes)))


if __name__=='__main__':
    evaluate(int(sys.argv[1]),int(sys.argv[2]))
