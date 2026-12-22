"""Checklist items (14/12) recomputed with BALANCE as the method (2026-12-22). Aggregate output only; every group statistic uses the five
wheels. One call = one backbone x set; run several in parallel.
 T  group Top-k / group majority (item 01), sampling runs given in the spec; paired 95% CI of BALANCE minus baseline (joint clip bootstrap).
 A  ablation (02, 04): word-level p + r (no wheel mapping); r under independent groups (Poisson-binomial); greedy search of the objective.
 F  LLM fusion (03), Omni-7B run 1, clips with every notebook-38 file.
 E  extraction configurations (09, 16): 16 descriptions x greedy extraction, greedy description x 16 extractions, no / 8-label limit.
 R  regret on the objective of BALANCE (10): U = mean over wheels of (p + r) / 2, x 100; space = subsets of <= 6 words of the 12 most
    frequent words plus the words of the best answer, so the best answer is inside the space; N = 2, 4, 8, 16 (one random subset per clip).
 O  human-reference oracles (11) and per-clip failure counts; relation of model gain and reference gain.
 I  agreement (07, 08): AUROC / ECE / reliability over unique groups, coverage by N, risk-coverage of the vote entropy.
 D  density (14, 17, 18): group counts, P / R / EW-F along lambda, k and tau, thinned references on the group level (15, MER2025-FG).
Usage: python -I v49_checklist_balance.py SP SPEC.json X38DIR OUT.json BB DS"""
import itertools, json, sys, time
from collections import Counter, defaultdict
from functools import lru_cache
import numpy as np

sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, X38, OUT, BB, DS = sys.argv[1:7]
import v25_analyses as V  # noqa: E402
from ew_metric import WHEELS  # noqa: E402
from p13_mbr import parse, decode as p13_decode  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import construct_cell  # noqa: E402
from v2_score import best_by_key  # noqa: E402
from v7_addendum4 import kofn, TAUS, mbr_pick  # noqa: E402
from v9_extra import auroc, spearman  # noqa: E402
from v23_baselines import GW, group_vote  # noqa: E402

LAM = [0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0]
TAG = {"MER2025-FG": "A", "OV-MERD+": "B", "EmoS-MELD": "C", "MER2026-FG": "D"}
bc = np.bitwise_count
V.init(SP); ew, G = V.EW_, V.G_; gw = GW(ew)


@lru_cache(None)
def subsets(m, M):
    return np.array([c + (m,) * (M - len(c)) for r in range(1, min(M, m) + 1) for c in itertools.combinations(range(m), r)], dtype=np.int64)


def ranked(S):
    cnt = Counter(x for s in S for x in set(s))
    return [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)]


def masks_of(words):
    return np.array([list(G.mask(x)) for x in words] + [[0] * 5], dtype=np.int64)


def pr(um, S):
    """Expected precision and recall per wheel of every row of group masks, averaged over all answers of S."""
    ny = bc(um).astype(float); p = np.zeros(um.shape); r = np.zeros(um.shape)
    for s in S:
        sm = np.array(G.masks(s), dtype=np.int64); ns = bc(sm).astype(float); inter = bc(um & sm).astype(float); ok = ns > 0
        p += np.where(ny > 0, inter / np.maximum(ny, 1), 0) * ok; r += inter / np.maximum(ns, 1) * ok
    return p / len(S), r / len(S)


def dedupe(cands):
    rep = {}
    for x in cands:
        rep.setdefault(tuple(G.mask(x)), x)
    return list(rep.values())


def first(val):
    return int(np.flatnonzero(val >= val.max() - 1e-9)[0])


def table(S, K=12, M=6, extra=()):
    w = dedupe(ranked(S)[:K] + [x for x in extra if ew.in_vocab(x)])
    if not w:
        return None
    idx = subsets(len(w), M); um = np.bitwise_or.reduce(masks_of(w)[idx], axis=1); p, r = pr(um, S)
    return w, idx, um, p.sum(1), r.sum(1)


