"""What does a clip-specific number of emotions add? Same objective p + r and same candidates as BALANCE, but the number of words is imposed. Aggregates only.
fixed k: exactly k words for every clip (fewer when a clip has fewer candidates); matched: k or k+1 at random so that the mean equals that of BALANCE; permuted: the sizes of BALANCE shuffled across clips. 20 draws each.
Paired 95% interval, bootstrap over clips (1,000), averaged over the draws. Usage: python -I v82_fixed_size.py SP SPEC.json CELL OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, _ = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; bc = np.bitwise_count; keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys); K = 6
L = np.array([list(Q.G.masks(gt[k])) if gt[k] else [0] * 5 for k in keys], dtype=np.int64)
M = np.zeros((K + 1, n, 5), dtype=np.int64); sz = np.zeros(n, int); real = np.zeros((K + 1, n))                        # masks and word counts of the best set of exactly k words
for i, k in enumerate(keys):
    T = Q.table(Xs[k])
    if not T: continue
    m = len(T[0]); val = T[3] + T[4]; s = (T[1] < m).sum(1); sz[i] = s[Q.first(val)]
    for q in range(1, K + 1):
        c = np.flatnonzero(s == min(q, m)); b = c[Q.first(val[c])]; M[q, i] = T[2][b]; real[q, i] = min(q, m)
W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(1000)]).astype(float); ok = (L > 0).astype(float); D = W @ ok; nl = np.maximum(bc(L), 1); I = np.arange(n)
def score(z):
    Y = M[z, I]; it = bc(Y & L).astype(float); P = (W @ (it / np.maximum(bc(Y), 1) * ok)) / D; C = (W @ (it / nl * ok)) / D; return 100 * (2 * P * C / (P + C)).mean(1), float(bc(Y).mean()), float(real[z, I].mean())
ci = lambda v: [round(float(v[0]), 2), *[round(float(x), 2) for x in np.percentile(v[1:], [2.5, 97.5])]]
B, gB, wB = score(sz); out = dict(cell=CELL, n=n, balance=dict(ewf=round(float(B[0]), 2), groups=round(gB, 3), words=round(wB, 3), sizes=np.bincount(sz, minlength=7).tolist()), fixed={}); rng = np.random.default_rng(7)
for q in range(1, K + 1): s, g, w = score(np.full(n, q)); out["fixed"][q] = dict(ewf=round(float(s[0]), 2), groups=round(g, 3), words=round(w, 3), minus=ci(B - s))
def draws(f):
    S, g, w = 0, [], []
    for _ in range(20): s, a, b = score(f()); S = S + s / 20; g.append(a); w.append(b)
    return dict(ewf=round(float(S[0]), 2), groups=round(float(np.mean(g)), 3), words=round(float(np.mean(w)), 3), minus=ci(B - S))
lo = np.interp(wB, [real[q].mean() for q in range(1, K + 1)], range(1, K + 1)); out["matched"] = draws(lambda: np.where((sz > 0), int(lo) + (rng.random(n) < lo - int(lo)), 0)); out["permuted"] = draws(lambda: np.where(sz > 0, np.maximum(rng.permutation(sz), 1), 0))
json.dump(out, open(OUT, "w")); print(CELL, out["balance"]); print("  fixed", {q: (v["ewf"], v["words"], v["minus"]) for q, v in out["fixed"].items()}); print("  matched", out["matched"]); print("  permuted", out["permuted"])
