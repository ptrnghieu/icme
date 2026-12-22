"""Optimality of BALANCE for the label-free objective J (EW-F with the expected precision and recall of the sampled answers); no reference
label is read (2026-12-22). Aggregate output only.
 J        mean over wheels of F(pbar_w, rbar_w), averages over evaluable clips in expectation (S_w = sum of the shares of non-empty answers).
 bound_am AM-HM upper bound on J over all joint choices of candidate sets: (1/5) sum_w (1/S_w) sum_i (p_iw + r_iw) / 2, maximized clip by clip.
 cert     sum of the per-wheel gaps (pbar - rbar)^2 / (2 (pbar + rbar)) / 5, averages over n (Proposition 2; wheels weighted by S_w / n).
 dual     tighter upper bound: min over t of (1/n) sum_i max_Y sum_w 2 [t_w^2 p + (1 - t_w)^2 r] (n / S_w) / 5, evaluated along the iteration.
 best     best J reached by the iteration lambda_w <- (pbar_w / rbar_w)^2 started at BALANCE (Proposition 1).
Usage: python -I v50_optimality.py SP SPEC.json OUT.json CELL [CELL ...]    (CELL = 7B/OV-MERD+/seed1 ...)"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, OUT, *CELLS = sys.argv[1:]
R = {r[0]: r for r in json.load(open(SPEC))}; res = {}
sys.argv = ["v49", SP, SPEC, "", "", "7B", "OV-MERD+"]
import v49_checklist_balance as Q  # noqa: E402
F = lambda x, y: np.where(x + y > 0, 2 * x * y / np.maximum(x + y, 1e-12), 0.0)  # noqa: E731
for c in CELLS:
    Q.DS = c.split("/")[1]; keys, Gr, Xs, _ = Q.load(R[c][2], R[c][3]); T = []
    for k in keys:
        S = Xs[k]; w = Q.dedupe(Q.ranked(S)[:12])
        if not w:
            continue
        idx = Q.subsets(len(w), 6); um = np.bitwise_or.reduce(Q.masks_of(w)[idx], axis=1); p, r = Q.pr(um, S); m = np.array([[x > 0 for x in Q.G.masks(s)] for s in S]).mean(0); T.append((p, r, m))
    n = len(keys); S_w = sum(t[2] for t in T)

    def run(a, b):  # per-clip maximizer of sum_w (a_w p + b_w r) / S_w: averages and value of the linear objective
        x, y, v = np.zeros(5), np.zeros(5), 0.0
        for p, r, _ in T:
            z = (p * (a / S_w) + r * (b / S_w)).sum(1); i = int(np.flatnonzero(z >= z.max() - 1e-12)[0]); x += p[i]; y += r[i]; v += z[i]
        return x / S_w, y / S_w, v / 5

    def bal():
        x, y = np.zeros(5), np.zeros(5)
        for p, r, _ in T:
            z = (p + r).sum(1); i = int(np.flatnonzero(z >= z.max() - 1e-9)[0]); x += p[i]; y += r[i]
        return x / S_w, y / S_w
    h = np.full(5, 0.5); x, y = bal(); J = float(F(x, y).mean()); am = run(h, h)[2]; xn, yn = x * S_w / n, y * S_w / n
    cert = float(((xn - yn) ** 2 / (2 * (xn + yn))).mean()); best, dual, X, Y = J, am, x, y
    for _ in range(25):
        a, b = 2 * Y ** 2 / (X + Y) ** 2, 2 * X ** 2 / (X + Y) ** 2; X, Y, v = run(a, b); best = max(best, float(F(X, Y).mean())); dual = min(dual, v)
        if dual - best < 1e-7:
            break
    res[c] = dict(n=n, S=(S_w / n).tolist(), p=x.tolist(), r=y.tolist(), J=100 * J, bound_am=100 * am, cert=100 * cert, best=100 * best, dual=100 * dual, lam_fix=((X / Y) ** 2).tolist())
    print(c, "S/n %.3f-%.3f" % ((S_w / n).min(), (S_w / n).max()), "p", np.round(x, 3), "r", np.round(y, 3), "J %.2f | AM bound %.2f (gap %.2f) | cert %.2f | best %.2f dual %.2f (gap of BALANCE %.2f)" % (100 * J, 100 * am, 100 * (am - J), 100 * cert, 100 * best, 100 * dual, 100 * (dual - J)), flush=True)
json.dump(res, open(OUT, "w"), indent=1)
