"""Analyses reported in the Analysis section of the F1 paper (2026-12-22), all on the five wheels of the metric; aggregate output only.
For each run (first sampling run of Qwen2.5-Omni-7B and MiniCPM-o-2.6, four sets):
 A agreement: units = (clip, wheel, candidate word); a word is correct on a wheel if its group is in the reference. AUROC of group and
   word frequency, reliability in 10 bins, ECE (definitions of v25_analyses.part_rq1); coverage of reference words / groups by 16 answers.
 B disagreement: entropy of the answers' group votes, mean over the five wheels; by quintile: per-clip F of BALANCE and words predicted by
   BALANCE and Clip-F; Spearman(entropy, per-clip F).
 C novel sets: five-wheel signature equal to no answer; share and per-clip gain over MBR by diversity quintile (v40 definitions).
 D sensitivity of BALANCE to K and M (exhaustive search); share of clips with more than 12 distinct sampled words and with six-word outputs.
Usage: python -I v48_paper_analyses.py SP SPEC.json OUT.json NAME [NAME ...]"""
import itertools, json, sys
from functools import lru_cache
from multiprocessing import Pool
import numpy as np

sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, OUT = sys.argv[1:4]; NAMES = sys.argv[4:]
import v25_analyses as V  # noqa: E402
from ew_metric import WHEELS  # noqa: E402
from p13_mbr import parse, decode as p13_decode  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import construct_cell  # noqa: E402
from v2_score import best_by_key  # noqa: E402

GRID = [(12, 6), (4, 6), (8, 6), (16, 6), (12, 2), (12, 3), (12, 4), (12, 8)]


def init():
    V.init(SP)


@lru_cache(None)
def subsets(m, M):
    """Subsets of size 1..M of m items in enumeration order, as rows of indices padded with m (an empty mask)."""
    S = [c + (m,) * (M - len(c)) for r in range(1, min(M, m) + 1) for c in itertools.combinations(range(m), r)]
    return np.array(S, dtype=np.int64)


def balance(S, K, M):
    G, ew = V.G_, V.EW_; cnt = {}
    for s in S:
        for x in set(s):
            cnt[x] = cnt.get(x, 0) + 1
    cands = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)][:K]
    if not cands:
        return []
    rep = {}
    for x in cands:
        rep.setdefault(tuple(G.mask(x)), x)
    sig = np.array([list(t) for t in rep] + [[0] * 5], dtype=np.int64); words = list(rep.values()); idx = subsets(len(words), M)
    um = np.bitwise_or.reduce(sig[idx], axis=1)  # subsets x wheels
    ny = np.bitwise_count(um).astype(float); val = np.zeros(len(um))
    for s in S:
        sm = np.array(G.masks(s), dtype=np.int64); ns = np.bitwise_count(sm).astype(float)
        inter = np.bitwise_count(um & sm).astype(float); ok = ns > 0
        val += (np.where(ny > 0, inter / np.maximum(ny, 1), 0) * ok).sum(1) + (inter / np.maximum(ns, 1) * ok).sum(1)
    val /= len(S); b = int(np.flatnonzero(val >= val.max() - 1e-9)[0])
    return [words[i] for i in idx[b] if i < len(words)]


def clip(args):
    S, X = args
    d = p13_decode(X, V.EW_)
    return {"grid": [balance(S, K, M) for K, M in GRID], "clipf": construct_cell(S, [], V.G_, V.EW_), "mbr": d["MBR"],
            "vocab": len({x for s in S for x in s if V.EW_.in_vocab(x)})}


def entropy5(S):
    hs = []
    for w in WHEELS:
        cnt = {}
        for s in S:
            for g in V.EW_.groups(s, w):
                cnt[g] = cnt.get(g, 0) + 1
        v = np.array(list(cnt.values()), float); hs.append(float(-(v / v.sum() * np.log(v / v.sum())).sum()) if len(v) else 0.0)
    return float(np.mean(hs))


