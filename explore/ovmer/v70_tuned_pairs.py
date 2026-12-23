"""BALANCE and Clip-F, each with its hyperparameter selected on the evaluated benchmark and run, and the single-answer variant (2026-12-23). Step 1 (cell): per-clip
precision and recall of the predictions, stored in the scratchpad only. Step 2 (join): paired differences with 95% intervals, 2,000 resamples of the clips; the runs of a
backbone share the resamples and are averaged. Aggregate output only.
Usage: python -I v70_tuned_pairs.py cell INDEX SPEC.json BETA_DIR OUT_DIR | join OUT_DIR OUT.json"""
import glob, json, os, sys
import numpy as np
SP = "/tmp/claude-0/s/963531029021/scratchpad"
BETAS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0]

def cell(idx, SPEC, BD, OD):
    sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
    import v40_balance_paper as B, v25_analyses as V
    from ew_metric import WHEELS
    from p13_mbr import parse
    from p16_density import Fast, construct_beta
    V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); F = Fast(ew, GT); one = np.ones(len(keys)); B.init(); res = [B.enum(Xs[k]) for k in keys]
    f = f"{BD}/r_{idx}.json"
    if os.path.exists(f): g = json.load(open(f))["grid"]
    else:
        fr = json.load(open("/home/user/icme/paper/inner_crowd/data/frontier.json"))[{"7B": "Qwen2.5-Omni-7B", "MC": "MiniCPM-o-2.6"}[name.split("/")[0]]][name.split("/")[1]]["CLIPF"]; assert len(fr) == len(BETAS); g = {str(b): [e, w] for b, (w, e) in zip(BETAS, fr)}  # stored as (words, EW-F) in the order of the grid of v47
    beta = max(g, key=lambda q: g[q][0]); el = {l: Fast.f(F.pr([r[1][l] for r in res]), one) for l in B.LAMS}; lam = max(el, key=el.get); sel = []
    for k in keys:
        S = Xs[k]; refs = [V.G_.masks(s) for s in S]; C = [[x for x in s if ew.in_vocab(x)] for s in list(S) + [parse(X[k].get("greedy") or "")]]; sc = [float(np.sum(sum(B.CCm.stats(refs, V.G_.masks(y))[:2]))) if y else -1. for y in C]; sel.append(C[int(np.argmax(sc))])
    P = {"bal": [r[1][1.0] for r in res], "bal_t": [r[1][lam] for r in res], "clip_t": [construct_beta(Xs[k], [], ew, F, float(beta), n_cand=12, kmax=6) for k in keys], "sel": sel}; memo = {}
    def gg(ys, w):
        o = set()
        for x in ys:
            if (x, w) not in memo: memo[x, w] = frozenset(ew.groups([x], w, "level1"))
            o |= memo[x, w]
        return o
    R = [[gg(y, w) for w in WHEELS] for y in GT]; out = dict(ok=np.array([[bool(r) for r in x] for x in R]), keys=np.array(keys))
    for m, Y in P.items():
        Q = [[gg(y or [], w) for w in WHEELS] for y in Y]; out[m + "_p"] = np.array([[len(q & r) / len(q) if q else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)]); out[m + "_r"] = np.array([[len(q & r) / len(r) if r else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)]); out[m + "_n"] = np.array([len(y or []) for y in Y])
    np.savez(f"{OD}/{name.replace('/', '__')}.npz", **out); print(name, "beta", beta, "lambda", lam, "| EW-F", {m: round(float(Fast.f(F.pr(Y), one)), 2) for m, Y in P.items()}, flush=True)

def join(OD, OUT):
    G = {}
    for p in sorted(glob.glob(f"{OD}/*.npz")): b, d, _ = os.path.basename(p)[:-4].split("__"); G.setdefault((b, d), []).append(np.load(p, allow_pickle=False))
    o = {}; c3 = lambda v: [round(float(v[-1]), 2), *[round(float(x), 2) for x in np.percentile(v[:-1], [2.5, 97.5])]]
    for (b, d), Z in G.items():
        K = [list(z["keys"]) for z in Z]; common = sorted(set(K[0]).intersection(*K[1:])) if len(K) > 1 else K[0]; ix = [[k.index(x) for x in common] for k in K]; n = len(common); rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)] + [np.ones(n)]).astype(float)
        def E(m):
            t = 0
            for z, i in zip(Z, ix): ok = z["ok"][i]; D = W @ ok; a, q = (W @ (z[m + "_p"][i] * ok)) / D, (W @ (z[m + "_r"][i] * ok)) / D; t = t + 100 * (2 * a * q / np.maximum(a + q, 1e-12)).mean(1)
            return t / len(Z)
        e = {m: E(m) for m in ("bal", "bal_t", "clip_t", "sel")}; o[f"{b}/{d}"] = dict(runs=len(Z), n=n, tuned=c3(e["bal_t"] - e["clip_t"]), free_minus_clip_t=c3(e["bal"] - e["clip_t"]), single=c3(e["bal"] - e["sel"]), ewf={m: round(float(v[-1]), 2) for m, v in e.items()}); print(b, d, o[f"{b}/{d}"])
    json.dump(o, open(OUT, "w"), indent=0)

if __name__ == "__main__":
    if sys.argv[1] == "cell": cell(int(sys.argv[2]), *sys.argv[3:6])
    else: join(*sys.argv[2:4])
