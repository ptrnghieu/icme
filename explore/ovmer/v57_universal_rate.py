"""Is there a better universal rate than one? (descriptive; 2026-12-23; aggregates only). Input: per-clip precision and recall for a grid of rates (v57_rate_checks.py).
 hindsight : best single rate for the mean EW-F of the four benchmarks, chosen on all references; its gain over lambda = 1.
 split-half: the same choice made on one half of the clips of every benchmark and scored on the other half (100 random splits).
 transfer  : rate chosen on the references of three benchmarks (mean EW-F), applied to the fourth; gain over lambda = 1 per benchmark and on average.
CIs: 1,000 bootstrap resamples of the clips within each benchmark, the choice of the rate repeated in every resample. Usage: python -I v57_universal_rate.py DIR [BACKBONE [OUTDIR]]"""
import json, sys
import numpy as np
D = sys.argv[1]; DS = ["MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"]
def ewf(z, w):  # z: P, R, M arrays [rate, clip, wheel]; w: clip weights -> EW-F per rate
    P, R, M = z; W = M * w[:, None]; d = W.sum(0); p = (P * W).sum(1) / d; r = (R * W).sum(1) / d; return 100 * np.where(p + r > 0, 2 * p * r / np.maximum(p + r, 1e-12), 0).mean(1)
def stats(E, one):  # E: [benchmark, rate]
    h = E.mean(0); a = h.max() - h[one]; t = []
    for i in range(4): o = np.delete(E, i, 0).mean(0); t.append(E[i, int(o.argmax())] - E[i, one])
    return a, np.array(t), int(h.argmax()), [int(np.delete(E, i, 0).mean(0).argmax()) for i in range(4)]
for bb, runs in (("7B", (1, 2, 3)), ("MC", (1,)), ("3B", (1,)), ("G4", (1,))):
    if len(sys.argv) > 2 and bb != sys.argv[2]: continue
    Z = [[], [], [], []]; grid = None
    for i, d in enumerate(DS):
        L = [np.load(f"{D}/{bb}_{d}_seed{s}.npz") for s in runs]; grid = L[0]["grid"]; ks = sorted(set.intersection(*[set(l["keys"].tolist()) for l in L]))
        for l in L: ix = {k: j for j, k in enumerate(l["keys"].tolist())}; q = [ix[k] for k in ks]; Z[i].append((l["P"][:, q].astype(float), l["R"][:, q].astype(float), l["M"][q].astype(float)))
    one = int(np.where(np.isclose(grid, 1))[0][0]); N = [z[0][2].shape[0] for z in Z]; E_ = lambda W: np.array([np.mean([ewf(z, w) for z in zz], 0) for zz, w in zip(Z, W)])
    E = E_([np.ones(n) for n in N]); a, t, h, tr = stats(E, one); rng = np.random.default_rng(5); B, BF = [], []
    for _ in range(1000): e = E_([np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for n in N]); x = stats(e, one); B.append([x[0], *x[1], x[1].mean()]); BF.append((e - e[:, [one]]).mean(0))
    q = np.percentile(np.array(B), [2.5, 97.5], axis=0); S = []
    for _ in range(100):
        W = [rng.permutation(n) < n // 2 for n in N]; e1, e2 = E_([w.astype(float) for w in W]), E_([(~w).astype(float) for w in W]); S.append(e2.mean(0)[int(e1.mean(0).argmax())] - e2.mean(0)[one])
    fix = {float(l): (E[:, j] - E[:, one]).mean() for j, l in enumerate(grid)}; bf = np.percentile(np.array(BF), [2.5, 97.5], axis=0)
    print(f"{bb} runs {len(runs)} | EW-F at 1: {E[:, one].round(2)} mean {E[:, one].mean():.2f}\n  hindsight: best rate {grid[h]} gain {a:+.2f} [{q[0][0]:+.2f}, {q[1][0]:+.2f}] | split-half gain {np.mean(S):+.2f} (sd {np.std(S):.2f})")
    print("  mean change by rate:", "; ".join(f"{l:g}: {v:+.2f} [{bf[0][j]:+.2f}, {bf[1][j]:+.2f}]" for j, (l, v) in enumerate(fix.items()) if l in (0.5, 0.8, 0.9, 1.1, 1.25, 1.5, 2.0)))
    if len(sys.argv) > 3: json.dump(dict(grid=grid.tolist(), ewf=E.round(3).tolist(), change_ci=bf.round(3).tolist(), hindsight=[float(grid[h]), float(a), *q[:, 0].tolist()], transfer_rate=[float(grid[j]) for j in tr], transfer_gain=t.round(3).tolist(), transfer_ci=q[:, 1:5].round(3).tolist(), transfer_mean=[float(t.mean()), *q[:, 5].tolist()], split_half=float(np.mean(S))), open(f"{sys.argv[3]}/uni_{bb}.json", "w"))
    print("  transfer: rate chosen on the other three:", [float(grid[j]) for j in tr], "gain", t.round(2), "CI", [f"[{q[0][1 + i]:+.2f}, {q[1][1 + i]:+.2f}]" for i in range(4)], f"| mean {t.mean():+.2f} [{q[0][5]:+.2f}, {q[1][5]:+.2f}]", flush=True)
