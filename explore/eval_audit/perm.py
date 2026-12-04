import sys,csv,json,re,numpy as np
sys.path.insert(0,'/home/user/icme/explore/ovmer')
from ew_metric import EW
SP='/tmp/claude-0/-home-user-icme/cb585641-8d97-5d0b-8ad0-edd998b81446/scratchpad/'
ew=EW(SP+'deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz')
gt={r['name']:[x.strip().lower() for x in r['openset'].split(',') if x.strip()] for r in csv.DictReader(open(SP+'deep/affectgpt/AffectGPT-RL/dataset/ovmerdplus-emotion.csv'))}
def parse(s):
    if not s: return []
    if '[' in s and ']' in s: s=s[s.rfind('[')+1:s.rfind(']')]
    return [x for x in (y.strip().strip('.').lower() for y in re.split(r'[,;]',s)) if x and re.fullmatch(r"[a-z \-']+",x)]
rng=np.random.default_rng(0)
def report(name,G,P):
    s=ew.corpus(G,P)[0]; sp=np.mean([ew.corpus(G,[P[i] for i in rng.permutation(len(P))])[0] for _ in range(5)])
    print(f"{name:34s} S={s:6.2f} S_perm={sp:6.2f} input-dependent={s-sp:6.2f} share_indep={sp/s:.2f} labels/clip={np.mean([len(p) for p in P]):.2f}")
for f,tag in [('p17r/labels.jsonl','7B'),('t2ov/labels_S2_X0.jsonl','3B')]:
    R=[json.loads(l) for l in open(SP+f)]; G=[gt[r['key'].split(':',1)[1]] for r in R]
    report(tag+' greedy',G,[parse(r['greedy']) for r in R])
    report(tag+' sample0',G,[parse(r['samples'][0]) for r in R])
    # union of 2 / 4 samples => denser sets (simulate 'label dumping')
    for m in (2,4,8):
        report(f'{tag} union of {m} samples',G,[sorted({x for s in r['samples'][:m] for x in parse(s)}) for r in R])
