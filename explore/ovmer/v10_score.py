"""Prereg 3 scorer (ideas/F1_prereg3_2026-12-08.md; committed before any output on MER2026-FG or E3mo exists).
One run per backbone (3B or 7B) scores the new test sets present in the spec. Config frozen as in prereg 2
(ideas/F1_config_frozen_2026-12-06.md): 16 descriptions -> official extraction X0; no VF.
Rows (identical code to Table 1 of the paper):
  GREEDY | MBR, TOPK, VOTE (p13_mbr.decode, as v4_score.py) | USC-self, USC-text (choice of v4_usc.py; choice 0 when missing,
  unparsed or too long) | KOFN (k fixed on dev: 2 for both backbones) | THR (MultiMER rule, tau fixed on dev: 0.15 for 3B,
  0.10 for 7B) | CONSTRUCT (= U0) | U2m3 (for the density prediction).
Reference: the 'gt' field of the items file written by p18_prepare_new.py; clips with an empty reference are dropped (counted).
Per row: EW-F level 1 (official corpus metric), P, R, words per set. Bootstrap: 2,000 paired draws over clips (seed 7); CI = 2.5/97.5.
Decisions (section 4 of the prereg):
  D9  (each backbone) MER2026-FG: CONSTRUCT - GREEDY, CI lower > 0.
  D10 (each backbone) MER2026-FG: CONSTRUCT - MBR, CI lower > 0.
  D11 (each backbone) MER2026-FG: CONSTRUCT - USC-text and CONSTRUCT - USC-self, CI lower > 0 (each comparison separately;
      a USC variant without output is reported as not run).
  D12 (each backbone) MER2026-FG: U2m3 - CONSTRUCT, CI lower > 0 (density 5.07 words lies above OV-MERD+ 3.84).
  D13 (each backbone) E3mo: CONSTRUCT - GREEDY, CI lower > 0.
  (E3mo CONSTRUCT - MBR is descriptive: with 531 clips the MDE, about 1.1, exceeds the plausible effect 0.3-1.1; prereg section 5.)
  H7  (each backbone, prediction) MER2026-FG: CONSTRUCT - KOFN and CONSTRUCT - THR lie strictly between their dev and OV-MERD+
      values (H7_REF below; prereg section 4) -> reported HOLDS / DOES NOT HOLD on the point estimates.
Descriptive: every other paired difference; E3mo by anchor type (golden / non-anchor) and by source; clips with an added silent
  audio track; MER2026-FG clips without an English subtitle.
Usage: python v10_score.py --backbone 3B|7B --spec spec.json --mapping wheel_mapping.npz --multimer_src build_ensemble_v16.py
         --report out.md [--fake_gt 1]
       spec.json = {"MER2026-FG": {"items": "...", "labels": "a,b", "usc_self": "...", "usc_text": "..."}, "E3mo": {...}}
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402
from v2_score import best_by_key  # noqa: E402
from v4_score import load_usc  # noqa: E402
from v7_addendum4 import kofn  # noqa: E402

K_DEV = {"3B": 2, "7B": 2}
TAU_DEV = {"3B": 0.15, "7B": 0.10}
# CONSTRUCT - KOFN / CONSTRUCT - THR on dev (MER2025-FG) and OV-MERD+, from v7_report_addendum4_2026-12-07.md (3B) and
# v8b_report_addendum4_7b_2026-12-08.md (7B); the H7 interval is (min, max) of the two values.
H7_REF = {"3B": {"KOFN": (-2.77, 1.22), "THR": (-3.31, 0.63)}, "7B": {"KOFN": (-3.27, 0.50), "THR": (-3.17, 0.76)}}
ROWS = ("GREEDY", "MBR", "USC-text", "USC-self", "TOPK", "VOTE", "KOFN", "THR", "CONSTRUCT", "U2m3")


def ci(x):
    return np.percentile(x, [2.5, 97.5])


def score_set(ds, s, bb, ew, G, NM, a):
    items = {json.loads(l)["key"]: json.loads(l) for l in open(s["items"])}
    X = {k: r for k, r in best_by_key(s["labels"]).items() if r.get("ds") == ds and len(r["samples"]) >= 16 and k in items}
    n_gen = len(X)
    keys = sorted(k for k in X if items[k]["gt"] or a.fake_gt)
    Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    if a.fake_gt:
        rng0 = np.random.default_rng(0); gt = {k: (Xs[k][int(rng0.integers(16))] or ["happy"]) for k in keys}
    else:
        gt = {k: items[k]["gt"] for k in keys}
    GT = [gt[k] for k in keys]; n = len(keys); fast = Fast(ew, GT); one = np.ones(n)
    US, UT = load_usc(s.get("usc_self"), ds), load_usc(s.get("usc_text"), ds)
    P = {"CONSTRUCT": decode_all(Xs, keys, ew, G, "U0", {}), "U2m3": decode_all(Xs, keys, ew, G, "U2m3", {}),
         "GREEDY": {k: parse(X[k].get("greedy") or "") for k in keys}}
    for k in keys:
        d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
        for m in ("TOPK", "VOTE", "MBR"):
            P.setdefault(m, {})[k] = d[m]
        SN = [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]]
        P.setdefault("KOFN", {})[k] = kofn(Xs[k], K_DEV[bb]); P.setdefault("THR", {})[k] = multimer_rule(SN, TAU_DEV[bb])
    cov = {}
    for name, U in (("USC-self", US), ("USC-text", UT)):
        cov[name] = (sum(k in U for k in keys), sum(1 for k in keys if k in U and not U[k].get("parsed")),
                     sum(1 for k in keys if k in U and U[k].get("too_long")))
        if U:
            P[name] = {k: Xs[k][U[k]["choice"]] if k in U else Xs[k][0] for k in keys}
    PR = {m: fast.pr([P[m][k] for k in keys]) for m in P}; pt = {m: Fast.f(PR[m], one) for m in P}
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    BS = {m: np.array([Fast.f(PR[m], w) for w in BW]) for m in P}
    it = [items[k] for k in keys]
    L = [f"## {ds}, {bb} ({n} scored clips; generated {n_gen}; empty reference dropped {n_gen - n}; reference words per clip "
         f"{np.mean([len(g) for g in GT]):.2f}; silent track added {sum(bool(x.get('audio_added')) for x in it)}; "
         f"empty subtitle {sum(not x.get('sub') for x in it)})", "",
         "| row | EW-F L1 | P | R | words per set |", "|---|---|---|---|---|"]
    for m in ROWS:
        if m not in P:
            L.append(f"| {m} | not run | | | |"); continue
        Pm = [P[m][k] for k in keys]; F, Pp, R = ew.corpus(GT, Pm)[:3]
        L.append(f"| {m} | {F:.2f} | {Pp:.2f} | {R:.2f} | {np.mean([len(x) for x in Pm]):.2f} |")
    L += [f"USC coverage (records, unparsed, too long): self {cov['USC-self']}, text {cov['USC-text']}", ""]
    D = {}
    for x, y in [("CONSTRUCT", m) for m in ROWS if m not in ("CONSTRUCT", "U2m3")] + [("U2m3", "CONSTRUCT")]:
        if x in P and y in P:
            D[(x, y)] = (pt[x] - pt[y], *ci(BS[x] - BS[y]))
            L.append(f"- {x} - {y} = {D[(x, y)][0]:+.2f} [{D[(x, y)][1]:+.2f}, {D[(x, y)][2]:+.2f}]")
    if ds == "E3mo":  # descriptive subgroups (point estimates; corpus metric inside each subgroup)
        L += ["", "Subgroups (descriptive): EW-F of CONSTRUCT / MBR / GREEDY", ""]
        groups = [("anchor " + v, np.array([x.get("anchor") == v for x in it], float)) for v in sorted({x.get("anchor") for x in it})]
        groups += [("source " + v, np.array([x.get("src") == v for x in it], float)) for v in sorted({x.get("src") for x in it})]
        for g, msk in groups:
            if msk.sum():
                L.append(f"- {g} (n={int(msk.sum())}): " + " / ".join(f"{Fast.f(PR[m], msk):.2f}" for m in ("CONSTRUCT", "MBR", "GREEDY")))
    return dict(L=L, D=D)


def main(a):
    ew = EW(a.mapping); G = Groups(ew); NM = load_norm_map(a.multimer_src); spec = json.load(open(a.spec)); bb = a.backbone
    sets = [d for d in ("MER2026-FG", "E3mo") if d in spec]
    R = {d: score_set(d, spec[d], bb, ew, G, NM, a) for d in sets}
    L = [f"# Prereg 3, backbone {bb}{' [TEST MODE: fake GT]' if a.fake_gt else ''}", f"k = {K_DEV[bb]}, tau = {TAU_DEV[bb]} (fixed on dev)", ""]
    for d in sets:
        L += R[d]["L"] + [""]
    L += ["## Pre-registered decisions", ""]
    hold = lambda c, lo: f"{'HOLDS' if lo > 0 else 'DOES NOT HOLD'}** ({c[0]:+.2f} [{c[1]:+.2f}, {c[2]:+.2f}])"
    if "MER2026-FG" in R:
        D = R["MER2026-FG"]["D"]
        L.append(f"- **D9 ({bb}, MER2026-FG): CONSTRUCT - GREEDY " + hold(D[("CONSTRUCT", "GREEDY")], D[("CONSTRUCT", "GREEDY")][1]))
        L.append(f"- **D10 ({bb}, MER2026-FG): CONSTRUCT - MBR " + hold(D[("CONSTRUCT", "MBR")], D[("CONSTRUCT", "MBR")][1]))
        for u in ("USC-text", "USC-self"):
            c = D.get(("CONSTRUCT", u))
            L.append(f"- **D11 ({bb}, MER2026-FG): CONSTRUCT - {u} " + (hold(c, c[1]) if c else "not run**"))
        L.append(f"- **D12 ({bb}, MER2026-FG): U2m3 - CONSTRUCT > 0 " + hold(D[("U2m3", "CONSTRUCT")], D[("U2m3", "CONSTRUCT")][1]))
        for m in ("KOFN", "THR"):
            lo, hi = H7_REF[bb][m]; v = D[("CONSTRUCT", m)][0]
            L.append(f"- **H7 ({bb}, MER2026-FG): CONSTRUCT - {m} in ({lo:+.2f}, {hi:+.2f}) {'HOLDS' if lo < v < hi else 'DOES NOT HOLD'}** ({v:+.2f})")
    if "E3mo" in R:
        D = R["E3mo"]["D"]
        L.append(f"- **D13 ({bb}, E3mo): CONSTRUCT - GREEDY " + hold(D[("CONSTRUCT", "GREEDY")], D[("CONSTRUCT", "GREEDY")][1]))
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--backbone", choices=["3B", "7B"], required=True)
    for x in ("spec", "mapping", "multimer_src", "report"):
        ap.add_argument("--" + x, required=True)
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
