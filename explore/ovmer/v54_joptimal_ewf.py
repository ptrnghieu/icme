"""BALANCE (lambda = 1) against the maximizer of the label-free objective J (rates iterated on the sampled answers), Omni-7B, mean over the three sampling
runs with a joint clip bootstrap; EW-F at level 1. Aggregate only. Usage: python -I v54_joptimal_ewf.py SP SPEC3.json DATASET [BACKBONE]"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, DS = sys.argv[1:4]; BB = sys.argv[4] if len(sys.argv) > 4 else "7B"; RUNS = [r for r in json.load(open(SPEC)) if r[0].startswith(f"{BB}/{DS}/")]
sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; F = lambda x, y: np.where(x + y > 0, 2 * x * y / np.maximum(x + y, 1e-12), 0.0)
def one_run(r):
    keys, _, Xs, gt = Q.load(r[2], r[3]); T = {}
    for k in keys:
        S = Xs[k]; w = Q.dedupe(Q.ranked(S)[:12])
        if not w: continue
        idx = Q.subsets(len(w), 6); um = np.bitwise_or.reduce(Q.masks_of(w)[idx], axis=1); p, q = Q.pr(um, S); m = np.array([[x > 0 for x in Q.G.masks(s)] for s in S]).mean(0); T[k] = (p, q, m, idx, w)
    S_w = sum(t[2] for t in T.values())
    def run(a, b, scale):
        x, y, c = np.zeros(5), np.zeros(5), {}
        for k, t in T.items():
            z = (t[0] * a / scale + t[1] * b / scale).sum(1); i = int(np.flatnonzero(z >= z.max() - 1e-10)[0]); x += t[0][i]; y += t[1][i]; c[k] = [t[4][j] for j in dict.fromkeys(t[3][i]) if j < len(t[4])]
        return x / S_w, y / S_w, c
    X, Y, bal = run(np.ones(5), np.ones(5), np.ones(5)); best = (-1,)
    for it in range(20):
        J = float(F(X, Y).mean())
        if J > best[0] + 1e-9: best = (J, C if it else bal, float(((X / Y) ** 2).mean()))
        elif it > 2: break
        a, b = 2 * Y ** 2 / (X + Y) ** 2, 2 * X ** 2 / (X + Y) ** 2; X, Y, C = run(a, b, S_w)
    return keys, gt, bal, best[1], best[2]
if __name__ == "__main__":
    with Pool(len(RUNS)) as P: res = P.map(one_run, RUNS)
    keys = sorted(set.intersection(*[set(r[0]) for r in res])); n = len(keys); fast = Q.Fast(Q.ew, [res[0][1][k] for k in keys]); one = np.ones(n)
    PR = [[fast.pr([r[j].get(k, []) for k in keys]) for j in (2, 3)] for r in res]; rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(1000)]
    m = lambda j, w: np.mean([Q.Fast.f(p[j], w) for p in PR]); d = [m(0, w) - m(1, w) for w in BW]
    print(f"{BB} {DS} runs {len(res)} n {n} | BALANCE {m(0, one):.2f} | J-optimal {m(1, one):.2f} | difference {m(0, one) - m(1, one):+.2f} [{np.percentile(d, 2.5):+.2f}, {np.percentile(d, 97.5):+.2f}] | rate at the J-optimum {[round(r[4], 2) for r in res]}", flush=True)
