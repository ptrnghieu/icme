"""Per-benchmark values behind ranges quoted in the appendix (aggregates only)."""
import json,sys,numpy as np
from collections import Counter
SP="/tmp/claude-0/s/963531029021/scratchpad"; sys.path.insert(0,"/home/user/icme/explore/ovmer"); BB,DS=sys.argv[1:3]; sys.argv=["x",SP,SP+"/a24/spec.json","","",BB,DS]
import v49_checklist_balance as Q
from p13_mbr import decode
from p16_density import Fast
spec={r[0]:r for r in json.load(open(SP+"/a24/spec.json"))}; r=spec[f"{BB}/{DS}/seed1"]; Q.DS=DS; keys,Gr,Xs,gt=Q.load(r[2],r[3]); ew=Q.ew; GT=[gt[k] for k in keys]; F=Fast(ew,GT); one=np.ones(len(keys)); T=[Q.table(Xs[k]) for k in keys]
B=[Q.pick(t,t[3]+t[4]) if t else [] for t in T]; nd=[len({x.lower().strip() for s in Xs[k] for x in s if ew.in_vocab(x)}) for k in keys]; allw=[x for k in keys for s in Xs[k] for x in s]
f=lambda Y: float(Fast.f(F.pr(Y),one))
def topk(S):
    n=[len(s) for s in S if s]; k=int(np.median(n)) if n else 0; c=Counter(x for s in S for x in set(s)); return [x for x,_ in sorted(c.items(),key=lambda z:(-z[1],z[0]))[:k]]
def topk2(S,S0):
    n=[len(s) for s in S0 if s]; k=int(np.median(n)) if n else 0; c=Counter(x for s in S for x in set(s)); return [x for x,_ in sorted(c.items(),key=lambda z:(-z[1],z[0]))[:k]]
def maj(S):
    c=Counter(x for s in S for x in set(s)); o=[x for x,_ in sorted(c.items(),key=lambda z:(-z[1],z[0])) if c[x]>=len(S)/2][:6]; return o or [x for x,_ in sorted(c.items(),key=lambda z:(-z[1],z[0]))[:1]]
M=[[[x for x in s if ew.in_vocab(x)] for s in Xs[k]] for k in keys]; U=[Xs[k] for k in keys]
c=[Counter(x for s in S for x in set(s)) for S in U]; none=np.mean([max(q.values(),default=0)<8 for q in c])
print(f"{BB} {DS}: Top-k with the original k, all {f([topk(S) for S in U]):.2f} mapped {f([topk2(a,b) for a,b in zip(M,U)]):.2f} BALANCE {f(B):.2f}")
