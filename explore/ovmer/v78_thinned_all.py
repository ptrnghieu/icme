"""Thinned references on the three MER benchmarks (2026-12-23; aggregates only): the clips, the answers and the decisions stay the same, each reference keeps at most k of its distinct emotions, chosen at random (20 draws).
Reports groups per wheel, the best rate and the EW-F of other rates minus that of rate 1 with a 95% interval (bootstrap over clips, averaged over the draws). Usage: python -I v78_thinned_all.py SP SPEC.json CELL OUTDIR"""
import json, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, RUN = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; V = Q.V; bc = np.bitwise_count; GRID = [.25, .35, .5, .6, .7, .8, .9, 1., 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3., 4.]; one = 7
keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys); T = [Q.table(Xs[k]) for k in keys]; mk = lambda ys: np.array([list(Q.G.masks(y)) if y else [0] * 5 for y in ys], dtype=np.int64)
YM = np.stack([mk([Q.pick(t, t[3] + l * t[4]) if t else [] for t in T]) for l in GRID]); ny = np.maximum(bc(YM), 1)          # rate x clip x wheel
EMO = []                                                                                                                     # distinct emotions of every reference as group masks
for k in keys:
    by = defaultdict(list); [by[V.sig_word(x)].append(x) for x in gt[k]]; s = sorted((x for x in by if x is not None), key=lambda t: tuple(tuple(sorted(v)) for v in t)); EMO.append(mk([by[x] for x in s]) if s else np.zeros((0, 5), dtype=np.int64))
W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(400)]).astype(float); rng = np.random.default_rng(7); out = dict(cell=CELL, n=n, emotions=float(np.mean([len(e) for e in EMO])), rows={})
def score(L):
    ok = (L > 0).astype(float); it = bc(YM & L).astype(float); D = W @ ok; P = np.stack([(W @ (a * ok)) / D for a in it / ny]); C = np.stack([(W @ (a * ok)) / D for a in it / np.maximum(bc(L), 1)]); return 100 * (2 * P * C / (P + C)).mean(2), float(bc(L).mean())
def peak(v):
    i = int(np.argmax(v)); x = np.log(GRID)
    if 0 < i < len(v) - 1: a, b, _ = np.polyfit(x[i - 1:i + 2], v[i - 1:i + 2], 2); return float(np.exp(-b / (2 * a)))
    return float(GRID[i])
ci = lambda v: [round(float(v[0]), 2), *[round(float(z), 2) for z in np.percentile(v[1:], [2.5, 97.5])]]
for k in (1, 2, 3, 4, 6, 0):
    S, g = 0, []; draws = 20 if k else 1
    for _ in range(draws):
        L = np.array([np.bitwise_or.reduce(e if not k or len(e) <= k else e[rng.permutation(len(e))[:k]], axis=0) if len(e) else np.zeros(5, dtype=np.int64) for e in EMO]); s, a = score(L); S = S + s / draws; g.append(a)
    out["rows"][str(k or "all")] = dict(groups=float(np.mean(g)), best=peak(S[:, 0]), at1=float(S[one, 0]), change={str(GRID[j]): ci(S[j] - S[one]) for j in (5, 9, 10, 12)})
json.dump(out, open(f"{OUT}/thin_{CELL.replace('/', '_')}.json", "w")); print("done", CELL)
