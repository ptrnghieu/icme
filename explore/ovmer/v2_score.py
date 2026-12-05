"""Tier 7v / 9v: score the vLLM run (pre-registered 2026-12-05 in ideas/F1_vllm_prereg_2026-12-05.md, committed before any vLLM
output of the full run exists; the 20-clip smoke of v1_report_2026-12-05.md read no labels).

Sets: MER2025-FG (dev, 1,000), OV-MERD+ (532), EmoS-MELD-2 (1,932 EmoS-MELD clips never scored before; v2_emos_split.py).
Data per set (all from the vLLM engine, Qwen2.5-Omni-3B fp16, S2 sampling, 16 samples + greedy):
  X : official description prompt -> official extractor (t1_extract.py, X0) -> labels_V_<set>.jsonl
  P : P(yes) of v2_verify.py on the X candidates -> verify_V_<set>_*.jsonl
  D : direct prompt (PROMPT_DIRECT, max 64 new tokens), each sample parsed by p13_mbr.parse -> direct_V_<set>_*.jsonl
Decoding: t4_score.decode_all (CONSTRUCT, W0, O0, candidate pool from the 16 samples), as tier 7. VF: drop labels with P(yes) < 0.1;
  a clip without P(yes) is decoded unfiltered; a label whose P(yes) is None is never dropped.
Rows (all mandatory, none chosen after seeing scores):
  M  = X-U2m3 + VF(0.1)   [method, locked on dev 2026-11-30]   A1 = X-U2m3   A4 = X-U0 + VF   A5 = X-U0   GREEDY = X greedy
  A2 = X-U2m2 + VF, A3 = X-U2m2 (OV-MERD+ only: m by annotation procedure = 2; on EmoS-MELD m = 1, i.e. U0 = A4/A5; on dev not
       pre-registered as a row, reported for completeness)
  D-U0, D-U2m3, D-GREEDY  (direct sampling rows)
Per row: EW-F level 1 (official corpus metric), P, R, mean labels per set, and S - S_perm (S_perm = mean score over 20 random
  permutations of the predicted sets across clips, seed 11; the input-independent part of the score).
Paired bootstrap over clips (2,000 draws, seed 7).
Pre-registered decisions:
  test sets (OV-MERD+, EmoS-MELD):
    R1  replication: M - GREEDY, HOLDS if the CI lower bound > 0 (each set separately).
    H3  density prediction (RQ3), EmoS-MELD only (1.3 labels per clip vs 6.2 on dev): A1 - A5 = (U2m3) - (U0) < 0, HOLDS if the CI
        upper bound < 0. On OV-MERD+ A1 - A5 is reported, no prediction.
  dev (MER2025-FG): tier 9v non-inferiority: (D-U2m3) - (X-U2m3), direct sampling NON-INFERIOR if the CI lower bound > -1.0.
Reported, not deciding: M - every other row; VF effect at each U; D rows vs X rows on test sets; mean labels per set.
Published reference numbers for OV-MERD+ (copied, not recomputed) and the earlier transformers-engine tier 7 (68.40 / 59.84).
Aggregate scores only (MER terms).
Usage: python v2_score.py --set OV-MERD+|EmoS-MELD|MER2025-FG --labels labels_V_x.jsonl --verify a.jsonl,b.jsonl --direct c.jsonl,d.jsonl
        --mapping wheel_mapping.npz --report out.md [--gt_csv file.csv (MER sets)] [--emos EmoS_repo_dir (EmoS-MELD)] [--fake_gt 1]
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402

TAU, MARGIN, NPERM = 0.1, 1.0, 20
PUBLISHED = [("AffectGPT (SFT, 7B LLM)", 62.52), ("AffectGPT-R1 (max over epochs scored on test)", 68.39), ("MER-R1 (last checkpoint)", 70.68),
             ("this pipeline, transformers engine, tier 7 (2026-12-01): M", 68.40), ("same, GREEDY", 59.84)]


def best_by_key(paths):
    best = {}
    for f in [p for p in paths.split(",") if p]:
        for l in open(f):
            r = json.loads(l)
            if r.get("ok") and (r["key"] not in best or len(r.get("samples") or []) > len(best[r["key"]].get("samples") or [])):
                best[r["key"]] = r
    return best


def emos_gt(emos_dir):
    """GT of EmoS-MELD exactly as p17_prepare.emos_meld: GoEmotions labels with annotator share >= 0.5, minus neutral/unsure."""
    import pandas as pd
    fr = [pd.read_excel(os.path.join(emos_dir, f"datasets/data-final/English/goemotion/goemotion_soft_labels_{s}.xlsx")) for s in ("first3000", "last2000")]
    d = pd.concat(fr, ignore_index=True); cols = [c for c in d.columns if c.startswith("goemotion_prob_")]
    out = {}
    for _, r in d.iterrows():
        gt = [c.replace("goemotion_prob_", "") for c in cols if float(r[c] or 0) >= 0.5 and c.split("_")[-1] not in ("neutral", "unsure")]
        if gt:
            out[f"meld:{int(r['Dialogue_ID'])}_{int(r['Utterance_ID'])}"] = gt
    return out


def main(a):
    ew = EW(a.mapping); G = Groups(ew); test = a.set != "MER2025-FG"
    X = {k: r for k, r in best_by_key(a.labels).items() if r.get("ds") == a.set and len(r["samples"]) >= 16}
    Draw = {k: r for k, r in best_by_key(a.direct).items() if r.get("ds") == a.set and len(r["samples"]) >= 16}
    pmap = {}
    for f in [p for p in a.verify.split(",") if p]:
        for l in open(f):
            r = json.loads(l)
            if r.get("ok") and r.get("ds") == a.set:
                pmap[r["key"]] = {c: p for c, p in zip(r["cands"], r["p_yes"]) if p is not None}
    keys = sorted(set(X) & set(Draw))
    if a.set == "EmoS-MELD":  # the test set is EmoS-MELD-2 (clips never scored before); anything else is dropped
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(a.emos)[0]); keys = [k for k in keys if k in keep]
    n = len(keys)
    Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    Ds = {k: [parse(t) for t in Draw[k]["samples"][:16]] for k in keys}
    if a.fake_gt:
        rng0 = np.random.default_rng(0); gt = {k: (Xs[k][int(rng0.integers(16))] or ["happy"]) for k in keys}
    elif a.set == "EmoS-MELD":
        g = emos_gt(a.emos); gt = {k: g[k] for k in keys}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    GT = [gt[k] for k in keys]; fast = Fast(ew, GT); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    preds = {"M": decode_all(Xs, keys, ew, G, "U2m3", pmap, tau=TAU), "A1": decode_all(Xs, keys, ew, G, "U2m3", {})}
    if a.set != "EmoS-MELD":
        preds["A2"] = decode_all(Xs, keys, ew, G, "U2m2", pmap, tau=TAU); preds["A3"] = decode_all(Xs, keys, ew, G, "U2m2", {})
    preds["A4"] = decode_all(Xs, keys, ew, G, "U0", pmap, tau=TAU); preds["A5"] = decode_all(Xs, keys, ew, G, "U0", {})
    preds["GREEDY"] = {k: parse(X[k].get("greedy") or "") for k in keys}
    preds["D-U0"] = decode_all(Ds, keys, ew, G, "U0", {}); preds["D-U2m3"] = decode_all(Ds, keys, ew, G, "U2m3", {})
    preds["D-GREEDY"] = {k: parse(Draw[k].get("greedy") or "") for k in keys}
    DESC = {"M": "X-U2m3 + VF(0.1) [method]", "A1": "X-U2m3", "A2": "X-U2m2 + VF", "A3": "X-U2m2", "A4": "X-U0 + VF", "A5": "X-U0",
            "GREEDY": "X greedy", "D-U0": "direct U0", "D-U2m3": "direct U2m3", "D-GREEDY": "direct greedy"}
    pr = {m: fast.pr([preds[m][k] for k in keys]) for m in preds}
    bs = {m: np.array([Fast.f(pr[m], w) for w in BW]) for m in preds}
    prng = np.random.default_rng(11); perms = [prng.permutation(n) for _ in range(NPERM)]
    L = [f"# Tier {'7v' if test else '9v'} (vLLM engine), {a.set}{' [TEST MODE: fake GT]' if a.fake_gt else ''}",
         f"clips scored {n} (X with 16 samples {len(X)}, D with 16 samples {len(Draw)}); with P(yes) {sum(k in pmap for k in keys)}", "",
         "| row | configuration | EW-F L1 (official) | P | R | fast (check) | S - S_perm | labels per set |", "|---|---|---|---|---|---|---|---|"]
    for m in preds:
        P_ = [preds[m][k] for k in keys]; F, P, R = ew.corpus(GT, P_)[:3]
        sperm = np.mean([Fast.f(fast.pr([P_[i] for i in p]), one) for p in perms])
        L.append(f"| {m} | {DESC[m]} | {F:.2f} | {P:.2f} | {R:.2f} | {Fast.f(pr[m], one):.2f} | {Fast.f(pr[m], one) - sperm:.2f} | "
                 f"{np.mean([len(x) for x in P_]):.2f} |")
    if not pmap:
        L.insert(2, "no P(yes) for this set (QA gate failed or verification not run): VF rows equal their rows without VF; R1 is read on A1")
    res = {}

    def diff(x, y):
        d = bs[x] - bs[y]; lo, hi = np.percentile(d, [2.5, 97.5]); pt = Fast.f(pr[x], one) - Fast.f(pr[y], one); res[(x, y)] = (pt, lo, hi)
        return f"- {x} - {y} = {pt:+.2f} [{lo:+.2f}, {hi:+.2f}] (SE {d.std():.3f})"
    L += ["", f"## Paired differences (bootstrap over clips, {a.boot} draws) [95% CI]"]
    pairs = [("M", x) for x in preds if x != "M"] + [("A4", "A5"), ("A1", "A5"), ("D-U2m3", "A1"), ("D-U0", "A5"),
                                                     ("D-U2m3", "D-U0"), ("D-U2m3", "D-GREEDY")]
    if "A2" in preds:
        pairs.append(("A2", "A3"))
    for x, y in pairs:
        L.append(diff(x, y))
    L += ["", "## Pre-registered decisions"]
    if test:
        pt, lo, hi = res[("M", "GREEDY")]
        L.append(f"- **R1 replication ({a.set}): {'HOLDS' if lo > 0 else 'DOES NOT HOLD'}** (M - GREEDY = {pt:+.2f} [{lo:+.2f}, {hi:+.2f}])")
        pt, lo, hi = res[("A1", "A5")]
        if a.set == "EmoS-MELD":
            L.append(f"- **H3 density prediction (U2m3 - U0 < 0): {'HOLDS' if hi < 0 else 'DOES NOT HOLD'}** ({pt:+.2f} [{lo:+.2f}, {hi:+.2f}])")
        else:
            L.append(f"- U2m3 - U0 (no prediction on this set): {pt:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    else:
        pt, lo, hi = res[("D-U2m3", "A1")]
        L.append(f"- **Tier 9v: direct sampling {'IS' if lo > -MARGIN else 'IS NOT'} non-inferior** (margin -{MARGIN}; D-U2m3 - X-U2m3 = "
                 f"{pt:+.2f} [{lo:+.2f}, {hi:+.2f}])")
    if a.set == "OV-MERD+":
        L += ["", "## Reference numbers (copied; not recomputed)"] + [f"- {p}: {v:.2f}" for p, v in PUBLISHED]
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True, choices=["OV-MERD+", "EmoS-MELD", "MER2025-FG"])
    for k in ("labels", "verify", "direct", "gt_csv", "emos", "mapping", "report"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
