"""Addendum 7 (ideas/F1_addendum7_checklist_2026-12-15.md): CPU analyses of the checklist on the cached answers. Aggregate only.
Parts (--part):
  rq1    items 07, 08: word vs group discrimination / calibration (units pooled over the five wheels: all candidate words and unique groups, 10 bins with counts);
         lexical and group coverage by N (groups: mean over the five wheels) (20 random subsets); risk-coverage of crowd entropy (AURC vs random and oracle order).
  rq2    items 10, 11: empirical regret in R-hat units (exact search over subsets of at most 6 words of the pool = top-12 sample words
         + greedy words, enumerated by distinct 5-wheel signature) by N in {4, 8, 16} and by crowd-diversity quintile; human-reference
         oracle selection vs oracle construction (per-clip F against the reference, corpus EW-F of the per-clip oracle choices).
  trained items 12, 13: AffectGPT (SFT) and AffectGPT-RL answers on the 48 probe clips (and SFT on 532): single answer (mean of 16
         positions), MBR, CONSTRUCT, paired CI; diversity, identical signatures, coverage, novel sets, oracle headroom, realised gain.
  rq3    items 14, 15, 17, 18: word / group cardinality of references and predictions; controlled thinning of MER2025-FG references by
         five-wheel emotion clusters (20 seeds) next to word-level thinning; full beta / tau / k sweeps and the transfer matrix; density signal in the
         crowd (Spearman within and across sets; leave-one-set-out linear prediction of reference group count).
  ext    items 19, 20: 2 x 2 (A per-clip + crowd, B corpus objective + crowd, C per-clip + density-adjusted crowd, D both).
Usage: python -I v25_analyses.py --sp SCRATCHPAD --part rq1|rq2|trained|rq3|ext --backbone 7B|3B|MC --out report.md --json out.json
"""
import argparse, itertools, json, math, os, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast, construct_beta  # noqa: E402
from t3_score import Groups, construct_cell, util, N_CAND, K_MAX  # noqa: E402
from v7_addendum4 import kofn, TAUS, mbr_pick  # noqa: E402
from v9_extra import auroc, auprc, spearman  # noqa: E402
from v16_tables import SETS, BETAS  # noqa: E402
from v23_baselines import load_any  # noqa: E402

EW_ = G_ = None


def init(sp):
    global EW_, G_
    EW_ = EW(f"{sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G_ = Groups(EW_)


def rh(ym, refs):
    ny = [v.bit_count() for v in ym]
    return float(np.mean([util(ym, ny, sm) for sm in refs])) if refs else 0.0


def sig5(Y):
    return tuple(G_.masks(Y))


def diversity(S):
    ss = [sig5(s) for s in S if s]; d = []
    for i in range(len(ss)):
        for j in range(i + 1, len(ss)):
            inter = sum((x & y).bit_count() for x, y in zip(ss[i], ss[j])); uni = sum((x | y).bit_count() for x, y in zip(ss[i], ss[j]))
            d.append(1 - inter / uni if uni else 0.0)
    return float(np.mean(d)) if d else 0.0


def entropy1(S):
    """Crowd entropy: entropy of the group distribution of the answers on each wheel, averaged over the five wheels."""
    hs = []
    for w in WHEELS:
        cnt = Counter(g for s in S for g in EW_.groups(s, w))
        v = np.array(list(cnt.values()), float)
        hs.append(float(-(v / v.sum() * np.log(v / v.sum())).sum()) if len(v) else 0.0)
    return float(np.mean(hs))


def ng5(Y):
    """Number of groups of a label set, averaged over the five wheels."""
    return float(np.mean([len(EW_.groups(Y, w)) for w in WHEELS]))


def cov5(U, g):
    """Share of the reference groups covered by the words U, averaged over the wheels on which the reference has a group (None if none)."""
    v = [len(EW_.groups(list(U), w) & EW_.groups(g, w)) / len(EW_.groups(g, w)) for w in WHEELS if EW_.groups(g, w)]
    return float(np.mean(v)) if v else None


def sig_word(x):
    """5-wheel signature of one word (its group on every wheel); words with the same signature are synonyms for the metric."""
    t = tuple(frozenset(EW_.groups([x], w)) for w in WHEELS)
    return t if any(t) else None


def pool_of(S, greedy):
    cnt = Counter(x for s in S for x in set(s))
    top = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if EW_.in_vocab(x)][:N_CAND]
    return top + [x for x in dict.fromkeys(greedy) if EW_.in_vocab(x) and x not in top]


def best_subset(pool, score):
    """Exact maximum of score(masks) over subsets of at most K_MAX words of pool, enumerated by distinct signature."""
    rep = {}
    for x in pool:
        rep.setdefault(sig5([x]), x)
    sigs = list(rep); best = (-1.0, [])
    for r in range(1, min(K_MAX, len(sigs)) + 1):
        for comb in itertools.combinations(range(len(sigs)), r):
            ym = [0] * len(WHEELS)
            for c in comb:
                ym = [a | b for a, b in zip(ym, sigs[c])]
            v = score(ym)
            if v > best[0] + 1e-12:
                best = (v, [rep[sigs[c]] for c in comb])
    return best


