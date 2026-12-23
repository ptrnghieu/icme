"""Which fixed rate is safest when the density of the references is unknown? References are built from the sampled answers themselves (v58: one emotion of an answer, one answer, the union of
two, three or four answers), so they exist for every density and no human label is used. For each fixed rate: the smallest and the mean share of the best EW-F that any rate on the grid
reaches, over the four benchmarks and the five densities. "split": decode with 8 answers, references from the other 8. "all": both from the same 16. (2026-12-23, idea of a simulated reviewer)
Usage: python -I v75_feasible_density.py DIR_WITH_v58_OUTPUTS OUT.json   (aggregates only)"""
import glob, json, sys
import numpy as np
C = {}
for p in glob.glob(sys.argv[1] + "/size_*.json"):
    d = json.load(open(p)); C[d["cell"]] = d
out = {}
for bb in ("7B", "MC"):
    for var in ("split", "all"):
        S, Z = [], []
        for cell, d in sorted(C.items()):
            if not cell.startswith(bb + "/"): continue
            c = np.array(d[var]["curve"]); S.append(c / c.max(1, keepdims=True)); Z.append(d[var]["size"]); g = d["grid"]
        A = np.concatenate(S); w, m = 100 * A.min(0), 100 * A.mean(0); i = int(w.argmax())
        out[f"{bb}/{var}"] = dict(grid=g, worst=[round(float(x), 2) for x in w], mean=[round(float(x), 2) for x in m], best_worst=g[i], best_mean=g[int(m.argmax())], sizes=[round(float(min(z[0] for z in Z)), 2), round(float(max(z[-1] for z in Z)), 2)], cells=len(S))
        print(bb, var, "groups per wheel %.2f-%.2f" % tuple(out[f"{bb}/{var}"]["sizes"]), "| best worst case at", g[i], "%.1f" % w[i], "|", {r: (round(float(w[g.index(r)]), 1), round(float(m[g.index(r)]), 1)) for r in (.7, .8, .9, 1.0, 1.1, 1.25, 1.5, 2.0)})
json.dump(out, open(sys.argv[2], "w"), indent=0)
