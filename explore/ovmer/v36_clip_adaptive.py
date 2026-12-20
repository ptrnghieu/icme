"""Exploratory (CPU, no prereg, not a paper result): clip-level CONSTRUCT variants without labels or tuned constants.
V1  per clip, maximise the linearised corpus contribution mean_w (E[P_w] + E[R_w]) / M_w (F1 linearised at P = R), local search
    (add / remove one word) from CONSTRUCT's set over CONSTRUCT's pool (top-12 words, at most 6).
V2  marginal expected F (item 02) with Jeffreys-smoothed group probabilities (k + 1/2) / (n + 1), every group of the wheel included.
V3  fixed point beta_i = E[P_i] / E[R_i] of the clip's own CONSTRUCT-beta solution (start beta 1, at most 10 iterations).
Omni-7B, notebook 40 runs 2 and 3; references (items files) used only for scoring. Usage: python -I clipadapt.py SP OUT.json"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
import v25_analyses as V
import v31_corpus_construct as CCm
from p16_density import Fast, construct_beta
from t3_score import construct_cell, K_MAX
from v23_baselines import GW, support, pool, greedy, pb
from v2_score import best_by_key
from p13_mbr import parse
from ew_metric import WHEELS

SP, OUT = sys.argv[1], sys.argv[2]
U1, U2 = f"{SP}/up_161a7eab", f"{SP}/up_209613b9"
SRC = {"MER2025-FG": (f"{U1}/results-4", "A"), "OV-MERD+": (f"{U1}/results-2", "B"),
       "MER2026-FG": (f"{U2}/results", "D"), "EmoS-MELD": (f"{U2}/results-2", "C")}
_FD = _GW = _UNIV = None


def init(sp):
    global _FD, _GW, _UNIV
    V.init(sp); _FD = Fast(V.EW_, [["happy"]]); _GW = GW(V.EW_)
    _UNIV = [set(V.EW_.wm[w]["level1"].values()) for w in WHEELS]


def pr_of(refs, words, cm):
    P, R, M = CCm.stats(refs, CCm.masks_of([x for x in words if x in cm], cm))
    ok = M > 1e-12
    return (float(np.mean(P[ok] / M[ok])), float(np.mean(R[ok] / M[ok]))) if ok.any() else (0.0, 0.0)


def v1(S, C):
    refs, cands, cm = CCm.clip_struct(S); cm.update({x: V.G_.mask(x) for x in C if x not in cm})
    J = lambda ws: sum(pr_of(refs, ws, cm))  # noqa: E731
    cur = [x for x in C if x in cm]; val = J(cur)
    while True:
        moves = [cur + [x] for x in cands if x not in cur and len(cur) < K_MAX] + [[y for y in cur if y != x] for x in cur if len(cur) > 1]
        best = max(((J(m), m) for m in moves), default=None, key=lambda z: z[0])
        if best is None or best[0] <= val + 1e-12:
            return cur
        val, cur = best


def v2(S):
    sup, ne = support(S, _GW)
    if not ne:
        return []
    n = len(ne)
    sm = [{g: (sup[w].get(g, 0.0) * n + 0.5) / (n + 1) for g in _UNIV[w]} for w in range(len(WHEELS))]
    cands, _ = pool(S, V.EW_)

    def util(Y):
        num = den = 0.0
        for w in range(len(WHEELS)):
            Q = set().union(*[_GW(x)[w] for x in Y]); a = len(Q)
            pin = [sm[w][g] for g in Q if g in sm[w]]; pout = [p for g, p in sm[w].items() if g not in Q]
            dx, dz = pb(pin), pb(pout); pne = 1 - dx[0] * dz[0]
            if pne <= 1e-12:
                continue
            e = 0.0
            if a:
                for x in range(1, len(dx)):
                    for z in range(len(dz)):
                        e += dx[x] * dz[z] * 2 * x / (a + x + z)
            num += e; den += pne
        return num / den if den else 0.0
    return greedy(cands, util)


def v3(S):
    refs, cands, cm = CCm.clip_struct(S); b = 1.0; Y = None
    for _ in range(10):
        Yn = construct_beta(S, [], V.EW_, _FD, b, n_cand=12, kmax=K_MAX)
        cm.update({x: V.G_.mask(x) for x in Yn if x not in cm})
        p, r = pr_of(refs, Yn, cm); bn = float(np.clip(p / r, 0.25, 4.0)) if r > 0 else b
        if Y is not None and sorted(Yn) == sorted(Y) and abs(bn - b) < 0.01:
            break
        Y, b = Yn, bn
    return Yn, b


def one(S):
    C = construct_cell(S, [], V.G_, V.EW_)
    y3, b3 = v3(S)
    return C, v1(S, C), v2(S), y3, b3


def load(ds, tag):
    d, N = SRC[ds]
    it = {json.loads(l)["key"]: json.loads(l) for l in open(f"{d}/items_v27_{N}.jsonl")}
    X = {k: r for k, r in best_by_key(f"{d}/labels_{tag}_{N}.jsonl").items() if len(r["samples"]) >= 16 and k in it}
    keys = sorted(k for k in X if it[k].get("gt"))
    return keys, {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}, [it[k]["gt"] for k in keys]


def main():
    init(SP); res = {}
    for tag in ("O7r2", "O7r3"):
        for ds in SRC:
            keys, Xs, GT = load(ds, tag)
            with Pool(4, initializer=init, initargs=(SP,)) as P:
                out = P.map(one, [Xs[k] for k in keys], chunksize=8)
            fast = Fast(V.EW_, GT); n = len(keys); one_ = np.ones(n)
            PR = {m: fast.pr([o[i] for o in out]) for i, m in enumerate(("C", "V1", "V2", "V3"))}
            rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(1000)]
            r = {"n": n}
            for i, m in enumerate(("C", "V1", "V2", "V3")):
                e = Fast.f(PR[m], one_); r[m] = dict(ew=e, words=float(np.mean([len(o[i]) for o in out])))
                if m != "C":
                    d = [Fast.f(PR[m], w) - Fast.f(PR["C"], w) for w in BW]
                    r[m]["diff"] = (e - r["C"]["ew"], *map(float, np.percentile(d, [2.5, 97.5])))
                    r[m]["changed"] = float(np.mean([sorted(o[i]) != sorted(o[0]) for o in out]))
            bs = np.array([o[4] for o in out]); r["V3"]["beta_quantiles"] = [float(x) for x in np.percentile(bs, [10, 50, 90])]
            res[f"{tag}/{ds}"] = r
            print(tag, ds, json.dumps(r, default=float), flush=True)
    json.dump(res, open(OUT, "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
