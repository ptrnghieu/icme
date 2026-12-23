"""Pooled comparisons on the three MER benchmarks (aggregates): mean over benchmarks (and over runs for the main backbone), 95% bootstrap over clips; also on the two benchmarks not used to fix the settings."""
import glob,os,numpy as np
SP="/tmp/claude-0/s/963531029021/scratchpad/"; D=("MER2025-FG","MER2026-FG","OV-MERD+")
ls=sorted(glob.glob(SP+"pair/*.npz")); print([os.path.basename(x) for x in ls][:20])
def ew(P,R,M,W): d=W@M; a,b=(W@(P*M))/d,(W@(R*M))/d; return 100*(2*a*b/(a+b)).mean(1)
ci=lambda v:"%+.2f [%.2f, %.2f]"%(v[0],*np.percentile(v[1:],[2.5,97.5]))
for bb,runs in (("7B",(1,2,3)),("MC",(1,)),("3B",(1,))):
    acc={}; E={}
    for d in D:
        z=np.load(SP+f"a33/clip/{bb}_{d}_seed1.npz"); n=z["M"].shape[0]; W=np.stack([np.ones(n)]+[np.bincount(np.random.default_rng(900+i).integers(0,n,n),minlength=n) for i in range(1500)]).astype(float)
        for r in runs:
            z=np.load(SP+f"a33/clip/{bb}_{d}_seed{r}.npz"); G=z["grid"].tolist(); P,R,M=(z[k].astype(float) for k in "PRM"); e=np.stack([ew(P[i],R[i],M,W) for i in range(len(G))]); E[d,r]=e
            for l in (.5,.8,1.1,1.25,1.5,1.75,2.0): acc.setdefault(("rate %g - 1"%l),{})[d,r]=e[G.index(l)]-e[G.index(1.0)]
            p=[x for x in ls if os.path.basename(x) in (f"{bb}__{d}__run{r}.npz",f"{bb}__{d}__seed{r}.npz")]
            if p:
                q=np.load(p[0]); ok=q["ok"].astype(float); W2=W if len(ok)==n else None
                if W2 is not None:
                    v={m:ew(q[m+"_p"],q[m+"_r"],ok,W2) for m in ("bal","bal_t","clip_t","sel")}; acc.setdefault("BALANCE* - Clip-F*",{})[d,r]=v["bal_t"]-v["clip_t"]; acc.setdefault("BALANCE - Clip-F*",{})[d,r]=v["bal"]-v["clip_t"]; acc.setdefault("BALANCE - one answer as output",{})[d,r]=v["bal"]-v["sel"]
    print("==",bb)
    for k,v in acc.items():
        f=lambda S:np.mean([np.mean([v[d,r] for r in runs if (d,r) in v],0) for d in S],0); print("  %-34s 3 sets %s | MER26+OV %s"%(k,ci(f(D)),ci(f(D[1:]))))
    # rate selected on the other two benchmarks (mean over runs), applied to the third
    m={d:np.mean([E[d,r] for r in runs],0) for d in D}; one=G.index(1.0); t=[]
    for d in D:
        s=np.mean([m[x][:,0] for x in D if x!=d],0); i=int(s.argmax()); t.append(m[d][i]-m[d][one]); print("   rate from the other two ->",d,G[i],ci(t[-1]))
    print("   mean",ci(np.mean(t,0)),"| best single rate over the three",G[int(np.mean([m[d][:,0] for d in D],0).argmax())],ci(np.mean([m[d][int(np.mean([m[x][:,0] for x in D],0).argmax())]-m[d][one] for d in D],0)))
