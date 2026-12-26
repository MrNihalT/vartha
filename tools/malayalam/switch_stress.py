"""Re-use previously seen public sentences only as a targeted regression test."""
from check_context_mac import Bilingual, recognizer, ROOT, json, mixed, correct, scores, Counter, np
from check_languages import clips

model=Bilingual(recognizer())
table=json.loads((ROOT/'models/weights/indic-adapted/ml-v1/spelling.json').read_text())
totals=[Counter(),Counter()]
comparison=Counter()
for i,((en,x),(ml,y)) in enumerate(zip(clips('en_us',20,0),clips('ml_in',20,0))):
    if len(en)+len(ml)>16*16000:continue
    audio=np.concatenate((en,ml))
    original,updated,_=mixed(model,audio)
    a,b=[scores(x+' '+y,correct(t,table)) for t in (original,updated)]
    totals[0].update(a)
    totals[1].update(b)
    comparison.update(clips=1,changed=int(original!=updated),better=int(a['errors']>b['errors']),worse=int(a['errors']<b['errors']))
print(json.dumps(dict(original=totals[0],updated=totals[1],comparison=comparison)))
