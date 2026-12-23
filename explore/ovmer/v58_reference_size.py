"""What the rate stands for, tested without labels (descriptive; 2026-12-23; aggregates only). BALANCE with rate lambda is scored against references built from sampled answers:
one emotion of an answer, one answer, and the union of m = 2, 3, 4 answers (20 random draws per clip). Two variants: "all" decodes with 16 answers and draws references from the
same 16; "split" decodes with 8 answers and draws references from the other 8. Best rates are interpolated (parabola in log lambda through the best grid point and its neighbors).
Usage: python -I v58_reference_size.py SP SPEC.json CELL OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, RUN = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; GRID = np.array([0.25, 0.35, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 5.0]); bc = np.bitwise_count; KINDS = ["one emotion", "1", "2", "3", "4"]
def best(v):
    i = int(np.argmax(v)); x = np.log(GRID)
    if 0 < i < len(v) - 1: a, b, _ = np.polyfit(x[i - 1:i + 2], v[i - 1:i + 2], 2); return float(np.exp(-b / (2 * a))) if a < 0 else float(GRID[i])
    return float(GRID[i])
keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); fast = Q.Fast(Q.ew, [gt[k] for k in keys]); res = dict(cell=CELL, n=len(keys), grid=GRID.tolist())
for name, dec, pool in (("all", slice(0, 16), range(16)), ("split", slice(0, 8), range(8, 16))):
    rng = np.random.default_rng(11); num = np.zeros((5, len(GRID), 2, 5)); den = np.zeros((5, 5)); size = np.zeros(5); psize = np.zeros(len(GRID)); pred = [[] for _ in GRID]; pool = list(pool)
    for k in keys:
        S = Xs[k]; T = Q.table(S[dec]); Y = [Q.pick(T, T[3] + l * T[4]) if T else [] for l in GRID]; [p.append(y) for p, y in zip(pred, Y)]
        M = np.array([np.bitwise_or.reduce(Q.masks_of(y), axis=0) for y in Y]); nY = bc(M).astype(float); psize += nY.mean(1); am = np.array([np.bitwise_or.reduce(Q.masks_of(s), axis=0) if s else np.zeros(5, int) for s in S])
        D = np.array([rng.permutation(pool)[:4] for _ in range(20)])
        for q in range(5):
            L = np.array([Q.G.mask(S[d[0]][rng.integers(len(S[d[0]]))]) if S[d[0]] else [0] * 5 for d in D], dtype=np.int64) if q == 0 else np.bitwise_or.reduce(am[D[:, :q]], axis=1)
            nL = bc(L).astype(float); ok = nL > 0; it = bc(M[:, None] & L[None]).astype(float); num[q, :, 0] += (it / np.maximum(nY[:, None], 1) * ok).sum(1); num[q, :, 1] += (it / np.maximum(nL, 1)[None] * ok).sum(1); den[q] += ok.sum(0); size[q] += nL.mean()
    x = num / den[:, None, None, :]; f = 100 * (2 * x[:, :, 0] * x[:, :, 1] / np.maximum(x[:, :, 0] + x[:, :, 1], 1e-12)).mean(2); e = np.array([Q.Fast.f(fast.pr(p), np.ones(len(keys))) for p in pred])
    res[name] = dict(kinds=KINDS, size=(size / len(keys)).tolist(), curve=f.round(4).tolist(), best=[best(v) for v in f], pred_size=(psize / len(keys)).tolist(), ewf=e.round(4).tolist(), human_best=best(e))
res["human_size"] = float(np.mean([[len(g) for g in fast.G[i]] for i in range(len(keys))])); json.dump(res, open(OUT, "w")); r = lambda v: [round(a, 2) for a in v]
print(CELL, "| all:", r(res["all"]["size"]), "->", r(res["all"]["best"]), "| split:", r(res["split"]["size"]), "->", r(res["split"]["best"]), "| human %.2f -> %.2f (8 answers: %.2f)" % (res["human_size"], res["all"]["human_best"], res["split"]["human_best"]), flush=True)
