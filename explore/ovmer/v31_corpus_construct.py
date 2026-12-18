"""Corpus-aware CONSTRUCT (post hoc, descriptive; 2026-12-18). Aggregate numbers only.

CONSTRUCT (A) maximises, per clip, the expected per-clip F against the 16 sampled answers. The reported metric, EW-F, averages
precision and recall over the corpus before combining them. Corpus-aware CONSTRUCT keeps CONSTRUCT's decision space (subsets of
the 12 most-named in-vocabulary words, at most 6 words) and replaces its objective by the plug-in corpus objective:
    J = mean over wheels of F(Pbar_w, Rbar_w),  Pbar_w = sum_i P_iw / sum_i M_iw,  Rbar_w = sum_i R_iw / sum_i M_iw,
where P_iw, R_iw are the expected precision and recall of clip i's set against its sampled answers on wheel w and M_iw the share
of answers with a group on that wheel (clips/wheels with no reference group are skipped by EW-F). No label is used.
Three variants, all starting from A and using single-word additions/removals as moves:
  CC-full   coordinate ascent over all clips of the evaluated set jointly (transductive: needs the whole test pool);
  CC-xfit   2-fold cross-fitting: the clips of one half are decided one by one, each against a fixed background equal to the mean
            clip statistics of the other half under A, scaled to the size of the set (no clip sees the statistics of its own half);
  CC-loso   each clip decided against a background from the other three benchmarks under A (no statistic of the evaluated set).
Reports EW-F, paired bootstrap CI vs A (2,000, seed 7), pooled over the four sets, and where the decisions change.
Usage: python -I v31_corpus_construct.py --sp SCRATCHPAD --backbone 7B|3B|MC --out report.md --json out.json [--limit n]
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v25_analyses as V  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import construct_cell, N_CAND, K_MAX  # noqa: E402
from v16_tables import SETS  # noqa: E402
from v23_baselines import load_any  # noqa: E402

NW = 5


def clip_struct(S):
    """Sample masks and the candidate pool of one clip (CONSTRUCT's pool)."""
    G = V.G_
    refs = [G.masks(s) for s in S]  # empty answers keep weight in the normaliser, as in v25 ext
    cnt = {}
    for s in S:
        for x in set(s):
            cnt[x] = cnt.get(x, 0) + 1
    cands = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if V.EW_.in_vocab(x)][:N_CAND]
    return refs, cands, {x: G.mask(x) for x in cands}


def stats(refs, ym):
    """Expected per-wheel (P, R, M) of a prediction with group masks ym against the sampled answers."""
    ny = [v.bit_count() for v in ym]; P = np.zeros(NW); R = np.zeros(NW); M = np.zeros(NW); t = len(refs)
    for sm in refs:
        for w in range(NW):
            if sm[w]:
                M[w] += 1
                inter = (ym[w] & sm[w]).bit_count() if ny[w] else 0
                if ny[w]:
                    P[w] += inter / ny[w]
                R[w] += inter / sm[w].bit_count()
    return (P / t, R / t, M / t) if t else (P, R, M)


BETA = 1.0  # beta of the corpus objective; 1 = the official (balanced) EW-F; other values only for the beta grid (--betas)


def obj(P, R, M):
    p = P / np.maximum(M, 1e-12); r = R / np.maximum(M, 1e-12); b2 = BETA * BETA
    return float(np.mean([(1 + b2) * a * b / (b2 * a + b) if b2 * a + b else 0.0 for a, b in zip(p, r)]))


def masks_of(words, cm):
    m = [0] * NW
    for x in words:
        for w, b in enumerate(cm[x]):
            m[w] |= b
    return m


def best_response(words, refs, cands, cm, bgP, bgR, bgM):
    """Local search (add / remove one word) maximising obj(background + this clip). Returns words and their stats."""
    cur = [x for x in words if x in cm]
    st = stats(refs, masks_of(cur, cm)); val = obj(bgP + st[0], bgR + st[1], bgM + st[2])
    while True:
        best = None
        moves = [cur + [x] for x in cands if x not in cur and len(cur) < K_MAX] + [[y for y in cur if y != x] for x in cur if len(cur) > 1]
        for nw in moves:
            s2 = stats(refs, masks_of(nw, cm)); v = obj(bgP + s2[0], bgR + s2[1], bgM + s2[2])
            if v > val + 1e-12 and (best is None or v > best[0]):
                best = (v, nw, s2)
        if best is None:
            return cur, st
        val, cur, st = best


def run_set(keys, Xs):
    A, ST, CL = [], [], []
    for q in keys:
        refs, cands, cm = clip_struct(Xs[q])
        a = construct_cell(Xs[q], [], V.G_, V.EW_)
        cm.update({x: V.G_.mask(x) for x in a if x not in cm})
        A.append(a); CL.append((refs, cands, cm)); ST.append(stats(refs, masks_of([x for x in a if x in cm], cm)))
    return A, ST, CL


