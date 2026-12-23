"""Check of the paper's claims, scores (aggregate only; 2026-12-23). Per cell: EW-F at level 1 (paper), level 2 and their mean (ranking score of the MER2025 challenge) for the
label-free decoders, decisions unchanged (level-1 objective); chance-corrected level-1 score (S-C)/(100-C), C = exact expectation when predictions are
paired with the references of random clips. Paired bootstrap 1,000, seed 7. Predictions are cached in the scratchpad (MER-derived, never committed).
Usage: python -I v53_claims_scores.py CELL_INDEX SPEC.json"""
import json, os, pickle, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC = sys.argv[2]; tag = os.path.basename(SPEC)[:-5]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
from multiprocessing import Pool
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS
from p13_mbr import parse, decode as dec

def main():
    V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys)
    pk = f"{SP}/claims/preds_{idx}_{tag}.pkl"
    if os.path.exists(pk): pred = pickle.load(open(pk, "rb"))
    else:
        with Pool(2, initializer=B.init) as P: res = P.map(B.enum, [Xs[k] for k in keys], chunksize=8)
        pred = {"GREEDY": [parse(X[k].get("greedy") or "") for k in keys], "CLIP-F": [r[0] for r in res], "BALANCE": [r[1][1.0] for r in res]}
        for k in keys:
            d = dec({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
            for m in ("TOPK", "VOTE", "MBR"): pred.setdefault(m, []).append(d[m])
        pickle.dump(pred, open(pk, "wb"))
    rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(1000)] + [np.ones(n)]).astype(float)
    memo = {}
    def G(x, w, lv):
        if (x, w, lv) not in memo: memo[x, w, lv] = frozenset(ew.groups([x], w, lv))
        return memo[x, w, lv]
    f = lambda x, y: 2 * x * y / np.maximum(x + y, 1e-12)
    S = {lv: {} for lv in ("level1", "level2")}; C = {}
    for lv in S:
        for m, Y in pred.items():
            s = np.zeros(1001); c = np.zeros(1001)
            for w in WHEELS:
                Q = [set().union(*[G(x, w, lv) for x in y]) if y else set() for y in Y]; R = [set().union(*[G(x, w, lv) for x in g]) if g else set() for g in GT]
                ix = {a: b for b, a in enumerate(sorted(set().union(*Q, *R)))}; q = np.zeros((n, len(ix))); r = np.zeros((n, len(ix)))
                for i in range(n):
                    for a in Q[i]: q[i, ix[a]] = 1
                    for a in R[i]: r[i, ix[a]] = 1
                qp = q / np.maximum(q.sum(1), 1)[:, None]; rr = r / np.maximum(r.sum(1), 1)[:, None]; wr = W * (r.sum(1) > 0); d = wr.sum(1)
                s += 20 * f(((qp * r).sum(1) * wr).sum(1) / d, ((q * rr).sum(1) * wr).sum(1) / d)
                if lv == "level1":
                    c += 20 * f(((W @ qp / W.sum(1)[:, None]) * (wr @ r / d[:, None])).sum(1), ((W @ q / W.sum(1)[:, None]) * (wr @ rr / d[:, None])).sum(1))
            S[lv][m] = s
            if lv == "level1": C[m] = c
    A = {m: (S["level1"][m] + S["level2"][m]) / 2 for m in pred}; K = {m: 100 * (S["level1"][m] - C[m]) / (100 - C[m]) for m in pred}
    r2 = lambda v: [round(float(v[-1]), 2), *[round(float(x), 2) for x in np.percentile(v[:-1], [2.5, 97.5])]]
    out = dict(name=name, n=n, **{lab_: {m: round(float(T[m][-1]), 2) for m in pred} for lab_, T in (("S1", S["level1"]), ("S2", S["level2"]), ("Avg", A), ("chance", C), ("kappa", K))},
               diff={f"BALANCE-{b}": dict(S1=r2(S["level1"]["BALANCE"] - S["level1"][b]), S2=r2(S["level2"]["BALANCE"] - S["level2"][b]), Avg=r2(A["BALANCE"] - A[b]),
                     minus_chance=r2((S["level1"]["BALANCE"] - C["BALANCE"]) - (S["level1"][b] - C[b])), kappa=r2(K["BALANCE"] - K[b])) for b in ("GREEDY", "MBR", "CLIP-F")})
    json.dump(out, open(f"{SP}/claims/audit2_{idx}_{tag}.json", "w"), indent=1); print("done", name, flush=True)

if __name__ == "__main__":
    main()
