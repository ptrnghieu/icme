import sys,csv,json,numpy as np
sys.path.insert(0,'/home/user/icme/explore/ovmer')
from ew_metric import EW
import importlib.util
spec=importlib.util.spec_from_file_location('m','/home/user/icme/explore/ovmer/p13_mbr.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
SP='/tmp/claude-0/-home-user-icme/cb585641-8d97-5d0b-8ad0-edd998b81446/scratchpad/'
ew=EW(SP+'deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz')
gt={r['name']:[x.strip().lower() for x in r['openset'].split(',') if x.strip()] for r in csv.DictReader(open(SP+'deep/affectgpt/AffectGPT-RL/dataset/ovmerdplus-emotion.csv'))}
rng=np.random.default_rng(0)
for f,tag in [('p17r/labels.jsonl','7B'),('t2ov/labels_S2_X0.jsonl','3B')]:
    R=[json.loads(l) for l in open(SP+f)]; G=[gt[r['key'].split(':',1)[1]] for r in R]
    D=[m.decode(r,ew) for r in R]
    for meth in ['GREEDY','TOPK','MBR','CONSTRUCT']:
        P=[d[meth] for d in D]; s=ew.corpus(G,P)[0]
        sp=np.mean([ew.corpus(G,[P[i] for i in rng.permutation(len(P))])[0] for _ in range(10)])
        print(f"{tag} {meth:9s} S={s:6.2f} S_perm={sp:6.2f} S-S_perm={s-sp:6.2f} labels/clip={np.mean([len(p) for p in P]):.2f}")
