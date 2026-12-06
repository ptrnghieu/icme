"""Addendum 2 analyses E6 (utility ablation) and E8 (RQ1 calibration); pre-registered in ideas/F1_prereg2_2026-12-06.md section 6
(addendum 2) before this script reads any test label. Data: the Omni-3B vLLM run (labels_V_*). Aggregate numbers only.

E6  CONSTRUCT with the utility replaced, everything else as U0 (12 candidates ranked by sample frequency, greedy addition while the
    expected utility over the 16 samples increases, at most 6 labels):
      U0      : emotion-wheel F1 per wheel on group sets, mean of the 5 wheels (= the metric's per-clip score)   [method]
      W-F1    : F1 on exact words
      W-JAC   : Jaccard on exact words
      G1-F1   : F1 on wheel-1 groups only
      G-P     : group precision only (mean of 5 wheels)
      G-R     : group recall only (mean of 5 wheels)
    Corpus EW-F, P, R, labels per set; paired bootstrap (2,000, seed 7) of U0 - each variant.
E8  RQ1 calibration. Unit = (clip, candidate label) for every distinct in-vocabulary label of the 16 samples; outcome = the label's
    wheel-1 group is in the GT wheel-1 groups. Scores: word frequency (share of samples containing the word) and group frequency
    (share of samples containing any word of its wheel-1 group). AUROC of each, with a clip-level bootstrap CI of the difference
    (2,000, seed 7); expected calibration error (10 equal-width bins) and the reliability table of group frequency.
Usage: python v6_analysis.py --labels labels_V_x.jsonl --set NAME --mapping npz --report out.md [--gt_csv csv | --emos dir]
"""
import argparse, csv, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p16_density import Fast  # noqa: E402
from v2_score import best_by_key, emos_gt  # noqa: E402

N_CAND, K_MAX = 12, 6


def f1(a, b):
    return 2 * len(a & b) / (len(a) + len(b)) if a and b else 0.0


def make_util(kind):
    """u(pred_repr, ref_repr) where repr = (word set, [group set per wheel])."""
    def mean_w(fn):
        def u(p, r):
            v = [fn(pg, rg) for pg, rg in zip(p[1], r[1]) if rg]
            return float(np.mean(v)) if v else 0.0
        return u
    return {"U0": mean_w(f1),
            "W-F1": lambda p, r: f1(p[0], r[0]),
            "W-JAC": lambda p, r: len(p[0] & r[0]) / len(p[0] | r[0]) if (p[0] | r[0]) else 0.0,
            "G1-F1": lambda p, r: f1(p[1][0], r[1][0]) if r[1][0] else 0.0,
            "G-P": mean_w(lambda pg, rg: len(pg & rg) / len(pg) if pg else 0.0),
            "G-R": mean_w(lambda pg, rg: len(pg & rg) / len(rg))}[kind]


def construct(S, ew, grp, util):
    cnt = {}
    for s in S:
        for x in set(s):
            cnt[x] = cnt.get(x, 0) + 1
    cands = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)][:N_CAND]
    refs = [(set(s), [set().union(*[grp(x, w) for x in s]) for w in WHEELS]) for s in S if s]
    if not refs:
        return cands[:1]
    cur, best = [], -1.0
    while len(cur) < K_MAX:
        gain = None
        for x in cands:
            if x in cur:
                continue
            c = cur + [x]; p = (set(c), [set().union(*[grp(y, w) for y in c]) for w in WHEELS])
            u = float(np.mean([util(p, r) for r in refs]))
            if gain is None or u > gain[0]:
                gain = (u, x)
        if gain is None or gain[0] <= best:
            break
        best = gain[0]; cur.append(gain[1])
    return cur or cands[:1]


