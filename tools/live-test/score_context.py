import json
from pathlib import Path
from collections import defaultdict, Counter
import sys
from context_review import suggest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from evaluation import accuracy


def score(offset, suffix=""):
    totals=defaultdict(Counter)
    for line in (ROOT/f'private/phase-01/context-{offset}{suffix}.jsonl').read_text().splitlines():
        item=json.loads(line)
        groups=item['groups']
        ref=item['ref']
        row=totals[item['lang']]
        for g in groups:
            result=suggest(g['prior'] if g['paired'] else g['draft'],g['joint'],g['indic'],g['english'])
            g['context']=result['text']
            row['groups']+=1
            row['revised']+=int(g['draft']!=g['context'])
            row['alternatives']+=int(bool(result['alternative']))
        if ref:
            row['clips']+=1
            for name in ('draft','prior','context'):
                metrics=accuracy(ref,' '.join(g[name] for g in groups))
                row[name+'_words']+=metrics['word_errors']
                row[name+'_chars']+=metrics['character_errors']
                if name=='prior':
                    prior=metrics['word_errors']
            row['better_than_prior']+=int(metrics['word_errors']<prior)
            row['worse_than_prior']+=int(metrics['word_errors']>prior)
            row['words']+=metrics['reference_words']
            row['chars']+=metrics['reference_characters']
    return totals


if __name__=='__main__':
    print(json.dumps(score(int(sys.argv[1]), *sys.argv[2:]),indent=2))
