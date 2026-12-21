"""EW-F versus words per prediction for every decoder with a label-count knob (descriptive; aggregate only; 2026-12-21).

Run 1 of each backbone (SPEC rows '<BB>/<set>/seed1'). Curves:
  TOPK(k)      : the k words named by the most answers (p13_mbr ranking), k = 1..8
  KOFN(k)      : Agent-MER rule, words named by at least k of the 16 answers (v7_addendum4.kofn), k = 1..16; Majority voting = k 8
  MULTIMER(t)  : MultiMER rank-weighted vote with threshold t, published clip to 3..6 words (p14_prior_aggregators.multimer_rule)
  CLIPF(beta)  : expected per-clip F_beta construction (p16_density.construct_beta, top-12 pool, at most 6 words); beta 1 = Clip-F
  BALANCE(lam) : argmax sum_w (p + lam r) over the BALANCE candidate family (v40_balance_paper.enum); lam 1 = BALANCE
Points: GREEDY, MBR. Output: JSON with (param, EW-F, words) per curve; labels used only for scoring.
Usage: python -I v47_frontier.py SP SPEC.json BB OUT.json"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, BB, OUT = sys.argv[1:5]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B  # noqa: E402
import v25_analyses as V  # noqa: E402
from p13_mbr import parse, decode as p13_decode  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast, construct_beta  # noqa: E402
from v7_addendum4 import kofn, TAUS  # noqa: E402

BETAS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0]
_FAST = None


def _cb(args):
    S, betas = args
    return [construct_beta(S, [], V.EW_, _FAST, b, n_cand=12, kmax=6) for b in betas]


def _init(GT):
    global _FAST
    B.init(); _FAST = Fast(V.EW_, GT)


def main():
    V.init(SP); ew = V.EW_; NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py"); out = {}
    for name, ds, lab, items in json.load(open(SPEC)):
        if name != f"{BB}/{ds}/seed1":
            continue
        keys, X, Xs, GT = B.load(ds, lab, items); n = len(keys)
        fast = Fast(ew, GT); one = np.ones(n)
        sc = lambda Y: (Fast.f(fast.pr(Y), one), float(np.mean([len(y) for y in Y])))  # noqa: E731
        with Pool(4, initializer=B.init) as P:
            res = P.map(B.enum, [Xs[k] for k in keys], chunksize=8)
        with Pool(4, initializer=_init, initargs=(GT,)) as P:
            cb = P.map(_cb, [(Xs[k], BETAS) for k in keys], chunksize=8)
        rank = []
        for k in keys:
            cnt = {}
            for s in Xs[k]:
                for x in set(s):
                    cnt[x] = cnt.get(x, 0) + 1
            rank.append([x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0]))])
        SN = [[[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]] for k in keys]
        dec = [p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew) for k in keys]
        row = dict(n=n,
                   TOPK=[(k, *sc([r[:k] for r in rank])) for k in range(1, 9)],
                   KOFN=[(k, *sc([kofn(Xs[q], k) for q in keys])) for k in range(1, 17)],
                   MULTIMER=[(t, *sc([multimer_rule(s, t) for s in SN])) for t in TAUS],
                   CLIPF=[(b, *sc([c[i] for c in cb])) for i, b in enumerate(BETAS)],
                   BALANCE=[(l_, *sc([r[1][l_] for r in res])) for l_ in B.LAMS],
                   GREEDY=sc([parse(X[k].get("greedy") or "") for k in keys]), MBR=sc([d["MBR"] for d in dec]))
        out[ds] = row
        print(name, "BALANCE(1)", [x for x in row["BALANCE"] if x[0] == 1.0], "CLIPF(1)", [x for x in row["CLIPF"] if x[0] == 1.0],
              "MBR", row["MBR"], flush=True)
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
