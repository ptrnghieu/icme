"""Closed loop for v77 (2026-12-23; aggregates only). Truth = references drawn from the calibrated probabilities (independent groups). Decisions = BALANCE with the uncalibrated support at every rate.
If understated support alone explains why rates above one score higher, the best rate against this truth must match the best rate against the human references. Usage: python -I v77b_closed_loop.py SP SPEC.json CELL OUTDIR"""
import sys
import numpy as np
a = sys.argv[1:5]; src = open("/home/user/icme/explore/ovmer/v77_calibrated_rate.py").read(); sys.argv = ["v77", "run", *a]
exec(src[src.index("import json, os, sys"):src.index("W_ = np.stack")])
exec("def peak" + src.split("def peak")[1].split("cross =")[0])
raw, tru = expected(q), expected(folds(3, iso)); S = m.sum(0); P, C = np.zeros((len(GRID), 5)), np.zeros((len(GRID), 5)); P2, C2 = P.copy(), C.copy()
for e, t, x in zip(raw, tru, T):
    if e is None: continue
    ps, rs = e[0].sum(1), e[1].sum(1); tp, tr = t[0].sum(1), t[1].sum(1)
    for j, l in enumerate(GRID):
        o = Q.first(ps + l * rs); P[j] += t[0][o]; C[j] += t[1][o]; o = Q.first(tp + l * tr); P2[j] += t[0][o]; C2[j] += t[1][o]
f = lambda P, C: 100 * (2 * (P / S) * (C / S) / (P / S + C / S)).mean(1); v, z = f(P, C), f(P2, C2)
r = json.load(open(f"{OUT}/{TAG}.json")); r["loop"] = dict(raw_best=peak(v), raw_gain15=float(v[10] - v[one]), raw_gain=float(v.max() - v[one]), cal_best=peak(z), cal_gain15=float(z[10] - z[one]), cal_loss=float(z.max() - z[one])); json.dump(r, open(f"{OUT}/{TAG}.json", "w")); j = r["joint"]; c = r["cal"]
print(f"{CELL:22s} uncalibrated decisions: best rate simulated {peak(v):.2f} / human {j['best']:.2f}; 1.5-1 simulated {v[10]-v[one]:+.2f} / human {j['change']['1.5'][0]:+.2f} | calibrated decisions: best simulated {peak(z):.2f} / human {c['best']:.2f}; 1.5-1 simulated {z[10]-z[one]:+.2f} / human {c['change']['1.5'][0]:+.2f}")
