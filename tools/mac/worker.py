"""One bounded transcription job from the native app. Only stdout carries text."""
from pathlib import Path
import hashlib
import json
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools/live-test'))
sys.path.insert(0,str(ROOT/'tools/mac'))
from orthography import correct
import numpy as np
from consensus import compare
from server import ML, recognizer, sherpa_onnx


def engine(adapted):
    if not adapted:
        return recognizer()
    path=ML.parent/'indic-adapted'/'model.int8.onnx'
    expected=(path.parent/'sha256.txt').read_text().strip()
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise ValueError('Invalid adapted weights')
    if hashlib.sha256((ML/'tokens.txt').read_bytes()).hexdigest()!='6b025c3055708763a952d21b73556ed02c9abd88cc706ff42e3cb94a984bdb88':
        raise ValueError('Invalid tokens')
    return sherpa_onnx.OfflineRecognizer.from_nemo_ctc(
        model=str(path),tokens=str(ML/'tokens.txt'),num_threads=4)


def sections(audio):
    start=0
    while start<len(audio):
        end=len(audio)
        if end-start>16*16000:
            end=min(range(start+9*16000,start+14*16000,320),
                    key=lambda i:np.mean(audio[i-960:i+960]**2))
        yield start,end
        start=end


def transcribe(audio,mode,adapted,spelling,consensus=False):
    table=None
    if spelling and mode!='en':
        table=json.loads((ML.parent/'indic-adapted/spelling.json').read_text())
    if mode=='en':
        from bilingual import english_model
        model=english_model()
    elif mode=='both':
        from bilingual import Bilingual
        model=Bilingual(engine(adapted))
    elif mode=='ml':
        model=engine(adapted)
    else:
        raise ValueError('Unknown language')
    for i,j in sections(audio):
        part=audio[i:j]
        text=''
        original=joint=''
        if len(part)>=1600 and np.max(np.abs(part))>=0.003:
            if mode=='both':
                from mixed_context import mixed
                original,text,joint=mixed(model,part)
            elif mode=='ml' and consensus:
                _,text=compare(model,part,table)
            else:
                stream=model.create_stream()
                stream.accept_waveform(16000,part)
                model.decode_stream(stream)
                text=stream.result.text.strip()
        if table is not None and not (mode=='ml' and consensus):
            text=correct(text,table)
        row = dict(start=i/16000,end=j/16000,text=text)
        if mode == 'both':
            row['missed'] = bool(not text and np.any(part))
            if len(part)>=1600 and np.max(np.abs(part))>=0.003:
                from bilingual import recognize
                try:
                    row['malayalam'] = compare(model.indic,part,table)[1]
                    row['english'] = recognize(model.english,part)
                except (RuntimeError, ValueError):
                    row['reviewFailed'] = True
            previous = correct(original,table) if table else original
            if previous and previous != text:
                row['alternate'] = previous
            elif consensus and np.any(part):
                # Review the exact same time window. Suggestions never own the draft.
                try:
                    from coverage_ml import decode
                    suggestion = ' '.join(s['text'] for s in decode(model,part,table) if s['text'])
                    if suggestion and suggestion.split() != text.split():
                        row['alternate'] = suggestion
                except (RuntimeError, ValueError, OSError, ImportError):
                    row['reviewFailed'] = True
            if joint and joint.split()!=text.split() and 'alternate' not in row:
                row['alternate'] = joint
        yield row


if __name__=='__main__':
    mode,version,spelling,*options=sys.argv[1:]
    data=sys.stdin.buffer.read(32000*1800+1)
    if not 3200<=len(data)<=32000*1800 or len(data)%2:
        sys.exit(2)
    audio=np.frombuffer(data,dtype='<i2').astype('float32')/32768
    for row in transcribe(audio,mode,version=='adapted',spelling=='spell',options==['compare']):
        print(json.dumps(row),flush=True)
