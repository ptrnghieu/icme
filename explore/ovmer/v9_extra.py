"""Addendum 6 (descriptive, 2026-12-08): inner-crowd and decision-space analyses for the figures of the F1 paper, on the Omni-3B and
Omni-7B vLLM runs (16 samples + greedy). Registered in ideas/F1_prereg2_2026-12-06.md section 10 before running. Aggregate only.

Per set and backbone:
  A  RQ1 evidence: AUROC and AUPRC of wheel-1 group frequency vs exact-word frequency for every distinct in-vocabulary word of the
     crowd (correct = its wheel-1 group is in the reference); reliability table (10 bins) of group frequency.
  A  crowd entropy: normalised entropy of the wheel-1 group vote distribution of the 16 samples; Spearman rho with the per-clip
     EW-F of CONSTRUCT; per-clip EW-F of CONSTRUCT by entropy quintile.
  C  composition: for each clip, the minimum number of samples whose union contains every word of the CONSTRUCT set (1 = some
     sample contains all of them); distribution 1 / 2 / 3 / >=4.
  C  diversity: mean pairwise Jaccard distance between the 5-wheel group signatures of the samples; share of novel clips and
     CONSTRUCT - MBR per-clip EW-F by diversity quintile.
  C  regret: per-clip oracle (vs reference) best sample and best subset of the 12 candidates are not recomputed here (sel_exact.py);
     here the per-clip difference R-hat(CONSTRUCT) - R-hat(MBR) (label-free) and the per-clip EW-F difference CONSTRUCT - MBR
     (mean, share > 0, share < 0, share = 0).
Usage: python v9_extra.py --spec spec.json --mapping npz --backbone 3B|7B --report out.md --json out.json [--sets A,B]
(2026-12-09: --sets and items-based sets added for MER2026-FG and E3mo of prereg 3; descriptive.)
"""
import argparse, itertools, json, math, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from t3_score import Groups, construct_cell  # noqa: E402
from v7_addendum4 import load_set, mbr_pick, rhat  # noqa: E402


