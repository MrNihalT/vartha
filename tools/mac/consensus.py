"""Select an actual decode closest to the others, preferring the original on ties."""
import numpy as np
from orthography import correct


def distance(a, b):
    costs = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            row.append(min(row[-1]+1, costs[j]+1, costs[j-1]+(x != y)))
        costs = row
    return costs[-1]


def choose(drafts):
    words = [s.split() for s in drafts]
    best = min(range(len(words)), key=lambda i: sum(distance(words[i], other) for other in words))
    return drafts[best] or drafts[0]


def compare(model, audio, table):
    drafts = []
    for left, right in [(0, 0), (1920, 3200), (4480, 1600)]:
        stream = model.create_stream()
        stream.accept_waveform(16000, np.pad(audio, (left, right)) if left else audio)
        model.decode_stream(stream)
        raw = stream.result.text.strip()
        drafts.append(correct(raw, table) if table else raw)
        if not drafts[0] or (len(drafts) == 2 and drafts[0] == drafts[1]):
            return drafts[0], drafts[0]
    return drafts[0], choose(drafts)
