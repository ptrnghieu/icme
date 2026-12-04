import sys,csv,collections,numpy as np
sys.path.insert(0,'/home/user/icme/explore/ovmer')
from ew_metric import EW, WHEELS
SP='/tmp/claude-0/-home-user-icme/cb585641-8d97-5d0b-8ad0-edd998b81446/scratchpad/'
ew=EW(SP+'deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz')
for fn in ['ovmerdplus','mer2025ov1000','mercaptionplus']:
    rows=list(csv.DictReader(open(SP+f'deep/affectgpt/AffectGPT-RL/dataset/{fn}-emotion.csv')))
    G=[[x.strip().lower() for x in r['openset'].split(',') if x.strip()] for r in rows]
    types=collections.Counter(x for g in G for x in g)
    ng=[len({grp for x in types for grp in ew.groups([x],w)}) for w in WHEELS]
    mapped=sum(v for x,v in types.items() if ew.groups([x],'wheel1'))/sum(types.values())
    # label-free constant: 6 most frequent GT labels of a DIFFERENT set would be fairer; here use fixed generic set
    const=['worried','anxious','frustrated','angry','concerned','happy']
    gl=[len(ew.groups(g,'wheel1')) for g in G]
    print(f"{fn}: n={len(G)} types={len(types)} labels/clip={np.mean([len(g) for g in G]):.2f} groups/wheel(level1)={ng} mapped_frac={mapped:.2f} gt_groups/clip(w1)={np.mean(gl):.2f}")
    print('   const6 EW (F,P,R)=',[round(x,2) for x in ew.corpus(G,[const]*len(G))])
    print('   const6 groups per wheel', [len(ew.groups(const,w)) for w in WHEELS])