def auroc(y, s):
    y = np.asarray(y); s = np.asarray(s, float); pos, neg = s[y == 1], s[y == 0]
    if not len(pos) or not len(neg):
        return float("nan")
    # average ranks for ties
    allv = np.concatenate([pos, neg]); order = np.argsort(allv, kind="mergesort"); ranks = np.empty(len(allv)); i = 0
    sv = allv[order]
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
    return float((ranks[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def main(a):
    ew = EW(a.mapping); fast = None
    X = {k: r for k, r in best_by_key(a.labels).items() if len(r["samples"]) >= 16}
    keys = sorted(X)
    if a.set == "EmoS-MELD":
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(a.emos)[0]); keys = [k for k in keys if k in keep]
        g = emos_gt(a.emos); gt = {k: g[k] for k in keys}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    n = len(keys); S = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}; GT = [gt[k] for k in keys]
    fast = Fast(ew, GT); grp = fast.grp; one = np.ones(n)
    L = [f"# Addendum-2 analyses E6 / E8, {a.set} ({n} clips)", "", "## E6. Utility ablation inside CONSTRUCT", "",
         "| utility | EW-F L1 | P | R | labels per set | U0 - this [95% CI] |", "|---|---|---|---|---|---|"]
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    PR = {}
    for kind in ("U0", "W-F1", "W-JAC", "G1-F1", "G-P", "G-R"):
        u = make_util(kind); P = [construct(S[k], ew, grp, u) for k in keys]; PR[kind] = (fast.pr(P), P)
    b0 = np.array([Fast.f(PR["U0"][0], w) for w in BW])
    for kind, (pr, P) in PR.items():
        F, Pp, R = ew.corpus(GT, P)[:3]
        if kind == "U0":
            d = "—"
        else:
            bd = b0 - np.array([Fast.f(pr, w) for w in BW]); lo, hi = np.percentile(bd, [2.5, 97.5])
            d = f"{Fast.f(PR['U0'][0], one) - Fast.f(pr, one):+.2f} [{lo:+.2f}, {hi:+.2f}]"
        L.append(f"| {kind} | {F:.2f} | {Pp:.2f} | {R:.2f} | {np.mean([len(x) for x in P]):.2f} | {d} |")

    # E8: calibration
    clip, y, sw, sg = [], [], [], []
    for i, k in enumerate(keys):
        g1 = ew.groups(GT[i], "wheel1"); ne = [s for s in S[k] if s]
        if not ne or not g1:
            continue
        words = sorted({x for s in ne for x in s if ew.in_vocab(x)})
        sgrp = [set().union(*[grp(x, "wheel1") for x in s]) for s in ne]
        for x in words:
            gx = grp(x, "wheel1")
            clip.append(i); y.append(int(bool(gx & g1)))
            sw.append(np.mean([x in s for s in ne])); sg.append(np.mean([bool(gx & q) for q in sgrp]))
    clip, y, sw, sg = map(np.array, (clip, y, sw, sg))
    aw, ag = auroc(y, sw), auroc(y, sg)
    uc = np.unique(clip); idx = {c: np.flatnonzero(clip == c) for c in uc}; rng2 = np.random.default_rng(7); diffs = []
    for _ in range(a.boot):
        pick = np.concatenate([idx[c] for c in rng2.choice(uc, len(uc), replace=True)])
        diffs.append(auroc(y[pick], sg[pick]) - auroc(y[pick], sw[pick]))
    lo, hi = np.nanpercentile(diffs, [2.5, 97.5])
    bins = np.minimum((sg * 10).astype(int), 9); ece = sum(abs(y[bins == b].mean() - sg[bins == b].mean()) * np.mean(bins == b) for b in range(10) if np.any(bins == b))
    L += ["", "## E8. RQ1: does the crowd predict which labels are right?", "",
          f"units (clip, candidate label): {len(y)}; share correct (wheel-1 group in GT): {100 * y.mean():.1f}%",
          f"- AUROC word frequency {aw:.3f}; AUROC group frequency {ag:.3f}; group - word {ag - aw:+.3f} [{lo:+.3f}, {hi:+.3f}] (clip bootstrap)",
          f"- ECE of group frequency (10 bins): {ece:.3f}", "", "| group frequency bin | units | mean frequency | share correct |", "|---|---|---|---|"]
    for b in range(10):
        m = bins == b
        if m.any():
            L.append(f"| {b / 10:.1f}-{(b + 1) / 10:.1f} | {m.sum()} | {sg[m].mean():.2f} | {y[m].mean():.2f} |")
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "set", "mapping", "report", "gt_csv", "emos"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--boot", type=int, default=2000)
    main(ap.parse_args())
