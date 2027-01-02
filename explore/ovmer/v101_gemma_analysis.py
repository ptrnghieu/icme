"""Gather the analysis results of Gemma 4 E4B (v48, v49, v53-v90 run on the G4 cells) into one file for the paper's tables and figures. Aggregates only.
Usage: python -I v101_gemma_analysis.py DIR OUT.json"""
import json, sys
import numpy as np
D, OUT = sys.argv[1:3]; S4 = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"); S = S4[:3]; J = lambda f: json.load(open(f"{D}/{f}.json")); o = {}
o["analyses"] = {s: J(f"v48_{s}")[f"G4/{s}/seed1"] for s in S4}
o["checklist"] = {s: {k: v for k, v in J(f"v49/G4_{s}").items() if k in ("O", "I")} for s in S4}
o["agreement"] = {k.split("/")[1]: v for k, v in J("v60").items() if k.startswith("G4/")}
o["hedging"] = {s: J(f"v63/{i}") for i, s in enumerate(S4)}; o["equal_size"] = {s: J(f"v67/{i}") for i, s in enumerate(S4)}
o["fixed_size"] = {s: J(f"v82/{s}") for s in S}; o["review_controls"] = {s: J(f"v84/{s}") for s in S}; o["thinned_decoders"] = {s: J(f"v81/{s}") for s in S}
o["thinned_rate"] = J("v69_G4"); o["thinned"] = {s: json.load(open(f"{D}/v78/thin_G4_{s}_seed1.json")) for s in S}
o["votes"], o["votes_common"] = J("v62"), J("v72"); o["reference_size"] = {s: J(f"v58/size_G4_{s}") for s in S4}; o["unknown_density"] = J("v86c_G4")
o["universal_rate"] = J("u57/uni_G4"); o["count_or_spread"] = {k: v for k, v in J("v95").items() if k.startswith("G4")}; o["regression"] = J("reg_G4")["G4"]
keep = ("n", "grid", "joint", "raw", "cal"); o["calibrated_rate"] = {f"{s}/run{r}": {k: v for k, v in J(f"v77/G4_{s}_seed{r}").items() if k in keep} for s in S for r in (1, 2, 3)}
f = {}
for s in S4:   # EW-F by rate, first run (same grid as v57)
    z = np.load(f"{D}/v57/G4_{s}_seed1.npz"); P, R, M = (z[k].astype(float) for k in "PRM"); W = M.sum(0); p, r = (P * M).sum(1) / W, (R * M).sum(1) / W; f[s] = (100 * (2 * p * r / (p + r)).mean(1)).round(3).tolist(); g = z["grid"].tolist()
o["rate_first_run"] = dict(grid=g, ewf=f); o["kappa"] = J("kappa"); o["unknown_density_all_models"] = J("u_all"); o["quintile"] = {s: [J(f"v83/{s}")["quintile"][i] for i in (0, 4)] for s in S}; o["groups_per_answer"] = {s: J(f"v49/G4_{s}")["D"]["answer"] for s in S4}
def rare(s):
    h = J(f"v77/hist_G4_{s}_seed1"); u, c, y = (np.concatenate([np.array(x[i], float) for x in h]) for i in range(3)); k = (u > 0) & (u <= .125 + 1e-9); return dict(units=int(c[k].sum()), mean_support=float((u * c)[k].sum() / c[k].sum()), share_in_references=float(y[k].sum() / c[k].sum()))
o["ablation_ci"] = {s: {k: v["diff"] for k, v in J(f"v49/G4_{s}")["A"]["rows"].items()} for s in S4}; o["rare_groups"] = {s: rare(s) for s in S}; json.dump(o, open(OUT, "w"))
print({k: (list(v)[:4] if isinstance(v, dict) else v) for k, v in o.items()})
