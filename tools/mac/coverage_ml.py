"""Mixed speech coverage. Keep the joint pass available for human review."""
from difflib import SequenceMatcher
from itertools import groupby
import re

import numpy as np

from bilingual import recognize, is_ml
from consensus import compare
from orthography import correct
from refined import merge, timed_indic, LATIN

RATE = 16000


def ranges(audio):
    """Prefer sustained pauses, with contiguous ownership of every sample."""
    step = 320
    frames = len(audio)//step
    rms = np.sqrt(np.mean(audio[:frames*step].reshape(-1, step)**2, axis=1))
    start = 0
    while start < len(audio):
        stop = min(len(audio), start+10*RATE)
        local = rms[start//step:stop//step]
        quiet = local <= np.percentile(local, 95)*0.04 if len(local) else []
        gaps = []
        for low, group in groupby(enumerate(quiet), key=lambda pair: pair[1]):
            if not low:
                continue
            indices = [i for i,_ in group]
            mid = start + (indices[0]+indices[-1]+1)//2*step
            if len(indices)>=7 and start+2*RATE <= mid <= len(audio)-2*RATE:
                gaps.append((len(indices),mid))
        if gaps:
            stop = max(gaps)[1]
        elif stop < len(audio):
            stop = min(range(start+5*RATE,start+9*RATE,step),
                       key=lambda i: np.mean(audio[i-960:i+960]**2))
        yield start,stop
        start = stop


def split_switch(words, audio):
    groups = [(ml,list(group)) for ml,group in groupby(words,is_ml)]
    for (_,left),(_,right) in zip(groups,groups[1:]):
        if min(len(left),len(right)) < 3:
            continue
        near = int(((left[-1][2]+right[0][1])/2-0.24)*RATE)
        choices = range(max(24000,near-7200),min(len(audio)-24000,near+7200),320)
        if choices:
            cut = min(choices,key=lambda i: np.mean(audio[i-640:i+640]**2))
            if np.mean(audio[cut-640:cut+640]**2) < np.mean(audio**2)*0.04:
                return cut


def read(model, audio, table, split=True):
    padded = np.pad(audio,(0,4800))
    words = model.joint.words(padded)
    joint = ' '.join(w[0] for w in words)
    if split:
        cut = split_switch(words,audio)
        if cut:
            halves = [read(model, a, table, False)[0] for a in (audio[:cut],audio[cut:])]
            if all(halves):
                return ' '.join(halves),joint
    en = recognize(model.english,padded)
    evidence = set(LATIN.findall(en.lower()))
    ml = sum(map(is_ml,words))
    verifier = recognize(model.verifier,padded)
    a,b = [''.join(LATIN.findall(t.lower())) for t in (en,verifier)]
    agreement = SequenceMatcher(None,a,b,autojunk=False).ratio()
    if a and (not ml and words or (ml<=1 and agreement>=0.72)):
        return en,joint
    # A joint decoder can transliterate entire Malayalam runs as English.
    # Require support before giving those runs precedence over Indic.
    confirmed = {w for w in LATIN.findall(joint.lower()) if len(w)>1 and w in evidence}
    if ml and not confirmed and agreement<0.5:
        _,text = compare(model.indic,audio,table)
        return text or joint,joint
    if not words or ml == len(words):
        _, text = compare(model.indic,audio,table)
        return text or joint or en,joint
    english_runs = [list(group) for lang,group in groupby(words,is_ml) if not lang]
    if any(len(run)>=2 for run in english_runs):
        text = joint
    else:
        text = merge(timed_indic(model.indic,padded),words,evidence)
        if len(text.split()) < 0.8*len(words):
            text = joint
    return correct(text,table) if table else text,joint


def decode(model,audio,table):
    for start,end in ranges(audio):
        part = audio[start:end]
        peak = float(np.max(np.abs(part)))
        text = alternate = ''
        if peak and len(part)>=1600:
            if peak<0.03:
                part = part*min(64,0.1/peak)
            text,alternate = read(model,part,table)
        yield dict(start=start/RATE,end=end/RATE,text=text,
                   alternate=alternate if alternate!=text else '',
                   missed=bool(peak and not text))
