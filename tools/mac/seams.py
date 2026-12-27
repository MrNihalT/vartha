"""Repair a dependent Malayalam sign stranded by a mixed-mode audio cut."""
import re
import unicodedata

# After a Latin stem use an independent vowel, not a combining sign on Latin.
VOWELS = dict(zip("ാിീുൂൃെേൈൊോൗ", "ആഇഈഉഊഋഎഏഐഒഓഔ"))
VOWELS["ൌ"] = "ഔ"


def dangling(text):
    return bool(text and 'ഀ' <= text[0] <= 'ൿ' and unicodedata.category(text[0]).startswith('M'))


def bridge(left, right, words, cut):
    """Return the joined word only with unique neighbours and a timed stem."""
    a, b = left.split(), right.split()
    if len(a) < 2 or len(b) < 2 or not dangling(b[0]):
        return None
    stem, ending = a[-1], b[0]
    if not re.fullmatch('[ഀ-ൿ]{1,8}',ending) or len(stem)<2:
        return None
    latin = re.fullmatch('[A-Za-z]+',stem)
    if latin and ending[0] in VOWELS:
        joined = stem + '-' + VOWELS[ending[0]] + ending[1:]
    elif re.fullmatch('[ഀ-ൿ]+',stem):
        joined = unicodedata.normalize('NFC',stem+ending)
    else:
        return None
    matches = []
    for i in range(1,len(words)-1):
        word,start,end = words[i]
        if words[i-1][0] != a[-2] or words[i+1][0] != b[1]:
            continue
        if not start <= cut <= end+.16 or end-start > 2.5:
            continue
        # A different suffix is not permission to rewrite what we heard.
        # Preserve the vowel and every letter of the original fragment.
        if word == joined or (latin and word.casefold().startswith(stem.casefold())
                              and re.fullmatch('[ഀ-ൿ]+',word[len(stem):])):
            matches.append(joined)
    return matches[0] if len(matches)==1 else None


def reconcile(left, right, audio, model):
    if not dangling(right['text']):
        return
    left['checkAudio'] = right['checkAudio'] = True
    if (left.get('speaker') != right.get('speaker') or left.get('overlap')
            or right.get('overlap') or left.get('beforeJoin') or right.get('beforeJoin')):
        return
    cut = round(right['start']*16000)
    start = max(round(left['start']*16000),cut-80000)
    stop = min(round(right['end']*16000),cut+80000)
    try:
        words = model.joint.words(audio[start:stop])
    except (RuntimeError, ValueError):
        right['reviewFailed'] = True
        return
    word = bridge(left['text'],right['text'],words,(cut-start)/16000)
    if word:
        for row in (left,right):
            row['beforeJoin'] = row['text']
        left['text'] = left['text'].rsplit(None,1)[0] + ' ' + word
        right['text'] = right['text'].split(None,1)[1]
        left['joinsNext'] = True