def regret_clip(args):
    S, greedy, gt = args
    refs = [G_.masks(s) for s in S if s]
    # construction space contains every selection candidate (checklist guideline): pool = top-12 sample words + greedy words + every
    # in-vocabulary word of the sampled answers; selection candidates = in-vocabulary part of every answer and of the greedy answer
    pool = pool_of(S, greedy); pool += [x for x in dict.fromkeys(x for s in S for x in s) if EW_.in_vocab(x) and x not in pool]
    C = construct_cell(S, [], G_, EW_)
    u_c = rh(G_.masks(C), refs)
    cands = [c for c in ([[x for x in s if EW_.in_vocab(x)] for s in S] + [[x for x in greedy if EW_.in_vocab(x)]]) if c]
    cands = [c for c in cands if len(set(sig5([x]) for x in c)) <= K_MAX]
    n_sel_all = sum(1 for s in S if s) + (1 if greedy else 0)
    u_sel = max([rh(G_.masks(c), refs) for c in cands] or [0.0])
    u_ex, _ = best_subset(pool, lambda ym: rh(ym, refs)) if refs else (0.0, [])
    out = dict(u_ex=u_ex, u_sel=u_sel, u_c=u_c, n_sel=len(cands), n_sel_all=n_sel_all, div=diversity(S))
    if gt is not None:
        gm = G_.masks(gt)
        f = lambda Y: util(G_.masks(Y), [v.bit_count() for v in G_.masks(Y)], gm)  # noqa: E731
        sel_all = [s for s in S if s] + ([greedy] if greedy else [])
        o_sel = max(sel_all, key=f) if sel_all else []
        fo, o_con = best_subset(pool, lambda ym: util(ym, [v.bit_count() for v in ym], gm))
        out.update(o_sel=o_sel, o_con=o_con, f_osel=f(o_sel) if o_sel else 0.0, f_ocon=fo)
    return out


def q5(x):
    x = np.asarray(x); return np.digitize(x, np.quantile(x, [.2, .4, .6, .8]))


def boot_diff(fast, A, B, n, nb=2000):
    one = np.ones(n); PA, PB = fast.pr(A), fast.pr(B); rng = np.random.default_rng(7)
    d = [Fast.f(PA, w) - Fast.f(PB, w) for w in (np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(nb))]
    return Fast.f(PA, one) - Fast.f(PB, one), *map(float, np.percentile(d, [2.5, 97.5]))


# ---------------------------------------------------------------- rq1
def part_rq1(a, data):
    out, L = {}, [f"# Addendum 7, items 07 and 08 ({a.backbone}; v25_analyses.py rq1; aggregate only)", ""]
    for ds, (keys, X, Xs, GT) in data.items():
        y, sg, sw, yu, su = [], [], [], [], []
        for q, g in zip(keys, GT):
            S = [s for s in Xs[q] if s]
            if not S:
                continue
            for w in WHEELS:  # units are pooled over the five wheels; a wheel is skipped when the reference has no group on it
                g1 = EW_.groups(g, w)
                if not g1:
                    continue
                s1 = [EW_.groups(s, w) for s in S]
                for x in sorted({x for s in S for x in s if EW_.in_vocab(x)}):
                    gx = EW_.groups([x], w)
                    if not gx:
                        continue
                    y.append(int(bool(gx & g1))); sw.append(np.mean([x in s for s in S])); sg.append(np.mean([bool(gx & h) for h in s1]))
                for gg in sorted(set().union(*s1)):  # unique groups: each group counted once per clip and wheel
                    yu.append(int(gg in g1)); su.append(np.mean([gg in h for h in s1]))
        y, sg, sw, yu, su = map(np.array, (y, sg, sw, yu, su))

        def rel(yy, ss):
            b = np.minimum((ss * 10).astype(int), 9)
            r = [(k / 10, int((b == k).sum()), float(ss[b == k].mean()) if (b == k).any() else None, float(yy[b == k].mean()) if (b == k).any() else None)
                 for k in range(10)]
            return r, float(sum(c * abs(m - o) for _, c, m, o in r if c) / len(yy))
        r_all, e_all = rel(y, sg); r_u, e_u = rel(yu, su)
        # coverage by N
        rng = np.random.default_rng(7); cov = {}
        for N in (1, 2, 4, 8, 16):
            lw, lg = [], []
            for _ in range(1 if N == 16 else 20):
                cw, cg = [], []
                for q, g in zip(keys, GT):
                    idx = rng.choice(16, N, replace=False); U = set(x for i in idx for x in Xs[q][i])
                    gw_ = set(x.lower().strip() for x in g); c5 = cov5(U, g)
                    if gw_:
                        cw.append(len(U & gw_) / len(gw_))
                    if c5 is not None:
                        cg.append(c5)
                lw.append(np.mean(cw)); lg.append(np.mean(cg))
            cov[N] = (float(np.mean(lw)), float(np.mean(lg)))
        # risk-coverage of entropy
        C = {q: construct_cell(Xs[q], [], G_, EW_) for q in keys}
        risk = np.array([1 - EW_.sample_f(g, C[q]) for q, g in zip(keys, GT)]); ent = np.array([entropy1(Xs[q]) for q in keys])

        def aurc(order):
            r = risk[order]; return float(np.mean(np.cumsum(r) / np.arange(1, len(r) + 1)))
        a_ent = aurc(np.argsort(ent, kind="stable")); a_or = aurc(np.argsort(risk, kind="stable")); a_rand = float(risk.mean())
        res = dict(n_units=len(y), auroc_group=auroc(y, sg), auroc_word=auroc(y, sw), auprc_group=auprc(y, sg), auprc_word=auprc(y, sw),
                   ece_all=e_all, reliability_all=r_all, n_unique=len(yu), auroc_unique=auroc(yu, su), ece_unique=e_u, reliability_unique=r_u,
                   coverage={str(k): v for k, v in cov.items()}, aurc_entropy=a_ent, aurc_random=a_rand, aurc_oracle=a_or,
                   spearman_entropy_risk=spearman(ent, risk))
        out[ds] = res
        L += [f"## {ds}", f"- all candidate words (n {len(y)}): AUROC group {res['auroc_group']:.3f} / word {res['auroc_word']:.3f}; AUPRC "
              f"{res['auprc_group']:.3f} / {res['auprc_word']:.3f}; ECE {e_all:.3f}",
              f"- unique groups, five wheels pooled (n {len(yu)}): AUROC {res['auroc_unique']:.3f}; ECE {e_u:.3f}",
              "- reliability, unique groups (bin: n, mean freq, share correct): " + "; ".join(f"{b:.1f}: {c}, {m:.2f}, {o:.2f}" for b, c, m, o in r_u if c),
              "- coverage by N (words / groups, mean over five wheels): " + ", ".join(f"N={k}: {100 * v[0]:.1f}% / {100 * v[1]:.1f}%" for k, v in cov.items()),
              f"- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order {a_ent:.3f}, random {a_rand:.3f}, oracle {a_or:.3f}; "
              f"Spearman(entropy, risk) {res['spearman_entropy_risk']:+.3f}", ""]
        print("\n".join(L[-7:]), flush=True)
    return out, L