def main():
    V.init(SP); ew = V.EW_; out = {}
    for name, ds, lab, items in json.load(open(SPEC)):
        if name not in NAMES:
            continue
        it = {json.loads(l)["key"]: json.loads(l) for l in open(items)}
        X = {k: r for k, r in best_by_key(lab).items() if r.get("ds") == ds and len(r["samples"]) >= 16 and k in it}
        keys = sorted(k for k in X if it[k].get("gt")); GT = [it[k]["gt"] for k in keys]; n = len(keys)
        Xs = [[parse(t) for t in X[k]["samples"][:16]] for k in keys]
        with Pool(4, initializer=init) as P:
            R = P.map(clip, [(s, {"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}) for s, k in zip(Xs, keys)], chunksize=8)
        fast = Fast(ew, GT); one = np.ones(n); ewf = lambda Y: Fast.f(fast.pr(Y), one)  # noqa: E731
        B = [r["grid"][0] for r in R]; C = [r["clipf"] for r in R]; Mb = [r["mbr"] for r in R]
        row = dict(n=n, ewf_balance=ewf(B), ewf_clipf=ewf(C), ewf_mbr=ewf(Mb),
                   grid={f"K{K}_M{M}": ewf([r["grid"][i] for r in R]) for i, (K, M) in enumerate(GRID)},
                   vocab_gt12=float(np.mean([r["vocab"] > 12 for r in R])), size6=float(np.mean([len(y) == 6 for y in B])),
                   size_dist=[float(np.mean([len(y) == j for y in B])) for j in range(7)])
        # A agreement
        y, sg, sw = [], [], []; cw, cg = [], []
        for S0, g in zip(Xs, GT):
            U = {x for s in S0 for x in s}; gw = {x.lower().strip() for x in g}; c5 = V.cov5(U, g)
            cw.append(len(U & gw) / len(gw))
            if c5 is not None:
                cg.append(c5)
            S = [s for s in S0 if s]
            if not S:
                continue
            voc = sorted({x for s in S for x in s if ew.in_vocab(x)}); fw = {x: np.mean([x in s for s in S]) for x in voc}
            for w in WHEELS:
                g1 = ew.groups(g, w)
                if not g1:
                    continue
                s1 = [ew.groups(s, w) for s in S]
                for x in voc:
                    gx = ew.groups([x], w)
                    if gx:
                        y.append(int(bool(gx & g1))); sw.append(fw[x]); sg.append(np.mean([bool(gx & h) for h in s1]))
        y, sg, sw = map(np.array, (y, sg, sw)); b = np.minimum((sg * 10).astype(int), 9)
        rel = [[k / 10, int((b == k).sum()), float(sg[b == k].mean()), float(y[b == k].mean())] for k in range(10) if (b == k).any()]
        row["agree"] = dict(units=len(y), auroc_group=V.auroc(y, sg), auroc_word=V.auroc(y, sw), reliability=rel,
                            ece=float(sum(c * abs(m - o) for _, c, m, o in rel) / len(y)), base=float(y.mean()), cover_words=float(np.mean(cw)), cover_groups=float(np.mean(cg)))
        # B disagreement
        ent = np.array([entropy5(S) for S in Xs]); q = V.q5(ent); fb = np.array([ew.sample_f(g, z) for g, z in zip(GT, B)]); fm = np.array([ew.sample_f(g, z) for g, z in zip(GT, Mb)])
        nb = np.array([len(z) for z in B]); nc = np.array([len(z) for z in C])
        qm = lambda v, qq: [float(np.asarray(v)[qq == k].mean()) for k in range(5)]  # noqa: E731
        row["disagree"] = dict(spearman=V.spearman(ent, fb), f_by_q=qm(fb, q), words_balance=qm(nb, q), words_clipf=qm(nc, q), n_q=[int((q == k).sum()) for k in range(5)])
        # C novel sets
        sig = lambda Y: tuple(frozenset(ew.groups(Y, w)) for w in WHEELS)  # noqa: E731
        nov = np.array([all(sig(z) != sig(s) for s in S if s) for S, z in zip(Xs, B)]); div = []
        for S in Xs:
            ss = [sig(s) for s in S if s]; d = []
            for i in range(len(ss)):
                for j in range(i + 1, len(ss)):
                    inter = sum(len(u & v) for u, v in zip(ss[i], ss[j])); uni = sum(len(u | v) for u, v in zip(ss[i], ss[j]))
                    d.append(1 - inter / uni if uni else 0.0)
            div.append(float(np.mean(d)) if d else 0.0)
        dq = V.q5(div); hyb = [z if t else m for z, m, t in zip(B, Mb, nov)]
        row["novel"] = dict(share=float(nov.mean()), by_q=qm(nov, dq), gain_by_q=qm(fb - fm, dq), hybrid_minus_mbr=ewf(hyb) - row["ewf_mbr"], all=row["ewf_balance"] - row["ewf_mbr"])
        out[name] = row
        print(name, json.dumps(row), flush=True)
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
