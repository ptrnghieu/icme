"""Checks of the fixed rate lambda = 1 (descriptive; 2026-12-23). Per cell and run: per-clip precision/recall of BALANCE on a grid of rates (saved to the scratchpad only) and a
label-free test of what the rate stands for: the same predictions scored against pseudo-references built from the sampled answers, namely one emotion of an answer, one answer,
and the union of m = 2, 3, 4 answers (20 random draws per clip). Prints aggregates only.
Usage: python -I v57_rate_checks.py SP SPEC.json CELL OUTDIR"""
import json, os, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, RUN = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; GRID = [0.25, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0]; bc = np.bitwise_count; KINDS = ["one emotion", "1 answer", "2 answers", "3 answers", "4 answers"]
keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); fast = Q.Fast(Q.ew, [gt[k] for k in keys]); rng = np.random.default_rng(11); pred = {l: [] for l in GRID}
num = np.zeros((len(KINDS), len(GRID), 2, 5)); den = np.zeros((len(KINDS), 5)); size = np.zeros((len(KINDS), 5))
for k in keys:
    S = Xs[k]; T = Q.table(S); M = []
    for l in GRID:
        y = Q.pick(T, T[3] + l * T[4]) if T else []; pred[l].append(y); M.append(np.bitwise_or.reduce(Q.masks_of(y), axis=0))
    M = np.array(M); nY = bc(M).astype(float); am = np.array([np.bitwise_or.reduce(Q.masks_of(s), axis=0) if s else np.zeros(5, int) for s in S])
    for q, kind in enumerate(KINDS):
        refs = []
        for _ in range(20):
            if q == 0: s = S[rng.integers(16)]; refs.append(np.array(Q.G.mask(s[rng.integers(len(s))])) if s else np.zeros(5, int))
            else: refs.append(np.bitwise_or.reduce(am[rng.choice(16, q, replace=False)], axis=0))
        L = np.array(refs, dtype=np.int64); nL = bc(L).astype(float); ok = nL > 0; inter = bc(M[:, None] & L[None]).astype(float)
        num[q, :, 0] += (inter / np.maximum(nY[:, None], 1) * ok).sum(1); num[q, :, 1] += (inter / np.maximum(nL, 1)[None] * ok).sum(1); den[q] += ok.sum(0); size[q] += nL.sum(0)
P, Rr, Mm = [], [], None
for l in GRID: a, b, Mm = fast.pr(pred[l]); P.append(a); Rr.append(b)
os.makedirs(OUT, exist_ok=True); np.savez_compressed(f"{OUT}/{CELL.replace('/', '_')}.npz", P=np.array(P, np.float32), R=np.array(Rr, np.float32), M=Mm.astype(np.float32), keys=np.array(keys), grid=np.array(GRID))
res = []
for q, kind in enumerate(KINDS):
    x = num[q] / den[q]; f = (2 * x[:, 0] * x[:, 1] / np.maximum(x[:, 0] + x[:, 1], 1e-12)).mean(1); res.append((kind, round(float((size[q] / (20 * len(keys))).mean()), 2), GRID[int(f.argmax())]))
ref = float(np.mean([[len(g) for g in fast.G[i]] for i in range(len(keys))])); e = [Q.Fast.f((p, r, Mm), np.ones(len(keys))) for p, r in zip(P, Rr)]
print(CELL, "| pseudo-reference: groups per wheel -> best rate:", "; ".join(f"{a} {b:.2f} -> {c}" for a, b, c in res), f"| human references {ref:.2f} -> {GRID[int(np.argmax(e))]}", flush=True)
