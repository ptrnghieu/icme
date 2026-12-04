import sys,csv,collections,numpy as np
sys.path.insert(0,'/home/user/icme/explore/ovmer')
from ew_metric import EW, WHEELS
SP='/tmp/claude-0/-home-user-icme/cb585641-8d97-5d0b-8ad0-edd998b81446/scratchpad/'
ew=EW(SP+'deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz')
def hit(gts,pred):  # official hitrate: skip samples whose mapped gt empty; hit=|pred∩gt|; mean over 5 wheels
    out=[]
    for w in WHEELS:
        h=[];n_skip=0
        for g in gts:
            G=ew.groups([g],w); 
            if not G: n_skip+=1; continue
            h.append(len(ew.groups(pred,w)&G))
        out.append(np.mean(h))
    return 100*np.mean(out), n_skip, len(gts)
meld={'NEU':'neutral','JOY':'joy','SUR':'surprise','ANG':'anger','SAD':'sadness','DIS':'disgust','FEA':'fear'}
M=[r for r in csv.DictReader(open(SP+'d1/meld_full_manifest.csv')) if r['mode']=='test']
gm=[meld.get(r['label'],r['label'].lower()) for r in M]
print('MELD test n',len(gm),collections.Counter(gm).most_common())
for g in sorted(set(gm)): print('  map',g,[sorted(ew.groups([g],w)) for w in WHEELS][:2])
cands=['anger','joy','sadness','disgust','fear','surprise']
for k in range(1,7): print('MELD const',cands[:k],[round(x,2) if isinstance(x,float) else x for x in hit(gm,cands[:k])])
R=list(csv.DictReader(open(SP+'mer24_cache/label-disdim.csv')))
g4=[r['discrete'].lower() for r in R]
print('MER2024 labelled n',len(g4),collections.Counter(g4).most_common())
c4=['worried','happy','angry','surprised','sad']
for k in range(1,6): print('MER24 const',c4[:k],[round(x,2) if isinstance(x,float) else x for x in hit(g4,c4[:k])])
