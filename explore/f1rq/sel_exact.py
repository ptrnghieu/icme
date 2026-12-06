"""Exploratory (dev only, process v5 'thăm dò'): is the gap of CONSTRUCT in the search, in the candidate filter, or in the objective?
Idea 1 (user, 2026-12-06): exact maximisation of the same objective as U0 (mean over the non-empty samples of the per-clip EW-F,
  i.e. mean over wheels where the sample has groups of the group-level F1) over all subsets of the candidate pool.
Idea 2: the same with the pool = all in-vocabulary labels of the 16 samples instead of the top 12.
Labels with an identical group signature on all 5 wheels are interchangeable for both the objective and the metric, so the pool
is reduced to distinct signatures (the most frequent label stands for its signature). Pools above MAXSIG signatures keep the MAXSIG
most frequent ones (count reported). Enumeration: all 2^n subsets with per-wheel bitmask OR (numpy, uint64).
Reported: share of clips where exact > greedy in objective; corpus EW-F of greedy (U0), exact (no cap and cap 6), for both pools;
oracle = best subset of the pool against the GT (per-clip metric), corpus EW-F, for both pools. Aggregate numbers only.
Usage: python sel_exact.py --labels labels_V_A.jsonl --gt_csv mer2025ov1000-emotion.csv --mapping npz [--limit N]
"""
import argparse, csv, json, os, sys, time
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ovmer"))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import parse  # noqa: E402
from t3_score import Groups, construct_cell, util  # noqa: E402

MAXSIG = 20


def pool(S, ew, G, top):
    cnt = {}
    for s in S:
        for x in set(s):
            cnt[x] = cnt.get(x, 0) + 1
    ranked = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)]
    ranked = ranked[:top] if top else ranked
    sig = {}
    for x in ranked:
        sig.setdefault(G.mask(x), x)
    reps = list(sig.values())
    return reps[:MAXSIG], len(reps) > MAXSIG


def enum_masks(reps, G):
    n = len(reps); M = np.zeros((len(WHEELS), 1 << n), dtype=np.uint64)
    for i, x in enumerate(reps):
        m = G.mask(x); lo = 1 << i
        for w in range(len(WHEELS)):
            M[w, lo:2 * lo] = M[w, :lo] | np.uint64(m[w])
    return M


def score_against(M, refs):
    """Mean over refs of the mean over wheels (ref non-empty) of group F1; refs = list of per-wheel int masks."""
    tot = np.zeros(M.shape[1]); ny = np.bitwise_count(M).astype(float)
    for r in refs:
        fs = [];
        for w, rm in enumerate(r):
            if not rm:
                continue
            i = np.bitwise_count(M[w] & np.uint64(rm)).astype(float)
            fs.append(np.where(i > 0, 2 * i / (ny[w] + bin(rm).count("1")), 0.0))
        tot += np.mean(fs, axis=0) if fs else 0.0
    return tot / max(1, len(refs))


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    if a.emos:  # EmoS-MELD-2 (v2_emos_split) with the EmoS GT; otherwise a MER csv
        from v2_emos_split import emos2_keys
        from v2_score import emos_gt
        keep = set(emos2_keys(a.emos)[0]); eg = emos_gt(a.emos); rows = {k.split(":", 1)[1]: eg[k] for k in keep}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
    R = [json.loads(l) for l in open(a.labels)]; R = [r for r in R if r.get("ok") and len(r["samples"]) >= 16 and r["key"].split(":", 1)[1] in rows][: (a.limit or None)]
    GT = [rows[r["key"].split(":", 1)[1]] for r in R]
    out = {k: [] for k in ("greedy", "ex12", "ex12c6", "or12", "exall", "exallc6", "orall")}
    better12 = betterall = capped = 0; t0 = time.time(); nsig = []
    for r, gt in zip(R, GT):
        S = [parse(t) for t in r["samples"][:16]]
        refs = [G.masks(s) for s in S if s]
        g = construct_cell(S, [], G, ew); out["greedy"].append(g)
        gm = G.masks(g); ng = [v.bit_count() for v in gm]
        g_obj = float(np.mean([util(gm, ng, rm) for rm in refs])) if refs else 0.0
        gtm = G.masks(gt)
        for tag, top in (("12", 12), ("all", 0)):
            reps, cap = pool(S, ew, G, top); capped += int(cap and tag == "all"); nsig.append(len(reps)) if tag == "all" else None
            if not reps or not refs:
                for k in ("ex", "or"):
                    out[k + tag].append(g)
                out["ex" + tag + "c6"].append(g); continue
            M = enum_masks(reps, G); obj = score_against(M, refs); obj[0] = -1.0
            size = np.bitwise_count(np.arange(M.shape[1], dtype=np.uint64))
            best = int(np.argmax(obj)); obj6 = np.where(size <= 6, obj, -1.0); best6 = int(np.argmax(obj6))
            orc = score_against(M, [gtm]); orc[0] = -1.0; bo = int(np.argmax(orc))
            lab = lambda idx: [reps[i] for i in range(len(reps)) if idx >> i & 1]
            out["ex" + tag].append(lab(best)); out["ex" + tag + "c6"].append(lab(best6)); out["or" + tag].append(lab(bo))
            if obj[best] > g_obj + 1e-9:
                if tag == "12":
                    better12 += 1
                else:
                    betterall += 1
    n = len(R)
    print(f"clips {n} | {time.time() - t0:.0f}s | distinct signatures in the full pool: mean {np.mean(nsig):.1f}, max {max(nsig)}; capped at {MAXSIG}: {capped}")
    print(f"exact objective > greedy objective: top-12 pool {100 * better12 / n:.1f}% of clips; full pool {100 * betterall / n:.1f}%")
    for k, v in out.items():
        F, P, Rr = ew.corpus(GT, v)[:3]
        print(f"{k:8s} EW-F {F:.2f}  P {P:.2f}  R {Rr:.2f}  labels/set {np.mean([len(x) for x in v]):.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "gt_csv", "mapping"):
        ap.add_argument("--" + k)
    ap.add_argument("--emos", default="")
    ap.add_argument("--limit", type=int, default=0)
    main(ap.parse_args())