def pick(T, val):
    b = first(val); return [T[0][i] for i in T[1][b] if i < len(T[0])]


def balance(S, lam=1.0):
    T = table(S); return pick(T, T[3] + lam * T[4]) if T else []


def U(Y, S):
    p, r = pr(np.array([G.masks(Y)], dtype=np.int64), S); return float((p + r).sum() / 10 * 100)


def greedy_search(S):
    w = dedupe(ranked(S)[:12]); cur, best = [], -1.0
    while w and len(cur) < 6:
        c = [(U(cur + [x], S), -i, x) for i, x in enumerate(w) if x not in cur]
        if not c or max(c)[0] <= best + 1e-9:
            break
        best, _, x = max(c); cur.append(x)
    return cur


def word_level(S):
    w = ranked(S)[:12]
    if not w:
        return []
    idx = subsets(len(w), 6); ref = [set(x for x in s if ew.in_vocab(x)) for s in S]; ref = [q for q in ref if q]
    inc = np.array([[x in q for q in ref] for x in w] + [[False] * len(ref)], float); inter = inc[idx].sum(1)
    val = (inter / (idx < len(w)).sum(1)[:, None] + inter / np.array([len(q) for q in ref])).mean(1)
    return [w[i] for i in idx[first(val)] if i < len(w)]


def pbin(ps):
    d = np.zeros(len(ps) + 1); d[0] = 1
    for q in ps:
        d[1:] = d[1:] * (1 - q) + d[:-1] * q; d[0] *= 1 - q
    return d


def independent(S):
    """p depends on the group shares only; r is replaced by its value when groups occur independently with these shares."""
    T = table(S)
    if not T:
        return []
    p = T[3]; r = np.zeros(len(p))
    for w in range(5):
        cnt = Counter(b for s in S for b in range(64) if (G.masks(s)[w] >> b) & 1); sh = {b: c / len(S) for b, c in cnt.items()}
        for b, q in sh.items():
            d = pbin([v for c, v in sh.items() if c != b]); r += ((T[2][:, w] >> b) & 1) * q * float((d / np.arange(1, len(d) + 1)).sum())
    return pick(T, p + r)


def clip_f(um, g):
    gm = np.array(G.masks(g), dtype=np.int64); ok = gm > 0; inter = bc(um & gm).astype(float)
    f = 2 * inter / np.maximum(bc(um) + bc(gm), 1); return (f * ok).sum(1) / max(ok.sum(), 1)


def oracle_set(S, g):
    gm = G.masks(g); w = [x for x in dedupe(ranked(S)) if any(a & b for a, b in zip(G.mask(x), gm))]
    if not w:
        return [], 0.0
    idx = subsets(len(w), 6 if len(w) <= 22 else 4); f = clip_f(np.bitwise_or.reduce(masks_of(w)[idx], axis=1), g); b = first(f)
    return [w[i] for i in idx[b] if i < len(w)], float(f[b])


def sig(Y):
    return tuple(G.masks(Y))


def ent5(S):
    hs = []
    for w in WHEELS:
        v = np.array(list(Counter(g for s in S for g in ew.groups(s, w)).values()), float)
        hs.append(float(-(v / v.sum() * np.log(v / v.sum())).sum()) if len(v) else 0.0)
    return float(np.mean(hs))


def load(lab, items):
    it = {json.loads(l)["key"]: json.loads(l) for l in open(items)}
    X = {k: r for k, r in best_by_key(lab).items() if r.get("ds") == DS and len(r["samples"]) >= 16 and k in it and it[k].get("gt")}
    keys = sorted(X); return keys, {k: parse(X[k].get("greedy") or "") for k in keys}, {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}, {k: it[k]["gt"] for k in keys}