def cc_full(A, ST, CL, max_sweeps=10):
    n = len(A); dec = [list(a) for a in A]; st = list(ST)
    tot = [sum(s[k] for s in st) for k in range(3)]
    for sweep in range(max_sweeps):
        changed = 0
        for i in range(n):
            refs, cands, cm = CL[i]
            bg = [tot[k] - st[i][k] for k in range(3)]
            nw, ns = best_response(dec[i], refs, cands, cm, *bg)
            if sorted(nw) != sorted(dec[i]):
                changed += 1; dec[i] = nw
            st[i] = ns; tot = [bg[k] + ns[k] for k in range(3)]
        if not changed:
            break
    return dec, sweep + 1


def cc_background(A, CL, bg_mean, n_total):
    """Each clip independently against a fixed background (mean clip statistics) scaled to n_total - 1 other clips."""
    out = []
    for i in range(len(A)):
        refs, cands, cm = CL[i]
        bg = [bg_mean[k] * (n_total - 1) for k in range(3)]
        out.append(best_response(A[i], refs, cands, cm, *bg)[0])
    return out


def grid(a):
    """Beta grid of the corpus objective (CC-full and CC-loso); EW-F is always the official balanced metric."""
    global BETA
    V.init(a.sp)
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{a.sp}/spec_v20b.json"))
    betas = [float(x) for x in a.betas.split(",")]
    data, prep = {}, {}
    for ds in SETS:
        keys, X, Xs, GT = load_any(a.backbone, ds, a.sp, spec_mc, a4)
        if a.limit:
            keys, GT = keys[:a.limit], GT[:a.limit]
        data[ds] = (keys, Xs, GT); prep[ds] = run_set(keys, Xs)
    mean_stats = {ds: [np.mean([s[k] for s in prep[ds][1]], 0) for k in range(3)] for ds in SETS}
    res = {}
    for ds in SETS:
        keys, Xs, GT = data[ds]; A, ST, CL = prep[ds]; n = len(keys); fast = Fast(V.EW_, GT); one = np.ones(n)
        others = [d for d in SETS if d != ds]; bg_lo = [np.mean([mean_stats[d][k] for d in others], 0) for k in range(3)]
        res[ds] = {"A": Fast.f(fast.pr(A), one)}
        for b in betas:
            BETA = b
            full, _ = cc_full(A, ST, CL); loso = cc_background(A, CL, bg_lo, n)
            res[ds][b] = dict(full=Fast.f(fast.pr(full), one), loso=Fast.f(fast.pr(loso), one),
                              words_full=float(np.mean([len(d) for d in full])), words_loso=float(np.mean([len(d) for d in loso])))
        print(ds, "done", flush=True)
    BETA = 1.0
    L = [f"# Beta grid of corpus-aware CONSTRUCT ({a.backbone}; v31_corpus_construct.py --betas; post hoc, descriptive; aggregate only)", "",
         "The corpus objective uses F_beta per wheel instead of the balanced F; EW-F below is always the official metric. "
         "A = CONSTRUCT (beta 1, per-clip objective). Best beta per set is selected with the labels of that set (ceiling, as Table B).", ""]
    for var in ("full", "loso"):
        L += [f"## CC-{var}: EW-F by beta (words per prediction)", "", "| beta | " + " | ".join(SETS) + " |", "|---" * (len(SETS) + 1) + "|",
              "| A (CONSTRUCT) | " + " | ".join(f"{res[ds]['A']:.2f}" for ds in SETS) + " |"]
        for b in betas:
            L.append(f"| {b:g} | " + " | ".join(f"{res[ds][b][var]:.2f} ({res[ds][b]['words_' + var]:.2f})" for ds in SETS) + " |")
        best = {ds: max(betas, key=lambda b: res[ds][b][var]) for ds in SETS}
        L += ["", "- best beta per set (label-informed): " + "; ".join(f"{ds} {best[ds]:g} -> {res[ds][best[ds]][var]:.2f} "
              f"({res[ds][best[ds]][var] - res[ds][1.0][var]:+.2f} vs beta 1, {res[ds][best[ds]][var] - res[ds]['A']:+.2f} vs A)" for ds in SETS)]
        # beta selected on the other three sets (mean EW-F gain over A), applied to the held-out set
        lo = {}
        for ds in SETS:
            oth = [d for d in SETS if d != ds]
            bsel = max(betas, key=lambda b: np.mean([res[d][b][var] - res[d]["A"] for d in oth])); lo[ds] = bsel
        L += ["- beta selected on the other three sets, applied to the held-out one: " + "; ".join(
              f"{ds} {lo[ds]:g} -> {res[ds][lo[ds]][var]:.2f} ({res[ds][lo[ds]][var] - res[ds]['A']:+.2f} vs A)" for ds in SETS), ""]
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump({ds: {str(k): v for k, v in r.items()} for ds, r in res.items()}, open(a.json, "w"), indent=1)
    print("\n".join(L), flush=True)


