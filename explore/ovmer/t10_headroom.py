"""Headroom decomposition of CONSTRUCT (2026-12-01): which stage of the pipeline holds the gap to the oracle ceiling?

Uses ground truth by design (oracle rows). Decisions are taken on the dev set (MER2025-FG); the OV-MERD+ rows are descriptive only and
must not be used to choose a method.
Pipeline: 16 sampled label lists -> candidate pool (in-vocabulary labels, top N_CAND = 12 by sample frequency) -> greedy set
construction under the expected utility -> predicted set. Per clip, GT utility = per-clip EW-F (mean over wheels, level 1); every
row is scored with the official corpus metric (ew_metric.corpus).
Rows:
  CONSTRUCT-U0 / U2m3        the method (no label used)
  ORACLE-SIZE (model order)   greedy order of CONSTRUCT-U0 continued to K_MAX = 6; the prefix length chosen with GT per clip
  ORACLE-SIZE (freq order)    candidates ranked by sample frequency; prefix length (1..12) chosen with GT per clip
  CARDINALITY = |GT|          frequency ranking, size = number of GT labels (capped at 12): the value of knowing only the count
  ORACLE-RANK (model size)    the pool reordered with GT (candidates whose groups hit the GT first, then by frequency); size = size of
                              the CONSTRUCT-U0 set: the value of a perfect ranking at the model's own size
  ORACLE-SUBSET pool 12       greedy subset selection from the 12-candidate pool with the GT utility
  ORACLE-SUBSET full pool     same from every in-vocabulary label of the 16 samples
  BEST SAMPLE                 the single sampled list with the best GT utility
Coverage: share of GT wheel-1 groups present in the pool of 12 / full pool.
Aggregate scores only.
Usage: python t10_headroom.py --labels labels_S2_X0.jsonl --gt_csv X.csv --mapping wheel_mapping.npz --name dev --report out.md
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402
from t3_score import Groups, util, N_CAND, K_MAX  # noqa: E402
from t4_score import decode_all  # noqa: E402


def f_gt(G, labels, gm):
    ym = G.masks(labels); ny = [v.bit_count() for v in ym]
    return util(ym, ny, gm)


def greedy(cands, G, refs, kmax, stop=True):
    cur, cur_m, best, order = [], [0] * 5, -1.0, []
    cm = {x: G.mask(x) for x in cands}
    while len(cur) < kmax:
        gain = None
        for x in cands:
            if x in cur:
                continue
            ym = [c | m for c, m in zip(cur_m, cm[x])]; ny = [v.bit_count() for v in ym]
            u = float(np.mean([util(ym, ny, sm) for sm in refs]))
            if gain is None or u > gain[0]:
                gain = (u, x, ym)
        if gain is None or (stop and gain[0] <= best):
            break
        best, x, cur_m = gain; cur.append(x)
    return cur


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    recs, greedy_desc = {}, {}
    for l in open(a.labels):
        r = json.loads(l)
        if r.get("ok"):
            recs[r["key"]] = [parse(t) for t in r["samples"][:16]]
            greedy_desc[r["key"]] = parse(r["greedy"]) if r.get("greedy") else None
    rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
    keys = sorted(k for k in recs if k.split(":", 1)[1] in rows)
    GT = [rows[k.split(":", 1)[1]] for k in keys]
    out = {m: {} for m in ("CONSTRUCT-U0", "CONSTRUCT-U2m3", "ORACLE-SIZE (model order)", "ORACLE-SIZE (freq order)",
                           "CARDINALITY = |GT|", "ORACLE-RANK (model size)", "ORACLE-SUBSET pool 12", "ORACLE-SUBSET full pool", "BEST SAMPLE")}
    if any(v is not None for v in greedy_desc.values()):
        out["GREEDY"] = {}
    out["CONSTRUCT-U0"] = decode_all(recs, keys, ew, G, "U0", {})
    out["CONSTRUCT-U2m3"] = decode_all(recs, keys, ew, G, "U2m3", {})
    cov12, covall, sz = [], [], []
    for k, gt in zip(keys, GT):
        S = recs[k]; gm = G.masks(gt)
        cnt = {}
        for s in S:
            for x in set(s):
                if ew.in_vocab(x):
                    cnt[x] = cnt.get(x, 0) + 1
        ranked = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0]))]
        pool = ranked[:N_CAND]
        refs = [G.masks(s) for s in S if s]
        if not pool or not refs:
            for m in out:
                if m not in ("CONSTRUCT-U0", "CONSTRUCT-U2m3", "GREEDY"):
                    out[m][k] = []
            if "GREEDY" in out:
                out["GREEDY"][k] = greedy_desc[k] or []
            cov12.append(0.0); covall.append(0.0); continue
        order = greedy(pool, G, refs, K_MAX, stop=False)
        out["ORACLE-SIZE (model order)"][k] = max((order[:i] for i in range(1, len(order) + 1)), key=lambda y: f_gt(G, y, gm))
        out["ORACLE-SIZE (freq order)"][k] = max((pool[:i] for i in range(1, len(pool) + 1)), key=lambda y: f_gt(G, y, gm))
        out["CARDINALITY = |GT|"][k] = pool[:min(len(gt), N_CAND)]
        hit = [x for x in pool if any(b & g for b, g in zip(G.mask(x), gm))]
        miss = [x for x in pool if x not in hit]
        n_model = max(1, len(out["CONSTRUCT-U0"][k])); sz.append(n_model)
        out["ORACLE-RANK (model size)"][k] = (hit + miss)[:n_model]
        out["ORACLE-SUBSET pool 12"][k] = greedy(pool, G, [gm], N_CAND)
        out["ORACLE-SUBSET full pool"][k] = greedy(ranked, G, [gm], len(ranked))
        out["BEST SAMPLE"][k] = max(S, key=lambda y: f_gt(G, y, gm) if y else -1)
        if "GREEDY" in out:
            out["GREEDY"][k] = greedy_desc[k] or []
        g1 = ew.groups(gt, "wheel1")
        if g1:
            cov12.append(len(ew.groups(pool, "wheel1") & g1) / len(g1)); covall.append(len(ew.groups(ranked, "wheel1") & g1) / len(g1))
    L = [f"# Headroom decomposition, {a.name} ({len(keys)} clips; GT labels/clip {np.mean([len(g) for g in GT]):.2f})", "",
         "| row | EW-F L1 | P | R | labels per set |", "|---|---|---|---|---|"]
    for m, P in out.items():
        F, Pp, R = ew.corpus(GT, [P.get(k, []) for k in keys])[:3]
        L.append(f"| {m} | {F:.2f} | {Pp:.2f} | {R:.2f} | {np.mean([len(P.get(k, [])) for k in keys]):.2f} |")
    L += ["", f"- wheel-1 GT groups covered: pool of 12 {100 * np.mean(cov12):.1f}%, full pool {100 * np.mean(covall):.1f}%",
          f"- mean CONSTRUCT-U0 set size {np.mean(sz):.2f}"]
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "gt_csv", "mapping", "report", "name"):
        ap.add_argument("--" + k, default="")
    main(ap.parse_args())
