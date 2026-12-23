"""How much each decoder loses because the support is not calibrated (v77 outputs; three MER benchmarks; aggregates)."""
import numpy as np
SP="/tmp/claude-0/s/963531029021/scratchpad/cal/"; D=("MER2025-FG","MER2026-FG","OV-MERD+")
def ev(a,W): P,R,ok=a; d=W@ok; p,r=(W@P)/d,(W@R)/d; return 100*(2*p*r/(p+r)).mean(1)
ci=lambda v:"%+.2f [%.2f, %.2f]"%(v[0],*np.percentile(v[1:],[2.5,97.5]))
for bb,runs in (("7B",(1,2,3)),("MC",(1,)),("3B",(1,))):
    A={}
    for d in D:
        n=len(np.load(SP+f"{bb}_{d}_seed1.npz")["rok"]); W=np.stack([np.ones(n)]+[np.bincount(np.random.default_rng(500+i).integers(0,n,n),minlength=n) for i in range(1500)]).astype(float)
        for s in runs:
            z=np.load(SP+f"{bb}_{d}_seed{s}.npz"); ok=z["rok"].astype(float)
            for k in ("raw_bal","cal_bal","raw_clipf","cal_clipf","cal_prop1"): A.setdefault(k,{}).setdefault(d,[]).append(ev((*z[k],ok),W))
    m={k:{d:np.mean(v[d],0) for d in D} for k,v in A.items()}; f=lambda k:np.mean([m[k][d] for d in D],0); lb,lc=f("cal_bal")-f("raw_bal"),f("cal_clipf")-f("raw_clipf")
    print(bb,"loss from uncalibrated support: BALANCE",ci(lb),"| Clip-F",ci(lc),"| Clip-F loses more by",ci(lc-lb),"| per benchmark (BALANCE / Clip-F):",[("%.2f / %.2f"%((m["cal_bal"][d]-m["raw_bal"][d])[0],(m["cal_clipf"][d]-m["raw_clipf"][d])[0])) for d in D])
