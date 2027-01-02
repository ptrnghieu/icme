"""Ratio of average precision to average recall of BALANCE against the sampled answers, per wheel (no labels); first run of each model. Usage: python -I v102_kappa_per_wheel.py SP GEMMA_SPEC.json MAIN_SPEC.json OUT.json"""
import json, sys
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, "/home/user/icme/explore/ovmer"); SP, GS, MS, OUT = sys.argv[1:5]; sys.argv = ["v49", SP, "", "", "", "G4", "MER2025-FG"]; import v49_checklist_balance as Q
bc = np.bitwise_count
def one(a):
    c, lab, it = a; Q.DS = c.split("/")[1]; keys, _, Xs, gt = Q.load(lab, it); P = np.zeros(5); R = np.zeros(5)
    for k in keys:
        S = [s for s in Xs[k] if s]
        if not S: continue
        Y = np.bitwise_or.reduce(Q.masks_of(Q.balance(Xs[k])), axis=0); L = np.array([np.bitwise_or.reduce(Q.masks_of(s), axis=0) for s in S]); i = bc(L & Y[None]).astype(float); ok = L > 0
        P += (i / np.maximum(bc(Y), 1) * ok).sum(0) / len(S); R += (i / np.maximum(bc(L), 1) * ok).sum(0) / len(S)
    return c, np.round(P / R, 3).tolist(), round(float(P.sum() / R.sum()), 3)
if __name__ == "__main__":
    J = [(r[0], r[2], r[3]) for r in json.load(open(GS)) if r[0].startswith("G4/") and r[0].endswith("seed1")] + [(r[0], r[2], r[3]) for r in json.load(open(MS)) if r[0].startswith(("7B/", "MC/")) and r[0].endswith("seed1")]
    with Pool(4) as p: o = {c: dict(wheels=w, all=a) for c, w, a in p.imap(one, J, chunksize=1)}
    json.dump(o, open(OUT, "w")); print(o)
