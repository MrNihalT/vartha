"""Reconsider adjacent chunks as one utterance after capture."""
import numpy as np


def readings(model, audio):
    from bilingual import recognize
    padded=np.pad(audio,(2000,4000))
    return dict(joint=model.joint.transcribe(padded), indic=recognize(model.indic,padded),
                english=recognize(model.english,padded))


def suggest(draft, joint, indic, english):
    from review import reconcile, edits, key
    from difflib import SequenceMatcher
    import re

    checked = reconcile(draft, joint, indic, english)
    out = checked.split()
    base = list(map(key, out))
    ml = indic.split()
    tokens = list(map(key, ml))
    both = list(map(key, joint.split()))
    supported = edits(base, both)
    for (i,j),(a,b) in edits(base,tokens).items():
        if j-i != 1 or b-a != 1:
            continue
        old, new = base[i], tokens[a]
        if not all(re.fullmatch("[ഀ-ൿ]+", w) and len(w) >= 4 for w in (old,new)):
            continue
        # A longer Malayalam decode can recover word endings across a cut.
        # Require a common stem and a nearby matching word. Avoid reversing
        # a word that the mixed model already supports.
        if (i,j) not in supported or old in both or old[:3]!=new[:3]:
            continue
        neighbour = ((i and a and base[i-1]==tokens[a-1]) or
                     (j<len(base) and b<len(tokens) and base[j]==tokens[b]))
        if neighbour and SequenceMatcher(None,old,new).ratio()>=0.72:
            out[i] = ml[a]
    text=" ".join(out)
    # An independent reading is available even when no safe edit was found.
    alternative = joint if re.search("[ഀ-ൿ]",draft) else english
    if list(map(key,alternative.split())) == list(map(key,text.split())):
        alternative = ""
    return dict(text=text, alternative=alternative)
