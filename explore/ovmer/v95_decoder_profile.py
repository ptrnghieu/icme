"""Average precision and recall against the human references, EW-F, J, groups per wheel, and per-clip F of greedy decoding, MBR, Clip-F, the exact maximizer of J, and BALANCE, one run per call (2026-12-25; aggregates only). Extends v91_exact_optimum.py; join: v95_join.py.
The maximizer of J uses no labels: Proposition 1 is iterated from BALANCE with one pair of weights per wheel, shared by all clips. Belief = the sampled answers themselves, as in the paper.
Usage: python -I v95_decoder_profile.py SP SPEC.json CELL OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; sys.argv = ["v49", SP, SPEC, "", "", *CELL.split("/")[:2]]
import v49_checklist_balance as Q
from t3_score import construct_cell
from v7_addendum4 import mbr_pick
Q.DS = CELL.split("/")[1]; bc = np.bitwise_count
keys, Gr, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys); T = []
def EF(um, S):
    f = np.zeros(len(um)); ny = bc(um).astype(float)
    for s in S: sm = np.array(Q.G.masks(s), dtype=np.int64); f += (2 * bc(um & sm) / np.maximum(ny + bc(sm), 1)).sum(1)
    return f
for k in keys:
    S = Xs[k]; w = Q.dedupe(Q.ranked(S)[:12])
    if not w: T.append(None); continue
    idx = Q.subsets(len(w), 6); um = np.bitwise_or.reduce(Q.masks_of(w)[idx], axis=1); p, r = Q.pr(um, S); T.append((w, idx, um, p, r, np.array([[x > 0 for x in Q.G.masks(s)] for s in S]).mean(0)))
Sw = sum(t[5] for t in T if t); at = lambda t, i: [t[0][j] for j in t[1][i] if j < len(t[0])]
def solve():
    a = b = np.ones(5); best = (-1, None, None)
    for _ in range(40):
        o = [None if t is None else Q.first(t[3] @ (a / Sw) + t[4] @ (b / Sw)) for t in T]; P = sum(t[3][i] for t, i in zip(T, o) if t) / Sw; r = sum(t[4][i] for t, i in zip(T, o) if t) / Sw; J = float((2 * P * r / (P + r)).mean())
        if J <= best[0] + 1e-10: break
        best = (J, o, ((P / r) ** 2).tolist()); a, b = 2 * r ** 2 / (P + r) ** 2, 2 * P ** 2 / (P + r) ** 2
    return best
J, o, rate = solve()
Y = dict(balance=[at(t, Q.first((t[3] + t[4]).sum(1))) if t else [] for t in T], jmax=[at(t, i) if t else [] for t, i in zip(T, o)], clipf=[construct_cell(Xs[k], [], Q.G, Q.ew) for k in keys],
         greedy=[Gr[k] for k in keys], mbr=[mbr_pick(Xs[k], Gr[k], Q.G) for k in keys])
RM = np.array([Q.G.masks(gt[k]) for k in keys], dtype=np.int64); ok = RM > 0; W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(2000)]).astype(float); D = W @ ok
def ev(y):
    M = np.array([Q.G.masks(x) if x else [0] * 5 for x in y], dtype=np.int64); it = bc(M & RM).astype(float); p, r = (W @ (it / np.maximum(bc(M), 1) * ok)) / D, (W @ (it / np.maximum(bc(RM), 1) * ok)) / D
    pj = rj = np.zeros(5)
    for m, k in zip(M, keys): a, b = Q.pr(m[None], Xs[k]); pj, rj = pj + a[0], rj + b[0]
    pj, rj = pj / Sw, rj / Sw; return 100 * (2 * p * r / (p + r)).mean(1), float(bc(M).mean()), 100 * float((2 * pj * rj / np.maximum(pj + rj, 1e-12)).mean()), 100 * p.mean(1), 100 * r.mean(1), float(bc(M)[ok].mean())
E = {k: ev(y) for k, y in Y.items()}
np.savez_compressed(OUT.replace(".json", ".npz"), **{f"{k}_{x}": v[i] for k, v in E.items() for x, i in (("f", 0), ("p", 3), ("r", 4))})
json.dump(dict(cell=CELL, n=n, J_max=100 * J, rate=rate, ewf={k: float(v[0][0]) for k, v in E.items()}, precision={k: float(v[3][0]) for k, v in E.items()}, recall={k: float(v[4][0]) for k, v in E.items()}, groups={k: v[1] for k, v in E.items()}, groups_scored={k: v[5] for k, v in E.items()}, J={k: v[2] for k, v in E.items()}, ref_groups=float(bc(RM)[ok].mean())), open(OUT, "w"), indent=1); print("done", CELL)
