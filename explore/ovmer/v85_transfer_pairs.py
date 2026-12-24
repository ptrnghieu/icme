"""BALANCE and CLIP-F, each with the hyperparameter that is best on average over the other two benchmarks (Tables tab:ratecost, data/clipf_beta_v68.json): paired differences with 95% intervals, runs share the resamples. Aggregates only.
Usage: python -I v85_transfer_pairs.py cell SP SPEC.json CELL LAMBDA BETA OUTDIR | join OUTDIR OUT.json"""
import glob, json, os, sys
import numpy as np
def cell(SP, SPEC, CELL, lam, beta, OD):
    sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.argv = ["x", SP, SPEC, "/dev/null"]
    import v40_balance_paper as B, v25_analyses as V
    sys.argv = ["v49", SP, SPEC, "", "", *CELL.split("/")[:2]]; import v49_checklist_balance as Q; Q.DS = CELL.split("/")[1]
    from p16_density import Fast, construct_beta
    V.init(SP); r = {x[0]: x for x in json.load(open(SPEC))}[CELL]; keys, X, Xs, GT = B.load(r[1], r[2], r[3]); F = Fast(V.EW_, GT); mk = lambda ys: np.array([list(V.G_.masks(y)) if y else [0] * 5 for y in ys], dtype=np.int64); bc = np.bitwise_count
    P = {"bal": [Q.balance(Xs[k]) for k in keys], "bal_t": [Q.balance(Xs[k], lam) for k in keys], "clip_t": [construct_beta(Xs[k], [], V.EW_, F, beta, n_cand=12, kmax=6) for k in keys]}; L = mk(GT); out = dict(ok=L > 0, keys=np.array(keys))
    for m, Y in P.items(): y = mk(Y); it = bc(y & L).astype(float); out[m + "_p"] = it / np.maximum(bc(y), 1); out[m + "_r"] = it / np.maximum(bc(L), 1)
    np.savez(f"{OD}/{CELL.replace('/', '__')}.npz", **out); print(CELL, lam, beta, {m: round(float(Fast.f(F.pr(Y), np.ones(len(keys)))), 2) for m, Y in P.items()}, flush=True)
def join(OD, OUT):
    G = {}; o = {}; av = {}
    for p in sorted(glob.glob(f"{OD}/*.npz")): b, d, _ = os.path.basename(p)[:-4].split("__"); G.setdefault((b, d), []).append(np.load(p))
    c = lambda v: [round(float(v[-1]), 2), *[round(float(x), 2) for x in np.percentile(v[:-1], [2.5, 97.5])]]
    for (b, d), Z in G.items():
        K = [list(z["keys"]) for z in Z]; com = sorted(set(K[0]).intersection(*K[1:])); ix = [[k.index(x) for x in com] for k in K]; n = len(com); rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)] + [np.ones(n)]).astype(float)
        def E(m):
            t = 0
            for z, i in zip(Z, ix): ok = z["ok"][i].astype(float); D = W @ ok; a, q = (W @ (z[m + "_p"][i] * ok)) / D, (W @ (z[m + "_r"][i] * ok)) / D; t = t + 100 * (2 * a * q / (a + q)).mean(1)
            return t / len(Z)
        e = {m: E(m) for m in ("bal", "bal_t", "clip_t")}; o[f"{b}/{d}"] = dict(runs=len(Z), n=n, transferred=c(e["bal_t"] - e["clip_t"]), free_minus_clip_t=c(e["bal"] - e["clip_t"]), ewf={m: round(float(v[-1]), 2) for m, v in e.items()}); av.setdefault(b, []).append(e)
    for b, v in av.items(): o[f"{b}/avg"] = dict(transferred=c(sum(x["bal_t"] - x["clip_t"] for x in v) / len(v)), free_minus_clip_t=c(sum(x["bal"] - x["clip_t"] for x in v) / len(v)), ewf={m: round(float(np.mean([x[m][-1] for x in v])), 2) for m in ("bal", "bal_t", "clip_t")})
    json.dump(o, open(OUT, "w"), indent=0); [print(k, v) for k, v in o.items()]
if __name__ == "__main__": cell(sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]) if sys.argv[1] == "cell" else join(*sys.argv[2:4])
