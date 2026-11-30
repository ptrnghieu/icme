"""Tier 3, knob O, variant O2: MultiMER's published hand-written normalisation map (NORM_MAP, 211 rules).

PRE-REGISTERED 2026-11-30, while the main t3_score.py run was still computing and BEFORE any of its output (including the O1 cells)
was read. Reason (label-free, explore/ovmer/t2_labelfree_check_2026-11-30.md): the automatic e5 map of O1 sends several frequent
strings to words whose emotion-wheel groups are wrong for the intended emotion (neutral -> balanced = joy on wheel 4;
urgent -> important = happy/angry/mad; good -> bad; formal -> casual). O2 tests the idea of mapping out-of-vocabulary labels with a
map that is not ours and was not tuned on these data.

Map: p14_prior_aggregators.load_norm_map(MultiMER/track2/build_ensemble_v16.py); an entry is used only if its target is in the
emotion-wheel vocabulary (208 of 211); every other string is left as is (dropped by the metric if out of vocabulary). As in O1, the
map is applied to every sample label before decoding.

Report (descriptive): for every (S, X, W, U) cell at N = 16 that the main run scored with O0, the O2 score, O2 - O0 and (added
2026-11-30, still before any main-run output was read) O2 - O1 with 95% paired-bootstrap CIs (2,000 draws, seed 7: the same
draws as t3_score.py). O2 - O1 compares the hand-written map with the automatic e5 map.
DECISION: at the configuration chosen by the main run (its "Chosen configuration" line), replace its O value by O2 if
O2 minus that configuration AS CHOSEN (with O0, or with O1 if the main run adopted O1; O1 = --oov_map) has CI lower bound > 0.
At the reference cell O2 - O0 is reported, not used.
No re-selection of the other knobs.
Aggregate scores only.
Usage: python t3_o2.py --labels_dir DIR --gt_csv CSV --mapping wheel_mapping.npz --multimer_src build_ensemble_v16.py
        --main_report t3_report.md --report t3_o2_report.md --oov_map oov_map.json [--boot 2000]
"""
import argparse, ast, csv, json, os, re, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p14_prior_aggregators import load_norm_map  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups, load_labels, decode_set  # noqa: E402


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    nm = {k: v for k, v in load_norm_map(a.multimer_src).items() if v and ew.in_vocab(v)}
    files = {(S, X): os.path.join(a.labels_dir, f"labels_{S}_{X}.jsonl") for S in ("S0", "S1", "S2") for X in ("X0", "X1", "X2")}
    files = {k: p for k, p in files.items() if os.path.exists(p)}
    keys = sorted(set.intersection(*[set(json.loads(l)["key"] for l in open(p)) for p in files.values()]))
    rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
    gts = [rows[k.split(":", 1)[1]] for k in keys]; n = len(keys); fast = Fast(ew, gts); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    txt = open(a.main_report).read()
    m = re.search(r"## Chosen configuration: (\{.*?\})", txt); chosen = ast.literal_eval(m.group(1))

    def cell(S, X, W, U, omap):
        dec = decode_set(load_labels(files[(S, X)], omap, 16), keys, ew, G, W, U)
        prm = fast.pr([dec[k] for k in keys])
        return Fast.f(prm, one), np.array([Fast.f(prm, w) for w in BW])

    o1 = json.load(open(a.oov_map))
    L = [f"# Tier 3, knob O2 (MultiMER NORM_MAP, {len(nm)} entries with an in-vocabulary target); dev MER2025-FG, n = {n}", "",
         "| cell (S/X/W/U) | O0 | O1 | O2 | O2 - O0 [95% CI] | O2 - O1 [95% CI] |", "|---|---|---|---|---|---|"]
    vs1 = {}
    res = {}
    for (S, X) in files:
        for W in ("W0", "W2"):
            for U in ("U0", "U1", "U2m2", "U2m3"):
                f0, b0 = cell(S, X, W, U, None); f1, b1 = cell(S, X, W, U, o1); f2, b2 = cell(S, X, W, U, nm); d = b2 - b0; e = b2 - b1
                res[(S, X, W, U)] = (f2 - f0, np.percentile(d, 2.5), np.percentile(d, 97.5))
                vs1[(S, X, W, U)] = (f2 - f1, np.percentile(e, 2.5), np.percentile(e, 97.5))
                r, v = res[(S, X, W, U)], vs1[(S, X, W, U)]
                L.append(f"| {S}/{X}/{W}/{U} | {f0:.2f} | {f1:.2f} | {f2:.2f} | {r[0]:+.2f} [{r[1]:+.2f}, {r[2]:+.2f}] | {v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}] |")
                print(L[-1], flush=True)
    ref = res[("S0", "X0", "W0", "U0")]
    ck = (chosen["S"], chosen["X"], chosen["W"], chosen["U"]); dc = res[ck]
    if chosen["O"] == "O1":  # compare with the configuration as chosen
        dc = vs1[ck]
    L += ["", f"- reference cell: O2 - O0 = {ref[0]:+.2f} [{ref[1]:+.2f}, {ref[2]:+.2f}] (reported, not used)",
          f"- chosen configuration of the main run {chosen}: O2 - {chosen['O']} = {dc[0]:+.2f} [{dc[1]:+.2f}, {dc[2]:+.2f}]",
          f"- cells where O2 - O0 has CI > 0: {sum(1 for v in res.values() if v[1] > 0)} of {len(res)}; CI < 0: {sum(1 for v in res.values() if v[2] < 0)}",
          f"- cells where O2 - O1 has CI > 0: {sum(1 for v in vs1.values() if v[1] > 0)} of {len(vs1)}; CI < 0: {sum(1 for v in vs1.values() if v[2] < 0)}",
          f"\n**Decision: {'adopt O2' if dc[1] > 0 else 'keep ' + chosen['O']}** at the chosen configuration"
          + (" (the main run had chosen O1; O2 replaces it only under the same rule)" if chosen["O"] == "O1" else "")]
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L[-5:]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels_dir", "gt_csv", "mapping", "multimer_src", "main_report", "report", "oov_map"):
        ap.add_argument("--" + k)
    ap.add_argument("--boot", type=int, default=2000)
    main(ap.parse_args())
