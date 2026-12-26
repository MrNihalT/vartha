"""Route sustained switches at acoustic pauses. Keep isolated words in context."""
from difflib import SequenceMatcher
from itertools import groupby
import re
import numpy as np
from bilingual import recognize
from consensus import compare
from refined import timed_indic

ML = re.compile('[ഀ-ൿ]')
EN = re.compile("[a-zA-Z]+(?:['’][a-zA-Z]+)?")


def stable(word, second):
    return any(word[0].casefold()==other.casefold() and abs(word[1]+.12-t)<.32
               for other,t,_ in second)


def boundary(audio, left, right):
    # RNNT emissions follow speech. Search for an actual quiet region, not
    # the timestamp of the last letter, which can already be in the next word.
    lo = max(16000, int((left[2]-.48)*16000))
    hi = min(len(audio)-16000, int((right[1]+.08)*16000))
    if hi <= lo:
        return None
    def energy(i):
        return np.mean(audio[i-800:i+800]**2)
    cut = min(range(lo,hi,160),key=energy)
    return cut if energy(cut)<.025*np.mean(audio**2) else None


def english_end(words, first):
    groups = [(flag,list(items)) for flag,items in groupby(range(len(words)),
              lambda i: bool(EN.fullmatch(words[i][0])))]
    for flag,run in groups:
        if not flag or len(run)<3:
            continue
        if first and run[0]<=2 and sum(bool(ML.search(w[0])) for w in words[run[-1]+1:])>=2:
            return run[-1]+1
        if not first and run[-1]>=len(words)-3 and sum(bool(ML.search(w[0])) for w in words[:run[0]])>=2:
            return run[0]


def english_supported(text, verifier, span):
    heard = EN.findall(text.casefold())
    other = EN.findall(verifier.casefold())
    expected = [w[0].casefold() for w in span if EN.fullmatch(w[0])]
    def shared(a,b):
        return sum(block.size for block in SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks())
    return (len(heard)>=3 and shared(heard,expected)>=2
            and shared(heard,other)>=max(2,len(heard)*.5))


def loanwords(indic, evidence, second, offset):
    """Map a word to its own CTC onset, never to the following verb."""
    slots = [w[0] for w in indic]
    used = set()
    for j,word in enumerate(evidence):
        if not EN.fullmatch(word[0]) or not stable(word,second):
            continue
        if any(0<=k<len(evidence) and EN.fullmatch(evidence[k][0]) for k in (j-1,j+1)):
            continue
        target = word[1]-offset-.24
        candidates = [(abs(w[1]-target),i) for i,w in enumerate(indic) if i not in used]
        if not candidates:
            continue
        gap,i = min(candidates)
        if gap>.20 or any(indic[i][0]==w[0] for w in evidence if ML.search(w[0])):
            continue
        slots[i] = word[0]
        used.add(i)
    return ' '.join(slots)


def route(model, audio, words, second, previous):
    if not second:
        return previous
    for first in (True,False):
        index = english_end(words,first)
        if not index:
            continue
        cut = boundary(audio,words[index-1],words[index])
        if cut is None:
            continue
        en,ml = (audio[:cut],audio[cut:]) if first else (audio[cut:],audio[:cut])
        english,indic = (words[:index],words[index:]) if first else (words[index:],words[:index])
        text = recognize(model.english,en)
        if not english_supported(text,recognize(model.verifier,en),english):
            continue
        if any(EN.fullmatch(w[0]) for w in indic):
            side = loanwords(timed_indic(model.indic,ml),indic,second,cut/16000 if first else 0)
        else:
            _,side = compare(model.indic,ml,None)
        if not side or len(side.split())<.7*len(indic):
            continue
        return ' '.join((text,side) if first else (side,text))
    # Preserve surrounding Malayalam when the old nearest-word substitution
    # hit the following verb. Only borrow well corroborated mixed phrases.
    loans = [i for i,w in enumerate(words) if EN.fullmatch(w[0])]
    # A lone English-looking token can be a misheard Malayalam name.
    # Require multiple distinct switches plus a missing Malayalam neighbour.
    old = set(previous.split())
    if (len({words[i][0].casefold() for i in loans})>=2
            and any(i+1<len(words) and words[i+1][0] not in old and stable(words[i+1],second)
                    for i in loans)
            and all(0<i<len(words)-1 and ML.search(words[i-1][0])
                      and ML.search(words[i+1][0]) and stable(words[i],second) for i in loans)
            and sum(stable(w,second) for w in words)>=.75*len(words)
            and len(words)>=.85*len(previous.split())):
        return ' '.join(w[0] for w in words)
    return previous