def batches(a):
    """Batch-size sensitivity: CC-full run inside random batches of size B (the batch is the only corpus it sees), EW-F scored on
    the whole set; 5 random partitions per B. CC-loso (fixed background from the other benchmarks) is batch-independent."""
    V.init(a.sp)
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{a.sp}/spec_v20b.json"))
    sizes = [int(x) for x in a.batch_sizes.split(",")]
    data, prep = {}, {}
    for ds in SETS:
        keys, X, Xs, GT = load_any(a.backbone, ds, a.sp, spec_mc, a4)
        if a.limit:
            keys, GT = keys[:a.limit], GT[:a.limit]
        data[ds] = (keys, Xs, GT); prep[ds] = run_set(keys, Xs)
    mean_stats = {ds: [np.mean([s[k] for s in prep[ds][1]], 0) for k in range(3)] for ds in SETS}
    res = {}
    for ds in SETS:
        keys, Xs, GT = data[ds]; A, ST, CL = prep[ds]; n = len(keys); fast = Fast(V.EW_, GT); one = np.ones(n)
        eA = Fast.f(fast.pr(A), one); res[ds] = {"A": eA}
        others = [d for d in SETS if d != ds]; bg_lo = [np.mean([mean_stats[d][k] for d in others], 0) for k in range(3)]
        res[ds]["loso"] = Fast.f(fast.pr(cc_background(A, CL, bg_lo, n)), one) - eA
        for B in sizes + [n]:
            gains = []
            for rep_ in range(1 if B >= n else a.reps):
                perm = np.random.default_rng(100 + rep_).permutation(n); dec = [None] * n
                for s0 in range(0, n, B):
                    idx = perm[s0:s0 + B].tolist()
                    sub, _ = cc_full([A[i] for i in idx], [ST[i] for i in idx], [CL[i] for i in idx])
                    for i, d in zip(idx, sub):
                        dec[i] = d
                gains.append(Fast.f(fast.pr(dec), one) - eA)
            res[ds][B if B < n else "full"] = (float(np.mean(gains)), float(np.std(gains, ddof=1)) if len(gains) > 1 else 0.0)
        print(ds, "done", flush=True)
    cols = [str(B) for B in sizes] + ["full"]
    L = [f"# Batch-size sensitivity of corpus-aware CONSTRUCT ({a.backbone}; v31_corpus_construct.py --batch_sizes; post hoc, descriptive; aggregate only)", "",
         f"CC-full run inside random batches of size B; EW-F on the whole set minus CONSTRUCT; mean +- SD over {a.reps} random partitions. "
         "CC-loso uses a fixed background from the other three benchmarks and does not depend on B.", "",
         "| set | " + " | ".join(f"B={c}" for c in cols) + " | CC-loso |", "|---" * (len(cols) + 2) + "|"]
    for ds in SETS:
        r = res[ds]
        L.append(f"| {ds} | " + " | ".join(f"{r[int(c) if c != 'full' else 'full'][0]:+.2f} ± {r[int(c) if c != 'full' else 'full'][1]:.2f}" for c in cols)
                 + f" | {r['loso']:+.2f} |")
    pooled = [float(np.mean([res[ds][int(c) if c != 'full' else 'full'][0] for ds in SETS])) for c in cols]
    L.append("| pooled (mean of sets) | " + " | ".join(f"{v:+.2f}" for v in pooled) + f" | {np.mean([res[ds]['loso'] for ds in SETS]):+.2f} |")
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump({ds: {str(k): v for k, v in r.items()} for ds, r in res.items()}, open(a.json, "w"), indent=1)
    print("\n".join(L), flush=True)


