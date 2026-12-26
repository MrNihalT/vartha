"""Paired public comparison for the Mac mixed-context rule."""
from mixed_eval import Bilingual,recognizer,ROOT,json,pairs,sections,np,correct,Counter,scores,sys
from mixed_context import mixed


def run(offset,count):
    model=Bilingual(recognizer())
    table=json.loads((ROOT/'models/weights/indic-adapted/ml-v1/spelling.json').read_text())
    totals=[Counter(),Counter()]
    changes=Counter()
    for i,(audio,ref) in enumerate(pairs()):
        if i<offset: continue
        readings=[mixed(model,audio[a:b]) for a,b in sections(audio)
                  if np.max(np.abs(audio[a:b]))>=0.003]
        texts=[' '.join(correct(x[n],table) for x in readings) for n in (0,1)]
        results=[scores(ref,t) for t in texts]
        for total,result in zip(totals,results):
            total.update(result)
        delta=results[1]['errors']-results[0]['errors']
        changes.update(clips=1,changed=int(texts[0]!=texts[1]),better=int(delta<0),worse=int(delta>0))
        if changes['clips']==count:break
    assert changes['clips']==count
    print(json.dumps(dict(original=totals[0],updated=totals[1],comparison=changes)))


if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]))
