"""Fine-tune only the final CTC projection. Never read the test split."""
import argparse
import json
import re
from itertools import groupby
import torch
from torch.nn import functional as F
from features import (BASE,CACHE,ROOT,TOKEN,TRAIN,decode,graph,np,onnx,hashlib,sys)
sys.path.insert(0,str(ROOT/'scripts'))
from evaluation import accuracy,normalize

DEST=BASE.parent/'indic-adapted'
PREFIX='ctc_decoder.decoder_layers.0.'
VOCAB={t:i for i,t in enumerate(TOKEN) if 0<i<256}
LONGEST=max(map(len,VOCAB))


def encode(ref):
    # Longest available BPE piece, preserving word boundaries.
    text='▁'+ref.replace(' ','▁')
    ids=[]
    while text:
        for n in range(min(LONGEST,len(text)),0,-1):
            if text[:n] in VOCAB:
                ids.append(VOCAB[text[:n]])
                text=text[n:]
                break
        else:
            return []
    return ids


def targets(ref, hidden, layer):
    # Retain the pretrained segmentation of correctly heard words rather
    # than imposing a new segmentation throughout the whole utterance.
    with torch.no_grad():
        best=layer(hidden).argmax(-1).unique_consecutive().tolist()
    pieces=[]
    for t in best:
        if t in (0,256):
            continue
        if not pieces or TOKEN[t].startswith("▁"):
            pieces.append([])
        pieces[-1].append(t)
    labels={''.join(TOKEN[t] for t in ts):ts for ts in pieces}
    return [t for word in ref.split() for t in labels.get("▁"+word,encode(word))]


def weights(m):
    return {x.name[len(PREFIX):]:x for x in m.graph.initializer if x.name.startswith(PREFIX)}


def pack(w,scale,zero):
    return np.clip(np.rint(w/scale)+int(zero),0,255).astype('uint8')


def fit(limit,epochs,tag):
    torch.set_num_threads(4)
    torch.manual_seed(2712)
    model=graph()
    tensors=weights(model)
    d={k:onnx.numpy_helper.to_array(v) for k,v in tensors.items()}
    scale,zero=d['weight_scale'],d['weight_zero_point']
    w=(d['weight_quantized'][:,:,0].astype('float32')-int(zero))*scale
    layer=torch.nn.Linear(512,257)
    layer.load_state_dict({'weight':torch.tensor(w),'bias':torch.tensor(d['bias'])})
    train,valid=[],[]
    paths=sorted(CACHE.glob('*.npz'))
    for path in paths:
        if int(path.stem)>=limit:
            continue
        with np.load(path) as z:
            ref=normalize(str(z['ref']))
            if not re.fullmatch('[ഀ-ൿ ]+',ref):
                continue
            hidden=torch.tensor(z["h"]).float()
            ids=targets(ref,hidden,layer) if encode(ref) else []
            if not ids or len(ids)+sum(a==b for a,b in zip(ids,ids[1:]))>len(z['h']):
                continue
            # All readings of an identical sentence belong to the same split.
            bucket=int(hashlib.sha256(ref.encode()).hexdigest()[:8],16)%10
            (valid if bucket==0 else train).append((hidden,torch.tensor(ids),ref,float(z['seconds'])))
    assert len(train)>=80 and len(valid)>=5
    info=dict(source='google/fleurs ml_in train shard 0',limit=limit,train=len(train),validation=len(valid),
              seconds=sum(r[3] for r in train),seed=2712,history=[])
    print(info,flush=True)
    opt=torch.optim.AdamW(layer.parameters(),lr=0.000075,weight_decay=0.01)
    best=None
    for epoch in range(epochs+1):
        if epoch:
            order=torch.randperm(len(train)).tolist()
            losses=[]
            for start in range(0,len(train),12):
                batch=[train[i] for i in order[start:start+12]]
                x,y,_,_=zip(*batch)
                logits=layer(torch.nn.utils.rnn.pad_sequence(x))
                loss=F.ctc_loss(logits.log_softmax(-1),torch.cat(y),
                                list(map(len,x)),list(map(len,y)),blank=256)
                if not torch.isfinite(loss):
                    raise ValueError("non-finite loss")
                opt.zero_grad()
                loss.backward()
                torch.nn.utils.clip_grad_norm_(layer.parameters(),1.)
                opt.step()
                losses.append(loss.item())
        q=pack(layer.weight.detach().numpy(),scale,zero)
        bias=layer.bias.detach().numpy().copy()
        quant=torch.tensor((q.astype('float32')-int(zero))*scale)
        scores=[accuracy(r,decode(F.linear(x,quant,torch.tensor(bias)).numpy())) for x,_,r,_ in valid]
        we,ce=[sum(a[k] for a in scores) for k in ('word_errors','character_errors')]
        row=dict(epoch=epoch,word_errors=we,char_errors=ce,loss=np.mean(losses).item() if epoch else None)
        info['history'].append(row)
        print(row,flush=True)
        if epoch and (best is None or we+ce/5<best[0]):
            best=we+ce/5,epoch,q,bias
    _,epoch,q,bias=best
    info.update(epoch=epoch)
    for key,arr in [('weight_quantized',q[:,:,None]),('bias',bias)]:
        tensors[key].CopyFrom(onnx.numpy_helper.from_array(arr,PREFIX+key))
    onnx.checker.check_model(model)
    dest=DEST/tag
    dest.mkdir(parents=True,exist_ok=False)
    target=dest/'model.int8.onnx'
    onnx.save(model,target)
    info['sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
    with TRAIN.open('rb') as f:
        info['train_sha256']=hashlib.file_digest(f,'sha256').hexdigest()
    (dest/'report.json').write_text(json.dumps(info,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('tag')
    p.add_argument('--limit',type=int,default=1400)
    p.add_argument('--epochs',type=int,default=6)
    a=p.parse_args()
    fit(a.limit,a.epochs,a.tag)
