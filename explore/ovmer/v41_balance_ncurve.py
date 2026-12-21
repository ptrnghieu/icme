"""BALANCE as a function of the crowd size N (descriptive, aggregate only). Same subsets as v12_budget.py: per set, rng seed 3,
N in NS, DRAWS random subsets of the 16 answers per clip for N < 16 (drawn clip by clip in sorted key order), N = 16 all answers.
Usage: python -I v41_balance_ncurve.py SP SPEC.json BACKBONE OUT.json   (SPEC as for v40; runs whose name starts with BACKBONE/)"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, BB, OUT = sys.argv[1:5]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B  # noqa: E402
import v25_analyses as V  # noqa: E402
from p16_density import Fast  # noqa: E402
from v12_budget import NS, DRAWS  # noqa: E402


def one(S):
    return B.enum(S)[1][1.0]


def main():
    V.init(SP); out = {}
    for name, ds, lab, items in json.load(open(SPEC)):
        if not name.startswith(BB + "/"):
            continue
        keys, X, Xs, GT = B.load(ds, lab, items); rng = np.random.default_rng(3); fast = Fast(V.EW_, GT); one_ = np.ones(len(keys)); res = {}
        with Pool(4, initializer=B.init) as P:
            for N in NS:
                sc = []
                for d in range(DRAWS if N < 16 else 1):
                    subs = [Xs[q] if N == 16 else [Xs[q][i] for i in sorted(rng.choice(16, N, replace=False))] for q in keys]
                    sc.append(100 * Fast.f(fast.pr(P.map(one, subs, chunksize=16)), one_))
                res[N] = [float(np.mean(sc)), float(np.std(sc))]
                print(name, N, res[N], flush=True)
        out[ds] = res
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
