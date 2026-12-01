"""Tier 9: direct label sampling vs description + extraction, dev MER2025-FG only (pre-registered 2026-12-01, before any direct sample).

D (direct): Qwen2.5-Omni-3B fp16, S2 sampling (min-p 0.05), 16 samples + 1 greedy, PROMPT_DIRECT of t1_describe.py, max_new_tokens 64.
   Each sample is parsed as a label list by p13_mbr.parse (first line, comma/semicolon split); no extractor, no OOV map (O0).
X (description): the tier-3 data, S2 + X0 (official extractor), O0, i.e. labels_S2_X0.jsonl of tier 2 (no greedy on dev).
Rows (EW-F level 1, official corpus metric): D-U0, D-U2m3, X-U0, X-U2m3 (N = 16, W0, candidate pool from the 16 samples), D-GREEDY.
Paired bootstrap over clips (2,000 draws, seed 7) on the clips present in both.
DECISION (primary): delta = (D-U2m3) - (X-U2m3). Direct sampling is NON-INFERIOR if the CI lower bound of delta > -1.0
  (1.0 = tier-3 MDE for comparisons between configurations). Reported but not deciding: (D-U0) - (X-U0); D-GREEDY.
  If non-inferior, the controlled timing of notebook 17 (t8_timing.py stages D16 vs N16 + extraction) decides whether direct sampling
  becomes the sampler of the next registered test run; this script reports the in-run seconds per clip only (different sessions).
Label-free statistics of D: labels per sample, empty samples, labels outside the emotion-wheel vocabulary, samples with CJK characters,
  samples that hit max_new_tokens.
Aggregate scores only.
Usage: python t9_score.py --direct direct_S2g_0of2.jsonl,direct_S2g_1of2.jsonl --x_labels labels_S2_X0.jsonl
        --gt_csv mer2025ov1000-emotion.csv --mapping wheel_mapping.npz --report t9_report.md [--x_desc desc_S2_*.jsonl] [--fake_gt 1]
"""
import argparse, csv, json, os, re, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402

MARGIN = 1.0
CJK = re.compile(r"[㐀-鿿]")


def load_direct(paths):
    best = {}
    for f in paths.split(","):
        for l in open(f):
            r = json.loads(l)
            if r.get("ok") and (r["key"] not in best or len(r["samples"]) > len(best[r["key"]]["samples"])):
                best[r["key"]] = r
    return best


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    Draw = load_direct(a.direct)
    D = {k: [parse(t) for t in r["samples"][:16]] for k, r in Draw.items() if len(r["samples"]) >= 16}
    Dg = {k: parse(Draw[k].get("greedy") or "") for k in D}
    X = {}
    for l in open(a.x_labels):
        r = json.loads(l)
        if r.get("ok"):
            X[r["key"]] = [parse(t) for t in r["samples"][:16]]
    keys = sorted(set(D) & set(X)); n = len(keys)
    if a.fake_gt:
        rng0 = np.random.default_rng(0); gt = {k: (X[k][int(rng0.integers(16))] or ["happy"]) for k in keys}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    GT = [gt[k] for k in keys]; fast = Fast(ew, GT); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    preds = {"D-U0": decode_all(D, keys, ew, G, "U0", {}), "D-U2m3": decode_all(D, keys, ew, G, "U2m3", {}),
             "X-U0": decode_all(X, keys, ew, G, "U0", {}), "X-U2m3": decode_all(X, keys, ew, G, "U2m3", {}),
             "D-GREEDY": {k: Dg[k] for k in keys}}
    pr = {m: fast.pr([preds[m][k] for k in keys]) for m in preds}
    bs = {m: np.array([Fast.f(pr[m], w) for w in BW]) for m in preds}
    L = [f"# Tier 9: direct label sampling vs description + extraction, dev MER2025-FG{' [TEST MODE: fake GT]' if a.fake_gt else ''}",
         f"clips: direct {len(D)} (16 samples), description {len(X)}, both {n}", "",
         "| row | EW-F L1 (official) | P | R | labels per set |", "|---|---|---|---|---|"]
    for m in preds:
        F, P, R = ew.corpus(GT, [preds[m][k] for k in keys])[:3]
        L.append(f"| {m} | {F:.2f} | {P:.2f} | {R:.2f} | {np.mean([len(preds[m][k]) for k in keys]):.2f} |")
    L += ["", "## Paired differences [95% CI]"]
    res = {}
    for x, y in (("D-U2m3", "X-U2m3"), ("D-U0", "X-U0"), ("D-U2m3", "D-U0"), ("D-U2m3", "D-GREEDY")):
        d = bs[x] - bs[y]; lo, hi = np.percentile(d, [2.5, 97.5]); pt = Fast.f(pr[x], one) - Fast.f(pr[y], one); res[(x, y)] = (pt, lo, hi)
        L.append(f"- {x} - {y} = {pt:+.2f} [{lo:+.2f}, {hi:+.2f}] (SE {d.std():.3f})")
    pt, lo, hi = res[("D-U2m3", "X-U2m3")]
    L += ["", f"**Decision: direct sampling {'IS' if lo > -MARGIN else 'IS NOT'} non-inferior** (margin -{MARGIN}; D-U2m3 - X-U2m3 = "
          f"{pt:+.2f} [{lo:+.2f}, {hi:+.2f}])"]
    S = [s for k in keys for s in D[k]]; raw = [t for k in keys for t in Draw[k]["samples"][:16]]
    labs = [x for s in S for x in s]
    hit = [(nt >= a.max_new) for k in keys for nt in Draw[k].get("n_tok", [])[:16]]
    L += ["", "## Label-free statistics of the direct samples",
          f"- labels per sample {np.mean([len(s) for s in S]):.2f}; empty samples {100 * np.mean([not s for s in S]):.1f}%",
          f"- labels outside the wheel vocabulary {100 * np.mean([not ew.in_vocab(x) for x in labs]):.1f}%; samples with CJK characters "
          f"{100 * np.mean([bool(CJK.search(t)) for t in raw]):.1f}%; samples at max_new_tokens {100 * np.mean(hit) if hit else float('nan'):.1f}%",
          f"- in-run seconds per clip (16 samples + greedy, one T4): direct mean {np.mean([Draw[k]['sec'] for k in keys]):.1f}, "
          f"median {np.median([Draw[k]['sec'] for k in keys]):.1f}"]
    if a.x_desc:
        xs = [json.loads(l) for f in a.x_desc.split(",") for l in open(f)]
        xs = [r["sec"] for r in xs if r.get("ok") and r["key"] in set(keys)]
        L.append(f"- in-run seconds per clip of the description run (S2, 16 samples, other sessions): mean {np.mean(xs):.1f}, "
                 f"median {np.median(xs):.1f} (extraction not included)")
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("direct", "x_labels", "gt_csv", "mapping", "report", "x_desc"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    ap.add_argument("--max_new", type=int, default=64)
    main(ap.parse_args())
