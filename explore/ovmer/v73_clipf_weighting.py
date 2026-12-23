"""Clip-F with the answer weights of BALANCE (2026-12-23, question of a simulated reviewer). The paper's Clip-F averages the F-score over the wheels of an answer and then over answers; BALANCE
averages over the answers that cover a wheel and then over wheels. Here both objectives use the second order, both are maximized exhaustively over the same sets, so only the objective differs.
Usage: python -I v73_clipf_weighting.py SP SPEC.json CELL OUT.json   (aggregates only)"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, RUN = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; bc = np.bitwise_count
keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); fast = Q.Fast(Q.ew, [gt[k] for k in keys]); Y = {m: [] for m in ("bal", "clip_paper", "clip_eq4")}
for k in keys:
    S = Xs[k]; T = Q.table(S)
    if not T: [Y[m].append([]) for m in Y]; continue
    am = np.array([np.bitwise_or.reduce(Q.masks_of(s), axis=0) if s else np.zeros(5, int) for s in S], dtype=np.int64); nL = bc(am).astype(float); ok = nL > 0
    um = np.asarray(T[2], dtype=np.int64); nY = bc(um).astype(float); f = 2. * bc(um[:, None] & am[None]) / np.maximum(nY[:, None] + nL[None], 1)      # subset x answer x wheel
    j = ok.any(1); w1 = (f * ok / np.maximum(ok.sum(1), 1)[None, :, None]).sum(2)[:, j].mean(1); w2 = ((f * ok).sum(1) / np.maximum(ok.sum(0), 1)).sum(1)
    Y["bal"].append(Q.pick(T, T[3] + T[4])); Y["clip_paper"].append(Q.pick(T, w1)); Y["clip_eq4"].append(Q.pick(T, w2))
n = len(keys); rng = np.random.default_rng(7); W = np.stack([np.ones(n)] + [np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)]).astype(float); P = {m: fast.pr(y) for m, y in Y.items()}
E = {m: np.array([Q.Fast.f(P[m], w) for w in W]) for m in Y}; c = lambda v: [round(float(v[0]), 2), *[round(float(x), 2) for x in np.percentile(v[1:], [2.5, 97.5])]]
res = dict(cell=CELL, n=n, ewf={m: round(float(v[0]), 2) for m, v in E.items()}, words={m: round(float(np.mean([len(y) for y in v])), 2) for m, v in Y.items()}, bal_minus_paper=c(E["bal"] - E["clip_paper"]), bal_minus_eq4=c(E["bal"] - E["clip_eq4"]), same_set=round(100 * float(np.mean([a == b for a, b in zip(Y["clip_paper"], Y["clip_eq4"])])), 1))
json.dump(res, open(OUT, "w")); print(json.dumps(res))