# ---------------------------------------------------------------- rq2
def part_rq2(a, data):
    out, L = {}, [f"# Addendum 7, items 10 and 11 ({a.backbone}; v25_analyses.py rq2; aggregate only)", "",
                  "Regret in R-hat units (0-1), mean over clips; construction space = subsets (<= 6 distinct signatures) of the top-12 sample words, the greedy words and every in-vocabulary word of the answers, so that it contains every selection candidate (answers and greedy answer).", ""]
    with Pool(a.procs, initializer=init, initargs=(a.sp,)) as P:
        for ds, (keys, X, Xs, GT) in data.items():
            res = {}
            for N in (4, 8, 16):
                rng = np.random.default_rng(7)
                sub = {q: (Xs[q] if N == 16 else [Xs[q][i] for i in sorted(rng.choice(16, N, replace=False))]) for q in keys}
                R = P.map(regret_clip, [(sub[q], parse(X[q].get("greedy") or ""), g if N == 16 else None) for q, g in zip(keys, GT)], chunksize=8)
                sr = np.array([r["u_ex"] - r["u_sel"] for r in R]); orr = np.array([r["u_ex"] - r["u_c"] for r in R])
                res[N] = dict(sel_regret=float(sr.mean()), opt_regret=float(orr.mean()), sel_pos=float((sr > 1e-9).mean()), opt_pos=float((orr > 1e-9).mean()),
                              sel_cands_kept=float(np.mean([r["n_sel"] / max(r["n_sel_all"], 1) for r in R])))
                if N == 16:
                    dq = q5([r["div"] for r in R])
                    res["by_div"] = [dict(sel=float(sr[dq == k].mean()), opt=float(orr[dq == k].mean())) for k in range(5)]
                    fast = Fast(EW_, GT); one = np.ones(len(keys))
                    C = [construct_cell(Xs[q], [], G_, EW_) for q in keys]; M = [mbr_pick(Xs[q], parse(X[q].get("greedy") or ""), G_) for q in keys]
                    ew = {m: Fast.f(fast.pr(v), one) for m, v in (("CONSTRUCT", C), ("MBR", M), ("ORACLE-SEL", [r["o_sel"] for r in R]),
                                                                    ("ORACLE-CON", [r["o_con"] for r in R]))}
                    fc = np.array([EW_.sample_f(g, c) for g, c in zip(GT, C)]); fm = np.array([EW_.sample_f(g, m) for g, m in zip(GT, M)])
                    hd = np.array([r["f_ocon"] - r["f_osel"] for r in R])
                    res["oracle"] = dict(ew=ew, perclip_osel=float(np.mean([r["f_osel"] for r in R])), perclip_ocon=float(np.mean([r["f_ocon"] for r in R])),
                                         exploit=(ew["CONSTRUCT"] - ew["MBR"]) / (ew["ORACLE-CON"] - ew["ORACLE-SEL"]),
                                         headroom_pos=float((hd > 1e-9).mean()), c_below_m=float((fc < fm - 1e-9).mean()),
                                         c_le_m_with_headroom=float(((fc <= fm + 1e-9) & (hd > 1e-9)).mean()),
                                         c_below_m_novel_share=None)
            out[ds] = res
            L += [f"## {ds} ({len(keys)} clips)"]
            for N in (4, 8, 16):
                r = res[N]
                L.append(f"- N={N}: selection regret {r['sel_regret']:.4f} (> 0 on {100 * r['sel_pos']:.1f}% of clips), optimisation regret "
                         f"{r['opt_regret']:.4f} (> 0 on {100 * r['opt_pos']:.1f}%); selection candidates kept {100 * r['sel_cands_kept']:.1f}%")
            L.append("- by diversity quintile (N=16), selection / optimisation regret: " + ", ".join(f"{x['sel']:.4f}/{x['opt']:.4f}" for x in res["by_div"]))
            o = res["oracle"]
            L += [f"- human-reference oracle, corpus EW-F: oracle selection {o['ew']['ORACLE-SEL']:.2f}, oracle construction {o['ew']['ORACLE-CON']:.2f}; "
                  f"MBR {o['ew']['MBR']:.2f}, CONSTRUCT {o['ew']['CONSTRUCT']:.2f}; CONSTRUCT realises {100 * o['exploit']:.1f}% of the oracle gap "
                  f"(per-clip oracle means {100 * o['perclip_osel']:.1f} / {100 * o['perclip_ocon']:.1f}; not strict corpus bounds)",
                  f"- oracle construction beats oracle selection on {100 * o['headroom_pos']:.1f}% of clips; CONSTRUCT < MBR on {100 * o['c_below_m']:.1f}%; "
                  f"CONSTRUCT <= MBR although construction headroom exists on {100 * o['c_le_m_with_headroom']:.1f}%", ""]
            print("\n".join(L[-9:]), flush=True)
    return out, L


