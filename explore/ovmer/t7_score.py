"""Tier 7 (test): score the frozen configuration on OV-MERD+ (3B pipeline now; the same script for the 7B run later).

PRE-REGISTERED 2026-11-30, after tiers 3-4 on dev and BEFORE any OV-MERD+ label extraction or P(yes) exists in this pipeline
(only the OV-MERD+ descriptions exist; no OV-MERD+ ground truth has been read by any tier of the tuning plan).
Frozen on dev (MER2025-FG): S2 sampling, X0 official extraction, O0 (no out-of-vocabulary map), W0, N = 16, candidate pool from the
16 samples only (as on dev; the greedy description is used for the GREEDY row only).
Tier 4 (t4_score.py, 2026-11-30) adopted VF with tau = 0.1: every sampled label with P(yes) < 0.1 is removed from every sample.
  A clip without P(yes) (verification failed) is decoded unfiltered.
Rows (ALL mandatory, none chosen after seeing scores; plan sections 7 and 9 plus the tier-4 adoption):
  M    = U2m3 + VF(0.1)      the method (dev choice)                      <- primary row
  A1   = U2m3                without verification
  A2   = U2m2 + VF(0.1)      m by the annotation procedure (OV-MERD+: two language branches)
  A3   = U2m2
  A4   = U0 + VF(0.1)
  A5   = U0                  original CONSTRUCT on these samples
  GREEDY                     the greedy description of the same model, official extraction
Reported per row: EW-F level 1 (official corpus metric, ew_metric.EW.corpus), mean labels per predicted set.
Paired bootstrap over clips (2,000 draws, seed 7) for: M - each other row; VF effect at each U (M - A1, A2 - A3, A4 - A5);
  U2m3 - U0 (A1 - A5).
Published reference numbers (copied, not recomputed): AffectGPT 62.52; AffectGPT-R1 68.39 (max over epochs scored on this test set);
  MER-R1 70.68 (last checkpoint). Aggregate scores only.
Usage: python t7_score.py --labels labels_S2_X0.jsonl (OV-MERD+ rows) [--verify verify_ovmerd_*.jsonl comma list]
        --gt_csv ovmerdplus-emotion.csv --mapping wheel_mapping.npz --report t7_report.md [--boot 2000] [--fake_gt 1]
Without --verify only the rows without VF are scored (marked PARTIAL).
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402

TAU = 0.1
ROWS = [("M", "U2m3", True), ("A1", "U2m3", False), ("A2", "U2m2", True), ("A3", "U2m2", False), ("A4", "U0", True), ("A5", "U0", False)]
DESC = {"M": "U2m3 + VF(0.1) [method]", "A1": "U2m3", "A2": "U2m2 + VF(0.1) [m by annotation procedure]", "A3": "U2m2",
        "A4": "U0 + VF(0.1)", "A5": "U0 [original CONSTRUCT]", "GREEDY": "GREEDY"}
PUBLISHED = [("AffectGPT (SFT, 7B LLM)", 62.52), ("AffectGPT-R1 (max over epochs scored on test)", 68.39), ("MER-R1 (last checkpoint)", 70.68)]


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    recs, greedy = {}, {}
    for l in open(a.labels):
        r = json.loads(l)
        if r.get("ok") and r.get("ds", "OV-MERD+") == "OV-MERD+":
            recs[r["key"]] = [parse(t) for t in r["samples"][:16]]; greedy[r["key"]] = parse(r["greedy"]) if r.get("greedy") else []
    pmap = {}
    if a.verify:
        for f in a.verify.split(","):
            for l in open(f):
                r = json.loads(l)
                if r.get("ok"):
                    pmap[r["key"]] = dict(zip(r["cands"], r["p_yes"]))
    keys = sorted(recs); n = len(keys)
    if a.fake_gt:
        rng0 = np.random.default_rng(0); gt = {k: (recs[k][int(rng0.integers(len(recs[k])))] or ["happy"]) for k in keys}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    G_ = [gt[k] for k in keys]; fast = Fast(ew, G_); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    rows = [r for r in ROWS if a.verify or not r[2]]
    preds = {name: decode_all(recs, keys, ew, G, U, pmap, tau=TAU if vf else 0.0) for name, U, vf in rows}
    preds["GREEDY"] = {k: greedy[k] for k in keys}
    pr = {m: fast.pr([preds[m][k] for k in keys]) for m in preds}
    bs = {m: np.array([Fast.f(pr[m], w) for w in BW]) for m in preds}
    L = [f"# Tier 7, OV-MERD+{' [TEST MODE: fake GT]' if a.fake_gt else ''}{'' if a.verify else ' [PARTIAL: no P(yes), rows without VF only]'}",
         f"clips {n}; with P(yes) {sum(k in pmap for k in keys)}; labels file {os.path.basename(a.labels)}", "",
         "| row | configuration | EW-F L1 (official corpus metric) | fast metric (check) | mean labels per set |", "|---|---|---|---|---|"]
    for m in preds:
        off = ew.corpus(G_, [preds[m][k] for k in keys])[0]
        L.append(f"| {m} | {DESC[m]} | {off:.2f} | {Fast.f(pr[m], one):.2f} | {np.mean([len(preds[m][k]) for k in keys]):.2f} |")
    L += ["", "## Paired differences (bootstrap over clips, 2,000 draws) [95% CI]"]
    pairs = ([("M", x) for x in preds if x != "M"] + [("A2", "A3"), ("A4", "A5")] if a.verify else []) + [("A1", "A5"), ("A1", "GREEDY")]
    for x, y in pairs:
        d = bs[x] - bs[y]; lo, hi = np.percentile(d, [2.5, 97.5])
        L.append(f"- {x} - {y} = {Fast.f(pr[x], one) - Fast.f(pr[y], one):+.2f} [{lo:+.2f}, {hi:+.2f}]")
    L += ["", "## Published reference numbers (copied from the papers; not recomputed)"] + [f"- {p}: {v:.2f}" for p, v in PUBLISHED]
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "verify", "gt_csv", "mapping", "report"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
