"""Check of the paper's claims, agreement of the answers (aggregate only; 2026-12-23; not in the paper).
1. Input-dependent part of EW-F: score minus the score of the same predictions paired with references of random clips (exact expectation of the
   averaged precision and recall over all clip pairs). 2. Agreement of the 16 answers on words and on groups, within a clip and between clips.
Usage: python -I v53_claims_agreement.py CELL_INDEX  (row of SPEC)"""
import json, sys, itertools
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC = sys.argv[2]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
from multiprocessing import Pool
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS
from p13_mbr import parse, decode as dec
from p16_density import Fast

def main():
    V.init(SP); ew = V.EW_; name, ds, lab, it = [r for r in json.load(open(SPEC))][idx]
    keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys); fast = Fast(ew, GT); one = np.ones(n)
    with Pool(2, initializer=B.init) as P: res = P.map(B.enum, [Xs[k] for k in keys], chunksize=8)
    pred = {"GREEDY": [parse(X[k].get("greedy") or "") for k in keys], "MBR": [], "CLIP-F": [r[0] for r in res], "BALANCE": [r[1][1.0] for r in res]}
    for k in keys: pred["MBR"].append(dec({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)["MBR"])
    rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(1000)] + [one]).astype(float)
    S, C = {}, {}
    for m, Y in pred.items():
        s = np.zeros(1001); c = np.zeros(1001)
        for j, w in enumerate(WHEELS):
            Q = [set().union(*[fast.grp(x, w) for x in y]) if y else set() for y in Y]; R = [fast.G[i][j] for i in range(n)]
            g = sorted(set().union(*Q, *R)); ix = {a: b for b, a in enumerate(g)}
            q = np.zeros((n, len(g))); r = np.zeros((n, len(g)))
            for i in range(n):
                for a in Q[i]: q[i, ix[a]] = 1
                for a in R[i]: r[i, ix[a]] = 1
            nq, nr = q.sum(1), r.sum(1); has = (nr > 0).astype(float); qp = q / np.maximum(nq, 1)[:, None]; rr = r / np.maximum(nr, 1)[:, None]
            wr = W * has; d = wr.sum(1)
            p1 = ((qp * r).sum(1) * wr).sum(1) / d; r1 = ((q * rr).sum(1) * wr).sum(1) / d
            # random pairing: predictions weighted by W (over all clips), references by W on clips with a group
            a = W @ qp / W.sum(1)[:, None]; b = wr @ r / d[:, None]; p2 = (a * b).sum(1)
            a = W @ q / W.sum(1)[:, None]; b = wr @ rr / d[:, None]; r2 = (a * b).sum(1)
            f = lambda x, y: 2 * x * y / np.maximum(x + y, 1e-12)
            s += f(p1, r1) * 20; c += f(p2, r2) * 20
        S[m], C[m] = s, c
    out = dict(name=name, ds=ds, n=n, S={m: round(S[m][-1], 2) for m in S}, chance={m: round(C[m][-1], 2) for m in S}, words={m: round(float(np.mean([len(y) for y in Y])), 2) for m, Y in pred.items()})
    for a, b in (("BALANCE", "GREEDY"), ("BALANCE", "MBR"), ("BALANCE", "CLIP-F"), ("MBR", "GREEDY")):
        t = S[a] - S[b]; u = (S[a] - C[a]) - (S[b] - C[b])
        out[f"{a}-{b}"] = dict(total=[round(float(x), 2) for x in (t[-1], *np.percentile(t[:-1], [2.5, 97.5]))], input_dependent=[round(float(x), 2) for x in (u[-1], *np.percentile(u[:-1], [2.5, 97.5]))])
    # agreement of answers
    jac = lambda a, b: len(a & b) / len(a | b) if a | b else None
    sw = [[frozenset(x.lower() for x in s) for s in Xs[k]] for k in keys]
    sg = [[[frozenset(set().union(*[fast.grp(x, w) for x in s]) if s else ()) for s in Xs[k]] for k in keys] for w in WHEELS]
    def within(M):
        v, sh = [], []
        for A in M:
            z = [jac(a, b) for a, b in itertools.combinations(A, 2) if a and b]
            if z: v.append(np.mean(z)); sh.append(np.mean([x > 0 for x in z]))
        return float(np.mean(v)), float(np.mean(sh))
    r2 = np.random.default_rng(3)
    def between(M, k=20000):
        i = r2.integers(0, n, k); j = r2.integers(0, n, k); a = r2.integers(0, 16, k); b = r2.integers(0, 16, k)
        z = [jac(M[p][x], M[q][y]) for p, q, x, y in zip(i, j, a, b) if p != q and M[p][x] and M[q][y]]
        return float(np.mean(z)), float(np.mean([x > 0 for x in z]))
    top = lambda M: float(np.mean([max(sum(g in a for a in A) for g in set().union(*A)) / max(1, sum(bool(a) for a in A)) for A in M if set().union(*A)]))
    out["agree"] = dict(words=dict(jaccard=within(sw)[0], share_any=within(sw)[1], chance_jaccard=between(sw)[0], chance_any=between(sw)[1], top_support=top(sw)),
                        groups={k: float(np.mean([f[i] for f in F])) for k, F, i in (("jaccard", [within(M) for M in sg], 0), ("share_any", [within(M) for M in sg], 1), ("chance_jaccard", [between(M) for M in sg], 0), ("chance_any", [between(M) for M in sg], 1))} | dict(top_support=float(np.mean([top(M) for M in sg]))))
    json.dump(out, open(f"{SP}/claims/audit_{idx}_{SPEC.split('/')[-1][:-5]}.json", "w"), indent=1); print("done", name, flush=True)

if __name__ == "__main__":
    main()