def main():
    t0 = time.time(); out = {}
    runs = [r for r in json.load(open(SPEC)) if r[0].startswith(f"{BB}/{DS}/")]; L = [load(r[2], r[3]) for r in runs]
    say = lambda k: (print(BB, DS, k, json.dumps(out[k]), f"[{time.time() - t0:.0f}s]", flush=True), json.dump(out, open(OUT, "w"), indent=1))  # noqa: E731
    # ---- T
    common = sorted(set.intersection(*[set(l[0]) for l in L])); n = len(common); GT = [L[0][3][k] for k in common]; fast = Fast(ew, GT); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
    per = []
    for keys, Gr, Xs, _ in L:
        P = {"BALANCE": [balance(Xs[k]) for k in common], "GROUP-TOPK": [group_vote(Xs[k], ew, gw, "topk") for k in common], "GROUP-MAJ": [group_vote(Xs[k], ew, gw, "maj") for k in common]}
        PR = {m: fast.pr(v) for m, v in P.items()}
        per.append(dict(ewf={m: Fast.f(PR[m], one) for m in P}, words={m: float(np.mean([len(y) for y in v])) for m, v in P.items()}, BS={m: np.array([Fast.f(PR[m], w) for w in BW]) for m in P}))
    ms = ("BALANCE", "GROUP-TOPK", "GROUP-MAJ")
    out["T"] = dict(n=n, runs=[p["ewf"] for p in per], mean={m: float(np.mean([p["ewf"][m] for p in per])) for m in ms}, sd={m: float(np.std([p["ewf"][m] for p in per], ddof=1)) if len(per) > 1 else None for m in ms},
                    words={m: float(np.mean([p["words"][m] for p in per])) for m in ms},
                    ci={m: [float(np.mean([p["ewf"]["BALANCE"] - p["ewf"][m] for p in per])), *map(float, np.percentile(np.mean([p["BS"]["BALANCE"] - p["BS"][m] for p in per], 0), [2.5, 97.5]))] for m in ms[1:]})
    say("T")
    # ---- run 1 from here
    keys, Gr, Xs, gtd = L[0]; n = len(keys); GT = [gtd[k] for k in keys]; S_ = [Xs[k] for k in keys]; fast = Fast(ew, GT); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
    f = lambda Y: Fast.f(fast.pr(Y), one)  # noqa: E731

    def cmp(A, B, ff=None, bw=None, o=None):
        ff, bw, o = ff or fast, bw or BW, one if o is None else o; a, b = ff.pr(A), ff.pr(B); d = [Fast.f(a, w) - Fast.f(b, w) for w in bw]
        return [Fast.f(a, o) - Fast.f(b, o), *map(float, np.percentile(d, [2.5, 97.5]))]
    TB = [table(S) for S in S_]; pick_l = lambda lam: [pick(T, T[3] + lam * T[4]) if T else [] for T in TB]  # noqa: E731
    BL = {l_: pick_l(l_) for l_ in LAM}; B = BL[1.0]; Mb = [p13_decode({"greedy": ", ".join(Gr[k]), "samples": [", ".join(s) for s in Xs[k]]}, ew)["MBR"] for k in keys]
    ab = {"word": [word_level(S) for S in S_], "independent": [independent(S) for S in S_], "greedy_search": [greedy_search(S) for S in S_]}
    out["A"] = dict(balance=f(B), mbr=f(Mb), rows={m: dict(ewf=f(v), words=float(np.mean([len(y) for y in v])), same=float(np.mean([sig(a) == sig(b) for a, b in zip(v, B)])), diff=cmp(B, v)) for m, v in ab.items()}); say("A")
    # ---- F, E
    if BB == "7B":
        s = TAG[DS]; rd = lambda q: {json.loads(l)["key"]: json.loads(l) for l in open(f"{X38}/x38_{q}_{s}.jsonl") if json.loads(l).get("ok")}  # noqa: E731
        Fz = rd("fuse"); C = {q: rd(q) for q in ("greedyX", "k16", "old", "max8")}; ks = [k for k in keys if k in Fz and all(k in v for v in C.values())]
        fk = Fast(ew, [gtd[k] for k in ks]); o1 = np.ones(len(ks)); r2 = np.random.default_rng(7); bw = [np.bincount(r2.integers(0, len(ks), len(ks)), minlength=len(ks)).astype(float) for _ in range(2000)]
        pos = {k: i for i, k in enumerate(keys)}; bk = [B[pos[k]] for k in ks]; fu = [parse(Fz[k]["labels"]) for k in ks]
        out["F"] = dict(n=len(ks), ewf=Fast.f(fk.pr(fu), o1), balance=Fast.f(fk.pr(bk), o1), words=float(np.mean([len(y) for y in fu])), diff=cmp(bk, fu, fk, bw, o1), minus_mbr=cmp(fu, [Mb[pos[k]] for k in ks], fk, bw, o1)); say("F")
        E = {}
        for q in ("current", "greedyX", "k16", "old", "max8"):
            if q == "current":
                XS, g_ = [Xs[k] for k in ks], [Gr[k] for k in ks]
            elif q == "k16":
                XS, g_ = [[parse(x) for x in C[q][k]["samples_k"][0][:16]] for k in ks], [[] for k in ks]
            else:
                XS, g_ = [[parse(x) for x in C[q][k]["samples"][:16]] for k in ks], [parse(C[q][k].get("greedy") or "") for k in ks]
            Tq = [table(S) for S in XS]; bl = {l_: Fast.f(fk.pr([pick(T, T[3] + l_ * T[4]) if T else [] for T in Tq]), o1) for l_ in LAM}
            sg = [[sig(x) for x in S if x] for S in XS]; bq = [pick(T, T[3] + T[4]) if T else [] for T in Tq]; ans = [x for S in XS for x in S if x]
            cv = [V.cov5({x for s in S for x in s}, gtd[k]) for S, k in zip(XS, ks)]
            E[q] = dict(balance=bl[1.0], mbr=Fast.f(fk.pr([mbr_pick(S, g, G) for S, g in zip(XS, g_)]), o1), words=float(np.mean([len(x) for x in ans])), groups=float(np.mean([V.ng5(x) for x in ans])),
                        coverage=float(np.mean([c for c in cv if c is not None])), identical=float(np.mean([len(set(z)) == 1 and len(z) == 16 for z in sg])), new=float(np.mean([all(sig(y) != t for t in z) for y, z in zip(bq, sg)])), best_lambda=max(bl, key=bl.get), ewf_best=max(bl.values()))
        out["E"] = E; say("E")
    # ---- R
    R = {}; r3 = np.random.default_rng(7); div = [V.diversity(S) for S in S_]; dq = V.q5(div)
    for N in (2, 4, 8, 16):
        sel, opt, gr, mb = [], [], [], []
        for S0, k in zip(S_, keys):
            S = S0 if N == 16 else [S0[i] for i in sorted(r3.choice(16, N, replace=False))]
            A_ = [q for q in ([[x for x in s if ew.in_vocab(x)] for s in S] + [[x for x in Gr[k] if ew.in_vocab(x)]]) if q]
            if not A_:
                continue
            u = [U(a, S) for a in A_]; best = A_[int(np.argmax(u))]; T = table(S, extra=best); ue = float((T[3] + T[4]).max() / 10 * 100)
            sel.append(ue - max(u)); opt.append(ue - U(balance(S), S)); gr.append(ue - U(greedy_search(S), S) if N == 16 else 0.0); mb.append(ue - U(mbr_pick(S, Gr[k], G), S))
        R[N] = dict(sel=float(np.mean(sel)), sel_pos=float(np.mean(np.array(sel) > 1e-6)), opt=float(np.mean(opt)), greedy=float(np.mean(gr)), mbr=float(np.mean(mb)))
        if N == 16 and len(sel) == n:
            R[N]["sel_by_div"] = [float(np.array(sel)[dq == q].mean()) for q in range(5)]; R[N]["opt_by_div"] = [float(np.array(opt)[dq == q].mean()) for q in range(5)]
    out["R"] = R; say("R")
    # ---- O
    fcl = lambda Y, g: float(clip_f(np.array([G.masks(Y)], dtype=np.int64), g)[0])  # noqa: E731
    osel, ocon = [], []
    for S, k, g in zip(S_, keys, GT):
        A_ = [s for s in S if s] + ([Gr[k]] if Gr[k] else []); osel.append(max(A_, key=lambda y: fcl(y, g)) if A_ else [])
        c, _ = oracle_set(S + [Gr[k]], g); ocon.append(c)
    fs, fo, fb, fm = (np.array([fcl(y, g) for y, g in zip(Z, GT)]) for Z in (osel, ocon, B, Mb)); hd = fo - fs > 1e-9
    ug = np.array([U(b, S) - U(m, S) for b, m, S in zip(B, Mb, S_)]); ch = np.array([sig(a) != sig(b) for a, b in zip(B, Mb)])
    PB, PM = fast.pr(B), fast.pr(Mb); refgain = np.array([(PB[0][i] + PB[1][i] - PM[0][i] - PM[1][i]).sum() / 10 * 100 for i in range(n)])
    res = dict(sel=f(osel), con=f(ocon), balance=f(B), mbr=f(Mb)); res["realised"] = (res["balance"] - res["mbr"]) / (res["con"] - res["sel"])
    res.update(headroom_clips=float(hd.mean()), fail=float((hd & (fb <= fm + 1e-9)).mean()), changed=float(ch.mean()), better=float((refgain[ch] > 1e-9).mean()), worse=float((refgain[ch] < -1e-9).mean()), model_gain=float(ug.mean()), ref_gain=float(refgain.mean()),
               spearman_gain=spearman(ug[ch], refgain[ch]), missed=float(np.mean([V.cov5([x for s in S for x in s], g) or 0 for S, g in zip(S_, GT)])))
    out["O"] = res; say("O")
    # ---- I
    yu, su = [], []
    for S0, g in zip(S_, GT):
        S = [s for s in S0 if s]
        for w in WHEELS:
            g1 = ew.groups(g, w)
            if g1 and S:
                s1 = [ew.groups(s, w) for s in S]
                for q in sorted(set().union(*s1)):
                    yu.append(int(q in g1)); su.append(np.mean([q in h for h in s1]))
    yu, su = np.array(yu), np.array(su); b = np.minimum((su * 10).astype(int), 9); rel = [[k / 10, int((b == k).sum()), float(su[b == k].mean()), float(yu[b == k].mean())] for k in range(10) if (b == k).any()]
    cov = {}; r4 = np.random.default_rng(7)
    for N in (1, 2, 4, 8, 16):
        lw, lg = [], []
        for _ in range(1 if N == 16 else 5):
            us = [{x for i in r4.choice(16, N, replace=False) for x in S[i]} for S in S_]
            lw.append(np.mean([len(u & {x.lower().strip() for x in g}) / len({x.lower().strip() for x in g}) for u, g in zip(us, GT)])); c = [V.cov5(u, g) for u, g in zip(us, GT)]; lg.append(np.mean([z for z in c if z is not None]))
        cov[N] = [float(np.mean(lw)), float(np.mean(lg))]
    ent = np.array([ent5(S) for S in S_]); grid = [i / 20 for i in range(2, 21)]; cur = lambda o: [float(fb[o][:max(1, int(round(c * n)))].mean() * 100) for c in grid]  # noqa: E731
    aurc = lambda o: float(np.mean(np.cumsum(1 - fb[o]) / np.arange(1, n + 1)))  # noqa: E731
    oe, oo = np.argsort(ent, kind="stable"), np.argsort(-fb, kind="stable")
    out["I"] = dict(units=len(yu), auroc=auroc(yu, su), ece=float(sum(c * abs(m - o) for _, c, m, o in rel) / len(yu)), reliability=rel, coverage=cov, risk=dict(grid=grid, entropy=cur(oe), oracle=cur(oo), all=float(fb.mean() * 100)),
                    aurc=dict(entropy=aurc(oe), oracle=aurc(oo), random=float(1 - fb.mean())), spearman=spearman(ent, fb)); say("I")
    # ---- D
    NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py"); SN = [[y for y in ([mm_normalize(x, NM) for x in sm] for sm in S)] for S in S_]; SN = [[[y for y in s if y] for s in S] for S in SN]
    KP = {k: [kofn(S, k) for S in S_] for k in range(1, 17)}; TP = {t: [multimer_rule(S, t) for S in SN] for t in TAUS}
    sw = lambda Y: dict(zip(("ew", "p", "r"), map(float, ew.corpus(GT, Y))), words=float(np.mean([len(y) for y in Y])), groups=float(np.mean([V.ng5(y) for y in Y])))  # noqa: E731
    ans = [s for S in S_ for s in S if s]; rg = [V.ng5(g) for g in GT]
    ft = dict(answer=[float(np.mean([V.ng5(s) for s in S if s] or [0])) for S in S_], union=[V.ng5([x for s in S for x in s]) for S in S_], entropy=list(ent), balance=[V.ng5(y) for y in B])
    D = dict(ref=float(np.mean(rg)), ref_hist=[float(np.mean([min(len(ew.groups(g, w)), 6) == j for g in GT for w in WHEELS])) for j in range(7)], answer=float(np.mean([V.ng5(s) for s in ans])), balance=float(np.mean(ft["balance"])), mbr=float(np.mean([V.ng5(y) for y in Mb])),
             lam={str(k): sw(v) for k, v in BL.items()}, k={str(k): sw(v) for k, v in KP.items()}, tau={str(k): sw(v) for k, v in TP.items()}, spearman={q: spearman(v, rg) for q, v in ft.items()}, feats={q: float(np.mean(v)) for q, v in ft.items()})
    if DS == "MER2025-FG":
        TH = {}; r5 = np.random.default_rng(7)
        for mode in ("group", "word"):
            for k in range(1, 7):
                rows = []
                for _ in range(20):
                    Gk = []
                    for g in GT:
                        if mode == "word":
                            Gk.append(list(r5.permutation(g)[:k]) if len(g) > k else list(g)); continue
                        by = defaultdict(list)
                        for x in g:
                            by[V.sig_word(x)].append(x)
                        grp = sorted((x for x in by if x is not None), key=lambda t: tuple(tuple(sorted(v)) for v in t)); keep = [grp[i] for i in r5.permutation(len(grp))[:k]] if len(grp) > k else grp
                        Gk.append([x for q in keep for x in by[q]] + by.get(None, []))
                    ff = Fast(ew, Gk); el = {q: Fast.f(ff.pr(v), one) for q, v in BL.items()}; et = {q: Fast.f(ff.pr(v), one) for q, v in TP.items()}; bl = max(el, key=el.get); bt = max(et, key=et.get)
                    rows.append(dict(words=float(np.mean([len(x) for x in Gk])), groups=float(np.mean([V.ng5(x) for x in Gk])), lam=bl, tau=float(bt), gain=el[bl] - el[1.0], bal=el[1.0]))
                TH[f"{mode}{k}"] = {m: float(np.mean([r[m] for r in rows])) for m in rows[0]}
        D["thin"] = TH
    out["D"] = D; json.dump(dict(rg=rg, ft=ft), open(OUT + ".clip", "w")); say("D"); print("DONE", BB, DS, f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