# ---------------------------------------------------------------- trained
def part_trained(a, data):
    from v4_score import gt_of
    from v2_score import best_by_key
    sp = a.sp; a4 = json.load(open(f"{sp}/a4/spec7b_full.json"))
    files = {"AffectGPT (SFT), 48": f"{sp}/up_0d014ccb/results/labels_v21_48_AGPT35.jsonl",
             "AffectGPT-RL (SFT+RL), 48": f"{sp}/up_22058d81/results/labels_v21_48_AGRL.jsonl",
             "AffectGPT (SFT), 532": f"{sp}/up_nb37/labels_v22_all16_AGPT35.jsonl",
             "AffectGPT-RL (SFT+RL), 532": f"{sp}/up_230aae67/results-2/labels_v26_all16_AGRL.jsonl"}  # notebook 39
    out, L = {}, ["# Addendum 7, items 12 and 13 (v25_analyses.py trained; aggregate only)", "",
                  "AffectGPT: public HF checkpoint MER-Caption+ face epoch 35. AffectGPT-RL: released Stage-2 epoch 60. They are NOT parent and child: "
                  "AffectGPT-RL starts from the Stage-1 checkpoint mercaptionplus_..._face_r1stage1 (Baidu only). Prompt ovlabel, top-p 0.9, temperature 1, "
                  "official extractor; no greedy answer (MBR over the 16 answers).", ""]
    keys7, X7, Xs7, GT7 = data["OV-MERD+"]
    probe = sorted({json.loads(l)["key"] for l in open(files["AffectGPT-RL (SFT+RL), 48"])})
    sets = dict(files)
    sets["Qwen2.5-Omni-7B (frozen), 48"] = None; sets["Qwen2.5-Omni-7B (frozen), 532"] = None
    with Pool(a.procs, initializer=init, initargs=(a.sp,)) as P:
        for name, f in sets.items():
            if f is None:
                keys = [k for k in keys7 if (k in probe if "48" in name else True)]; Xs = {k: Xs7[k] for k in keys}
                gtd = dict(zip(keys7, GT7)); GT = [gtd[k] for k in keys]
            else:
                X = {k: r for k, r in best_by_key(f).items() if r.get("ds") == "OV-MERD+" and len(r["samples"]) >= 16}
                keys = sorted(X); Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
                gt = gt_of("OV-MERD+", keys, a4, Xs, 0); GT = [gt[k] for k in keys]
            n = len(keys); fast = Fast(EW_, GT); one = np.ones(n)
            C = [construct_cell(Xs[q], [], G_, EW_) for q in keys]; M = [mbr_pick(Xs[q], [], G_) for q in keys]
            single = [Fast.f(fast.pr([Xs[q][j] for q in keys]), one) for j in range(16)]
            dCM = boot_diff(fast, C, M, n); dC0 = boot_diff(fast, C, [Xs[q][0] for q in keys], n)
            R = P.map(regret_clip, [(Xs[q], [], g) for q, g in zip(keys, GT)], chunksize=4)
            sigs = [[sig5(s) for s in Xs[q] if s] for q in keys]
            ident = float(np.mean([len(set(s)) == 1 and len(s) == 16 for s in sigs]))
            nov = float(np.mean([all(sig5(c) != t for t in s) for c, s in zip(C, sigs)]))
            ngrp = float(np.mean([ng5([x for s in Xs[q] for x in s]) for q in keys]))
            cov = float(np.mean([c for c in (cov5([x for s in Xs[q] for x in s], g) for q, g in zip(keys, GT)) if c is not None]))
            ew_osel = Fast.f(fast.pr([r["o_sel"] for r in R]), one); ew_ocon = Fast.f(fast.pr([r["o_con"] for r in R]), one)
            res = dict(n=n, single_mean=float(np.mean(single)), single_sd=float(np.std(single, ddof=1)), mbr=Fast.f(fast.pr(M), one),
                       construct=Fast.f(fast.pr(C), one), c_minus_m=dCM, c_minus_single0=dC0, identical=ident, novel=nov, groups=ngrp, coverage=cov,
                       oracle_sel=ew_osel, oracle_con=ew_ocon, headroom=ew_ocon - ew_osel, sel_regret=float(np.mean([r["u_ex"] - r["u_sel"] for r in R])))
            out[name] = res
            L.append(f"- {name} ({n} clips): single answer {res['single_mean']:.2f} (SD {res['single_sd']:.2f}); MBR {res['mbr']:.2f}; CONSTRUCT "
                     f"{res['construct']:.2f}; CONSTRUCT - MBR {dCM[0]:+.2f} [{dCM[1]:+.2f}, {dCM[2]:+.2f}]; CONSTRUCT - answer 0 {dC0[0]:+.2f} "
                     f"[{dC0[1]:+.2f}, {dC0[2]:+.2f}] | groups in crowd (mean over five wheels) {ngrp:.2f}; identical signatures {100 * ident:.1f}%; coverage "
                     f"{100 * cov:.1f}%; novel {100 * nov:.1f}%; oracle selection / construction {ew_osel:.2f} / {ew_ocon:.2f} (headroom "
                     f"{ew_ocon - ew_osel:+.2f}); selection regret (R-hat) {res['sel_regret']:.4f}")
            print(L[-1], flush=True)
    return out, L


