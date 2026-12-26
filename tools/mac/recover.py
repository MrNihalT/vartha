"""Restore words confirmed by both a mixed and a specialist reading."""
from difflib import SequenceMatcher
from collections import Counter
import re
import unicodedata
import numpy as np


def keys(text):
    return [''.join(c for c in unicodedata.normalize('NFC',token.casefold())
                    if unicodedata.category(c)[0] in 'LMN') for token in text.split()]


def insertions(base, other):
    """Only fill gaps, never overwrite an existing word. Avoid ambiguous anchors."""
    counts = Counter(base)
    for tag,i,j,a,b in SequenceMatcher(None,base,other,autojunk=False).get_opcodes():
        if tag != 'insert' or not 1 <= b-a <= 6:
            continue
        left = i>0 and a>0 and base[i-1]==other[a-1] and counts[base[i-1]]==1
        right = i<len(base) and b<len(other) and base[i]==other[b] and counts[base[i]]==1
        if not ((left and right) or (not i and right and not a)
                or (i==len(base) and left and b==len(other))):
            continue
        if not all(other[a:b]) or set(other[a:b]) & set(base[max(0,i-2):i+2]):
            continue
        yield i,a,b


def restore(text, joint, ml, en):
    base = keys(text)
    if not base:
        return text
    words = text.split()
    mixed = keys(joint)
    specialists = [keys(ml),keys(en)]
    for i,a,b in reversed(list(insertions(base,mixed))):
        gap = mixed[a:b]
        if any(any(c.isdigit() for c in word) for word in gap):
            continue
        # Require a matching sequence including at least one shared neighbour.
        for reading in specialists:
            options = [mixed[a-1:b]] if a else []
            if b<len(mixed):
                options.append(mixed[a:b+1])
            if any(reading[k:k+len(span)]==span for span in options for k in range(len(reading))):
                words[i:i] = joint.split()[a:b]
                break
    return ' '.join(words)


def prepare(part):
    """Lift quiet PCM without treating constant DC or digital silence as speech."""
    if not len(part):
        return part
    peak = float(np.max(np.abs(part)))
    if peak >= .003 or peak < 2/32768:
        return part
    centered = part - np.mean(part)
    level = float(np.max(np.abs(centered)))
    if level < 2/32768:
        return part
    # Do not amplify a stationary noise floor.
    blocks = len(part)//320
    if blocks < 5:
        return part
    energy = np.mean(centered[:blocks*320].reshape(-1,320)**2,axis=1)
    if np.percentile(energy,95) <= 5*np.percentile(energy,20):
        return part
    return centered*min(64,.05/level)


def agreement(text, ml, en):
    """Count words also heard in order by the corresponding specialist."""
    tokens = keys(text)
    count = 0
    for is_ml,reading in [(True,ml),(False,en)]:
        side = [t for t in tokens if t and bool(re.search('[ഀ-ൿ]',t)) == is_ml]
        count += sum(block.size for block in SequenceMatcher(
            None,side,keys(reading),autojunk=False).get_matching_blocks())
    return count


def uncertain(text, ml, en, joint=""):
    n = len(keys(text))
    return restore(text,joint,ml,en)!=text or n == 0 or agreement(text,ml,en) <= n-2 or (
        len(keys(en))>=n+3 and re.search('[a-z]',text,re.I) is not None)


def select(text,joint,ml,en,short):
    """Only promote longer evidence when the specialists also support it."""
    if not short:
        return text
    base = keys(text)
    other = keys(short)
    # When an English sentence is partially transliterated, only promote a
    # complete English pass if it preserves all already recognised English
    # in order and the joint pass also has a sustained English run.
    english = [t for t in base if re.search('[a-z]',t)]
    alignment = SequenceMatcher(None,english,other,autojunk=False)
    preserved = sum(b.size for b in alignment.get_matching_blocks())
    if (agreement(joint,ml,'') == 0 and len(english)>=3 and len(base)-len(english)>=2
            and len(other)>=len(base) and not re.search('[ഀ-ൿ]',short)
            and preserved==len(english) and len(other)-preserved>=2
            and agreement(short,'',en)>=.65*len(other)
            and agreement(joint,'',en)>=.5*len(keys(joint))
            and agreement(joint,'',en)>=3
            and not any(c.isdigit() for c in text+short)):
        return short
    # Require a third witness for an insertion and protect existing words.
    longer = restore(text,joint,ml,en)
    if longer!=text and keys(longer)==other:
        return longer
    return text
