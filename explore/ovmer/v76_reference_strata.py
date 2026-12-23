"""Exploration: best rate and size of the references inside the three OV-MER benchmarks, clips grouped by the average number of level-1 groups of their human reference. Aggregates only."""
import json,sys,numpy as np
sys.path.insert(0,"/home/user/icme/explore/ovmer"); SP="/tmp/claude-0/s/963531029021/scratchpad"
import v25_analyses as V
from ew_metric import WHEELS
V.init(SP); ew=V.EW_; spec={r[0]:r for r in json.load(open(SP+"/a20/spec.json"))}; rng=np.random.default_rng(7)
def f(P,R,M,W):
    d=W@M; out=[]
    for l in range(P.shape[0]): a=(W@(P[l]*M))/d; b=(W@(R[l]*M))/d; out.append(100*(2*a*b/(a+b)).mean(1))
    return np.array(out)
for bb in ("7B","MC"):
    A={}
    for ds in ("MER2025-FG","MER2026-FG","OV-MERD+"):
        z=np.load(f"{SP}/a33/clip/{bb}_{ds}_seed1.npz"); g=z["grid"].tolist(); ks=z["keys"].tolist(); it={json.loads(l)["key"]:json.loads(l) for l in open(spec[f"{bb}/{ds}/seed1"][3])}
        n=np.array([np.mean([len(ew.groups(it[k]["gt"],w,"level1")) for w in WHEELS]) for k in ks]); w=np.array([len(it[k]["gt"]) for k in ks]); A[ds]=(z["P"].astype(float),z["R"].astype(float),z["M"].astype(float),n,w)
    for name,sel in (("each",list(A)),):
        for lo,hi in ((0,1.0001),(1.0001,1.6001),(1.6001,2.2001),(2.2001,9)):
            P=np.concatenate([A[d][0][:,(A[d][3]>=lo)&(A[d][3]<hi)] for d in A],1); R=np.concatenate([A[d][1][:,(A[d][3]>=lo)&(A[d][3]<hi)] for d in A],1); M=np.concatenate([A[d][2][(A[d][3]>=lo)&(A[d][3]<hi)] for d in A]); n=M.shape[0]
            W=np.stack([np.ones(n)]+[np.bincount(rng.integers(0,n,n),minlength=n) for _ in range(400)]).astype(float); E=f(P,R,M,W); j=g.index(1.0); b=int(E[:,0].argmax())
            nn=np.concatenate([A[d][3][(A[d][3]>=lo)&(A[d][3]<hi)] for d in A]); ww=np.concatenate([A[d][4][(A[d][3]>=lo)&(A[d][3]<hi)] for d in A]); cnt=[int(((A[d][3]>=lo)&(A[d][3]<hi)).sum()) for d in A]
            c=lambda r:"%+.2f [%.2f, %.2f]"%((E[g.index(r)]-E[j])[0],*np.percentile((E[g.index(r)]-E[j])[1:],[2.5,97.5]))
            print(bb,f"groups {lo:.1f}-{hi:.1f}","clips",n,cnt,"| groups %.2f words %.2f"%(nn.mean(),ww.mean()),"| best rate",g[b],"| 0.8:",c(.8),"| 1.5:",c(1.5),"| 2:",c(2.0),"| EW-F at 1 %.1f"%E[j,0])
