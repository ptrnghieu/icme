"""Settings tuned on the MER benchmarks applied to MER2025-FG with thinned references (2026-12-23; request of two simulated reviewers). Same draws as v49 (seed 7, modes group and word,
20 draws per k). For every k: density, EW-F change of BALANCE at the rates 1.5 and 2 against rate 1, best rate, and for MultiMER the loss of the threshold selected on the full
references (tau 0.10) against the best threshold on the thinned ones. Full references as the last row. Aggregate output only.
Usage: python -I v69_thinned_transfer.py CELL_INDEX SPEC.json OUT.json"""
import json, os, pickle, sys
from collections import defaultdict
from multiprocessing import Pool
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC, OUT = sys.argv[2:4]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule
from p16_density import Fast
from v7_addendum4 import TAUS

def main():
    V.init(SP); ew = V.EW_; NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py"); name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys); one = np.ones(n); pk = f"{SP}/acl_review/clip/lam_{idx}.pkl"
    if os.path.exists(pk): res = pickle.load(open(pk, "rb"))
    else:
        with Pool(3, initializer=B.init) as P: res = P.map(B.enum, [Xs[k] for k in keys], chunksize=8)
        pickle.dump(res, open(pk, "wb"))
    BL = {l: [r[1][l] for r in res] for l in B.LAMS}; SN = [[[y for y in (mm_normalize(x, NM) for x in s) if y] for s in Xs[k]] for k in keys]; TP = {t: [multimer_rule(s, t) for s in SN] for t in TAUS}; r5 = np.random.default_rng(7); out = {}
    def row(Gk):
        ff = Fast(ew, Gk); el = {q: Fast.f(ff.pr(v), one) for q, v in BL.items()}; et = {q: Fast.f(ff.pr(v), one) for q, v in TP.items()}; bl, bt = max(el, key=el.get), max(et, key=et.get)
        return dict(words=float(np.mean([len(x) for x in Gk])), groups=float(np.mean([V.ng5(x) for x in Gk])), lam=bl, tau=float(bt), d125=el[1.25] - el[1.0], d15=el[1.5] - el[1.0], d2=el[2.0] - el[1.0], d08=el[.8] - el[1.0], tau_loss=et[min(et, key=lambda t: abs(t - .10))] - et[bt])
    for mode in ("group", "word"):
      for k in range(1, 7):
        rows = []
        for _ in range(20):
            Gk = []
            for q in GT:
                if mode == "word":
                    Gk.append(list(r5.permutation(q)[:k]) if len(q) > k else list(q)); continue
                by = defaultdict(list)
                for x in q: by[V.sig_word(x)].append(x)
                grp = sorted((x for x in by if x is not None), key=lambda t: tuple(tuple(sorted(v)) for v in t)); keep = [grp[i] for i in r5.permutation(len(grp))[:k]] if len(grp) > k else grp
                Gk.append([x for z in keep for x in by[z]] + by.get(None, []))
            rows.append(row(Gk))
        out[f"{mode}{k}"] = {m: round(float(np.mean([r[m] for r in rows])), 3) for m in rows[0]}; print(mode, k, out[f"{mode}{k}"], flush=True)
    out["full"] = {m: round(float(v), 3) for m, v in row(GT).items()}; print("full", out["full"]); json.dump(dict(name=name, rows=out), open(OUT, "w"), indent=0)

if __name__ == "__main__": main()
