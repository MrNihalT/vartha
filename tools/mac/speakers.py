"""Ephemeral offline speaker turns. No names, profiles or embeddings are saved."""
from collections import defaultdict
import hashlib
import os
from pathlib import Path

import numpy as np
import sherpa_onnx as sherpa

RATE = 16000
WEIGHTS = Path(os.environ.get("VARTHA_DATA", Path(__file__).resolve().parents[2]))/'models/weights/speakers'
MODELS = {
    'model.onnx': '220ad67ca923bef2fa91f2390c786097bf305bceb5e261d4af67b38e938e1079',
    '3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx':
        'f1ee61be04000b50392a63442e5dd9feaea7e81dddd494d3647cf1c3d88a1498',
}


def detect(audio, count):
    if len(audio) < RATE or not np.any(audio):
        return []
    paths = []
    for name, digest in MODELS.items():
        path = WEIGHTS/name
        with path.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest() != digest:
                raise ValueError('Invalid speaker model')
        paths.append(str(path))
    config = sherpa.OfflineSpeakerDiarizationConfig(
        segmentation=sherpa.OfflineSpeakerSegmentationModelConfig(
            pyannote=sherpa.OfflineSpeakerSegmentationPyannoteModelConfig(model=paths[0]),num_threads=2),
        embedding=sherpa.SpeakerEmbeddingExtractorConfig(model=paths[1],num_threads=2),
        clustering=sherpa.FastClusteringConfig(num_clusters=count,threshold=.8))
    if not config.validate():
        raise ValueError('Invalid speaker configuration')
    detector = sherpa.OfflineSpeakerDiarization(config)
    turns = detector.process(audio).sort_by_start_time()
    ids = {}
    return [(max(0,round(t.start*RATE)),min(len(audio),round(t.end*RATE)),
             ids.setdefault(t.speaker,len(ids)+1)) for t in turns if t.end>t.start]


def spans(audio, turns, sections):
    """Cut near speaker changes. Retain all intervening silence and short speech."""
    cuts = [0]
    single_group = len({who for _,_,who in turns}) == 1
    for (_,end,who),(start,_,other) in zip(turns,turns[1:]):
        # When Auto merges every voice, keep long pauses editable. Otherwise
        # keep the decoder context intact throughout each detected turn.
        if (who == other and (not single_group or start-end < RATE*.8)) or end-start > RATE*.2:
            continue
        mid = (end+start)//2
        if mid-cuts[-1]<RATE or len(audio)-mid<RATE:
            continue
        if start-end < RATE*.16:
            mid = min(range(mid-2400,mid+2401,160),
                      key=lambda i:np.mean(audio[i-480:i+480]**2))
        cuts.append(mid)
    cuts.append(len(audio))
    for a,b in zip(cuts,cuts[1:]):
        for i,j in sections(audio[a:b]):
            yield i+a,j+a


def label(row, turns, start, end):
    duration = defaultdict(int)
    for a,b,who in turns:
        if a >= end:
            break
        if b > start:
            duration[who] += max(0,min(b,end)-max(a,start))
    if not duration:
        return
    winner = max(duration,key=duration.get)
    if sum(duration.values())-duration[winner] >= RATE*.2:
        row['overlap'] = row['checkAudio'] = True
    elif duration[winner] >= RATE*.45:
        row['speaker'] = winner
