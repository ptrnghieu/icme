"""EW-F of BALANCE, CLIP-F and MBR on the clips kept when the most uncertain ones (vote entropy) are withheld, and precision and recall of BALANCE by entropy quintile. Aggregates only.
Usage: python -I v83_retained_clips.py SP SPEC.json CELL PREDS.pkl OUT.json"""
import json, pickle, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, PREDS, OUT = sys.argv[1:6]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, _ = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; bc = np.bitwise_count; keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys); pred = pickle.load(open(PREDS, "rb")); NM = ["BALANCE", "CLIP-F", "MBR"]
mk = lambda ys: np.array([list(Q.G.masks(y)) if y else [0] * 5 for y in ys], dtype=np.int64)
L = mk([gt[k] for k in keys]); Y = np.stack([mk(pred[m]) for m in NM]); H = np.array([float(np.mean(Q.ent5(Xs[k]))) if any(Xs[k]) else 9. for k in keys]); order = np.argsort(H, kind="stable"); ok = (L > 0).astype(float); it = bc(Y & L).astype(float); Pi = it / np.maximum(bc(Y), 1) * ok; Ri = it / np.maximum(bc(L), 1) * ok
def f(w):
    D = w @ ok; P = np.stack([(w @ a) / D for a in Pi]); C = np.stack([(w @ a) / D for a in Ri]); return 100 * (2 * P * C / (P + C)).mean(2), 100 * P[0].mean(1), 100 * C[0].mean(1)
W0 = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(1000)]).astype(float); ci = lambda v: [round(float(v[0]), 2), *[round(float(x), 2) for x in np.percentile(v[1:], [2.5, 97.5])]]; o = dict(cell=CELL, keep={}, quintile=[])
for c in (1., .8, .6, .5):
    m = np.zeros(n); m[order[:round(c * n)]] = 1; S, _, _ = f(W0 * m); o["keep"][str(c)] = dict(ewf={a: round(float(S[i, 0]), 1) for i, a in enumerate(NM)}, minus={a: ci(S[0] - S[i]) for i, a in enumerate(NM) if i})
for q in np.array_split(order, 5):
    m = np.zeros(n); m[q] = 1; S, P, C = f((W0 * m)[:1]); o["quintile"].append(dict(ewf=round(float(S[0, 0]), 1), precision=round(float(P[0]), 1), recall=round(float(C[0]), 1)))
json.dump(o, open(OUT, "w")); print(CELL, json.dumps(o["keep"])); print("  quintiles P", [x["precision"] for x in o["quintile"]], "R", [x["recall"] for x in o["quintile"]])