# ---------------------------------------------------------------- rq3
def part_rq3(a, data):
    NM = load_norm_map(f"{a.sp}/multimer/track2/build_ensemble_v16.py")
    out, L = {"sets": {}}, [f"# Addendum 7, items 14, 15, 17, 18 ({a.backbone}; v25_analyses.py rq3; aggregate only)", ""]
    preds, crowd = {}, {}
    for ds, (keys, X, Xs, GT) in data.items():
        C = [construct_cell(Xs[q], [], G_, EW_) for q in keys]; M = [mbr_pick(Xs[q], parse(X[q].get("greedy") or ""), G_) for q in keys]
        SN = {q: [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[q]] for q in keys}
        fast = Fast(EW_, GT)
        B = {b: [construct_beta(Xs[q], [], EW_, fast, b, n_cand=12, kmax=6) for q in keys] for b in BETAS}
        T = {t: [multimer_rule(SN[q], t) for q in keys] for t in TAUS}; Kk = {k: [kofn(Xs[q], k) for q in keys] for k in range(1, 17)}
        preds[ds] = dict(C=C, B=B, T=T, K=Kk)

        def card(Ys):
            w = [len(y) for y in Ys]; g = [[len(EW_.groups(y, wh)) for wh in WHEELS] for y in Ys]
            return dict(words=float(np.mean(w)), groups_by_wheel=[float(x) for x in np.mean(g, 0)],
                        groups_mean5=float(np.mean(g)),
                        hist_5={str(k): float(np.mean([min(v, 6) == k for x in g for v in x])) for k in range(7)})
        ans = [s for q in keys for s in Xs[q] if s]
        cd = dict(reference=card(GT), answers=card(ans), construct=card(C), mbr=card(M))
        sw = lambda Ys: {b: v for b, v in zip(("ew", "p", "r"), EW_.corpus(GT, Ys))}  # noqa: E731
        sweep = dict(beta={str(b): dict(**sw(B[b]), words=float(np.mean([len(y) for y in B[b]]))) for b in BETAS},
                     tau={str(t): dict(**sw(T[t]), words=float(np.mean([len(y) for y in T[t]]))) for t in TAUS},
                     k={str(k): dict(**sw(Kk[k]), words=float(np.mean([len(y) for y in Kk[k]]))) for k in range(1, 17)})
        # density signal (item 18), per clip
        refg = [ng5(g) for g in GT]
        feats = dict(groups_per_answer=[float(np.mean([ng5(s) for s in Xs[q] if s] or [0])) for q in keys],
                     union_groups=[ng5([x for s in Xs[q] for x in s]) for q in keys],
                     entropy=[entropy1(Xs[q]) for q in keys], words_per_answer=[float(np.mean([len(s) for s in Xs[q] if s] or [0])) for q in keys])
        crowd[ds] = (refg, feats)
        sp_ = {f: spearman(v, refg) for f, v in feats.items()}
        out["sets"][ds] = dict(cardinality=cd, sweep=sweep, spearman_refgroups=sp_, set_mean_refgroups=float(np.mean(refg)),
                               set_mean_feats={f: float(np.mean(v)) for f, v in feats.items()})
        L += [f"## {ds}", "- cardinality (words; groups on wheels 1..5 | mean): " + "; ".join(
            f"{n}: {v['words']:.2f} words, groups " + "/".join(f"{x:.2f}" for x in v["groups_by_wheel"]) + f" | {v['groups_mean5']:.2f}" for n, v in cd.items()),
              "- group-count histogram of references, clip x wheel pooled (0..6+): " + ", ".join(f"{100 * v:.0f}%" for v in cd["reference"]["hist_5"].values()),
              "- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): " + ", ".join(f"{100 * v:.0f}%" for v in cd["construct"]["hist_5"].values()),
              "- beta sweep (EW-F / P / R / words): " + "; ".join(f"{b}: {v['ew']:.2f}/{v['p']:.1f}/{v['r']:.1f}/{v['words']:.2f}" for b, v in sweep["beta"].items()),
              "- density signal: Spearman(crowd stat, reference groups, mean over five wheels) " + ", ".join(f"{f} {v:+.3f}" for f, v in sp_.items()), ""]
        print("\n".join(L[-6:]), flush=True)
    # transfer matrix (item 17): parameter selected on row set, EW-F on column set minus label-free CONSTRUCT
    sel = {}
    for ds in data:
        GT = data[ds][3]; p = preds[ds]
        sel[ds] = dict(beta=max(BETAS, key=lambda b: EW_.corpus(GT, p["B"][b])[0]), tau=max(TAUS, key=lambda t: EW_.corpus(GT, p["T"][t])[0]),
                       k=max(range(1, 17), key=lambda k: EW_.corpus(GT, p["K"][k])[0]))
    TM = {}
    for m, key in (("beta", "B"), ("tau", "T"), ("k", "K")):
        TM[m] = {r: {c: EW_.corpus(data[c][3], preds[c][key][sel[r][m]])[0] - EW_.corpus(data[c][3], preds[c]["C"])[0] for c in data} for r in data}
    out["selected"] = sel; out["transfer"] = TM
    L += ["## Transfer matrix (item 17): value selected on the row set, EW-F on the column set minus label-free CONSTRUCT", ""]
    for m in TM:
        L += [f"{m}: | selected on | " + " | ".join(data) + " |", "|---|" + "---|" * len(data)]
        L += [f"| {r} ({sel[r][m]}) | " + " | ".join(f"{TM[m][r][c]:+.2f}" for c in data) + " |" for r in data] + [""]
    # density signal across sets (item 18): leave-one-set-out linear prediction of the per-clip reference group count (mean over five wheels)
    names = list(feats)
    Xall = {ds: np.column_stack([crowd[ds][1][f] for f in names] + [np.ones(len(crowd[ds][0]))]) for ds in data}
    yall = {ds: np.array(crowd[ds][0], float) for ds in data}
    lo = {}
    for ds in data:
        Xtr = np.vstack([Xall[d] for d in data if d != ds]); ytr = np.concatenate([yall[d] for d in data if d != ds])
        w = np.linalg.lstsq(Xtr, ytr, rcond=None)[0]; pr = Xall[ds] @ w
        lo[ds] = dict(pred_mean=float(pr.mean()), true_mean=float(yall[ds].mean()), r2=float(1 - ((yall[ds] - pr) ** 2).sum() / ((yall[ds] - yall[ds].mean()) ** 2).sum()))
    out["loso"] = lo
    L += ["## Density signal across sets (item 18): leave-one-set-out linear prediction of reference groups per clip (mean over five wheels)", ""]
    L += [f"- {ds}: predicted mean {v['pred_mean']:.2f} vs true {v['true_mean']:.2f}; per-clip R^2 {v['r2']:+.3f}" for ds, v in lo.items()]
    L += ["- set-level means (reference groups; crowd groups per answer, union groups, entropy, words per answer): "
          + "; ".join(f"{ds}: {out['sets'][ds]['set_mean_refgroups']:.2f} | " + ", ".join(f"{v:.2f}" for v in out['sets'][ds]['set_mean_feats'].values()) for ds in data), ""]
    # controlled thinning (item 15), MER2025-FG: group-level vs word-level, 20 seeds
    ds = "MER2025-FG"; keys, X, Xs, GT = data[ds]; p = preds[ds]; rng = np.random.default_rng(7); TH = {}
    for mode in ("group", "word"):
        for k in range(1, 7):
            rows = []
            for _ in range(20):
                GTk = []
                for g in GT:
                    if mode == "word":
                        GTk.append(list(rng.permutation(g)[:k]) if len(g) > k else list(g))
                    else:
                        by = defaultdict(list)
                        for x in g:
                            by[sig_word(x)].append(x)
                        grp = sorted((x for x in by if x is not None), key=lambda t: tuple(tuple(sorted(v)) for v in t))
                        keep = [grp[i] for i in rng.permutation(len(grp))[:k]] if len(grp) > k else grp
                        # emotions = clusters of words with the same 5-wheel signature; unmapped words carry no group and stay
                        GTk.append([x for gg in keep for x in by[gg]] + by.get(None, []))
                f = Fast(EW_, GTk); one = np.ones(len(GTk))
                eb = {b: Fast.f(f.pr(p["B"][b]), one) for b in BETAS}; et = {t: Fast.f(f.pr(p["T"][t]), one) for t in TAUS}
                bb = max(eb, key=eb.get); tt = max(et, key=et.get)
                rows.append(dict(words=float(np.mean([len(x) for x in GTk])), groups=float(np.mean([ng5(x) for x in GTk])),
                                 beta=bb, tau=tt, gain_beta=eb[bb] - eb[1.0]))
            TH[f"{mode}_{k}"] = {m: float(np.mean([r[m] for r in rows])) for m in rows[0]}
    out["thinning"] = TH
    L += ["## Controlled thinning of MER2025-FG references (item 15), 20 seeds: mean words / groups (mean over five wheels) per reference; emotions removed as clusters of words with the same five-wheel signature; selected beta, "
          "selected tau, gain of best beta over beta = 1", ""]
    L += [f"- {m}-level, at most {k}: {v['words']:.2f} words / {v['groups']:.2f} groups; beta {v['beta']:.2f}; tau {v['tau']:.2f}; gain {v['gain_beta']:+.2f}"
          for m in ("group", "word") for k in range(1, 7) for v in [TH[f"{m}_{k}"]]]
    print("\n".join(L[-30:]), flush=True)
    return out, L


