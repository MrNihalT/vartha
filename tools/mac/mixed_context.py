"""Preserve a corroborated language switch inside a longer recognition window."""
from difflib import SequenceMatcher
import re
import numpy as np
from bilingual import phrases

ML = re.compile('[ഀ-ൿ]')
EN = re.compile('[a-z]+', re.I)


def key(word):
    return word.casefold().strip('.,?!:;"()')


def repair(primary, words, padded):
    """Only change anchored spans with a matching second mixed reading."""
    draft = primary.split()
    tokens = [w[0] for w in words]
    stable = [any(key(t)==key(other) and abs(start+.12-time)<.32
                  for other,time,_ in padded) for t,start,_ in words]
    alignment = SequenceMatcher(None, list(map(key,draft)),list(map(key,tokens)),autojunk=False)
    if not ML.search(primary):
        # English specialists sometimes agree on a transliteration. Preserve
        # their English words up to a shared anchor, including insertions.
        for i,j,n in alignment.get_matching_blocks():
            if n < 1:
                continue
            tail = tokens[j+n:]
            head = tokens[:j]
            if (i+n >= 3 and j+n >= 3 and len(tail)>=2 and
                    ML.search(tail[0]) and sum(bool(ML.search(w)) for w in tail)>=2
                    and all(stable[j+n:]) and len(tail)>=0.6*len(draft[i+n:])):
                return ' '.join(draft[:i+n]+tail)
            if (len(tokens)-j>=3 and len(head)>=2 and ML.search(head[-1])
                    and sum(bool(ML.search(w)) for w in head)>=2
                    and all(stable[:j]) and len(head)>=0.6*i):
                return ' '.join(head+draft[i:])
    else:
        # An English loan can appear twice when the CTC timing replaces
        # the *next* word. Only repair between exact shared neighbours.
        for j in range(1,len(tokens)-2):
            if not EN.fullmatch(tokens[j]) or not all(stable[j-1:j+3]):
                continue
            if not all(ML.search(tokens[k]) for k in (j-1,j+1,j+2)):
                continue
            hits = [i for i in range(2,len(draft)-1)
                    if key(draft[i])==key(tokens[j])
                    and key(draft[i-2])==key(tokens[j-1])
                    and key(draft[i+1])==key(tokens[j+2])
                    and ML.search(draft[i-1])]
            if len(hits)==1:
                i=hits[0]
                draft[i-1:i+1]=tokens[j:j+2]
    return ' '.join(draft)


def mixed(model, samples, specialists=True):
    originals, updated, joint = [], [], []
    for clip in phrases(samples):
        evidence = []
        original = model.phrase(clip,evidence=evidence)
        candidate = original
        if sum(bool(ML.search(w[0])) for w in evidence)>=2 and EN.search(original):
            try:
                second = model.joint.words(np.pad(clip,(1920,4800)))
            except (RuntimeError, ValueError):
                second = []
            candidate = repair(original,evidence,second)
            if specialists:
                from specialists import route
                original = candidate
                candidate = route(model,clip,evidence,second,original)
        originals.append(original)
        updated.append(candidate)
        joint.append(' '.join(w[0] for w in evidence) or original)
    return tuple(' '.join(filter(None, group)) for group in (originals, updated, joint))
