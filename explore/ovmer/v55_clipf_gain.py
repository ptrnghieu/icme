"""Where the gain of BALANCE over Clip-F comes from (descriptive, aggregate only; 2026-12-23).
Same 16 sampled answers and the same 12 candidate words for both decoders. Per run: share of clips on which both cover the same groups on all five wheels;
EW-F of both on the remaining clips; share of the gain kept when BALANCE is used only on the least consistent answers (quintiles of the vote entropy, five
wheels) and Clip-F elsewhere; change of average precision and recall; label-free objective J of both. Means over the available runs, joint clip bootstrap.
Usage: python -I v55_clipf_gain.py SP SPEC.json BACKBONE DATASET OUT.json"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, BB, DS, OUT = sys.argv[1:6]; RUNS = [r for r in json.load(open(SPEC)) if r[0].startswith(f"{BB}/{DS}/")]
sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
from t3_score import construct_cell
Q.DS = DS; F = lambda x, y: np.where(x + y > 0, 2 * x * y / np.maximum(x + y, 1e-12), 0.0)


def one(S):
    b, c = Q.balance(S), construct_cell(S, [], Q.G, Q.ew); m = np.array([[x > 0 for x in Q.G.masks(s)] for s in S]).mean(0)
    e = [Q.pr(np.array([Q.G.masks(y)], dtype=np.int64), S) if y else (np.zeros((1, 5)), np.zeros((1, 5))) for y in (b, c)]
    return b, c, Q.sig(b) == Q.sig(c), Q.ent5(S), m, [(p[0], r[0]) for p, r in e]


def main():
    L = [Q.load(r[2], r[3]) for r in RUNS]; keys = sorted(set.intersection(*[set(l[0]) for l in L])); n = len(keys); GT = [L[0][3][k] for k in keys]; fast = Q.Fast(Q.ew, GT); w1 = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(1000)]; rows, bs = [], []
    for _, _, Xs, _ in L:
        with Pool(2) as P:
            res = P.map(one, [Xs[k] for k in keys], chunksize=16)
        B, C, same, ent = [r[0] for r in res], [r[1] for r in res], np.array([r[2] for r in res]), np.array([r[3] for r in res]); d = (~same).astype(float)
        q = np.argsort(np.argsort(ent, kind="stable"), kind="stable") * 5 // n; f = Q.Fast.f; PB, PC = fast.pr(B), fast.pr(C)
        mix = lambda keep: fast.pr([b if k else c for b, c, k in zip(B, C, keep)])
        av = lambda PR: [100 * float(np.mean((x * PR[2]).sum(0) / PR[2].sum(0))) for x in PR[:2]]; Sw = sum(r[4] for r in res)
        J = [100 * float(F(sum(r[5][i][0] for r in res) / Sw, sum(r[5][i][1] for r in res) / Sw).mean()) for i in (0, 1)]; g = f(PB, w1) - f(PC, w1); H = {t: mix(q >= 5 - t) for t in (1, 2, 3)}
        rows.append(dict(balance=f(PB, w1), clipf=f(PC, w1), gain=g, same=100 * float(same.mean()), differ_by_q=[100 * float(d[q == k].mean()) for k in range(5)], balance_diff=f(PB, d), clipf_diff=f(PC, d), gain_diff=f(PB, d) - f(PC, d),
                         words=[float(np.mean([len(y) for y in z])) for z in (B, C)], words_diff=[float(np.mean([len(y) for y, s in zip(z, same) if not s])) for z in (B, C)], prec_rec=[av(PB), av(PC)], J=J, **{f"kept_top{t}": f(H[t], w1) - f(PC, w1) for t in H}))
        bs.append([[f(PB, w) - f(PC, w), f(PB, w * d) - f(PC, w * d), f(H[2], w) - f(PC, w)] for w in BW])
    m = {k: np.mean([r[k] for r in rows], 0).round(2).tolist() for k in rows[0]}; b = np.mean(bs, 0); ci = np.percentile(b, [2.5, 97.5], axis=0).round(2)
    m.update(cell=f"{BB}/{DS}", n=n, runs=len(rows), ci_gain=ci[:, 0].tolist(), ci_gain_diff=ci[:, 1].tolist(), ci_kept_top2=ci[:, 2].tolist()); json.dump(m, open(OUT, "w"), indent=1); print(json.dumps(m), flush=True)


main()
