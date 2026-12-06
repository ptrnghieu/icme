"""Constants of CONSTRUCT and the content of the inner crowd (descriptive; config ideas/F1_config_frozen_2026-12-06.md).
Label-free part (any set): how often the caps bind
  - distinct in-vocabulary labels in the 16 samples per clip (cap: 12 candidates), and whether a U0 label comes from rank > 12;
  - U0 set size distribution (cap: 6 labels); labels per sample.
GT part (dev freely; test sets only under addendum 2):
  - coverage of the GT by the crowd, as a function of N (1, 2, 4, 8, 16; 20 random sample subsets, seed 3): share of GT labels
    (exact word), of GT wheel-1 groups, and of GT groups averaged over the 5 wheels, present in the union of the N samples;
  - coverage by the top-K candidates (K = 4, 6, 8, 12, 16, all) of the 16-sample crowd;
  - U0 corpus EW-F when varying one constant at a time: N in {1, 2, 4, 8, 16} (20 subsets), n_cand in {4, 6, 8, 12, 16, 24, all},
    k_max in {1, 2, 3, 4, 6, 8, 12}; MBR and GREEDY for reference.
Aggregate numbers only.
Usage: python v5_crowd.py --labels labels_V_x.jsonl --set NAME --mapping npz --report out.md [--gt_csv csv | --emos dir] [--labelfree 1]
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t3_score  # noqa: E402
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from t3_score import Groups, construct_cell  # noqa: E402
from v2_score import best_by_key, emos_gt  # noqa: E402

NS, NCANDS, KMAXS = (1, 2, 4, 8, 16), (4, 6, 8, 12, 16, 24, 999), (1, 2, 3, 4, 6, 8, 12)


def u0(S, ew, G, n_cand=12, k_max=6):
    t3_score.N_CAND, t3_score.K_MAX = n_cand, k_max
    try:
        return construct_cell(S, [], G, ew)
    finally:
        t3_score.N_CAND, t3_score.K_MAX = 12, 6


def ranked(S, ew):
    cnt = {}
    for s in S:
        for x in set(s):
            cnt[x] = cnt.get(x, 0) + 1
    return [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)]


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    X = {k: r for k, r in best_by_key(a.labels).items() if len(r["samples"]) >= 16}
    keys = sorted(X)
    if a.set == "EmoS-MELD" and a.emos:
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(a.emos)[0]); keys = [k for k in keys if k in keep]
    S = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}; n = len(keys)
    R = {k: ranked(S[k], ew) for k in keys}; P0 = {k: u0(S[k], ew, G) for k in keys}
    L = [f"# Inner crowd and CONSTRUCT constants, {a.set} ({n} clips)", "", "## Label-free"]
    nd = np.array([len(R[k]) for k in keys]); sz = np.array([len(P0[k]) for k in keys])
    beyond = np.mean([any(x not in R[k][:12] for x in P0[k]) for k in keys])
    L += [f"- labels per sample: mean {np.mean([len(s) for k in keys for s in S[k]]):.2f}; empty samples "
          f"{100 * np.mean([not s for k in keys for s in S[k]]):.1f}%",
          f"- distinct in-vocabulary labels in the 16 samples: mean {nd.mean():.1f}, median {np.median(nd):.0f}; clips with > 12: {100 * np.mean(nd > 12):.1f}%",
          f"- U0 sets using a label ranked below 12: {100 * beyond:.1f}% (impossible by construction; check)",
          f"- U0 set size: mean {sz.mean():.2f}; distribution " + ", ".join(f"{s}: {100 * np.mean(sz == s):.1f}%" for s in range(1, 7)),
          f"- U0 sets at the cap of 6 labels: {100 * np.mean(sz == 6):.1f}%"]
    if a.labelfree:
        open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L)); return
    if a.set == "EmoS-MELD":
        g = emos_gt(a.emos); gt = {k: g[k] for k in keys}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    GT = [gt[k] for k in keys]
    gw = {k: [ew.groups(gt[k], w) for w in WHEELS] for k in keys}

    def cover(k, labels):
        words = set(labels); gs = [ew.groups(list(labels), w) for w in WHEELS]
        wcov = np.mean([x in words for x in gt[k]]) if gt[k] else np.nan
        per = [len(g & h) / len(g) for g, h in zip(gw[k], gs) if g]
        return wcov, (len(gw[k][0] & gs[0]) / len(gw[k][0]) if gw[k][0] else np.nan), (np.mean(per) if per else np.nan)
    rng = np.random.default_rng(3)
    L += ["", "## Coverage of the reference labels by the crowd (union of N samples; 20 random subsets for N < 16)", "",
          "| N | exact GT words | GT wheel-1 groups | GT groups, mean of 5 wheels | U0 EW-F | MBR EW-F |", "|---|---|---|---|---|---|"]
    for N in NS:
        reps = 1 if N == 16 else 20; cw, c1, c5, fu, fm = [], [], [], [], []
        for _ in range(reps):
            sub = {k: [S[k][i] for i in sorted(rng.choice(16, N, replace=False))] for k in keys}
            cv = np.array([cover(k, [x for s in sub[k] for x in s]) for k in keys])
            cw.append(np.nanmean(cv[:, 0])); c1.append(np.nanmean(cv[:, 1])); c5.append(np.nanmean(cv[:, 2]))
            fu.append(ew.corpus(GT, [u0(sub[k], ew, G) for k in keys])[0])
            idx = {k: [i for i in range(16)] for k in keys}
            fm.append(ew.corpus(GT, [p13_decode({"greedy": X[k].get("greedy") or "", "samples": [X[k]["samples"][i] for i in
                                                  sorted(rng.choice(16, N, replace=False))] if N < 16 else X[k]["samples"][:16]}, ew)["MBR"] for k in keys])[0])
        L.append(f"| {N} | {100 * np.mean(cw):.1f}% | {100 * np.mean(c1):.1f}% | {100 * np.mean(c5):.1f}% | {np.mean(fu):.2f} | {np.mean(fm):.2f} |")
    L += ["", "## Coverage by the top-K candidates of the 16-sample crowd", "", "| K | exact GT words | GT wheel-1 groups | GT groups, 5 wheels |", "|---|---|---|---|"]
    for K in NCANDS:
        cv = np.array([cover(k, R[k][:K]) for k in keys])
        L.append(f"| {'all' if K == 999 else K} | {100 * np.nanmean(cv[:, 0]):.1f}% | {100 * np.nanmean(cv[:, 1]):.1f}% | {100 * np.nanmean(cv[:, 2]):.1f}% |")
    L += ["", "## U0 corpus EW-F, one constant varied at a time (default n_cand 12, k_max 6, N 16)", ""]
    L.append("- n_cand: " + ", ".join(f"{'all' if c == 999 else c}: {ew.corpus(GT, [u0(S[k], ew, G, n_cand=c) for k in keys])[0]:.2f}" for c in NCANDS))
    L.append("- k_max: " + ", ".join(f"{m}: {ew.corpus(GT, [u0(S[k], ew, G, k_max=m) for k in keys])[0]:.2f}" for m in KMAXS))
    L.append(f"- reference: GREEDY {ew.corpus(GT, [parse(X[k].get('greedy') or '') for k in keys])[0]:.2f}; mean GT labels per clip {np.mean([len(g) for g in GT]):.2f}")
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "set", "mapping", "report", "gt_csv", "emos"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--labelfree", type=int, default=0)
    main(ap.parse_args())
