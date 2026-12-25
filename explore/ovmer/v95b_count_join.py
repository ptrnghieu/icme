"""Average v90_count_or_spread.py over the three sampling runs; best rate from the averaged curve. Joint clip bootstrap (same resamples in every run). Usage: python -I v95b_count_join.py DIR OUT.json"""
import json, sys
import numpy as np
D, OUT = sys.argv[1:3]; o = {}; S = ("MER2025-FG", "MER2026-FG", "OV-MERD+")
def peak(g, v):
    i = int(np.argmax(v)); x = np.log(g)
    if 0 < i < len(v) - 1: a, b, _ = np.polyfit(x[i - 1:i + 2], v[i - 1:i + 2], 2); return float(np.exp(-b / (2 * a)))
    return float(g[i])
def boots(f):
    z = np.load(f); rok = z["rok"]; n = len(rok); W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(1000)]).astype(float); d = W @ rok; e = {}
    for k in z.files:
        if k == "rok": continue
        a, c = z[k]; a, c = (W @ a) / d, (W @ c) / d; e[k] = 100 * (2 * a * c / (a + c)).mean(1)
    return e
ci = lambda v: [round(float(v[0]), 2), *[round(float(z), 2) for z in np.percentile(v[1:], [2.5, 97.5])]]
for m in ("7B", "MC"):
    pool = {k: [] for k in ("raw", "count", "spread", "cal")}
    for d in S:
        J = [json.load(open(f"{D}/{m}_{d}_seed{r}.json")) for r in (1, 2, 3)]; E = [boots(f"{D}/{m}_{d}_seed{r}.npz") for r in (1, 2, 3)]; c = dict(factor=float(np.mean([j["factor"] for j in J])))
        for k in pool:
            v = np.mean([e[f"{k}_bal"] - e[f"{k}_clipf"] for e in E], 0); pool[k].append(v)
            c[k] = dict(best=round(peak(J[0]["grid"], np.mean([j[k]["ewf"] for j in J], 0)), 2), diff=ci(v), clipf_gain=ci(np.mean([e[f"{k}_clipf"] - e["raw_clipf"] for e in E], 0)), balance_gain=ci(np.mean([e[f"{k}_bal"] - e["raw_bal"] for e in E], 0)))
        o[f"{m}/{d}"] = c
    o[f"{m}/mean"] = {k: dict(diff=ci(np.mean(v, 0)), best=round(float(np.mean([o[f"{m}/{d}"][k]["best"] for d in S])), 2)) for k, v in pool.items()}
json.dump(o, open(OUT, "w"), indent=1)
for k, v in o.items(): print(k); [print("   ", a, b) for a, b in v.items()]
