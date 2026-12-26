"""Re-listen to a completed draft. Never use typed references as evidence."""
from difflib import SequenceMatcher
import re
import unicodedata

import numpy as np


CHILLU = {"ല്": "ൽ", "ള്": "ൾ", "ര്": "ർ", "ന്": "ൻ", "ണ്": "ൺ"}


def key(word):
    return re.sub(r"^[^a-z0-9ഀ-ൿ]+|[^a-z0-9ഀ-ൿ]+$", "",
                  unicodedata.normalize("NFC", word).casefold())


def edits(base, witness):
    """Word spans in the original draft, including any unchanged anchors."""
    ops = SequenceMatcher(None, base, witness, autojunk=False).get_opcodes()
    out = {}
    for tag, i, j, a, b in ops:
        if tag != "replace":
            continue
        if j-i == b-a:
            for offset in range(j-i):
                out[i+offset, i+offset+1] = (a+offset, a+offset+1)
        elif max(j-i, b-a) <= 3:
            out[i,j] = (a,b)
    return out


def reconcile(draft, joint, indic, english):
    original = draft.split()
    joint_words = joint.split()
    base, mixed, ml, en = [list(map(key, words)) for words in
                          (original, joint_words, indic.split(), english.split())]
    first, second, third = [edits(base, words) for words in (mixed, ml, en)]
    output = original.copy()
    for (i,j), (a,b) in first.items():
        old, new = base[i:j], mixed[a:b]
        if not all(old+new) or any(re.search(r"\d", w) for w in old+new):
            continue
        if any(re.search("[a-z]", w) and re.search("[ഀ-ൿ]", w) for w in old+new):
            continue
        is_ml = all(re.search("[ഀ-ൿ]", w) for w in new)
        other, tokens = (second, ml) if is_ml else (third, en)
        # Indic may spell the same terminal consonant with a virama.
        # Require a matching stem and an explicit chillu in the joint pass.
        ending = (is_ml and len(old) == len(new) == 1 and len(old[0]) >= 4
                  and old[0][-2:] in CHILLU
                  and old[0][:-2]+CHILLU[old[0][-2:]] == new[0]
                  and old[0] in ml)
        if not ending and ((i,j) not in other or tokens[slice(*other[i,j])] != new):
            continue
        # Keep independently supported English, even if both Indian models
        # write a loanword in Malayalam. Avoid changing short names to English.
        if is_ml and any(w in en for w in old):
            continue
        if not is_ml and any(re.search("[ഀ-ൿ]", w) for w in old):
            continue
        if any(re.search("[a-z]", w) for w in old) and is_ml:
            if not any(re.search("[ഀ-ൿ]", w) for w in base) or len(set(ml).intersection(mixed)) < 2:
                continue
        output[i] = " ".join(joint_words[a:b])
        output[i+1:j] = [""] * (j-i-1)
    return draft if output == original else " ".join(w for w in output if w)


def review(model, samples, draft):
    from bilingual import recognize
    # Different frame alignment and trailing silence give the transducer
    # time to emit delayed endings without moving the recorded cut.
    audio = np.pad(samples, (2000, 4000))
    return reconcile(draft, model.joint.transcribe(audio),
                     recognize(model.indic, audio), recognize(model.english, audio))
