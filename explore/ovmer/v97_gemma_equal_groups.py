"""Gemma 4 E4B, first run: BALANCE minus Clip-F(beta) at an equal average number of groups per wheel (as v67, part a: linear interpolation along the beta
curve inside every clip resample). Aggregate output only. Usage: python -I v97_gemma_equal_groups.py INDEX SPEC.json OUT.json"""
import json, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer"); SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx, SPEC, OUT = int(sys.argv[1]), sys.argv[2], sys.argv[3]; sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS
from p16_density import Fast, construct_beta
V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys); F = Fast(ew, GT); B.init()
size = lambda Y: np.array([np.mean([len(ew.groups(y, w, "level1")) for w in WHEELS]) for y in Y])  # noqa: E731
bal = [B.enum(Xs[k])[1][1.0] for k in keys]; betas = [0.8, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0]; cur = [[construct_beta(Xs[k], [], ew, F, b, n_cand=12, kmax=6) for k in keys] for b in betas]
pb, sb, pc, sc = F.pr(bal), size(bal), [F.pr(c) for c in cur], [size(c) for c in cur]


def diff(w):
    x = np.array([np.average(s, weights=w) for s in sc]); y = np.array([Fast.f(p, w) for p in pc]); t = np.average(sb, weights=w); o = np.argsort(x); return Fast.f(pb, w) - np.interp(t, x[o], y[o]), not x.min() <= t <= x.max()


one = np.ones(n); rng = np.random.default_rng(7); D = [diff(np.bincount(rng.integers(0, n, n), minlength=n).astype(float)) for _ in range(1000)]; d = [x[0] for x in D]
r = dict(name=name, n=n, balance=float(Fast.f(pb, one)), groups=float(sb.mean()), clipf_groups=float(sc[1].mean()), clipf=float(Fast.f(pc[1], one)), equal_groups=[float(diff(one)[0]), *map(float, np.percentile(d, [2.5, 97.5]))], outside=float(np.mean([x[1] for x in D])))
json.dump(r, open(OUT, "w")); print(r)
