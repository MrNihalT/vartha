"""Reference-based scores only. No model, fabricated transcripts or inferred goldens."""

import unicodedata


def normalize(text):
    """NFC, casefold, punctuation as spaces; preserve combining marks/joiners."""
    text = unicodedata.normalize("NFC", text).casefold()
    return " ".join("".join(
        char if (unicodedata.category(char)[0] in "LNM" or char in "\u200c\u200d") else " "
        for char in text
    ).split())


def edit_distance(reference, hypothesis):
    # Linear space; symmetric distance, denominator remains reference length below.
    if len(reference) < len(hypothesis):
        reference, hypothesis = hypothesis, reference
    previous = list(range(len(hypothesis) + 1))
    for index, left in enumerate(reference, 1):
        current = [index]
        for column, right in enumerate(hypothesis, 1):
            current.append(min(current[-1] + 1, previous[column] + 1,
                               previous[column - 1] + (left != right)))
        previous = current
    return previous[-1]


def accuracy(reference, hypothesis):
    if reference is None:
        return {"status": "unmeasured-no-reference", "wer": None, "cer": None}
    normalized_reference, normalized_hypothesis = normalize(reference), normalize(hypothesis)
    words = normalized_reference.split()
    chars = list(normalized_reference.replace(" ", ""))
    if not words or not chars:
        raise ValueError("reference must contain nonempty speech text after normalization")
    word_errors = edit_distance(words, normalized_hypothesis.split())
    char_errors = edit_distance(chars, list(normalized_hypothesis.replace(" ", "")))
    return {"status": "reference-scored", "normalization": "NFC-casefold-LNM-joiners-v1",
            "wer": word_errors / len(words), "word_errors": word_errors,
            "reference_words": len(words), "cer": char_errors / len(chars),
            "character_errors": char_errors, "reference_characters": len(chars),
            "cer_unit": "Unicode code points excluding whitespace, not grapheme clusters"}
