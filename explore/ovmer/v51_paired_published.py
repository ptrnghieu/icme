"""Paired comparison on the 532 OV-MERD+ clips of the frozen Omni-7B with BALANCE (three sampling runs) and AffectGPT-RL reproduced from its public
checkpoint (16 single answers; the same answers with BALANCE), and greedy decoding of Omni-7B by input modality. Descriptive; aggregate only.
Usage: python -I v51_paired_published.py SP SPEC.json AGRL_LABELS OUT.json AT_LABELS VT_LABELS"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, AG, OUT, AT, VT = sys.argv[1:7]
sys.argv = [sys.argv[0], SP, SPEC, "-", "/dev/null", "7B", "OV-MERD+"]
import v49_checklist_balance as Q  # noqa: E402
runs = [r for r in json.load(open(SPEC)) if r[0].startswith("7B/OV-MERD+/")]; L = [Q.load(r[2], r[3]) for r in runs]; ka, _, xa, gt = Q.load(AG, runs[0][3])
keys = sorted(set(ka).intersection(*[set(l[0]) for l in L])); n = len(keys); fast = Q.Fast(Q.ew, [gt[k] for k in keys]); one = np.ones(n); F = Q.Fast.f
rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
pr = lambda f: fast.pr([f(k) for k in keys])  # noqa: E731
B = [pr(lambda k, X=l[2]: Q.balance(X[k])) for l in L]; one_ans = [pr(lambda k, j=j: xa[k][j]) for j in range(16)]; BA = pr(lambda k: Q.balance(xa[k])); Gr = [pr(lambda k, g=l[1]: g[k]) for l in L]
m = lambda P, w: float(np.mean([F(p, w) for p in P])); ci = lambda a, b: [m(a, one) - m(b, one), *map(float, np.percentile([m(a, w) - m(b, w) for w in BW], [2.5, 97.5]))]  # noqa: E731
out = dict(n=n, balance=m(B, one), agrl_single=m(one_ans, one), agrl_balance=F(BA, one), greedy=m(Gr, one), balance_minus_agrl_single=ci(B, one_ans), balance_minus_agrl_balance=ci(B, [BA]), greedy_minus_agrl_single=ci(Gr, one_ans),
           balance_ci=[m(B, one), *map(float, np.percentile([m(B, w) for w in BW], [2.5, 97.5]))])
for nm, f in (("A+T", AT), ("V+T", VT)):
    k2, g2, x2, gt2 = Q.load(f, runs[0][3]); ff = Q.Fast(Q.ew, [gt2[k] for k in k2]); o = np.ones(len(k2)); out[nm] = dict(n=len(k2), greedy=F(ff.pr([g2[k] for k in k2]), o), balance=F(ff.pr([Q.balance(x2[k]) for k in k2]), o))
json.dump(out, open(OUT, "w"), indent=1); print(json.dumps(out, indent=1))
