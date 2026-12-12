"""Density figure data of the restructured F1 paper (aggregate only).
(1) Natural sets: the hyperparameter of each method selected on the set itself (k of k-of-N, tau of Threshold, beta of CONSTRUCT-F_beta),
    with words per reference and per answer (read from the v16_tables.py json).
(2) Controlled thinning of the MER2025-FG references to at most k words (k = 1..6, 20 draws each, seed 1000*k + r) with the clips and the
    answers fixed: for each draw, the selected beta, tau and k and the gain of beta* over beta = 1; reported as the mean over draws.
Usage: python -I v17_density.py --sp SCRATCHPAD --backbone 7B|3B --out out.json
"""
import argparse, json, os, random, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast, construct_beta  # noqa: E402
from v7_addendum4 import kofn, TAUS  # noqa: E402
from v16_tables import load, BETAS  # noqa: E402


def main(a):
    ew = EW(f"{a.sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz")
    NM = load_norm_map(f"{a.sp}/multimer/track2/build_ensemble_v16.py")
    keys, X, Xs, GT, s = load("MER2025-FG", a.sp, a.backbone); fast = Fast(ew, GT)
    PB = {b: [construct_beta(Xs[k], [], ew, fast, b, n_cand=12, kmax=6) for k in keys] for b in BETAS}
    SN = {k: [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]] for k in keys}
    PT = {t: [multimer_rule(SN[k], t) for k in keys] for t in TAUS}
    PK = {kk: [kofn(Xs[k], kk) for k in keys] for kk in range(1, 17)}
    out = {"thin": []}
    for kmax in (1, 2, 3, 4, 5, 6):
        rows = []
        for r in range(a.draws):
            rng = random.Random(1000 * kmax + r)
            T = [rng.sample(g, min(kmax, len(g))) for g in GT]
            sb = {b: ew.corpus(T, PB[b])[0] for b in BETAS}; st = {t: ew.corpus(T, PT[t])[0] for t in TAUS}
            sk = {kk: ew.corpus(T, PK[kk])[0] for kk in PK}
            bb = max(sb, key=sb.get)
            rows.append(dict(dens=float(np.mean([len(t) for t in T])), beta=bb, gain=sb[bb] - sb[1.0], tau=max(st, key=st.get),
                             k=max(sk, key=sk.get)))
        m = {key: float(np.mean([x[key] for x in rows])) for key in rows[0]}; m["kmax"] = kmax
        out["thin"].append(m); print(m, flush=True)
    json.dump(out, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--backbone", choices=["3B", "7B"]); ap.add_argument("--out"); ap.add_argument("--draws", type=int, default=20)
    main(ap.parse_args())
