"""Why a fixed rate of one (descriptive, aggregate only; 2026-12-23). BALANCE with rate lambda on a grid, per clip argmax of sum_w (p_iw + lambda r_iw):
 J(lambda) and the averages pbar, rbar against the sampled answers; EW-F(lambda) and the averages Pbar, Rbar against the references; words per clip.
 bound(lambda): upper bound on J* from the tangent plane at pbar/rbar = sqrt(lambda), (1/5) sum_i max_Y sum_w (a p + b r) / S_w, a = 2/(1+t)^2, b = 2 t^2/(1+t)^2.
Usage: python -I v56_rate.py SP SPEC.json CELL OUT.json    (CELL = 7B/OV-MERD+/seed1 ...)"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; sys.argv = ["v49", SP, SPEC, "", "", CELL.split("/")[0], CELL.split("/")[1]]
import v49_checklist_balance as Q
Q.DS = CELL.split("/")[1]; F = lambda x, y: np.where(x + y > 0, 2 * x * y / np.maximum(x + y, 1e-12), 0.0)
GRID = [0.25, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0]
keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); T, W = [], []
for k in keys:
    S = Xs[k]; w = Q.dedupe(Q.ranked(S)[:12]); W.append(w)
    if not w: T.append(None); continue
    idx = Q.subsets(len(w), 6); um = np.bitwise_or.reduce(Q.masks_of(w)[idx], axis=1); p, r = Q.pr(um, S); T.append((p, r, np.array([[x > 0 for x in Q.G.masks(s)] for s in S]).mean(0), idx))
S_w = sum(t[2] for t in T if t); fast = Q.Fast(Q.ew, [gt[k] for k in keys]); one = np.ones(len(keys)); out = dict(cell=CELL, n=len(keys), rows=[])
for lam in GRID:
    t = lam ** .5; a, b = 2 / (1 + t) ** 2, 2 * lam / (1 + t) ** 2; x, y, pred, ub = np.zeros(5), np.zeros(5), [], 0.0
    for tt, w in zip(T, W):
        if tt is None: pred.append([]); continue
        z = (tt[0] + lam * tt[1]).sum(1); i = int(np.flatnonzero(z >= z.max() - 1e-9)[0]); x += tt[0][i]; y += tt[1][i]; ub += float(((a * tt[0] + b * tt[1]) / S_w).sum(1).max()); pred.append([w[j] for j in tt[3][i] if j < len(w)])
    x, y = x / S_w, y / S_w; PR = fast.pr(pred); av = [100 * float(np.mean((q * PR[2]).sum(0) / PR[2].sum(0))) for q in PR[:2]]
    out["rows"].append(dict(lam=lam, J=100 * float(F(x, y).mean()), p=100 * float(x.mean()), r=100 * float(y.mean()), ub=100 * ub / 5, ewf=Q.Fast.f(PR, one), P=av[0], R=av[1], words=float(np.mean([len(set(q)) for q in pred])), lam_ans=float(((x / y) ** 2).mean()),
                            lam_ref=float((((PR[0] * PR[2]).sum(0) / PR[2].sum(0) / ((PR[1] * PR[2]).sum(0) / PR[2].sum(0))) ** 2).mean())))
json.dump(out, open(OUT, "w"), indent=1); print(CELL, "done", flush=True)
