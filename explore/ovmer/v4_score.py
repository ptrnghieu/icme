"""Prereg 2 scorer (ideas/F1_prereg2_2026-12-06.md; committed before any USC or Omni-7B output exists).
One run per backbone (3B or 7B) scores all its sets. Config: ideas/F1_config_frozen_2026-12-06.md (U0 main method; amendment A1 USC).
Rows per set (X samples = 16 descriptions -> official extraction X0; no VF):
  U0 (method) | GREEDY | TOPK | VOTE | MBR | USC-self | USC-text | U2m3 (for D4)
  USC-* = the extracted label list of the description chosen by v4_usc.py (choice 0 when unparsed or too long; counts reported).
Per row: EW-F level 1 (official corpus metric), P, R, labels per set, S - S_perm (20 permutations, seed 11).
Bootstrap: 2,000 paired draws over clips per set (seed 7). Pooled over the two test sets = mean of the two set-level differences,
  the two sets resampled independently with the same draw index; CI = 2.5/97.5 percentiles.
RQ2 subgroups: 'novel' = clips whose U0 set has a 5-wheel group signature equal to no sample (label-free).
Decisions (test sets OV-MERD+ and EmoS-MELD-2):
  D1 (7B): U0 - GREEDY, CI lower > 0 on each test set.
  D2 (each backbone, each USC variant): pooled U0 - USC, CI lower > 0 (per-set CIs reported).
  D3 (7B): pooled U0 - MBR on novel clips, CI lower > 0; AND pooled U0 - MBR on the other clips, CI inside [-0.5, +0.5].
  D4 (7B): EmoS-MELD-2 U2m3 - U0, CI upper < 0.
The dev set (MER2025-FG) is scored with the same rows, no decision. Aggregate numbers only.
Usage: python v4_score.py --backbone 3B|7B --spec spec.json --mapping wheel_mapping.npz --report out.md
       spec.json = {"OV-MERD+": {"labels": "...", "usc_self": "a,b", "usc_text": "c"}, "EmoS-MELD": {...}, "MER2025-FG": {...},
                    "gt_ov": "ovmerdplus-emotion.csv", "gt_dev": "mer2025ov1000-emotion.csv", "emos": "EmoS dir"}  [--fake_gt 1]
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402
from v2_score import best_by_key, emos_gt  # noqa: E402

TESTS = ("OV-MERD+", "EmoS-MELD")
ROWS = ("U0", "GREEDY", "TOPK", "VOTE", "MBR", "USC-self", "USC-text", "U2m3")
NPERM = 20


def load_usc(paths, ds):
    out = {}
    for p in [x for x in (paths or "").split(",") if x]:
        for l in open(p):
            r = json.loads(l)
            if r.get("ok") and r.get("ds") == ds:
                out[r["key"]] = r
    return out


def gt_of(ds, keys, spec, Xs, fake):
    if fake:
        rng0 = np.random.default_rng(0); return {k: (Xs[k][int(rng0.integers(16))] or ["happy"]) for k in keys}
    if ds == "EmoS-MELD":
        g = emos_gt(spec["emos"]); return {k: g[k] for k in keys}
    rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()]
            for r in csv.DictReader(open(spec["gt_ov" if ds == "OV-MERD+" else "gt_dev"], encoding="utf-8"))}
    return {k: rows[k.split(":", 1)[1]] for k in keys}


def score_set(ds, spec, ew, G, a):
    s = spec[ds]
    X = {k: r for k, r in best_by_key(s["labels"]).items() if r.get("ds") == ds and len(r["samples"]) >= 16}
    US, UT = load_usc(s.get("usc_self"), ds), load_usc(s.get("usc_text"), ds)
    keys = sorted(X)
    if ds == "EmoS-MELD" and not a.fake_gt:
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(spec["emos"])[0]); keys = [k for k in keys if k in keep]
    n = len(keys); Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    gt = gt_of(ds, keys, spec, Xs, a.fake_gt); GT = [gt[k] for k in keys]; fast = Fast(ew, GT); one = np.ones(n)
    P = {"U0": decode_all(Xs, keys, ew, G, "U0", {}), "U2m3": decode_all(Xs, keys, ew, G, "U2m3", {}),
         "GREEDY": {k: parse(X[k].get("greedy") or "") for k in keys}}
    for k in keys:
        d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
        for m in ("TOPK", "VOTE", "MBR"):
            P.setdefault(m, {})[k] = d[m]
    cov = {}
    for name, U in (("USC-self", US), ("USC-text", UT)):
        P[name] = {k: Xs[k][U[k]["choice"]] if k in U else Xs[k][0] for k in keys}
        cov[name] = (sum(k in U for k in keys), sum(1 for k in keys if k in U and not U[k].get("parsed")),
                     sum(1 for k in keys if k in U and U[k].get("too_long")))
    PR = {m: fast.pr([P[m][k] for k in keys]) for m in P}
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    sig = lambda L: tuple(frozenset(ew.groups(L, w)) for w in WHEELS)
    nov = np.array([all(sig(P["U0"][k]) != sig(x) for x in Xs[k] if x) for k in keys], float)
    BS = {m: np.array([Fast.f(PR[m], w) for w in BW]) for m in P}
    BSg = {(m, g): np.array([Fast.f(PR[m], w * msk) for w in BW]) for m in ("U0", "MBR") for g, msk in (("novel", nov), ("other", 1 - nov))}
    prng = np.random.default_rng(11); perms = [prng.permutation(n) for _ in range(NPERM)]
    L = [f"## {ds} ({n} clips; novel {100 * nov.mean():.1f}%)", "", "| row | EW-F L1 | P | R | labels per set | S - S_perm |", "|---|---|---|---|---|---|"]
    for m in ROWS:
        Pm = [P[m][k] for k in keys]; F, Pp, R = ew.corpus(GT, Pm)[:3]
        sp = np.mean([Fast.f(fast.pr([Pm[i] for i in p]), one) for p in perms])
        L.append(f"| {m} | {F:.2f} | {Pp:.2f} | {R:.2f} | {np.mean([len(x) for x in Pm]):.2f} | {Fast.f(PR[m], one) - sp:.2f} |")
    L += [f"USC coverage (records, unparsed, too long): self {cov['USC-self']}, text {cov['USC-text']}", ""]
    pt = {m: Fast.f(PR[m], one) for m in P}
    ptg = {(m, g): Fast.f(PR[m], msk) for m in ("U0", "MBR") for g, msk in (("novel", nov), ("other", 1 - nov))}
    return dict(L=L, BS=BS, BSg=BSg, pt=pt, ptg=ptg)


def ci(x):
    return np.percentile(x, [2.5, 97.5])


def main(a):
    ew = EW(a.mapping); G = Groups(ew); spec = json.load(open(a.spec))
    sets = [d for d in ("MER2025-FG",) + TESTS if d in spec]
    R = {d: score_set(d, spec, ew, G, a) for d in sets}
    L = [f"# Prereg 2, backbone {a.backbone}{' [TEST MODE: fake GT]' if a.fake_gt else ''}", ""]
    for d in sets:
        L += R[d]["L"]
    L += ["## Paired differences per set [95% CI]", ""]
    for d in sets:
        for x, y in (("U0", "GREEDY"), ("U0", "MBR"), ("U0", "USC-self"), ("U0", "USC-text"), ("U0", "TOPK"), ("U0", "VOTE"), ("U2m3", "U0")):
            lo, hi = ci(R[d]["BS"][x] - R[d]["BS"][y])
            L.append(f"- {d}: {x} - {y} = {R[d]['pt'][x] - R[d]['pt'][y]:+.2f} [{lo:+.2f}, {hi:+.2f}]")
        for g in ("novel", "other"):
            lo, hi = ci(R[d]["BSg"][("U0", g)] - R[d]["BSg"][("MBR", g)])
            L.append(f"- {d}: U0 - MBR on {g} clips = {R[d]['ptg'][('U0', g)] - R[d]['ptg'][('MBR', g)]:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    T = [d for d in TESTS if d in R]
    if len(T) == 2:
        pool = lambda f: (np.mean([f(R[d], "pt") for d in T]), *ci(np.mean([f(R[d], "BS") for d in T], axis=0)))
        L += ["", "## Pre-registered decisions", ""]
        if a.backbone == "7B":
            for d in T:
                lo, hi = ci(R[d]["BS"]["U0"] - R[d]["BS"]["GREEDY"]); pt = R[d]["pt"]["U0"] - R[d]["pt"]["GREEDY"]
                L.append(f"- **D1 ({d}): U0 - GREEDY {'HOLDS' if lo > 0 else 'DOES NOT HOLD'}** ({pt:+.2f} [{lo:+.2f}, {hi:+.2f}])")
        for u in ("USC-self", "USC-text"):
            pt, lo, hi = pool(lambda r, k: (r[k]["U0"] - r[k][u]) if k == "pt" else (r["BS"]["U0"] - r["BS"][u]))
            L.append(f"- **D2 ({a.backbone}, {u}, pooled): U0 - {u} {'HOLDS' if lo > 0 else 'DOES NOT HOLD'}** ({pt:+.2f} [{lo:+.2f}, {hi:+.2f}])")
        if a.backbone == "7B":
            res = {}
            for g in ("novel", "other"):
                res[g] = pool(lambda r, k, g=g: (r["ptg"][("U0", g)] - r["ptg"][("MBR", g)]) if k == "pt" else (r["BSg"][("U0", g)] - r["BSg"][("MBR", g)]))
            ok = res["novel"][1] > 0 and res["other"][1] > -0.5 and res["other"][2] < 0.5
            L.append(f"- **D3 (7B, RQ2 pooled): {'HOLDS' if ok else 'DOES NOT HOLD'}** (novel {res['novel'][0]:+.2f} [{res['novel'][1]:+.2f}, "
                     f"{res['novel'][2]:+.2f}]; other {res['other'][0]:+.2f} [{res['other'][1]:+.2f}, {res['other'][2]:+.2f}], must lie in [-0.5, +0.5])")
            d = "EmoS-MELD"; lo, hi = ci(R[d]["BS"]["U2m3"] - R[d]["BS"]["U0"]); pt = R[d]["pt"]["U2m3"] - R[d]["pt"]["U0"]
            L.append(f"- **D4 (7B, EmoS-MELD-2): U2m3 - U0 < 0 {'HOLDS' if hi < 0 else 'DOES NOT HOLD'}** ({pt:+.2f} [{lo:+.2f}, {hi:+.2f}])")
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--backbone", choices=["3B", "7B"], required=True); ap.add_argument("--spec"); ap.add_argument("--mapping")
    ap.add_argument("--report"); ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
