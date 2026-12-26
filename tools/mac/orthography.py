"""Malayalam spelling decisions from public training-split word and suffix counts."""
from collections import Counter
import json
import re
import unicodedata

ENDINGS = {"ല്":"ൽ","ള്":"ൾ","ര്":"ർ","ന്":"ൻ","ണ്":"ൺ"}
ML = re.compile(r"[ഀ-ൿ]+")


def learn(sentences):
    counts = Counter()
    for sentence in sorted(set(sentences)):
        for word in unicodedata.normalize('NFC', sentence).split():
            if ML.fullmatch(word):
                counts[word] += 1
    suffix = Counter()
    for word,n in counts.items():
        for k in range(1,min(9,len(word))+1):
            suffix[word[-k:]] += n
    return dict(words=dict(counts),suffix=dict(suffix))


def correct(text, table):
    words, suffix = table['words'], table['suffix']
    def ending(word):
        if len(word)<4 or word[-2:] not in ENDINGS:
            return word
        target = word[:-2]+ENDINGS[word[-2:]]
        if words.get(target,0)>=2 and words.get(word,0)==0:
            return target
        if words.get(word,0)>0:
            return word
        for k in range(min(len(word)-2,7),-1,-1):
            good=suffix.get(target[-k-1:],0)
            bad=suffix.get(word[-k-2:],0)
            if good+bad>=12:
                return target if good>=12*(1+bad) else word
        return word

    result=[]
    for token in text.split():
        if not ML.fullmatch(token):
            result.append(token)
            continue
        word=ending(token)
        if result and ML.fullmatch(result[-1]) and words.get(result[-1]+word,0)>=3 and (
                not words.get(result[-1]) or not words.get(word)):
            result[-1]+=word
            continue
        if len(word)>=7 and word not in words:
            splits=[(words.get(word[:i],0)*words.get(word[i:],0),i) for i in range(2,len(word)-1)]
            weight,i=max(splits)
            if weight>=12:
                result.extend([word[:i],word[i:]])
                continue
        result.append(word)
    return ' '.join(result)


def respace(text, table):
    """Recheck boundaries without changing any letters in the first pass."""
    words = table['words']
    result = []
    for token in text.split():
        if not ML.fullmatch(token):
            result.append(token)
            continue
        if result and ML.fullmatch(result[-1]) and (
                token not in words or result[-1] not in words):
            joined = result[-1] + token
            if joined in words:
                result[-1] = joined
                continue
        if len(token) >= 6 and token not in words:
            splits = [(token[:i], token[i:]) for i in range(2, len(token)-1)
                      if token[:i] in words and token[i:] in words]
            if len(splits) == 1:
                result.extend(splits[0])
                continue
        result.append(token)
    return ' '.join(result)
