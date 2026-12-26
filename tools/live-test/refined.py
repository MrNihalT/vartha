"""Experimental switch handling. Times are seconds relative to this chunk."""
from difflib import SequenceMatcher
from itertools import groupby
import re

import numpy as np

from bilingual import is_ml, recognize, phrases

CHILLU = {"ല്": "ൽ", "ള്": "ൾ", "ര്": "ർ", "ന്": "ൻ", "ണ്": "ൺ"}
LATIN = re.compile("[a-z]+", re.I)


def timed_indic(engine, samples):
    stream = engine.create_stream()
    stream.accept_waveform(16000, samples)
    engine.decode_stream(stream)
    result = stream.result
    words = []
    boundary = True
    for token, t in zip(result.tokens, result.timestamps):
        if not token.strip():
            boundary = True
            continue
        if boundary or token.startswith(" "):
            words.append(["", t, t])
        words[-1][0] += token.strip()
        words[-1][2] = t
        boundary = False
    return words


def center(word):
    return (word[1]+word[2])/2


def merge(indic, joint, evidence):
    # Match Malayalam neighbours first. RNNT emissions often lag CTC.
    if not indic:
        return " ".join(w[0] for w in joint)
    anchors = {}
    for j, word in enumerate(joint):
        if not is_ml(word) or LATIN.search(word[0]):
            continue
        for i in sorted(range(len(indic)), key=lambda k: abs(center(word)-center(indic[k])-0.24)):
            target = indic[i]
            if i in anchors.values() or abs(center(word)-center(target)-0.24) > 0.5:
                continue
            old = target[0]
            if old == word[0] or (old[-2:] in CHILLU and
                                  old[:-2]+CHILLU[old[-2:]] == word[0]):
                anchors[j] = i
                target[0] = word[0]
                break
    delays = [center(joint[j])-center(indic[i]) for j, i in anchors.items()]
    delay = float(np.median(delays)) if delays else 0.24
    used = set(anchors.values())
    for j, word in enumerate(joint):
        parts = LATIN.findall(word[0].lower())
        if not parts:
            continue
        confirmed = any(p in evidence and len(p) >= 2 for p in parts)
        nearby = j-1 in anchors or j+1 in anchors
        if not confirmed and not (nearby and len(parts[0]) >= 3 and not is_ml(word)):
            continue
        lo = max((i+1 for k,i in anchors.items() if k < j), default=0)
        hi = min((i for k,i in anchors.items() if k > j), default=len(indic))
        candidates = [(abs(center(word)-delay-center(indic[i])), i)
                      for i in range(lo, hi) if i not in used]
        if not candidates:
            continue
        gap, i = min(candidates)
        if gap > (0.32 if confirmed else 0.18):
            continue
        # Keep inflected forms intact if only the English stem was heard.
        if not is_ml(word) and indic[i][0].endswith(
                ("ത്തിൽ", "ത്തിൽനിന്ന്", "യിൽ", "ിൽ", "ില്", "ിന്", "ിന്റെ",
                 "ുടെ", "കൾ", "ാണ്", "ിലേക്ക്", "ോടെ", "ുമായി", "ുക്ക്")):
            continue
        indic[i][0] = word[0]
        anchors[j] = i
        used.add(i)
    return " ".join(w[0] for w in indic)


def refined(model, samples, split=True):
    # A clear pause can separate languages even when one decoder misses
    # the entire second language. Detect it before asking for script labels.
    if split:
        parts = list(phrases(samples))
        if len(parts) > 1:
            return " ".join(refined(model, part, False) for part in parts).strip()
    words = model.joint.words(samples)
    if not words:
        return model.phrase(samples)
    groups = [(ml, list(ws)) for ml, ws in groupby(words, is_ml)]
    if len(groups) == 1 and not groups[0][0]:
        return recognize(model.english, samples)
    # Re-evaluate a sustained switch on either side of an acoustic pause.
    # Never carve an isolated term or suffix out of its context.
    if split:
        for (_, left), (_, right) in zip(groups, groups[1:]):
            if min(len(left), len(right)) < 3:
                continue
            near = int(((left[-1][2]+right[0][1])/2-0.24)*16000)
            cuts = range(max(24000, near-6400), min(len(samples)-24000, near+6400), 320)
            if not cuts:
                continue
            def power(i):
                return np.mean(samples[i-960:i+960]**2)
            cut = min(cuts, key=power)
            if power(cut) < 0.02*np.mean(samples**2):
                return " ".join((refined(model, samples[:cut], False),
                                 refined(model, samples[cut:], False))).strip()
    en = recognize(model.english, samples)
    evidence = set(LATIN.findall(en.lower()))
    ml_count = sum(is_ml(w) for w in words)
    if ml_count <= len(words)*0.25 or (ml_count == len(words) <= 4 and len("".join(LATIN.findall(en))) >= 10):
        check = recognize(model.verifier, samples)
        letters = lambda s: "".join(LATIN.findall(s.lower()))
        if en and SequenceMatcher(None, letters(en), letters(check), autojunk=False).ratio() >= 0.68:
            return en
    if any(not ml and len(span) >= 3 for ml, span in groups):
        return " ".join(w[0] for w in words)
    # Two confirmed adjacent English words may map to one CTC word.
    # Keep the joint span intact instead of dropping half of it.
    compact = "".join(LATIN.findall(en.lower()))
    if any(not ml and len(span) == 2 and
           (all(w[0].lower() in evidence for w in span) or
            "".join(w[0].lower() for w in span) in compact)
           for ml, span in groups):
        return " ".join(w[0] for w in words)
    return merge(timed_indic(model.indic, samples), words, evidence)
