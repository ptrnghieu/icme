"""Clip-F(beta) with beta selected on the evaluated benchmark, for the label-informed block of Table 1 (2026-12-23): EW-F and words for the beta grid of v47 in every run.
Usage: python -I v68_clipf_beta_runs.py "i,j,..." SPEC.json OUT_PREFIX"""
import json, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; IDS = [int(x) for x in sys.argv[1].split(",")]; SPEC, OUT = sys.argv[2:4]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from p16_density import Fast, construct_beta
BETAS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0]
V.init(SP)
for i in IDS:
    name, ds, lab, it = json.load(open(SPEC))[i]; keys, X, Xs, GT = B.load(ds, lab, it); F = Fast(V.EW_, GT); one = np.ones(len(keys)); r = {}
    for b in BETAS:
        Y = [construct_beta(Xs[k], [], V.EW_, F, b, n_cand=12, kmax=6) for k in keys]; r[str(b)] = [round(float(Fast.f(F.pr(Y), one)), 4), round(float(np.mean([len(y) for y in Y])), 4)]
    json.dump(dict(name=name, grid=r), open(f"{OUT}_{i}.json", "w")); m = max(r, key=lambda q: r[q][0]); print(name, "best beta", m, r[m], flush=True)
