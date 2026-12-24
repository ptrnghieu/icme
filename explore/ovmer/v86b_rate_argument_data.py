"""Which part of the gain of a rate above one is due to the weights, and which to the support? (2026-12-24; aggregates only)
For any references and any two predictions, F' - F <= (A' - A) + (P - R)^2 / (2 (P + R)) with A = (P + R) / 2 (per wheel, then averaged; v86). The second term is all that equal WEIGHTS can cost;
everything beyond it needs a higher average of precision and recall, for which equal weights are right by definition, i.e. better knowledge of the references.
Output per cell: the weight term of BALANCE against the human references, the best rate for EW-F and for A, and paired differences to rate 1 in both measures (95% interval, bootstrap over clips).
Usage: python -I v86b_rate_argument_data.py SP SPEC.json CELL OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, _ = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; bc = np.bitwise_count; G = [.25, .35, .5, .6, .7, .8, .9, 1., 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3., 4.]; one = G.index(1.)
keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys); T = [Q.table(Xs[k]) for k in keys]; L = np.array([list(Q.G.masks(gt[k])) if gt[k] else [0] * 5 for k in keys], dtype=np.int64)
pick = lambda l: np.array([[int(x) for x in t[2][Q.first(t[3] + l * t[4])]] if t else [0] * 5 for t in T], dtype=np.int64); Y = np.stack([pick(l) for l in G])      # noqa: E731
ok = (L > 0).astype(float); it = bc(Y & L).astype(float); Pi, Ri = it / np.maximum(bc(Y), 1) * ok, it / np.maximum(bc(L), 1) * ok
W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(1000)]).astype(float); D = W @ ok
P = np.stack([(W @ a) / D for a in Pi]); C = np.stack([(W @ a) / D for a in Ri]); F = 100 * (2 * P * C / (P + C)).mean(2); A = 50 * (P + C).mean(2)                                    # rate x bootstrap
def peak(v):
    i = int(np.argmax(v)); x = np.log(G)
    if 0 < i < len(v) - 1: a, b, _ = np.polyfit(x[i - 1:i + 2], v[i - 1:i + 2], 2); return float(np.exp(-b / (2 * a)))
    return float(G[i])
ci = lambda v: [round(float(v[0]), 2), *[round(float(z), 2) for z in np.percentile(v[1:], [2.5, 97.5])]]
p1, r1 = P[one, 0], C[one, 0]; o = dict(cell=CELL, n=n, P=round(100 * float(p1.mean()), 2), R=round(100 * float(r1.mean()), 2), ewf=round(float(F[one, 0]), 2), average=round(float(A[one, 0]), 2), weight_term=round(100 * float(((p1 - r1) ** 2 / (2 * (p1 + r1))).mean()), 3),
    best_ewf=round(peak(F[:, 0]), 2), best_average=round(peak(A[:, 0]), 2), top_gain_ewf=round(float(F[:, 0].max() - F[one, 0]), 2), top_gain_average=round(float(A[:, 0].max() - A[one, 0]), 2),
    diff={str(l): dict(ewf=ci(F[G.index(l)] - F[one]), average=ci(A[G.index(l)] - A[one])) for l in (.8, 1.25, 1.5, 2.)}, grid=G, curve_ewf=[round(float(x), 3) for x in F[:, 0]], curve_average=[round(float(x), 3) for x in A[:, 0]])
json.dump(o, open(OUT, "w")); print(CELL, {k: v for k, v in o.items() if k not in ("grid", "curve_ewf", "curve_average", "cell", "n")})
