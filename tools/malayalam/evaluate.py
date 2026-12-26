"""Test the exported INT8 model through the same engine used in the app."""
from features import BASE, ROOT, DATA, TRAIN, rows, sys, hashlib
from train import DEST
import json
import sherpa_onnx
sys.path.insert(0,str(ROOT/'scripts'))
sys.path.insert(0,str(ROOT/'tools/live-test'))
from evaluation import accuracy,normalize
from server import recognizer


sys.path.insert(0,str(ROOT/'tools/mac'))
from orthography import correct


def collect(tag,count=60,second=False):
    folder=DEST/tag
    report=json.loads((folder/'report.json').read_text())
    model=folder/'model.int8.onnx'
    assert hashlib.sha256(model.read_bytes()).hexdigest()==report['sha256']
    engines=[recognizer(),sherpa_onnx.OfflineRecognizer.from_nemo_ctc(
        model=str(model),tokens=str(BASE/'tokens.txt'),num_threads=4)]
    import pyarrow.parquet as pq
    known=set(map(normalize,pq.read_table(TRAIN,columns=['transcription'])['transcription'].to_pylist()))
    # Previous experiments sampled the 2–9 second clips. Exclude all
    # readings of those sentences and use distinct longer test sentences.
    test=DATA/'fleurs-ml_in.parquet'
    for row in pq.read_table(test,columns=['transcription','num_samples']).to_pylist():
        if row['num_samples']<=9*16000:
            known.add(normalize(row['transcription']))
    table=json.loads((folder/'spelling.json').read_text()) if second else None
    remaining=60 if second else 0
    total={k:dict(word_errors=0,character_errors=0,reference_words=0,reference_characters=0,ending_matches=0)
           for k in (['base','adapted','base_spell','adapted_spell'] if second else ['base','adapted'])}
    better=worse=done=0
    for s,ref in rows(DATA/'fleurs-ml_in.parquet'):
        if not 9<len(s)/16000<=16 or normalize(ref) in known:continue
        known.add(normalize(ref))
        if remaining:
            remaining-=1
            continue
        errors=[]
        drafts=[]
        for name,engine in zip(total,engines):
            stream=engine.create_stream()
            stream.accept_waveform(16000,s)
            engine.decode_stream(stream)
            drafts.append(stream.result.text)
        if second:
            drafts+= [correct(text,table) for text in drafts]
        for name,text in zip(total,drafts):
            metrics=accuracy(ref,text)
            errors.append(metrics['word_errors'])
            for key in total[name]:
                total[name][key]+=metrics[key] if key!='ending_matches' else int(normalize(ref)[-2:]==normalize(text)[-2:])
        better+=errors[-1]<errors[0]
        worse+=errors[-1]>errors[0]
        done+=1
        if done==count:break
    assert done==count
    result=dict(test_clips=done,better=better,worse=worse,counts=total)
    print(result)
    with (folder/('spell-test.json' if second else 'test.json')).open('x') as f:json.dump(result,f,indent=2)


if __name__=='__main__':collect(sys.argv[1],second='--spell' in sys.argv)
