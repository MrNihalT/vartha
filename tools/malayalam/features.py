"""Cache frozen IndicConformer representations from public FLEURS train only."""
from io import BytesIO
from pathlib import Path
import hashlib
import os
import sys
import time
import numpy as np
import onnx
import onnxruntime as ort
import pyarrow.parquet as pq
import soundfile as sf
import kaldi_native_fbank as knf

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT/'models/weights/indic-ml'
DATA = ROOT/'private/phase-01'
TRAIN = DATA/'ml-train.parquet'
CACHE = DATA/'ml-hidden'
TOKEN = [line.rsplit(' ',1)[0] for line in (BASE/'tokens.txt').read_text().splitlines()]
SOURCE = BASE/'model.int8.onnx'
SHA = '390b8f9e7092324d9da586829114db62f792e917d59e86e57771f058ff0d6733'
HIDDEN = '/layers.16/norm_out/Add_1_output_0'


def graph():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SHA
    return onnx.load(SOURCE)


def session():
    m = graph()
    m.graph.output.append(onnx.helper.make_tensor_value_info(HIDDEN,onnx.TensorProto.FLOAT,['B','T',512]))
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = 4
    opts.inter_op_num_threads = 1
    return ort.InferenceSession(m.SerializeToString(),opts,providers=['CPUExecutionProvider'])


def extract(net, samples):
    opt = knf.FbankOptions()
    opt.frame_opts.dither = 0
    opt.frame_opts.snip_edges = False
    opt.mel_opts.num_bins = 80
    opt.mel_opts.high_freq = -400
    fb = knf.OnlineFbank(opt)
    fb.accept_waveform(16000,samples.tolist())
    fb.input_finished()
    x = np.stack([fb.get_frame(i) for i in range(fb.num_frames_ready)])
    x = (x-x.mean(0))/(x.std(0,ddof=1)+1e-5)
    y,h = net.run(None,dict(audio_signal=x.T[None],length=np.array([len(x)],np.int64)))
    return y[0], h[0]


def decode(y):
    ids = y.argmax(-1)
    keep = ids[np.r_[True,ids[1:]!=ids[:-1]]]
    return ''.join(TOKEN[i] for i in keep if 0<i<256).replace('▁',' ').strip()


def rows(path):
    for batch in pq.ParquetFile(path).iter_batches(batch_size=16):
        for row in batch.to_pylist():
            samples,rate = sf.read(BytesIO(row['audio']['bytes']),dtype='float32')
            assert rate==16000 and samples.ndim==1
            yield samples,row['transcription']


def cache(count):
    os.umask(0o077)
    CACHE.mkdir(exist_ok=True)
    net = session()
    t = time.monotonic()
    for i,(samples,ref) in enumerate(rows(TRAIN)):
        if i>=count:
            break
        dest = CACHE/f'{i:05}.npz'
        if dest.exists():
            continue
        if not 1<=len(samples)/16000<=25:
            continue
        scores,h = extract(net,samples)
        np.savez(dest,h=h.astype('float16'),ref=ref,seconds=len(samples)/16000,raw=decode(scores))
        if i%50==0:
            print(i,round(time.monotonic()-t,1),flush=True)


if __name__ == '__main__':
    cache(int(sys.argv[1]))
