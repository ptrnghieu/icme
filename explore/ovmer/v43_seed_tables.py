"""Omni-7B, three sampling runs (seed 1 = original, seeds 2-3 = notebook 40): mean +- SD over runs of every decoder of Tables 1 and
3, on the clips present in all runs, and 95% CIs of mean differences from a joint clip bootstrap (2,000, seed 7: one resample of clips
applied to all three runs, difference averaged over runs). Hyperparameters of label-informed rows are selected per run on that run.
Descriptive, aggregate only. Usage: python -I v43_seed_tables.py SP SPEC.json OUT.json   (SPEC = a19/spec.json, 7B rows used)"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, OUT = sys.argv[1:4]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B  # noqa: E402
import v25_analyses as V  # noqa: E402
from p13_mbr import parse, decode as p13_decode  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from v7_addendum4 import kofn, TAUS  # noqa: E402


def main():
    V.init(SP); ew = V.EW_; NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py")
    spec = [r for r in json.load(open(SPEC)) if r[0].startswith("7B/")]; out = {}
    for ds in ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"):
        runs = [r for r in spec if r[1] == ds]; L = [B.load(ds, r[2], r[3]) for r in runs]
        common = sorted(set.intersection(*[set(l[0]) for l in L])); n = len(common)
        gt0 = dict(zip(L[0][0], L[0][3])); GT = [gt0[k] for k in common]; fast = Fast(ew, GT); one = np.ones(n)
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
        per = []
        for (keys, X, Xs, _), r in zip(L, runs):
            with Pool(4, initializer=B.init) as P:
                res = P.map(B.enum, [Xs[k] for k in common], chunksize=8)
            Pd = {"GREEDY": [parse(X[k].get("greedy") or "") for k in common], "CLIP-F": [x[0] for x in res], "BALANCE": [x[1][1.0] for x in res]}
            for k in common:
                d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
                for m in ("TOPK", "VOTE", "MBR"):
                    Pd.setdefault(m, []).append(d[m])
            SN = [[[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]] for k in common]
            f = lambda Y: Fast.f(fast.pr(Y), one)  # noqa: E731
            lam = {l_: [x[1][l_] for x in res] for l_ in B.LAMS}; ls = {l_: f(v) for l_, v in lam.items()}
            kof = {kk: [kofn(Xs[k], kk) for k in common] for kk in range(1, 17)}; ks = {kk: f(v) for kk, v in kof.items()}
            thr = {t: [multimer_rule(s, t) for s in SN] for t in TAUS}; ts = {t: f(v) for t, v in thr.items()}
            lb, kb, tb = max(ls, key=ls.get), max(ks, key=ks.get), max(ts, key=ts.get)
            Pd["BALANCE-lambda*"] = lam[lb]; Pd["KOFN*"] = kof[kb]; Pd["THR*"] = thr[tb]
            PR = {m: fast.pr(v) for m, v in Pd.items()}
            per.append(dict(name=r[0], ewf={m: Fast.f(PR[m], one) for m in PR}, best=dict(lam=lb, k=kb, tau=float(tb)),
                            words={m: float(np.mean([len(y) for y in v])) for m, v in Pd.items()},
                            BS={m: np.array([Fast.f(PR[m], w) for w in BW]) for m in PR}))
            print(ds, r[0], {m: round(v, 2) for m, v in per[-1]["ewf"].items()}, per[-1]["best"], flush=True)
        ms = list(per[0]["ewf"])
        o = dict(n=n, runs=[dict(name=p["name"], ewf=p["ewf"], best=p["best"]) for p in per],
                 mean={m: float(np.mean([p["ewf"][m] for p in per])) for m in ms},
                 sd={m: float(np.std([p["ewf"][m] for p in per], ddof=1)) for m in ms},
                 words={m: float(np.mean([p["words"][m] for p in per])) for m in ms}, ci={})
        for a, b in [("BALANCE", x) for x in ("GREEDY", "TOPK", "VOTE", "MBR", "CLIP-F", "KOFN*", "THR*")] + [("BALANCE-lambda*", "KOFN*"), ("BALANCE-lambda*", "THR*")]:
            d = np.mean([p["BS"][a] - p["BS"][b] for p in per], axis=0)
            o["ci"][f"{a}-{b}"] = [o["mean"][a] - o["mean"][b], *map(float, np.percentile(d, [2.5, 97.5]))]
        out[ds] = o
        print(ds, "mean", {m: f"{o['mean'][m]:.2f}+-{o['sd'][m]:.2f}" for m in ms}, flush=True)
        print(ds, "ci", {k: [round(x, 2) for x in v] for k, v in o["ci"].items()}, flush=True)
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
