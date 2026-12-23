"""Mean per-clip F-score next to EW-F for the label-free decoders (2026-12-23; question of a simulated reviewer). Aggregate output only.
per-clip F of a clip = mean over the wheels on which its reference covers a group of 2PR/(P+R); clips without any such wheel are skipped.
Paired bootstrap over clips, 2,000 resamples, seed 7. Predictions are cached in the scratchpad (MER-derived, never committed).
Usage: python -I v61_per_clip.py CELL_INDEX SPEC.json OUT.json"""
import json, os, pickle, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC, OUT = sys.argv[2:4]; tag = os.path.basename(SPEC)[:-5]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS

V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys)
pred = pickle.load(open(f"{SP}/claims/preds_{idx}_{tag}.pkl", "rb")); memo = {}
def g(ys, w):
    out = set()
    for x in ys:
        if (x, w) not in memo: memo[x, w] = frozenset(ew.groups([x], w, "level1"))
        out |= memo[x, w]
    return out
R = [[g(y, w) for w in WHEELS] for y in GT]; ok = np.array([[bool(r) for r in x] for x in R]); has = ok.any(1); P_, R_, F_ = {}, {}, {}
for m, Y in pred.items():
    Q = [[g(y or [], w) for w in WHEELS] for y in Y]; p = np.array([[len(q & r) / len(q) if q else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)]); r = np.array([[len(q & r) / len(r) if r else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)])
    P_[m], R_[m] = p, r; f = np.where(p + r > 0, 2 * p * r / np.maximum(p + r, 1e-12), 0.); F_[m] = np.where(has, (f * ok).sum(1) / np.maximum(ok.sum(1), 1), np.nan)
rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)] + [np.ones(n)]).astype(float)
def ewf(m):
    d = W @ ok; a, b = (W @ (P_[m] * ok)) / d, (W @ (R_[m] * ok)) / d; return 100 * (2 * a * b / (a + b)).mean(1)
clip = {m: 100 * (W[:, has] @ F_[m][has]) / W[:, has].sum(1) for m in pred}; E = {m: ewf(m) for m in pred}
q = lambda v: [round(float(v[-1]), 2), *[round(float(x), 2) for x in np.percentile(v[:-1], [2.5, 97.5])]]
o = dict(name=name, n=n, ewf={m: round(float(E[m][-1]), 2) for m in pred}, per_clip={m: round(float(clip[m][-1]), 2) for m in pred}, diff={b: dict(ewf=q(E["BALANCE"] - E[b]), per_clip=q(clip["BALANCE"] - clip[b])) for b in ("GREEDY", "MBR", "CLIP-F")})
json.dump(o, open(OUT, "w")); print(name, "| EW-F", o["ewf"], "| per clip", o["per_clip"], "\n    ", {b: (v["ewf"][0], v["per_clip"]) for b, v in o["diff"].items()}, flush=True)
