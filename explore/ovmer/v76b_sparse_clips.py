"""Exploration: (a) effect of the rate inside each benchmark for clips with few and with many reference groups, (b) decoders on the clips with at most one group per wheel. Aggregates only."""
import json,sys,pickle,numpy as np
sys.path.insert(0,"/home/user/icme/explore/ovmer"); SP="/tmp/claude-0/s/963531029021/scratchpad"
sys.argv=["x",SP,SP+"/a20/spec.json","/dev/null"]
import v25_analyses as V, v40_balance_paper as B
from ew_metric import WHEELS
V.init(SP); ew=V.EW_; spec=json.load(open(SP+"/a20/spec.json")); rng=np.random.default_rng(7); memo={}
def g(ys,w):
    o=set()
    for x in ys:
        if (x,w) not in memo: memo[x,w]=frozenset(ew.groups([x],w,"level1"))
        o|=memo[x,w]
    return o
pc=lambda v:"%+.2f [%.2f, %.2f]"%(v[0],*np.percentile(v[1:],[2.5,97.5]))
for bb,ids in (("7B",(0,3,1)),("MC",(5,4,6))):
    pool=[]
    for i in ids:
        name,ds,lab,it=spec[i][:4]; keys,X,Xs,GT=B.load(ds,lab,it); pred=pickle.load(open(f"{SP}/claims/preds_{i}_spec.pkl","rb")); R=[[g(y,w) for w in WHEELS] for y in GT]; n=np.array([np.mean([len(r) for r in x]) for x in R]); ok=np.array([[bool(r) for r in x] for x in R]).astype(float)
        z=np.load(f"{SP}/a33/clip/{bb}_{ds}_seed1.npz"); assert z["keys"].tolist()==keys, "order"; G=z["grid"].tolist(); P,Q,M=(z[k].astype(float) for k in "PRM")
        def F(sel):
            W=np.stack([np.ones(sel.sum())]+[np.bincount(rng.integers(0,sel.sum(),sel.sum()),minlength=sel.sum()) for _ in range(400)]).astype(float); m=M[sel]; d=W@m; return np.array([(lambda a,b:100*(2*a*b/(a+b)).mean(1))((W@(P[l][sel]*m))/d,(W@(Q[l][sel]*m))/d) for l in range(len(G))])
        for nm,sel in (("<=1",n<=1.0001),(">2",n>2.0001)):
            E=F(sel); j=G.index(1.0); print(name,nm,"clips",int(sel.sum()),"| best",G[int(E[:,0].argmax())],"| 1.5:",pc(E[G.index(1.5)]-E[j]),"| 2:",pc(E[G.index(2.0)]-E[j]))
        D={}
        for m,Y in pred.items(): D[m]=np.array([[(len(q&r)/len(q) if q else 0.,len(q&r)/len(r) if r else 0.) for q,r in zip([g(y or [],w) for w in WHEELS],x)] for y,x in zip(Y,R)])
        s=n<=1.0001; pool.append(({m:v[s] for m,v in D.items()},ok[s],{m:[len(y or []) for y,k in zip(Y,s) if k] for m,Y in pred.items()}))
    ok=np.concatenate([p[1] for p in pool]); N=len(ok); W=np.stack([np.ones(N)]+[np.bincount(rng.integers(0,N,N),minlength=N) for _ in range(1000)]).astype(float); d=W@ok; E={}
    for m in pool[0][0]: x=np.concatenate([p[0][m] for p in pool]); a,b=(W@(x[...,0]*ok))/d,(W@(x[...,1]*ok))/d; E[m]=100*(2*a*b/(a+b)).mean(1)
    print("==",bb,"sparse pool",N,{m:round(float(v[0]),2) for m,v in E.items()}); print("   BALANCE minus:",{m:pc(E["BALANCE"]-v) for m,v in E.items() if m!="BALANCE"})
