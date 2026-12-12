"""Scoring of prereg 4 (MiniCPM-o-2.6: D14-D16 and Tables A/B; A+T / V+T cells on OV-MERD+) and prereg 5 (AffectGPT-matched prompt,
descriptive). Aggregate numbers only. Same scorer as v16_tables.score_one (Table A and Table B rows, paired bootstrap 2,000, seed 7).
Pooled over sets (prereg 4 section 4): unweighted mean of the per-set differences; each draw resamples clips within every set.
A USC row is scored only when its file covers every clip of the set (need_full_usc); otherwise it is reported as pending.
Usage: python -I v20_score.py --sp SCRATCHPAD --spec spec_v20.json --out report.md --json out.json
spec: {"MC": {set: {"labels": path, "usc_self": path, "usc_text": path, "items": path}}, "cells": {cond: labels path},
       "agrl": {name: labels path}, "official": {name: labels path of the official-prompt run of the same backbone}}
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p14_prior_aggregators import load_norm_map  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402
from v2_score import best_by_key  # noqa: E402
from v4_score import gt_of  # noqa: E402
from v16_tables import score_one, SETS, ROWS_A  # noqa: E402


def load_set(ds, labels, items_path, a4spec):
    X = {k: r for k, r in best_by_key(labels).items() if r.get("ds") == ds and len(r["samples"]) >= 16}
    if ds == "MER2026-FG":
        items = {json.loads(l)["key"]: json.loads(l) for l in open(items_path)}
        keys = sorted(k for k in X if k in items and items[k].get("gt"))
        Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
        return keys, X, Xs, [items[k]["gt"] for k in keys]
    keys = sorted(X)
    if ds == "EmoS-MELD":
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(a4spec["emos"])[0]); keys = [k for k in keys if k in keep]
    Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    gt = gt_of(ds, keys, a4spec, Xs, 0)
    return keys, X, Xs, [gt[k] for k in keys]


def ci(x):
    return float(np.mean(x)), *map(float, np.percentile(x, [2.5, 97.5]))


def main(a):
    ew = EW(f"{a.sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew)
    NM = load_norm_map(f"{a.sp}/multimer/track2/build_ensemble_v16.py")
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); spec = json.load(open(a.spec))
    out, L = {"MC": {}, "pooled": {}, "cells": {}, "agrl": {}}, ["# Prereg 4 (MiniCPM-o-2.6) and prereg 5 (AffectGPT-matched prompt): scores (v20_score.py)", ""]
    BSd = {}
    for ds in SETS:
        s = spec["MC"].get(ds) if "mc" in a.parts else None
        if not s:
            continue
        keys, X, Xs, GT = load_set(ds, s["labels"], s.get("items"), a4)
        o, P, pt, BS = score_one(keys, X, Xs, GT, s, ds, ew, G, NM, a.boot, need_full_usc=True)
        o["usc_pending"] = [m for m in ("USC-self", "USC-text") if m not in P]
        out["MC"][ds] = o
        BSd[ds] = {m: BS["CONSTRUCT"] - BS[m] for m in ("GREEDY", "MBR", "USC-text", "USC-self") if m in BS}
        L += [f"## MiniCPM-o-2.6, {ds} ({o['n']} clips; {o['ref_words']:.2f} words/reference; {o['answer_words']:.2f} words/answer)", "",
              "| row | EW-F | words | CONSTRUCT minus row [95% CI] |", "|---|---|---|---|"]
        for m in ROWS_A:
            if m in P:
                c = "" if m == "CONSTRUCT" else "{:+.2f} [{:+.2f}, {:+.2f}]".format(*o["A"][m])
                L.append(f"| {m} | {pt[m]:.2f} | {o['words'][m]:.2f} | {c} |")
        for m in o["usc_pending"]:
            L.append(f"| {m} | pending (file does not cover all clips) | | |")
        b = o["best"]
        L += ["", f"Table B: k* {b['KOFN']} -> {pt['KOFN*']:.2f}; tau* {b['THR']} -> {pt['THR*']:.2f}; beta* {b['CONSTRUCT-beta']} -> {pt['CONSTRUCT-beta*']:.2f}"]
        L += ["- CONSTRUCT-beta* minus {}* = {:+.2f} [{:+.2f}, {:+.2f}]".format(m, *o["B"][m]) for m in ("KOFN", "THR")] + [""]
        print("\n".join(L[-16:]), flush=True)
    if "mc" in a.parts:
        decisions(out, BSd, L)
    # descriptive cells: CONSTRUCT and Greedy EW-F with bootstrap CI on OV-MERD+
    def describe(path, ds="OV-MERD+", budget=False):
        keys, X, Xs, GT = load_set(ds, path, None, a4); fast = Fast(ew, GT); n = len(keys); one = np.ones(n)
        P = {"CONSTRUCT": decode_all(Xs, keys, ew, G, "U0", {}), "GREEDY": {k: parse(X[k].get("greedy") or "") for k in keys}}
        for k in keys:
            d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew); P.setdefault("MBR", {})[k] = d["MBR"]
        rng = np.random.default_rng(7)
        for N in ((4, 8) if budget else ()):  # subsets of the 16 answers, 20 draws as v12_budget.py (prereg 5 only)
            vals = []
            for _ in range(20):
                idx = sorted(rng.choice(16, N, replace=False).tolist())
                sub = {k: [Xs[k][i] for i in idx] for k in keys}
                vals.append(ew.corpus(GT, [decode_all(sub, keys, ew, G, "U0", {})[k] for k in keys])[0])
            P[f"_N{N}"] = float(np.mean(vals))
        PR = {m: fast.pr([P[m][k] for k in keys]) for m in ("CONSTRUCT", "GREEDY", "MBR")}
        BW = [np.bincount(np.random.default_rng(7 + i).integers(0, n, n), minlength=n).astype(float) for i in range(a.boot)]
        r = {"n": n, "N4": P.get("_N4"), "N8": P.get("_N8"), "words_answer": float(np.mean([len(t) for k in keys for t in Xs[k] if t]))}
        for m in PR:
            r[m] = (Fast.f(PR[m], one), *np.percentile([Fast.f(PR[m], w) for w in BW], [2.5, 97.5]))
            r[m + "_words"] = float(np.mean([len(P[m][k]) for k in keys]))
        return r, keys, PR, BW
    if "cells" in a.parts:
     L += ["", "## A+T / V+T cells on OV-MERD+ (descriptive, prereg 4 R-b, R-c)", "", "| condition | CONSTRUCT [95% CI] | Greedy | MBR |", "|---|---|---|---|"]
     for c, p in spec.get("cells", {}).items():
        r, *_ = describe(p); out["cells"][c] = r
        L.append(f"| {c} | {r['CONSTRUCT'][0]:.2f} [{r['CONSTRUCT'][1]:.2f}, {r['CONSTRUCT'][2]:.2f}] | {r['GREEDY'][0]:.2f} | {r['MBR'][0]:.2f} |")
    if "agrl" in a.parts:
     L += ["", "## AffectGPT-matched short-answer prompt on OV-MERD+ (descriptive, prereg 5)", "",
          "| backbone | CONSTRUCT N=16 [95% CI] | N=8 | N=4 | Greedy | MBR | words/answer | vs official CONSTRUCT [paired 95% CI] |", "|---|---|---|---|---|---|---|---|"]
     for name, p in spec.get("agrl", {}).items():
        r, keys, PR, BW = describe(p, budget=True)
        ro, keys_o, PRo, _ = describe(spec["official"][name])
        common = sorted(set(keys) & set(keys_o)); assert common == keys == keys_o, (len(keys), len(keys_o))
        dd = [Fast.f(PR["CONSTRUCT"], w) - Fast.f(PRo["CONSTRUCT"], w) for w in BW]
        r["vs_official"] = (r["CONSTRUCT"][0] - ro["CONSTRUCT"][0], *np.percentile(dd, [2.5, 97.5])); r["official"] = ro["CONSTRUCT"][0]
        out["agrl"][name] = r
        L.append(f"| {name} | {r['CONSTRUCT'][0]:.2f} [{r['CONSTRUCT'][1]:.2f}, {r['CONSTRUCT'][2]:.2f}] | {r['N8']:.2f} | {r['N4']:.2f} | {r['GREEDY'][0]:.2f} | "
                 f"{r['MBR'][0]:.2f} | {r['words_answer']:.2f} | {r['vs_official'][0]:+.2f} [{r['vs_official'][1]:+.2f}, {r['vs_official'][2]:+.2f}] (official {ro['CONSTRUCT'][0]:.2f}) |")
    print("\n".join(L[-14:]), flush=True)
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1, default=float)



def decisions(out, BSd, L):
    L += ["## Decisions (prereg 4 section 4)", ""]
    d14 = {ds: out["MC"][ds]["A"]["GREEDY"] for ds in out["MC"]}
    L.append("- D14 (CONSTRUCT - Greedy > 0 on each set): " + "; ".join(f"{ds} {v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]" for ds, v in d14.items())
             + (" -> HOLDS" if len(d14) == 4 and all(v[1] > 0 for v in d14.values()) else " -> NOT MET" if len(d14) == 4 else " -> incomplete"))
    for m, dn in (("MBR", "D15"), ("USC-text", "D16 (text)"), ("USC-self", "D16 (self)")):
        have = [ds for ds in BSd if m in BSd[ds]]
        if len(have) < 4:
            L.append(f"- {dn}: pending ({len(have)}/4 sets complete)"); continue
        pooled = np.mean([BSd[ds][m] for ds in have], axis=0)
        pt_ = float(np.mean([out["MC"][ds]["A"][m][0] for ds in have])); lo, hi = np.percentile(pooled, [2.5, 97.5])
        out["pooled"][m] = (pt_, float(lo), float(hi))
        L.append(f"- {dn}: CONSTRUCT - {m}, pooled over 4 sets = {pt_:+.2f} [{lo:+.2f}, {hi:+.2f}] -> {'HOLDS' if lo > 0 else 'NOT MET'}")
    print("\n".join(L[-6:]), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--spec"); ap.add_argument("--out"); ap.add_argument("--json"); ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--parts", default="mc,cells,agrl")
    main(ap.parse_args())
