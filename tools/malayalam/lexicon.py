"""Fit a spelling layer from distinct public Malayalam training sentences."""
import json
import sys
from pathlib import Path
import pyarrow.parquet as pq

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'tools/mac'))
from orthography import learn

if __name__=='__main__':
    sentences=pq.read_table(root/'private/phase-01/ml-train.parquet',columns=['transcription'])['transcription'].to_pylist()
    dest=root/'models/weights/indic-adapted/ml-v1/spelling.json'
    with dest.open('x') as f:json.dump(learn(sentences),f,ensure_ascii=False,sort_keys=True)
