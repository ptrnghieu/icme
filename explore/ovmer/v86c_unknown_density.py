"""Which fixed rate loses least when the density of the references is unknown? No human label is used: the references are built from sampled answers (v58: one emotion of an answer, one answer, the union of two, three or four answers).
For each range of densities: the rate with the smallest largest loss over the three benchmarks and two model families, and the largest loss of rates 1 and 1.25. all: decoding and references use the same 16 answers; split: disjoint halves.
Usage: python -I v86c_unknown_density.py DIR_WITH_size_JSON OUT.json"""
import glob, json, sys
import numpy as np
C = [json.load(open(p)) for p in sorted(glob.glob(sys.argv[1] + "/size_*.json")) if "EmoS" not in p]; g = C[0]["grid"]; o, q = g.index(1.0), g.index(1.25); out = {}
for v in ("all", "split"):
    for name, ix in (("one to two answers", (1, 2)), ("one emotion to two answers", (0, 1, 2)), ("one to three answers", (1, 2, 3)), ("one emotion to three answers", (0, 1, 2, 3)), ("one emotion to four answers", (0, 1, 2, 3, 4))):
        L = np.concatenate([np.array(c[v]["curve"])[list(ix)] for c in C]); loss = (L.max(1, keepdims=True) - L).max(0); share = 100 * (L / L.max(1, keepdims=True)).min(0); s = [np.mean([c[v]["size"][k] for c in C]) for k in ix]
        out[f"{v}/{name}"] = dict(groups=[round(float(min(s)), 2), round(float(max(s)), 2)], best=g[int(loss.argmin())], loss_best=round(float(loss.min()), 2), loss_1=round(float(loss[o]), 2), share_1=round(float(share[o]), 1), loss_125=round(float(loss[q]), 2)); print(v, name, out[f"{v}/{name}"])
    A = np.array([c[v]["curve"] for c in C]); out[f"{v}/1.25 minus 1"] = {k: round(float((A[:, i, q] - A[:, i, o]).mean()), 2) for i, k in enumerate(("one emotion", "one answer", "two answers", "three answers", "four answers"))}; print(v, "1.25 minus 1", out[f"{v}/1.25 minus 1"])
json.dump(out, open(sys.argv[2], "w"), indent=0)
