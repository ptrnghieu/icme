"""Exploratory (no prereg, not for paper results): surprisingly-popular style decoding.
Prior of an emotion = its mean support over the clips of a corpus (unlabeled). Score = support - lambda*prior.
Corpus prior: 'own' = same test set (transductive, no labels); 'loso' = the other three sets."""
import sys, json
sys.path.insert(0, "/home/user/icme/explore/ovmer")
from collections import defaultdict
from multiprocessing import Pool
import numpy as np
import v25_analyses as V
from t3_score import construct_cell
from v9_extra import auroc

LAMS = [0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0]

def wsig(x): return V.sig5([x])

def supports(S):
    S = [s for s in S if s]; n = max(len(S), 1); d = defaultdict(float)
    for s in S:
        for g in {wsig(x) for x in s if V.EW_.in_vocab(x)}: d[g] += 1 / n
    return d

def gsupports(S, w):
    S = [s for s in S if s]; n = max(len(S), 1); d = defaultdict(float)
    for s in S:
        for g in V.EW_.groups(s, w): d[g] += 1 / n
    return d

def dec(args):
    S, prior, lam = args
    bonus = {}
    for s in S:
        for x in s:
            if V.EW_.in_vocab(x): bonus[x] = -lam * prior.get(wsig(x), 0.0)
    return construct_cell(S, [], V.G_, V.EW_, bonus=bonus if lam else None)

def topk_swap(S, C, prior, mode):
    sup = supports(S); csig = {wsig(x) for x in C if V.EW_.in_vocab(x)}; k = len(csig)
    rep = {}
    for s in S:
        for x in s:
            if V.EW_.in_vocab(x): rep.setdefault(wsig(x), x)
    sc = {g: (v - prior.get(g, 0) if mode == "diff" else v / (prior.get(g, 0) + 0.02)) for g, v in sup.items()}
    top = sorted(sc, key=lambda g: (-sc[g], -sup[g]))[:k]
    return [rep[g] for g in top]

def main(sp, bb):
    V.init(sp); a4 = json.load(open(f"{sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{sp}/spec_v20b.json"))
    D = {ds: V.load_any(bb, ds, sp, spec_mc, a4) for ds in V.SETS}
    # priors over signatures and over (wheel, group)
    P, PG = {}, {}
    for ds, (keys, X, Xs, GT) in D.items():
        acc = defaultdict(float); accg = defaultdict(float)
        for q in keys:
            for g, v in supports(Xs[q]).items(): acc[g] += v
            for w in V.WHEELS:
                for g, v in gsupports(Xs[q], w).items(): accg[(w, g)] += v
        P[ds] = ({g: v / len(keys) for g, v in acc.items()}, len(keys)); PG[ds] = ({g: v / len(keys) for g, v in accg.items()}, len(keys))
    def loso(Pd, ds):
        tot = sum(n for d, (_, n) in Pd.items() if d != ds); acc = defaultdict(float)
        for d, (p, n) in Pd.items():
            if d == ds: continue
            for g, v in p.items(): acc[g] += v * n / tot
        return dict(acc)
    res = {}
    with Pool(4, initializer=V.init, initargs=(sp,)) as pool:
        for ds, (keys, X, Xs, GT) in D.items():
            r = {}
            # diagnostics (labels used only to measure): pooled and within-clip AUROC on (clip, wheel, group)
            for pn, pg in (("own", PG[ds][0]), ("loso", loso(PG, ds))):
                y, s0, s1, s2, wc = [], [], [], [], {"sup": [], "diff": [], "lift": []}
                for q, g in zip(keys, GT):
                    for w in V.WHEELS:
                        g1 = V.EW_.groups(g, w)
                        if not g1: continue
                        sup = gsupports(Xs[q], w)
                        if not sup: continue
                        yy = [int(k in g1) for k in sup]; a = [sup[k] for k in sup]; b = [sup[k] - pg.get((w, k), 0) for k in sup]
                        c = [sup[k] / (pg.get((w, k), 0) + 0.02) for k in sup]
                        y += yy; s0 += a; s1 += b; s2 += c
                        if 0 < sum(yy) < len(yy):
                            for nm, v in (("sup", a), ("diff", b), ("lift", c)): wc[nm].append(auroc(np.array(yy), np.array(v)))
                r[f"auroc_{pn}"] = dict(pooled_sup=auroc(np.array(y), np.array(s0)), pooled_diff=auroc(np.array(y), np.array(s1)), pooled_lift=auroc(np.array(y), np.array(s2)),
                                        within_sup=float(np.mean(wc["sup"])), within_diff=float(np.mean(wc["diff"])), within_lift=float(np.mean(wc["lift"])), n_within=len(wc["sup"]))
            fast = V.Fast(V.EW_, GT); one = np.ones(len(keys)); ew = lambda L: V.Fast.f(fast.pr(L), one)
            C = [construct_cell(Xs[q], [], V.G_, V.EW_) for q in keys]; r["CONSTRUCT"] = ew(C)
            for pn, pr in (("own", P[ds][0]), ("loso", loso(P, ds))):
                r[f"swap_diff_{pn}"] = ew([topk_swap(Xs[q], c, pr, "diff") for q, c in zip(keys, C)])
                r[f"swap_lift_{pn}"] = ew([topk_swap(Xs[q], c, pr, "lift") for q, c in zip(keys, C)])
                r[f"sup_topk"] = ew([topk_swap(Xs[q], c, {}, "diff") for q, c in zip(keys, C)])
                for lam in LAMS[1:]:
                    Y = pool.map(dec, [(Xs[q], pr, lam) for q in keys], chunksize=16)
                    r[f"spc_{pn}_{lam}"] = ew(Y); r[f"words_{pn}_{lam}"] = float(np.mean([len(y) for y in Y]))
            res[ds] = r; print(ds, json.dumps(r), flush=True)
    json.dump(res, open(f"{sp}/a14/sp_{bb}.json", "w"), indent=1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
