"""Check of the paper's claims (aggregate only; 2026-12-23). OV-MERD+: Omni-7B + BALANCE / MBR / greedy (three runs) against 16 single answers of the reproduced AffectGPT-RL: level 1, level 2, mean, chance-corrected."""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, AG = sys.argv[1:4]
sys.argv = [sys.argv[0], SP, SPEC, "-", "/dev/null", "7B", "OV-MERD+"]
import v49_checklist_balance as Q
from ew_metric import WHEELS
from p13_mbr import decode as dec
runs = [r for r in json.load(open(SPEC)) if r[0].startswith("7B/OV-MERD+/")]; L = [Q.load(r[2], r[3]) for r in runs]; ka, _, xa, gt = Q.load(AG, runs[0][3])
keys = sorted(set(ka).intersection(*[set(l[0]) for l in L])); n = len(keys); ew = Q.ew; GT = [gt[k] for k in keys]
rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(1000)] + [np.ones(n)]).astype(float); memo = {}
def G(x, w, lv):
    if (x, w, lv) not in memo: memo[x, w, lv] = frozenset(ew.groups([x], w, lv))
    return memo[x, w, lv]
f = lambda x, y: 2 * x * y / np.maximum(x + y, 1e-12)
def score(Y, lv):
    s = np.zeros(1001); c = np.zeros(1001)
    for w in WHEELS:
        A = [set().union(*[G(x, w, lv) for x in y]) if y else set() for y in Y]; R = [set().union(*[G(x, w, lv) for x in g]) if g else set() for g in GT]
        ix = {a: b for b, a in enumerate(sorted(set().union(*A, *R)))}; q = np.zeros((n, len(ix))); r = np.zeros((n, len(ix)))
        for i in range(n):
            for a in A[i]: q[i, ix[a]] = 1
            for a in R[i]: r[i, ix[a]] = 1
        qp = q / np.maximum(q.sum(1), 1)[:, None]; rr = r / np.maximum(r.sum(1), 1)[:, None]; wr = W * (r.sum(1) > 0); d = wr.sum(1)
        s += 20 * f(((qp * r).sum(1) * wr).sum(1) / d, ((q * rr).sum(1) * wr).sum(1) / d)
        c += 20 * f(((W @ qp / W.sum(1)[:, None]) * (wr @ r / d[:, None])).sum(1), ((W @ q / W.sum(1)[:, None]) * (wr @ rr / d[:, None])).sum(1))
    return s, c
sysm = {"BALANCE": [[Q.balance(l[2][k]) for k in keys] for l in L], "MBR": [[dec({"greedy": ", ".join(l[1][k]), "samples": [", ".join(s) for s in l[2][k][:16]]}, ew)["MBR"] for k in keys] for l in L],
        "GREEDY": [[l[1][k] for k in keys] for l in L], "AGRL-single": [[xa[k][j] for k in keys] for j in range(16)], "AGRL-BALANCE": [[Q.balance(xa[k]) for k in keys]]}
T = {}
for m, ys in sysm.items():
    a = [score(y, "level1") for y in ys]; b = [score(y, "level2") for y in ys]
    T[m] = dict(S1=np.mean([x[0] for x in a], 0), S2=np.mean([x[0] for x in b], 0), chance=np.mean([x[1] for x in a], 0), kappa=np.mean([100 * (x[0] - x[1]) / (100 - x[1]) for x in a], 0), words=np.full(1001, np.mean([len(y) for ys_ in ys for y in ys_])))
    T[m]["Avg"] = (T[m]["S1"] + T[m]["S2"]) / 2; T[m]["minus_chance"] = T[m]["S1"] - T[m]["chance"]
    print(m, {k: round(float(v[-1]), 2) for k, v in T[m].items()}, flush=True)
for a, b in (("BALANCE", "AGRL-single"), ("MBR", "AGRL-single"), ("BALANCE", "AGRL-BALANCE"), ("GREEDY", "AGRL-single")):
    print(a, "-", b, {k: [round(float((T[a][k] - T[b][k])[-1]), 2), *[round(float(x), 2) for x in np.percentile((T[a][k] - T[b][k])[:-1], [2.5, 97.5])]] for k in ("S1", "S2", "Avg", "minus_chance", "kappa")}, flush=True)
