"""BALANCE (per clip, lambda = 1) versus corpus-level CONSTRUCT (CC-full: coordinate ascent of the plug-in corpus EW-F over all clips,
v31_corpus_construct.cc_full) on Omni-7B, three sampling runs (descriptive, aggregate only; 2026-12-21).

Clips present in all three runs; mean +- SD over runs; 95% CIs of mean differences from a joint clip bootstrap (2,000, seed 7), as
v43_seed_tables. Also reports words per prediction and the agreement of BALANCE with CC-full (same group signature on wheel 1..5).
Usage: python -I v45_balance_vs_cc.py SP SPEC.json DATASET OUT.json   (SPEC = a19/spec.json, 7B rows used)"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, DS, OUT = sys.argv[1:5]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B  # noqa: E402
import v25_analyses as V  # noqa: E402
import v31_corpus_construct as CC  # noqa: E402
from p13_mbr import decode as p13_decode  # noqa: E402
from p16_density import Fast  # noqa: E402


def main():
    V.init(SP); ew = V.EW_
    runs = [r for r in json.load(open(SPEC)) if r[0].startswith("7B/") and r[1] == DS]
    L = [B.load(DS, r[2], r[3]) for r in runs]
    common = sorted(set.intersection(*[set(l[0]) for l in L])); n = len(common)
    gt0 = dict(zip(L[0][0], L[0][3])); GT = [gt0[k] for k in common]; fast = Fast(ew, GT); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
    per = []
    for (keys, X, Xs, _), r in zip(L, runs):
        with Pool(4, initializer=B.init) as P:
            res = P.map(B.enum, [Xs[k] for k in common], chunksize=8)
        A, ST, CL = CC.run_set(common, Xs)
        ccd, sweeps = CC.cc_full(A, ST, CL)
        Pd = {"CLIP-F": [x[0] for x in res], "BALANCE": [x[1][1.0] for x in res], "CC-FULL": ccd,
              "MBR": [p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)["MBR"] for k in common]}
        PR = {m: fast.pr(v) for m, v in Pd.items()}
        sig = lambda y: tuple(V.G_.masks(y))  # noqa: E731
        agree = float(np.mean([sig(a) == sig(b) for a, b in zip(Pd["BALANCE"], Pd["CC-FULL"])]))
        per.append(dict(name=r[0], sweeps=sweeps, agree=agree, ewf={m: Fast.f(PR[m], one) for m in PR},
                        words={m: float(np.mean([len(y) for y in v])) for m, v in Pd.items()},
                        BS={m: np.array([Fast.f(PR[m], w) for w in BW]) for m in PR}))
        print(DS, r[0], "sweeps", sweeps, "agree %.3f" % agree, {m: round(v, 2) for m, v in per[-1]["ewf"].items()}, flush=True)
    ms = list(per[0]["ewf"])
    o = dict(n=n, runs=[dict(name=p["name"], ewf=p["ewf"], sweeps=p["sweeps"], agree=p["agree"], words=p["words"]) for p in per],
             mean={m: float(np.mean([p["ewf"][m] for p in per])) for m in ms},
             sd={m: float(np.std([p["ewf"][m] for p in per], ddof=1)) for m in ms},
             words={m: float(np.mean([p["words"][m] for p in per])) for m in ms},
             agree=float(np.mean([p["agree"] for p in per])), ci={})
    for a, b in [("BALANCE", "CC-FULL"), ("BALANCE", "CLIP-F"), ("CC-FULL", "CLIP-F"), ("BALANCE", "MBR"), ("CC-FULL", "MBR")]:
        d = np.mean([p["BS"][a] - p["BS"][b] for p in per], axis=0)
        o["ci"][f"{a}-{b}"] = [o["mean"][a] - o["mean"][b], *map(float, np.percentile(d, [2.5, 97.5]))]
    print(DS, "mean", {m: f"{o['mean'][m]:.2f}+-{o['sd'][m]:.2f}" for m in ms}, flush=True)
    print(DS, "ci", {k: [round(x, 2) for x in v] for k, v in o["ci"].items()}, flush=True)
    json.dump(o, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
