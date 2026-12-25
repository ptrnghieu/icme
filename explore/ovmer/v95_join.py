"""Join v95_decoder_profile.py over the three sampling runs (joint clip bootstrap, differences averaged over runs). Usage: python -I v95_join.py DIR OUT.json"""
import json, sys
import numpy as np
D, OUT = sys.argv[1:3]; o = {}; B = {}
ci = lambda v: [round(float(v[0]), 2), *[round(float(z), 2) for z in np.percentile(v[1:], [2.5, 97.5])]]
for m in ("7B", "MC"):
    for d in ("MER2025-FG", "MER2026-FG", "OV-MERD+"):
        T = [f"{D}/{m}_{d}_seed{r}" for r in (1, 2, 3)]; J = [json.load(open(t + ".json")) for t in T]; Z = [np.load(t + ".npz") for t in T]; assert len({j["n"] for j in J}) == 1
        mean = lambda k: {q: round(float(np.mean([j[k][q] for j in J])), 3) for q in J[0][k]}
        a = {q: np.mean([z[f"{q}_{x}"] for z in Z], 0) for x in "f" for q in J[0]["ewf"]}; B[m, d] = a
        o[f"{m}/{d}"] = dict(n=J[0]["n"], ref_groups=J[0]["ref_groups"], rate=float(np.mean([j["rate"] for j in J])), J_max=float(np.mean([j["J_max"] for j in J])), **{k: mean(k) for k in ("ewf", "precision", "recall", "groups", "groups_scored", "J")},
                             jmax_minus={q: ci(a["jmax"] - a[q]) for q in ("greedy", "mbr", "clipf")}, balance_minus={q: ci(a["balance"] - a[q]) for q in ("greedy", "mbr", "clipf", "jmax")})
    o[m + "/mean"] = {f"{x}_minus_{q}": ci(np.mean([B[m, d][x] - B[m, d][q] for d in ("MER2025-FG", "MER2026-FG", "OV-MERD+")], 0)) for x, q in (("jmax", "clipf"), ("jmax", "mbr"), ("balance", "clipf"), ("balance", "jmax"))}
json.dump(o, open(OUT, "w"), indent=1)
for k, v in o.items(): print(k, json.dumps(v)[:1500] if "mean" in k else "\n".join([""] + [f"  {q}: P {v['precision'][q]:.2f} R {v['recall'][q]:.2f} F {v['ewf'][q]:.2f} g {v['groups_scored'][q]:.2f}" for q in v["ewf"]] + [f"  ref {v['ref_groups']:.2f} rate {v['rate']:.2f} jmax-clipf {v['jmax_minus']['clipf']} bal-clipf {v['balance_minus']['clipf']} bal-jmax {v['balance_minus']['jmax']}"]))