# ---------------------------------------------------------------- ext (19, 20)
def part_ext(a, data):
    out, L = {"sets": {}}, [f"# Addendum 7, items 19 and 20 ({a.backbone}; v25_analyses.py ext; aggregate only)", "",
                            "A: CONSTRUCT (per-clip objective, crowd as is). B: corpus EW-F objective with the crowd as reference distribution, "
                            "coordinate ascent over each clip's candidate sets (A, CONSTRUCT-beta for every beta, MBR, the sampled answers; C is not in B's menu), "
                            "label-free and transductive. C: CONSTRUCT with samples weighted so that their group-count distribution (mean over the five wheels, rounded) matches the target references "
                            "(oracle, diagnostic). D: B with the weights of C.", ""]
    BSD = {}
    for ds, (keys, X, Xs, GT) in data.items():
        n = len(keys); fast = Fast(EW_, GT); one = np.ones(n)
        cnt5 = lambda Y: min(int(round(ng5(Y))), 6)  # noqa: E731  (group count averaged over the five wheels, rounded)
        m_ref = Counter(cnt5(g) for g in GT); m_ans = Counter(cnt5(s) for q in keys for s in Xs[q] if s)
        tot_r, tot_a = sum(m_ref.values()), sum(m_ans.values())
        wfun = lambda s: (m_ref.get(cnt5(s), 0) / tot_r) / (m_ans[cnt5(s)] / tot_a) if s else 0.0  # noqa: E731
        A = [construct_cell(Xs[q], [], G_, EW_) for q in keys]
        Cw = []
        for q in keys:
            w = [wfun(s) for s in Xs[q]]
            Cw.append(construct_cell(Xs[q], [], G_, EW_, weights=w) if sum(w) > 0 else A[len(Cw)])
        def menu(i, q, with_c):
            S = Xs[q]; cs = [A[i]] + ([Cw[i]] if with_c else []) + [mbr_pick(S, parse(X[q].get("greedy") or ""), G_)] + [s for s in S if s]
            cs += [construct_beta(S, [], EW_, fast, b, n_cand=12, kmax=6) for b in BETAS]
            uniq = []
            for c in cs:
                if c and sorted(c) not in [sorted(u) for u in uniq]:
                    uniq.append(c)
            return uniq
        # B must stay label-free: its menu excludes C (whose weights use the target references); D keeps C in its menu
        # (fix 2026-12-18: the first runs gave B the menu with C)
        cands_lf = [menu(i, q, False) for i, q in enumerate(keys)]
        cands = [menu(i, q, True) for i, q in enumerate(keys)]

        def stats(i, c, weights):
            """Expected per-wheel P, R and evaluable mass of candidate c on clip i, with the samples as references."""
            ym = G_.masks(c); ny = [v.bit_count() for v in ym]; P = np.zeros(5); R = np.zeros(5); Mw = np.zeros(5)
            S = Xs[keys[i]]; ws = weights[i]; tw = sum(ws)
            for s, wt in zip(S, ws):
                if not s or wt <= 0:
                    continue
                sm = G_.masks(s)
                for w in range(5):
                    if sm[w]:
                        Mw[w] += wt
                        inter = (ym[w] & sm[w]).bit_count() if ny[w] else 0
                        if ny[w]:
                            P[w] += wt * inter / ny[w]
                        R[w] += wt * inter / sm[w].bit_count()
            return (P / tw, R / tw, Mw / tw) if tw else (P, R, Mw)

        def corpus_opt(weights, init, cands):
            ST = [[stats(i, c, weights) for c in cands[i]] for i in range(n)]
            ch = [next((j for j, c in enumerate(cands[i]) if sorted(c) == sorted(init[i])), 0) for i in range(n)]
            sP = sum(ST[i][ch[i]][0] for i in range(n)); sR = sum(ST[i][ch[i]][1] for i in range(n)); sM = sum(ST[i][ch[i]][2] for i in range(n))
            obj = lambda P, R, M: float(np.mean([2 * p * r / (p + r) if p + r else 0 for p, r in zip(P / np.maximum(M, 1e-12), R / np.maximum(M, 1e-12))]))  # noqa: E731
            cur = obj(sP, sR, sM)
            for sweep in range(10):
                changed = 0
                for i in range(n):
                    P0, R0, M0 = sP - ST[i][ch[i]][0], sR - ST[i][ch[i]][1], sM - ST[i][ch[i]][2]
                    vals = [obj(P0 + s[0], R0 + s[1], M0 + s[2]) for s in ST[i]]; j = int(np.argmax(vals))
                    if vals[j] > cur + 1e-12 and j != ch[i]:
                        ch[i] = j; sP, sR, sM = P0 + ST[i][j][0], R0 + ST[i][j][1], M0 + ST[i][j][2]; cur = vals[j]; changed += 1
                if not changed:
                    break
            return [cands[i][ch[i]] for i in range(n)], sweep + 1
        w1 = [[1.0] * len(Xs[q]) for q in keys]; wd = [[wfun(s) for s in Xs[q]] for q in keys]
        B, itB = corpus_opt(w1, A, cands_lf); D, itD = corpus_opt(wd, Cw, cands)
        # mechanism: where does B change the per-clip decision (label-free description)
        dw = np.array([len(b) - len(x) for b, x in zip(B, A)]); ent = np.array([entropy1(Xs[q]) for q in keys]); qe = q5(ent)
        mech = dict(more=float((dw > 0).mean()), fewer=float((dw < 0).mean()), same_set=float(np.mean([sorted(b) == sorted(x) for b, x in zip(B, A)])),
                    dwords_by_entropy_quintile=[float(dw[qe == k].mean()) for k in range(5)],
                    groups5=dict(A=float(np.mean([ng5(x) for x in A])), B=float(np.mean([ng5(x) for x in B]))),
                    menu_size=float(np.mean([len(c) for c in cands_lf])))
        PR = {m: fast.pr(v) for m, v in (("A", A), ("B", B), ("C", Cw), ("D", D))}; pt = {m: Fast.f(v, one) for m, v in PR.items()}
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
        BS = {m: np.array([Fast.f(v, w) for w in BW]) for m, v in PR.items()}
        BSD[ds] = {"B-A": BS["B"] - BS["A"], "C-A": BS["C"] - BS["A"], "D-B": BS["D"] - BS["B"], "D-C": BS["D"] - BS["C"]}
        dd = {k: (float(np.mean(v)) if False else pt[k[0]] - pt[k[2]], *map(float, np.percentile(v, [2.5, 97.5]))) for k, v in BSD[ds].items()}
        out["sets"][ds] = dict(ew=pt, diffs=dd, words={m: float(np.mean([len(y) for y in v])) for m, v in (("A", A), ("B", B), ("C", Cw), ("D", D))},
                               sweeps={"B": itB, "D": itD}, mechanism=mech)
        L += [f"## {ds} ({n} clips)", "- EW-F: " + ", ".join(f"{m} {v:.2f} ({out['sets'][ds]['words'][m]:.2f} words)" for m, v in pt.items()),
              "- " + "; ".join(f"{k} {v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]" for k, v in dd.items()),
              f"- B vs A (label-free): same set {100 * mech['same_set']:.1f}% of clips; more words {100 * mech['more']:.1f}%; fewer {100 * mech['fewer']:.1f}%; "
              f"groups (5-wheel mean) A {mech['groups5']['A']:.2f} -> B {mech['groups5']['B']:.2f}; word change by crowd-entropy quintile (low -> high) "
              + ", ".join(f"{v:+.2f}" for v in mech["dwords_by_entropy_quintile"]) + f"; menu {mech['menu_size']:.1f} sets per clip", ""]
        print("\n".join(L[-3:]), flush=True)
    pooled = {k: np.mean([BSD[ds][k] for ds in data], 0) for k in ("B-A", "C-A", "D-B", "D-C")}
    out["pooled"] = {k: (float(np.mean([out["sets"][ds]["diffs"][k][0] for ds in data])), *map(float, np.percentile(v, [2.5, 97.5]))) for k, v in pooled.items()}
    worst = min(out["sets"][ds]["diffs"]["B-A"][0] for ds in data)
    q3 = out["pooled"]["B-A"][1] > 0 and worst > -0.5
    L += ["## Pooled over the four sets", ""] + [f"- {k}: {v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]" for k, v in out["pooled"].items()]
    L += [f"- Q3 (switch method only if B - A pooled lower bound > 0 and no set below -0.5; worst set {worst:+.2f}): {'HOLDS' if q3 else 'NOT MET'}"]
    out["Q3"] = q3
    print("\n".join(L[-7:]), flush=True)
    return out, L


def main(a):
    init(a.sp)
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{a.sp}/spec_v20b.json"))
    data = {}
    if a.part != "trained" or True:
        for ds in SETS:
            keys, X, Xs, GT = load_any(a.backbone, ds, a.sp, spec_mc, a4)
            if a.limit:  # smoke test only
                GT = GT[:a.limit]; keys = keys[:a.limit]
            data[ds] = (keys, X, Xs, GT)
    out, L = {"rq1": part_rq1, "rq2": part_rq2, "trained": part_trained, "rq3": part_rq3, "ext": part_ext}[a.part](a, data)
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1, default=str)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--part"); ap.add_argument("--backbone", choices=["7B", "3B", "MC"], default="7B")
    ap.add_argument("--out"); ap.add_argument("--json"); ap.add_argument("--procs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0)
    main(ap.parse_args())
