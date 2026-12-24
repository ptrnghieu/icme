"""Controls asked for in the ARR simulation (aggregates only). (1) One size for all clips at the average number of GROUPS of BALANCE: k or k+1 words at random, 20 draws, paired 95% interval.
(2) AUROC of word and group support when a candidate counts as correct only if the word itself is in the reference. (3) Clips without any mapped word in the answers.
Usage: python -I v84_review_controls.py SP SPEC.json CELL OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, _ = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
from v23_baselines import support
def rankdata(a):
    u, inv, c = np.unique(np.asarray(a, float), return_inverse=True, return_counts=True); return (np.cumsum(c) - (c - 1) / 2)[inv]
Q.DS = DS; bc = np.bitwise_count; keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys); K = 6; gw = Q.gw
L = np.array([list(Q.G.masks(gt[k])) if gt[k] else [0] * 5 for k in keys], dtype=np.int64); M = np.zeros((K + 1, n, 5), dtype=np.int64); sz = np.zeros(n, int); ws, gs, ok_, empty = [], [], [], 0
for i, k in enumerate(keys):
    T = Q.table(Xs[k])
    if not T: empty += 1; continue
    m = len(T[0]); val = T[3] + T[4]; s = (T[1] < m).sum(1); sz[i] = s[Q.first(val)]
    for q in range(1, K + 1): c = np.flatnonzero(s == min(q, m)); M[q, i] = T[2][c[Q.first(val[c])]]
    sup, _ = support(Xs[k], gw); ref = set(gt[k])
    for x in {y for a in Xs[k] for y in a if Q.ew.in_vocab(y)}:
        v = [max(sup[w][g] for g in gw(x)[w]) for w in range(5) if gw(x)[w]]
        if v: ws.append(sum(x in a for a in Xs[k])); gs.append(float(np.mean(v))); ok_.append(x in ref)
auc = lambda s: (lambda r, y: float((r[y].sum() - y.sum() * (y.sum() + 1) / 2) / (y.sum() * (~y).sum())))(rankdata(s), np.array(ok_))
W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(1000)]).astype(float); ok = (L > 0).astype(float); D = W @ ok; nl = np.maximum(bc(L), 1); I = np.arange(n)
def score(z):
    Y = M[z, I]; it = bc(Y & L).astype(float); P = (W @ (it / np.maximum(bc(Y), 1) * ok)) / D; C = (W @ (it / nl * ok)) / D; return 100 * (2 * P * C / (P + C)).mean(1), float(bc(Y).mean())
B, gB = score(sz); g = [score(np.full(n, q))[1] for q in range(1, K + 1)]; lo = float(np.interp(gB, g, range(1, K + 1))); rng = np.random.default_rng(7); S, gm = 0, []
for _ in range(20): s, a = score(np.where(sz > 0, int(lo) + (rng.random(n) < lo - int(lo)), 0)); S = S + s / 20; gm.append(a)
o = dict(cell=CELL, size=round(lo, 3), groups=[round(gB, 3), round(float(np.mean(gm)), 3)], equal_groups=[round(float((B - S)[0]), 2), *[round(float(x), 2) for x in np.percentile((B - S)[1:], [2.5, 97.5])]], auroc_exact=dict(word=round(auc(ws), 3), group=round(auc(gs), 3), positives=round(float(np.mean(ok_)), 4)), no_mapped_word=empty)
json.dump(o, open(OUT, "w")); print(o)
