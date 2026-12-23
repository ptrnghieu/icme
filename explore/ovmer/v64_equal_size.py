"""BALANCE (rate 1) against the per-clip objective at equal prediction size, with paired intervals (2026-12-23; request of the simulated reviewers). First sampling run.
Clip-F(beta) = expected per-clip F_beta construction (p16_density.construct_beta, top 12, at most 6 words). In every bootstrap resample of the clips, the EW-F of
Clip-F(beta) is interpolated linearly in beta at the size of BALANCE; size = average words, or average groups per wheel. Aggregate output only.
Usage: python -I v64_equal_size.py CELL_INDEX SPEC.json OUT.json"""
import json, os, pickle, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC, OUT = sys.argv[2:4]; tag = os.path.basename(SPEC)[:-5]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS
from p16_density import Fast, construct_beta

BETAS = [0.8, 1.0, 1.25, 1.5, 1.75, 2.0]
V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); F = Fast(ew, GT); n = len(keys); pred = pickle.load(open(f"{SP}/claims/preds_{idx}_{tag}.pkl", "rb")); memo = {}
Y = {b: [construct_beta(Xs[k], [], ew, F, b, n_cand=12, kmax=6) for k in keys] for b in BETAS}; Y["BAL"] = pred["BALANCE"]
def g(ys, w):
    o = set()
    for x in ys:
        if (x, w) not in memo: memo[x, w] = frozenset(ew.groups([x], w, "level1"))
        o |= memo[x, w]
    return o
R = [[g(y, w) for w in WHEELS] for y in GT]; ok = np.array([[bool(r) for r in x] for x in R]); rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)] + [np.ones(n)]).astype(float); D = W @ ok; E, S1, S2 = {}, {}, {}
for m, P in Y.items():
    Q = [[g(y or [], w) for w in WHEELS] for y in P]; p = np.array([[len(q & r) / len(q) if q else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)]); r_ = np.array([[len(q & r) / len(r) if r else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)])
    a, b = (W @ (p * ok)) / D, (W @ (r_ * ok)) / D; E[m] = 100 * (2 * a * b / (a + b)).mean(1); S1[m] = W @ np.array([len(y or []) for y in P]) / W.sum(1); S2[m] = W @ np.array([np.mean([len(q) for q in z]) for z in Q]) / W.sum(1)
out = dict(name=name)
for nm, S in (("words", S1), ("groups", S2)):
    d = np.array([E["BAL"][i] - np.interp(S["BAL"][i], [S[b][i] for b in BETAS], [E[b][i] for b in BETAS]) for i in range(len(W))]); out[nm] = [round(float(d[-1]), 2), *[round(float(x), 2) for x in np.percentile(d[:-1], [2.5, 97.5])]]
out["clipf_beta"] = {str(b): round(float(E[b][-1]), 2) for b in BETAS}; out["tuned_gap_beta"] = round(float(max(E[b][-1] for b in BETAS)), 2); json.dump(out, open(OUT, "w")); print(name, out["words"], out["groups"], out["clipf_beta"], flush=True)
