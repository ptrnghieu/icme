"""Does each objective win on its own measure? BALANCE (p + r) against Clip-F (expected per-clip F), scored by EW-F and by the mean per-clip F-score, with the support as sampled and with calibrated support.
Same decisions and resamples as v79b_support_sensitivity.py (output of v77_calibrated_rate.py; diagnostic that uses reference labels; aggregates only). Usage: python -I v80_own_measure.py CAL_DIR OUT.json"""
import json, sys
import numpy as np
SP, OUT = sys.argv[1:3]; D = ("MER2025-FG", "MER2026-FG", "OV-MERD+")
def ewf(P, R, M, W): d = W @ M; a, b = (W @ (P * M)) / d, (W @ (R * M)) / d; return 100 * (2 * a * b / (a + b)).mean(1)
def clip(P, R, M, W): f = np.where(P + R > 0, 2 * P * R / np.maximum(P + R, 1e-12), 0); return 100 * ((W @ (f * M)) / (W @ M)).mean(1)
ci = lambda v: [round(float(v[0]), 2), *[round(float(x), 2) for x in np.percentile(v[1:], [2.5, 97.5])]]
out = {}
for bb, runs in (("7B", (1, 2, 3)), ("MC", (1, 2, 3)), ("3B", (1,))):
    A = {}
    for d in D:
        n = len(np.load(f"{SP}/{bb}_{d}_seed1.npz")["rok"]); W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(500 + i).integers(0, n, n), minlength=n) for i in range(1500)]).astype(float)
        for r in runs:
            z = np.load(f"{SP}/{bb}_{d}_seed{r}.npz"); ok = z["rok"].astype(float)
            for s in ("raw", "cal", "cal2", "logi"):
                for m, f in (("ewf", ewf), ("clip", clip)): A.setdefault((s, m), {}).setdefault(d, []).append(f(*z[f"{s}_bal"], ok, W) - f(*z[f"{s}_clipf"], ok, W))
    M = {k: {d: np.mean(v[d], 0) for d in D} for k, v in A.items()}; avg = lambda k: np.mean([M[k][d] for d in D], 0)
    out[bb] = {f"{s}/{m}": dict(mean=ci(avg((s, m))), **{d: ci(M[(s, m)][d]) for d in D}) for s, m in M}
    out[bb]["cal/ewf-clip"] = dict(mean=ci(avg(("cal", "ewf")) - avg(("cal", "clip"))))
    for k in ("raw/ewf", "raw/clip", "cal/ewf", "cal/clip", "cal/ewf-clip"): print(bb, k, out[bb][k])
json.dump(out, open(OUT, "w"), indent=0)
