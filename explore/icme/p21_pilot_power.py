"""Pilot power for P21 (pilot rows only; descriptive). Usage: python -I p21_pilot_power.py <dist.csv>"""
import sys, numpy as np, pandas as pd
D = pd.read_csv(sys.argv[1]); D = D[(D.kind == "pair") & (D.ds == "cremad") & (D.pilot)]
D["L"] = np.log(D.s / D.n)
w = D.pivot_table(index=["pair", "actor"], columns=["enc", "layer", "level"], values="L").dropna().reset_index()
print("pairs", len(w), "actors", w.actor.nunique())
for l in range(6):
    print("layer", l, {f"{e}{lv}": round(float(w[(e, l, lv)].mean()), 3) for e in ("VJ", "VM") for lv in ("LO", "MD", "HI")})
I = (w[("VJ", 5, "LO")] - w[("VM", 5, "LO")]) - (w[("VJ", 5, "HI")] - w[("VM", 5, "HI")])
x = (np.arange(6) + 1) / 6; xc = x - x.mean()
sl = {e: np.stack([w[(e, l, "LO")] - w[(e, l, "HI")] for l in range(6)], 1) @ xc / (xc @ xc) for e in ("VJ", "VM")}
S = pd.Series(sl["VJ"] - sl["VM"])
for name, v in (("C1 I", I), ("C2 Delta", S)):
    am = v.groupby(w.actor).mean(); sd_pair = float(v.std(ddof=1)); sd_act = float(am.std(ddof=1))
    # per-actor variance of an actor mean with 5 pairs; 85 actors in the main test
    se85 = sd_act / np.sqrt(85)
    print(f"{name}: mean {v.mean():.4f}  pair SD {sd_pair:.4f}  actor-mean SD {sd_act:.4f} (n_act {len(am)})  "
          f"per-actor means {np.round(am.values, 4).tolist()}  SE85 {se85:.4f}  CI half {1.96*se85:.4f}  MDE80 {2.8*se85:.4f}")
from scipy.stats import chi2
for name, v in (("C1 I", I), ("C2 Delta", S)):
    sd = float(pd.Series(np.asarray(v)).groupby(w.actor.values).mean().std(ddof=1)); up = sd * np.sqrt(3 / chi2.ppf(0.05, 3))
    print(f"{name}: SD upper 95% (chi2, df 3) {up:.4f}; MDE80 at 85 actors with that SD {2.8*up/np.sqrt(85):.4f}")
for e in ("VJ", "VM"):
    print(e, "gap LO-HI by layer", [round(float((w[(e, l, 'LO')] - w[(e, l, 'HI')]).mean()), 3) for l in range(6)])
print("last layer d_low (VJ-VM)", round(float((w[('VJ',5,'LO')]-w[('VM',5,'LO')]).mean()),3), "d_high", round(float((w[('VJ',5,'HI')]-w[('VM',5,'HI')]).mean()),3))
