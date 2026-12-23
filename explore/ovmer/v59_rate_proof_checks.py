"""Checks for the proof of Proposition 2 (general interval [l,u] of the ratio p/r; the rate l*u is the best fixed rate). No data needed.
Part 1: symbolic identities and random multi-clip problems solved by brute force. Part 2: explicit candidate sets and answers for the second part of the proof.
Usage: python v59_rate_proof_checks.py   (needs sympy)"""
import sympy as sp, numpy as np, itertools
a,b,k,l,s=sp.symbols('a b kappa lambda s',positive=True); m=sp.sqrt(a*b); F=lambda x,y:2*x*y/(x+y)
G=(1+m)**2/((1+a)*(1+b)); share=lambda K,M,L:K*(1+M)*(M+L)/((1+K)*M*(K+L))
print('denominator at both ends is (1+a)(1+b):',[sp.simplify((1+x)*(x+a*b)/x-(1+a)*(1+b))==0 for x in (a,b)],'| second derivative in kappa:',sp.simplify(sp.diff(k+a*b/k+1+a*b,k,2)))
A=(a*s,s); v=s*(a+l)/(m+l); B=(m*v,v)
print('tie on p+lambda r:',sp.simplify(A[0]+l*A[1]-B[0]-l*B[1])==0,'| share formula:',sp.simplify(F(*A)/F(*B)-share(a,m,l))==0,'| equals the guarantee at lambda=ab:',sp.simplify(share(a,m,a*b)-G)==0, sp.simplify(share(b,m,a*b)-G)==0)
print('d share/d lambda, a:',sp.factor(sp.simplify(sp.diff(share(a,sp.Symbol('m',positive=True),l),l))),'| b:',sp.factor(sp.simplify(sp.diff(share(b,sp.Symbol('m',positive=True),l),l))))
c=sp.symbols('c',positive=True); print('a=1/c, b=c gives 4c/(1+c)^2:',sp.simplify(G.subs({a:1/c,b:c})-4*c/(1+c)**2)==0)
# brute force: random multi-clip problems whose every choice has a ratio in [lo,hi]; then realizable sets
rng=np.random.default_rng(11); f=lambda x,y:2*x*y/(x+y); bad=0; tight=1; n_ok=0
for _ in range(6000):
    lo,hi=np.sort(np.exp(rng.uniform(-1.2,1.2,2))); n,K=rng.integers(1,5),rng.integers(2,6); r=rng.uniform(.05,1,(n,K)); p=r*rng.uniform(lo,hi,(n,K)); q=p.max(); p,r=p/max(1,q),r/max(1,q)
    ch=np.array(list(itertools.product(range(K),repeat=n))); P=p[np.arange(n),ch].mean(1); R=r[np.arange(n),ch].mean(1); J=f(P,R).max(); i=(p+lo*hi*r).argmax(1); x,y=p[np.arange(n),i].mean(),r[np.arange(n),i].mean(); g=(1+np.sqrt(lo*hi))**2/((1+lo)*(1+hi)); sh=f(x,y)/J; bad+=sh<g-1e-12; tight=min(tight,sh/g); n_ok+=1
print('brute force: %d problems, violations %d, smallest share/guarantee %.4f'%(n_ok,bad,tight))
# ---- part 2
from fractions import Fraction as Fr; import math
F=lambda x,y:2*x*y/(x+y)
def pr(Y,L): return sum(Fr(len(Y&x),len(Y)) for x in L)/len(L), sum(Fr(len(Y&x),len(x)) for x in L)/len(L)
def make(p,r,base):  # one group of answers: share q, k=1..; returns (answer groups, candidate groups, share)
    # p/r = h/|G(Y)|; candidate and answer nested
    z=p/r; h,g=z.numerator,z.denominator; k=min(h,g); ans=frozenset(range(base,base+h)); Y=frozenset(list(range(base,base+k))+list(range(base+h,base+h+g-k))); q=r*h/k; return ans,Y,q
bad=0; n=0
for l,u in ((Fr(2,3),Fr(3,2)),(Fr(1,4),Fr(1)),(Fr(1,2),Fr(2)),(Fr(4,9),Fr(9,4)),(Fr(1),Fr(4)),(Fr(1,3),Fr(3,4)),(Fr(3,2),Fr(8,3)*1)):
    t2=l*u; t=Fr(math.isqrt(t2.numerator),math.isqrt(t2.denominator))
    if t*t!=t2: t=Fr(math.sqrt(t2)).limit_denominator(12)
    G=float((1+math.sqrt(t2))**2/((1+l)*(1+u)))
    for lam in (t2*Fr(5,4),t2*2,t2*4,t2*Fr(4,5),t2/2,t2/4):
        e=l if lam>t2 else u; s=Fr(1,8); v=s*(e+lam)/(t+lam); eps=Fr(1,400)
        A=(e*s*(1+eps),s) if lam>t2 else (e*s,s*(1+eps)); aA,YA,qA=make(*A,0); aB,YB,qB=make(t*v,v,10**7)
        N=(qA.denominator*qB.denominator)//math.gcd(qA.denominator,qB.denominator); 
        if N>60000: N=None
        assert qA+qB<=1
        # exact check through the share formula and, when small enough, through an explicit list of answers
        pa,ra=qA*Fr(len(YA&aA),len(YA)),qA*Fr(len(YA&aA),len(aA)); pb,rb=qB*Fr(len(YB&aB),len(YB)),qB*Fr(len(YB&aB),len(aB)); assert (pa,ra)==A and (pb,rb)==(t*v,v) and not (YA&YB) and not (aA&YB) and not (aB&YA)
        ret=pa+lam*ra>pb+lam*rb; sh=float(F(pa,ra)/F(pb,rb)); ok=ret and sh<G and l<=pa/ra<=u and l<=pb/rb<=u; n+=1; bad+=not ok
        if not ok: print('check',float(l),float(u),float(lam),ret,sh,G)
print('explicit problems:',n,'failures:',bad)
