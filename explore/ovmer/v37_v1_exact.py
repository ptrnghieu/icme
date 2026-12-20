"""Exploratory: V1 variants. Objective per clip:
  V1        mean over wheels with M_iw > 0 of (P_iw + R_iw) / M_iw   (as in v36; per-clip normalisation)
  V1-exact  sum over wheels of (P_iw + R_iw)                         (first-order term with equal wheel weights c_w)
Search: 'local' = add/remove from CONSTRUCT's set (as v36); 'exact' = every subset of at most 6 distinct five-wheel signatures of
CONSTRUCT's pool (top-12 words). Omni-7B, notebook 40 runs 2 and 3; labels only for scoring. Usage: python -I v1exact.py SP OUT.json"""
import itertools, json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.path.insert(0, "/tmp/claude-0/s/963531029021/scratchpad/a18")
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1] + [ARGS[0], "/dev/null"]
import clipadapt as CA
import v25_analyses as V
import v31_corpus_construct as CCm
from p16_density import Fast
from t3_score import construct_cell, K_MAX

SP, OUT = ARGS


def objs(refs, words, cm):
    P, R, M = CCm.stats(refs, CCm.masks_of([x for x in words if x in cm], cm)); ok = M > 1e-12
    v1 = float(np.mean((P[ok] + R[ok]) / M[ok])) if ok.any() else 0.0
    return v1, float(np.sum(P + R))


def local(C, refs, cands, cm, k):
    cur = [x for x in C if x in cm]; val = objs(refs, cur, cm)[k]
    while True:
        moves = [cur + [x] for x in cands if x not in cur and len(cur) < K_MAX] + [[y for y in cur if y != x] for x in cur if len(cur) > 1]
        best = max(((objs(refs, m, cm)[k], m) for m in moves), default=None, key=lambda z: z[0])
        if best is None or best[0] <= val + 1e-12:
            return cur
        val, cur = best


def exact(refs, cands, cm, k):
    rep = {}
    for x in cands:
        rep.setdefault(tuple(cm[x]), x)
    reps = list(rep.values()); best = (-1.0, reps[:1])
    for r in range(1, min(K_MAX, len(reps)) + 1):
        for comb in itertools.combinations(reps, r):
            v = objs(refs, list(comb), cm)[k]
            if v > best[0] + 1e-12:
                best = (v, list(comb))
    return best[1]


def one(S):
    C = construct_cell(S, [], V.G_, V.EW_)
    refs, cands, cm = CCm.clip_struct(S); cm.update({x: V.G_.mask(x) for x in C if x not in cm})
    if not cands:
        return C, C, C, C, C
    return C, local(C, refs, cands, cm, 0), local(C, refs, cands, cm, 1), exact(refs, cands, cm, 0), exact(refs, cands, cm, 1)


NAMES = ("C", "V1-local", "V1exact-local", "V1-exhaustive", "V1exact-exhaustive")


def main():
    CA.init(SP); res = {}
    for tag in ("O7r2", "O7r3"):
        for ds in CA.SRC:
            keys, Xs, GT = CA.load(ds, tag)
            with Pool(4, initializer=CA.init, initargs=(SP,)) as P:
                out = P.map(one, [Xs[k] for k in keys], chunksize=8)
            fast = Fast(V.EW_, GT); n = len(keys); one_ = np.ones(n)
            PR = {m: fast.pr([o[i] for o in out]) for i, m in enumerate(NAMES)}
            rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(1000)]
            r = {"n": n}
            for i, m in enumerate(NAMES):
                e = Fast.f(PR[m], one_); r[m] = dict(ew=e, words=float(np.mean([len(o[i]) for o in out])))
                if m != "C":
                    d = [Fast.f(PR[m], w) - Fast.f(PR["C"], w) for w in BW]
                    r[m]["diff"] = (e - r["C"]["ew"], *map(float, np.percentile(d, [2.5, 97.5])))
            res[f"{tag}/{ds}"] = r; print(tag, ds, json.dumps(r, default=float), flush=True)
    json.dump(res, open(OUT, "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
