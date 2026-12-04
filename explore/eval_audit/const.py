import sys,json,csv,collections,numpy as np
sys.path.insert(0,'/home/user/icme/explore/ovmer')
from ew_metric import EW
SP='/tmp/claude-0/-home-user-icme/cb585641-8d97-5d0b-8ad0-edd998b81446/scratchpad/'
ew=EW(SP+'deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz')
exec(open('vocab.py').read().split('def stats')[0].split("gt={")[0])
gt={r['name']:[x.strip().lower() for x in r['openset'].split(',') if x.strip()] for r in csv.DictReader(open(SP+'deep/affectgpt/AffectGPT-RL/dataset/ovmerdplus-emotion.csv'))}
keys=sorted(gt); G=[gt[k] for k in keys]
# constant predictions: candidate vocab = top-40 GT-frequent labels (oracle-ish) and top labels from model greedy (label-free)
R=[json.loads(l) for l in open(SP+'p17r/labels.jsonl')]
import re
def parse(s):
    if not s: return []
    if '[' in s and ']' in s: s=s[s.rfind('[')+1:s.rfind(']')]
    return [x for x in (y.strip().strip('.').lower() for y in re.split(r'[,;]',s)) if x and re.fullmatch(r"[a-z \-']+",x)]
cm=collections.Counter(x for r in R for x in parse(r['greedy']) if ew.in_vocab(x))
cand=[k for k,_ in cm.most_common(30)]
# greedy forward selection of a constant set maximizing corpus F (label-free vocabulary, but selection uses GT -> oracle constant)
best=[];cur=0
for step in range(8):
    sc=[(ew.corpus(G,[best+[c]]*len(G))[0],c) for c in cand if c not in best]
    s,c=max(sc)
    if s<=cur: break
    best.append(c);cur=s; print(step,round(s,2),best)
# label-free constant: model's top-k most frequent greedy labels
for k in (1,2,3,4,5,6):
    print('labelfree const top',k,cand[:k],[round(x,2) for x in ew.corpus(G,[cand[:k]]*len(G))])
gr=[parse(r['greedy']) for r in R]; gk={r['key'].split(':',1)[1]:parse(r['greedy']) for r in R}
print('7B greedy',[round(x,2) for x in ew.corpus(G,[gk[k] for k in keys])])
