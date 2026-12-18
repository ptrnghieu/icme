"""Exploratory: count vs identity decomposition of the oracle gap (post hoc, descriptive; aggregate only)."""
import sys, json, itertools
sys.path.insert(0, "/home/user/icme/explore/ovmer")
from collections import Counter
from multiprocessing import Pool
import numpy as np
import v25_analyses as V
from p13_mbr import parse
from t3_score import construct_cell, util

def subset_best(sigs, score, sizes):
    best = (-1.0, ())
    for r in sizes:
        if r < 1 or r > len(sigs): continue
        for comb in itertools.combinations(range(len(sigs)), r):
            ym = [0] * 5
            for c in comb: ym = [a | b for a, b in zip(ym, sigs[c])]
            v = score(ym)
            if v > best[0] + 1e-12: best = (v, comb)
    return best

def clip(args):
    S, greedy, gt = args
    EW_, G_ = V.EW_, V.G_
    pool = V.pool_of(S, greedy); pool += [x for x in dict.fromkeys(x for s in S for x in s) if EW_.in_vocab(x) and x not in pool]
    rep = {}
    for x in pool: rep.setdefault(V.sig5([x]), x)
    sigs = list(rep)
    sup = [sum(1 for s in S if any(V.sig5([w]) == g for w in s if EW_.in_vocab(w))) for g in sigs]
    gm = G_.masks(gt); sc = lambda ym: util(ym, [v.bit_count() for v in ym], gm)
    C = construct_cell(S, [], G_, EW_); csig = set(V.sig5([w]) for w in C if EW_.in_vocab(w))
    fo, oc = subset_best(sigs, sc, range(1, min(V.K_MAX, len(sigs)) + 1))
    osig = set(sigs[c] for c in oc); k = len(osig)
    order = sorted(range(len(sigs)), key=lambda i: (-sup[i], i))
    topk = [rep[sigs[i]] for i in order[:k]]
    kc = len(csig)
    fi, ic = subset_best(sigs, sc, [kc])   # perfect identity at CONSTRUCT's count
    ident = [rep[sigs[c]] for c in ic]
    rank = {i: r for r, i in enumerate(order)}
    o_sup = [sup[sigs.index(g)] for g in osig]; o_rank = [rank[sigs.index(g)] for g in osig]
    extra = [sup[sigs.index(g)] for g in csig - osig if g in sigs]; miss = [sup[sigs.index(g)] for g in osig - csig]
    return dict(o_con=[rep[g] for g in osig], topk=topk, ident=ident, C=C, k=k, kc=kc, o_sup=o_sup, o_rank=o_rank, extra=extra, miss=miss,
                same=(csig == osig))

def main(sp, bb):
    V.init(sp)
    a4 = json.load(open(f"{sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{sp}/spec_v20b.json"))
    print(f"## {bb}")
    for ds in V.SETS:
        keys, X, Xs, GT = V.load_any(bb, ds, sp, spec_mc, a4)
        with Pool(4, initializer=V.init, initargs=(sp,)) as P:
            R = P.map(clip, [(Xs[q], parse(X[q].get("greedy") or ""), g) for q, g in zip(keys, GT)], chunksize=8)
        fast = V.Fast(V.EW_, GT); one = np.ones(len(keys)); ew = lambda L: V.Fast.f(fast.pr(L), one)
        e = {m: ew([r[m] for r in R]) for m in ("C", "topk", "ident", "o_con")}
        osup = np.concatenate([r["o_sup"] for r in R]); orank = np.concatenate([r["o_rank"] for r in R])
        ex = np.concatenate([r["extra"] for r in R] or [[]]); mi = np.concatenate([r["miss"] for r in R] or [[]])
        out = dict(ds=ds, ew=e, k_or=float(np.mean([r["k"] for r in R])), k_c=float(np.mean([r["kc"] for r in R])),
                   same=float(np.mean([r["same"] for r in R])),
                   o_sup_mean=float(osup.mean()), o_sup_le2=float((osup <= 2).mean()), o_sup_ge8=float((osup >= 8).mean()),
                   o_rank_top=float((orank < np.array(0)+999).mean()), o_rank_gt_k=None,
                   extra_n=float(np.mean([len(r["extra"]) for r in R])), extra_sup=float(ex.mean()) if len(ex) else 0,
                   extra_ge8=float((ex >= 8).mean()) if len(ex) else 0,
                   miss_n=float(np.mean([len(r["miss"]) for r in R])), miss_sup=float(mi.mean()) if len(mi) else 0,
                   miss_le2=float((mi <= 2).mean()) if len(mi) else 0)
        # oracle emotions outside the top-k by support (k = oracle size)
        out["o_out_topk"] = float(np.mean([np.mean([rk >= r["k"] for rk in r["o_rank"]]) for r in R if r["k"]]))
        print(json.dumps(out), flush=True)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