def main(a):
    if a.betas:
        return grid(a)
    if a.batch_sizes:
        return batches(a)
    V.init(a.sp)
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{a.sp}/spec_v20b.json"))
    data, prep = {}, {}
    for ds in SETS:
        keys, X, Xs, GT = load_any(a.backbone, ds, a.sp, spec_mc, a4)
        if a.limit:
            keys, GT = keys[:a.limit], GT[:a.limit]
        data[ds] = (keys, Xs, GT); prep[ds] = run_set(keys, Xs)
        print(f"{ds}: prepared {len(keys)} clips", flush=True)
    mean_stats = {ds: [np.mean([s[k] for s in prep[ds][1]], 0) for k in range(3)] for ds in SETS}
    out, L, BSD = {"sets": {}}, [f"# Corpus-aware CONSTRUCT ({a.backbone}; v31_corpus_construct.py; post hoc, descriptive; aggregate only)", "",
                                 "A = CONSTRUCT. CC-full: coordinate ascent of the plug-in corpus EW-F over all clips (transductive). "
                                 "CC-xfit: 2-fold cross-fitting, each clip decided against the other half's statistics. "
                                 "CC-loso: each clip decided against statistics of the other three benchmarks. Same decision space as CONSTRUCT "
                                 "(top-12 words, at most 6); no labels.", ""], {}
    for ds in SETS:
        keys, Xs, GT = data[ds]; A, ST, CL = prep[ds]; n = len(keys)
        full, sweeps = cc_full(A, ST, CL)
        rng = np.random.default_rng(7); perm = rng.permutation(n); halves = [set(perm[: n // 2].tolist()), set(perm[n // 2:].tolist())]
        xfit = [None] * n
        for h in (0, 1):
            other = [i for i in range(n) if i not in halves[h]]
            bg = [np.mean([ST[i][k] for i in other], 0) for k in range(3)]
            idx = sorted(halves[h]); dec = cc_background([A[i] for i in idx], [CL[i] for i in idx], bg, n)
            for i, d in zip(idx, dec):
                xfit[i] = d
        others = [d for d in SETS if d != ds]
        bg_lo = [np.mean([mean_stats[d][k] for d in others], 0) for k in range(3)]
        loso = cc_background(A, CL, bg_lo, n)
        fast = Fast(V.EW_, GT); one = np.ones(n)
        PR = {m: fast.pr(v) for m, v in (("A", A), ("CC-full", full), ("CC-xfit", xfit), ("CC-loso", loso))}
        pt = {m: Fast.f(v, one) for m, v in PR.items()}
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
        BS = {m: np.array([Fast.f(v, w) for w in BW]) for m, v in PR.items()}
        BSD[ds] = {m: BS[m] - BS["A"] for m in ("CC-full", "CC-xfit", "CC-loso")}
        diffs = {m: (pt[m] - pt["A"], *map(float, np.percentile(BSD[ds][m], [2.5, 97.5]))) for m in BSD[ds]}
        ent = np.array([V.entropy1(Xs[q]) for q in keys]); qe = V.q5(ent)
        mech = {}
        for m, dec in (("CC-full", full), ("CC-xfit", xfit), ("CC-loso", loso)):
            dw = np.array([len(d) - len(x) for d, x in zip(dec, A)])
            mech[m] = dict(same=float(np.mean([sorted(d) == sorted(x) for d, x in zip(dec, A)])), more=float((dw > 0).mean()), fewer=float((dw < 0).mean()),
                           words=float(np.mean([len(d) for d in dec])), by_entropy=[float(dw[qe == k].mean()) for k in range(5)])
        out["sets"][ds] = dict(n=n, ew=pt, diffs=diffs, mechanism=mech, sweeps=sweeps, words_A=float(np.mean([len(x) for x in A])))
        L += [f"## {ds} ({n} clips; CC-full converged in {sweeps} sweeps)", "",
              "| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |",
              "|---|---|---|---|---|---|---|", f"| A (CONSTRUCT) | {pt['A']:.2f} | | {np.mean([len(x) for x in A]):.2f} | | | |"]
        for m in ("CC-full", "CC-xfit", "CC-loso"):
            d = diffs[m]; me = mech[m]
            L.append(f"| {m} | {pt[m]:.2f} | {d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}] | {me['words']:.2f} | {100 * me['same']:.1f}% | "
                     f"{100 * me['more']:.1f}% / {100 * me['fewer']:.1f}% | " + " / ".join(f"{v:+.2f}" for v in me["by_entropy"]) + " |")
        L.append("")
        print("\n".join(L[-7:]), flush=True)
    out["pooled"] = {}
    L += ["## Pooled over the four sets (unweighted mean of per-set differences)", ""]
    for m in ("CC-full", "CC-xfit", "CC-loso"):
        v = np.mean([BSD[ds][m] for ds in SETS], 0); pt = float(np.mean([out["sets"][ds]["diffs"][m][0] for ds in SETS]))
        lo, hi = np.percentile(v, [2.5, 97.5]); out["pooled"][m] = (pt, float(lo), float(hi))
        L.append(f"- {m} - A: {pt:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    print("\n".join(L[-4:]), flush=True)
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1, default=float)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--backbone", choices=["7B", "3B", "MC"], default="7B")
    ap.add_argument("--out"); ap.add_argument("--json"); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--betas", default="", help="comma-separated beta grid of the corpus objective (runs the grid instead of the main analysis)")
    ap.add_argument("--batch_sizes", default="", help="comma-separated batch sizes for the batch-size sensitivity analysis")
    ap.add_argument("--reps", type=int, default=5)
    main(ap.parse_args())