def auroc(y, s):
    y = np.asarray(y); s = np.asarray(s, float); pos, neg = s[y == 1], s[y == 0]
    if not len(pos) or not len(neg):
        return float("nan")
    allv = np.concatenate([pos, neg]); order = allv.argsort(); r = np.empty(len(allv)); r[order] = np.arange(1, len(allv) + 1)
    for v in np.unique(allv):  # average ranks for ties
        m = allv == v; r[m] = r[m].mean()
    return float((r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def auprc(y, s):
    y = np.asarray(y); s = np.asarray(s, float); o = np.argsort(-s, kind="mergesort"); y = y[o]; s = s[o]
    tp = 0; ap = 0.0; P = y.sum(); i = 0; n = len(y)
    while i < n:  # handle ties as one threshold
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        k = y[i:j].sum(); tp_new = tp + k
        if k:
            ap += (k / P) * (tp_new / j)
        tp = tp_new; i = j
    return float(ap)


def spearman(a, b):
    ra = np.argsort(np.argsort(a)); rb = np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def min_cover(Y, S):
    Y = set(Y)
    if not Y:
        return 0
    sets = [set(s) & Y for s in S if set(s) & Y]
    for k in range(1, 5):
        for c in itertools.combinations(range(len(sets)), k):
            if set().union(*[sets[i] for i in c]) >= Y:
                return k
    return 5


def load_items_set(ds, spec):
    """Prereg-3 sets (MER2026-FG, E3mo): reference from the 'gt' field of the items file; same clip filter as v10_score.py."""
    from p13_mbr import parse
    from v2_score import best_by_key
    s = spec[ds]; items = {json.loads(l)["key"]: json.loads(l) for l in open(s["items"])}
    X = {k: r for k, r in best_by_key(s["labels"]).items() if r.get("ds") == ds and len(r["samples"]) >= 16 and k in items}
    keys = sorted(k for k in X if items[k]["gt"])
    Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    Gr = {k: parse(X[k].get("greedy") or "") for k in keys}
    return keys, Xs, Gr, [items[k]["gt"] for k in keys]


def main(a):
    ew = EW(a.mapping); G = Groups(ew); spec = json.load(open(a.spec)); out = {}
    L = [f"# Addendum 6 ({a.backbone}): inner crowd and decision space (aggregate only)", ""]
    for ds in (a.sets.split(",") if a.sets else ("MER2025-FG", "OV-MERD+", "EmoS-MELD")):
        keys, Xs, Gr, GT = load_items_set(ds, spec) if "items" in spec[ds] else load_set(ds, spec, ew, 0); n = len(keys)
        C = [construct_cell(Xs[q], [], G, ew) for q in keys]; M = [mbr_pick(Xs[q], Gr[q], G) for q in keys]
        fc = np.array([ew.sample_f(g, c) for g, c in zip(GT, C)]); fm = np.array([ew.sample_f(g, m) for g, m in zip(GT, M)])
        # A: evidence
        yv, sg, sw = [], [], []
        for q, g in zip(keys, GT):  # same units as v6_analysis.py E8: non-empty samples, clips with a wheel-1 reference group
            S = [s for s in Xs[q] if s]; g1 = ew.groups(g, "wheel1")
            if not S or not g1:
                continue
            sig1 = [ew.groups(s, "wheel1") for s in S]
            for x in sorted({x for s in S for x in s if ew.in_vocab(x)}):
                gx = ew.groups([x], "wheel1")
                yv.append(int(bool(gx & g1))); sw.append(np.mean([x in s for s in S])); sg.append(np.mean([bool(gx & h) for h in sig1]))
        yv, sg, sw = map(np.array, (yv, sg, sw))
        bins = np.minimum((sg * 10).astype(int), 9); rel = [(b / 10, int((bins == b).sum()), float(sg[bins == b].mean()) if (bins == b).any() else float("nan"),
                                                             float(yv[bins == b].mean()) if (bins == b).any() else float("nan")) for b in range(10)]
        ece = float(sum(c * abs(m - o) for _, c, m, o in rel if c) / len(yv))
        # A: entropy
        ent = []
        for q in keys:
            cnt = {}
            for s in Xs[q]:
                for gg in ew.groups(s, "wheel1"):
                    cnt[gg] = cnt.get(gg, 0) + 1
            v = np.array(list(cnt.values()), float)
            ent.append(float(-(v / v.sum() * np.log(v / v.sum())).sum()) if len(v) else 0.0)
        ent = np.array(ent); eq = np.digitize(ent, np.quantile(ent, [.2, .4, .6, .8]))
        # C: composition, diversity, novel, regret
        sig = lambda Y: tuple(frozenset(ew.groups(Y, w)) for w in WHEELS)
        nov = np.array([all(sig(c) != sig(x) for x in Xs[q] if x) for q, c in zip(keys, C)])
        cov = np.array([min_cover(c, Xs[q]) for q, c in zip(keys, C)])
        div = []
        for q in keys:
            ss = [sig(s) for s in Xs[q] if s]; d = []
            for i in range(len(ss)):
                for j in range(i + 1, len(ss)):
                    inter = sum(len(x & y) for x, y in zip(ss[i], ss[j])); uni = sum(len(x | y) for x, y in zip(ss[i], ss[j]))
                    d.append(1 - inter / uni if uni else 0.0)
            div.append(float(np.mean(d)) if d else 0.0)
        div = np.array(div); dq = np.digitize(div, np.quantile(div, [.2, .4, .6, .8]))
        rc = np.array([rhat(c, Xs[q], G) for q, c in zip(keys, C)]); rm = np.array([rhat(m, Xs[q], G) for q, m in zip(keys, M)])
        dlt = fc - fm
        res = dict(n=n, auroc_group=auroc(yv, sg), auroc_word=auroc(yv, sw), auprc_group=auprc(yv, sg), auprc_word=auprc(yv, sw),
                   base_rate=float(yv.mean()), ece=ece, reliability=rel, spearman_entropy_fc=spearman(ent, fc),
                   fc_by_entropy_q=[float(fc[eq == k].mean()) for k in range(5)], entropy_q_edges=[float(x) for x in np.quantile(ent, [.2, .4, .6, .8])],
                   cover_dist={str(k): float((cov == k).mean()) for k in range(0, 6)}, novel=float(nov.mean()),
                   novel_by_div_q=[float(nov[dq == k].mean()) for k in range(5)], gain_by_div_q=[float(dlt[dq == k].mean()) for k in range(5)],
                   div_q_edges=[float(x) for x in np.quantile(div, [.2, .4, .6, .8])],
                   rhat_c_gt_m=float((rc > rm + 1e-12).mean()), rhat_c_lt_m=float((rc < rm - 1e-12).mean()),
                   dclip_mean=float(dlt.mean()), dclip_pos=float((dlt > 1e-12).mean()), dclip_neg=float((dlt < -1e-12).mean()),
                   dclip_pos_novel=float((dlt[nov] > 1e-12).mean()), dclip_neg_novel=float((dlt[nov] < -1e-12).mean()))
        out[ds] = res
        L += [f"## {ds} ({n} clips)",
              f"- RQ1: AUROC group {res['auroc_group']:.3f} / word {res['auroc_word']:.3f}; AUPRC group {res['auprc_group']:.3f} / word {res['auprc_word']:.3f} (base rate {res['base_rate']:.3f}); ECE {ece:.3f}",
              f"- reliability (bin, units, mean freq, share correct): " + "; ".join(f"{b:.1f}:{c}:{m:.2f}:{o:.2f}" for b, c, m, o in rel if c),
              f"- crowd entropy vs per-clip EW-F of CONSTRUCT: Spearman {res['spearman_entropy_fc']:+.3f}; by entropy quintile " + ", ".join(f"{x:.3f}" for x in res['fc_by_entropy_q']),
              f"- min samples covering the CONSTRUCT set: " + ", ".join(f"{k}: {100 * v:.1f}%" for k, v in res['cover_dist'].items() if v),
              f"- novel {100 * res['novel']:.1f}%; by diversity quintile novel " + ", ".join(f"{100 * x:.0f}%" for x in res['novel_by_div_q'])
              + "; per-clip CONSTRUCT - MBR " + ", ".join(f"{x:+.3f}" for x in res['gain_by_div_q']),
              f"- R-hat(CONSTRUCT) > R-hat(MBR) on {100 * res['rhat_c_gt_m']:.1f}% of clips, < on {100 * res['rhat_c_lt_m']:.1f}%",
              f"- per-clip EW-F CONSTRUCT - MBR: mean {res['dclip_mean']:+.4f}; > 0 on {100 * res['dclip_pos']:.1f}%, < 0 on {100 * res['dclip_neg']:.1f}% "
              f"(novel clips: > 0 {100 * res['dclip_pos_novel']:.1f}%, < 0 {100 * res['dclip_neg_novel']:.1f}%)", ""]
        print("\n".join(L[-9:]), flush=True)
    open(a.report, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("spec", "mapping", "backbone", "report", "json", "sets"):
        ap.add_argument("--" + x)
    main(ap.parse_args())
