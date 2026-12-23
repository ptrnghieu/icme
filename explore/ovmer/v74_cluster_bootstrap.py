"""Paired bootstrap that resamples whole dialogues instead of clips on EmoS-MELD (2026-12-23, question of a simulated reviewer): clips of one dialogue share speakers and scenes.
Usage: python -I v74_cluster_bootstrap.py CELL_INDEX SPEC.json OUT.json   (aggregates only; predictions come from the scratchpad cache)"""
import json, os, pickle, re, sys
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
R = [[g(y, w) for w in WHEELS] for y in GT]; ok = np.array([[bool(r) for r in x] for x in R]).astype(float); PR = {}
for m, Y in pred.items():
    Q = [[g(y or [], w) for w in WHEELS] for y in Y]; PR[m] = np.array([[(len(q & r) / len(q) if q else 0., len(q & r) / len(r) if r else 0.) for q, r in zip(a, b)] for a, b in zip(Q, R)])
dia = np.array([re.match(r"meld:(\d+)_", k).group(1) for k in keys]); u, inv = np.unique(dia, return_inverse=True); G = len(u); rng = np.random.default_rng(7)
def ewf(m, W):
    d = W @ ok; a, b = (W @ (PR[m][..., 0] * ok)) / d, (W @ (PR[m][..., 1] * ok)) / d; return 100 * (2 * a * b / (a + b)).mean(1)
clipW = np.stack([np.ones(n)] + [np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)]).astype(float)
diaW = np.stack([np.ones(n)] + [np.bincount(rng.integers(0, G, G), minlength=G)[inv] for _ in range(2000)]).astype(float)
c = lambda v: [round(float(v[0]), 2), *[round(float(x), 2) for x in np.percentile(v[1:], [2.5, 97.5])]]; o = dict(name=name, clips=n, dialogues=int(G), max_clips=int(np.bincount(inv).max()))
for b in pred:
    if b != "BALANCE": o[b] = dict(by_clip=c(ewf("BALANCE", clipW) - ewf(b, clipW)), by_dialogue=c(ewf("BALANCE", diaW) - ewf(b, diaW)))
json.dump(o, open(OUT, "w")); print(json.dumps(o))
