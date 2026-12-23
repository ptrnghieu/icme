"""First sampling run, one cell, aggregate output only (2026-12-23): (a) EW-F of the label-free decoders at level 2 of the wheels, with paired 95% intervals (2,000 resamples) for
BALANCE minus MBR and minus Clip-F; (b) mean per-clip F-score at level 1, clips excluded on all wheels count as zero as in section 5.1; (c) the quantities of Proposition 2:
density ratio s (groups per wheel in a reference over groups per wheel in an answer), ratio kappa_w = p/r against the answers for BALANCE on every wheel, guaranteed share.
Usage: python -I v71_level2_guarantee.py CELL_INDEX SPEC.json OUT.json"""
import json, os, pickle, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC, OUT = sys.argv[2:4]; tag = os.path.basename(SPEC)[:-5]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS
V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys); pred = pickle.load(open(f"{SP}/claims/preds_{idx}_{tag}.pkl", "rb")); rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)] + [np.ones(n)]).astype(float); out = dict(name=name)
c3 = lambda v: [round(float(v[-1]), 2), *[round(float(x), 2) for x in np.percentile(v[:-1], [2.5, 97.5])]]
for lev in ("level2", "level1"):
    memo = {}
    def g(ys, w):
        o = set()
        for x in ys:
            if (x, w) not in memo: memo[x, w] = frozenset(ew.groups([x], w, lev))
            o |= memo[x, w]
        return o
    R = [[g(y, w) for w in WHEELS] for y in GT]; ok = np.array([[bool(r) for r in x] for x in R]); D = W @ ok; E, C = {}, {}
    for m, Y in pred.items():
        Q = [[g(y or [], w) for w in WHEELS] for y in Y]; p = np.array([[len(q & r) / len(q) if q else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)]); r_ = np.array([[len(q & r) / len(r) if r else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)])
        a, b = (W @ (p * ok)) / D, (W @ (r_ * ok)) / D; E[m] = 100 * (2 * a * b / np.maximum(a + b, 1e-12)).mean(1); f = np.where(p + r_ > 0, 2 * p * r_ / np.maximum(p + r_, 1e-12), 0.); C[m] = 100 * (W @ ((f * ok).sum(1) / np.maximum(ok.sum(1), 1))) / n
    out[lev] = dict(ewf={m: round(float(v[-1]), 2) for m, v in E.items()}, diff={m: c3(E["BALANCE"] - E[m]) for m in ("MBR", "CLIP-F", "GREEDY")})
    if lev == "level1":
        out["check_official"] = round(float(ew.corpus(GT, pred["BALANCE"])[0]), 2); out["per_clip"] = dict(f={m: round(float(v[-1]), 2) for m, v in C.items()}, diff={m: c3(C["BALANCE"] - C[m]) for m in ("GREEDY", "MBR", "CLIP-F")})
    else: out["check_official2"] = round(float(ew.corpus(GT, pred["BALANCE"], "level2")[0]), 2)
P = np.zeros(5); Rr = np.zeros(5); M = np.zeros(5); ga = []
for k, y in zip(keys, pred["BALANCE"]):
    refs = [V.G_.masks(s) for s in Xs[k]]; a, b, m = B.CCm.stats(refs, V.G_.masks(y or [])); P += a; Rr += b; M += m; ga += [V.ng5(s) for s in Xs[k] if s]
kap = P / Rr; rg = float(np.mean([V.ng5(x) for x in GT])); s = rg / float(np.mean(ga)); G = lambda s, k: k * (1 + s ** .5) ** 2 / ((1 + k) * (1 + s * k)); sw = [float(np.mean([len(ew.groups(x, w)) for x in GT]) / np.mean([len(ew.groups(y, w)) for kk in keys for y in Xs[kk] if y])) for w in WHEELS]
out["guarantee"] = dict(s=round(s, 3), s_wheels=[round(x, 3) for x in sw], kappa_wheels=[round(float(x), 3) for x in kap], kappa=round(float((P / M).mean() / (Rr / M).mean()), 3), share_min=round(100 * float(min(G(s, k) for k in kap)), 2), share_mean=round(100 * G(s, float((P / M).mean() / (Rr / M).mean())), 2), share_J=round(100 * float(min(G(1., k) for k in kap)), 2), share_worst=round(100 * float(min(G(a, k) for a, k in zip(sw, kap))), 2))
json.dump(out, open(OUT, "w"), indent=0); print(name, json.dumps(out["level2"]), "\n   per clip", json.dumps(out["per_clip"]), "\n   ", json.dumps(out["guarantee"]), out["check_official"], out["check_official2"], flush=True)
