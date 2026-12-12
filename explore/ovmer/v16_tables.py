"""Tables A and B of the restructured F1 paper (ideas/F1_restructure_plan_2026-12-10.md; user decisions 2026-12-10 and 2026-12-12).
No development set: the four sets are evaluation sets. Aggregate numbers only.
Table A (label-free decoders, same code as Table 1 of the paper / v10_score.py): GREEDY, MBR, USC-text, USC-self, TOPK, VOTE (Majority),
  CONSTRUCT (= U0, beta 1). Paired bootstrap over clips (2,000 draws, seed 7) for CONSTRUCT minus every other row.
Table B (one hyperparameter per method selected on the evaluated set itself by maximum EW-F; an upper bound for every method):
  KOFN k in 1..16, THR (MultiMER rule) tau in 0.05..1.00 step 0.05, CONSTRUCT-beta beta in 0.5..3.0 step 0.25
  (p16_density.construct_beta with n_cand 12 and kmax 6 = M of the paper). Paired bootstrap at the selected values
  (the CI does not include the selection step).
Also: words per reference and per answer, and words per prediction for every row.
Usage: python -I v16_tables.py --sp SCRATCHPAD --backbone 7B|3B --out report.md --json out.json
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast, construct_beta  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402
from v2_score import best_by_key  # noqa: E402
from v4_score import load_usc, gt_of  # noqa: E402
from v7_addendum4 import kofn, TAUS  # noqa: E402

SETS = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD")
BETAS = [round(x, 2) for x in np.arange(0.5, 3.0001, 0.25)]
ROWS_A = ("GREEDY", "MBR", "USC-text", "USC-self", "TOPK", "VOTE", "CONSTRUCT")


def load(ds, sp, bb):
    if ds == "MER2026-FG":
        s = json.load(open(f"{sp}/p3score/spec_{bb}.json"))[ds]
        items = {json.loads(l)["key"]: json.loads(l) for l in open(s["items"])}
        X = {k: r for k, r in best_by_key(s["labels"]).items() if r.get("ds") == ds and len(r["samples"]) >= 16 and k in items}
        keys = sorted(k for k in X if items[k]["gt"])
        Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
        return keys, X, Xs, [items[k]["gt"] for k in keys], s
    spec = json.load(open(f"{sp}/a4/{'spec7b_full' if bb == '7B' else 'spec3b'}.json")); s = spec[ds]
    X = {k: r for k, r in best_by_key(s["labels"]).items() if r.get("ds") == ds and len(r["samples"]) >= 16}
    keys = sorted(X)
    if ds == "EmoS-MELD":
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(spec["emos"])[0]); keys = [k for k in keys if k in keep]
    Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    gt = gt_of(ds, keys, spec, Xs, 0)
    return keys, X, Xs, [gt[k] for k in keys], s


def score_one(keys, X, Xs, GT, s, ds, ew, G, NM, boot, need_full_usc=False):
    """Table A and Table B numbers of one set; returns (o, P, pt, BS). need_full_usc: drop a USC row whose file misses clips
    (instead of falling back to Response 0) - used for runs still in progress."""
    class _A: pass
    a = _A(); a.boot = boot
    n = len(keys); fast = Fast(ew, GT); one = np.ones(n)
    US, UT = load_usc(s.get("usc_self"), ds), load_usc(s.get("usc_text"), ds)
    P = {"CONSTRUCT": decode_all(Xs, keys, ew, G, "U0", {}), "GREEDY": {k: parse(X[k].get("greedy") or "") for k in keys}}
    SN = {}
    for k in keys:
        d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
        for m in ("TOPK", "VOTE", "MBR"):
            P.setdefault(m, {})[k] = d[m]
        SN[k] = [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]]
    for name, U in (("USC-self", US), ("USC-text", UT)):
        if U and (not need_full_usc or all(k in U for k in keys)):
            P[name] = {k: Xs[k][U[k]["choice"]] if k in U else Xs[k][0] for k in keys}
    # Table B grids, selected on the set itself
    grid = {"KOFN": {kk: {k: kofn(Xs[k], kk) for k in keys} for kk in range(1, 17)},
            "THR": {t: {k: multimer_rule(SN[k], t) for k in keys} for t in TAUS},
            "CONSTRUCT-beta": {b: {k: construct_beta(Xs[k], [], ew, fast, b, n_cand=12, kmax=6) for k in keys} for b in BETAS}}
    best = {}
    for m, gd in grid.items():
        sc = {p: ew.corpus(GT, [gd[p][k] for k in keys])[0] for p in gd}
        pb = max(sc, key=sc.get); best[m] = pb; P[m + "*"] = gd[pb]
    PR = {m: fast.pr([P[m][k] for k in keys]) for m in P}; pt = {m: Fast.f(PR[m], one) for m in P}
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    BS = {m: np.array([Fast.f(PR[m], w) for w in BW]) for m in P}
    diff = lambda x, y: (pt[x] - pt[y], *np.percentile(BS[x] - BS[y], [2.5, 97.5]))  # noqa: E731
    ref_w = float(np.mean([len(g) for g in GT])); ans_w = float(np.mean([len(t) for k in keys for t in Xs[k] if t]))
    o = {"n": n, "ref_words": ref_w, "answer_words": ans_w, "ew": {m: pt[m] for m in P},
         "words": {m: float(np.mean([len(P[m][k]) for k in keys])) for m in P}, "best": best,
         "A": {m: diff("CONSTRUCT", m) for m in ROWS_A if m in P and m != "CONSTRUCT"},
         "B": {m: diff("CONSTRUCT-beta*", m + "*") for m in ("KOFN", "THR")}}
    o["beta1"] = ew.corpus(GT, [grid["CONSTRUCT-beta"][1.0][k] for k in keys])[0]
    return o, P, pt, BS


def main(a):
    ew = EW(f"{a.sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew)
    NM = load_norm_map(f"{a.sp}/multimer/track2/build_ensemble_v16.py")
    out, L = {}, [f"# Tables A and B, {a.backbone} (aggregate only; v16_tables.py)", ""]
    for ds in SETS:
        keys, X, Xs, GT, s = load(ds, a.sp, a.backbone)
        o, P, pt, BS = score_one(keys, X, Xs, GT, s, ds, ew, G, NM, a.boot)
        n, best = o['n'], o['best']
        ref_w, ans_w = o['ref_words'], o['answer_words']
        out[ds] = o
        L += [f"## {ds} ({n} clips; {ref_w:.2f} words per reference; {ans_w:.2f} words per non-empty answer)", "",
              "| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |", "|---|---|---|---|"]
        for m in ROWS_A:
            if m in P:
                c = "" if m == "CONSTRUCT" else "{:+.2f} [{:+.2f}, {:+.2f}]".format(*o["A"][m])
                L.append(f"| {m} | {pt[m]:.2f} | {o['words'][m]:.2f} | {c} |")
        L += ["", f"Table B (selected on {ds}): KOFN k* = {best['KOFN']} -> {pt['KOFN*']:.2f}; THR tau* = {best['THR']} -> {pt['THR*']:.2f}; "
              f"CONSTRUCT beta* = {best['CONSTRUCT-beta']} -> {pt['CONSTRUCT-beta*']:.2f} (beta 1.00 -> "
              f"{o['beta1']:.2f})"]
        for m in ("KOFN", "THR"):
            L.append("- CONSTRUCT-beta* minus {}* = {:+.2f} [{:+.2f}, {:+.2f}]".format(m, *o["B"][m]))
        L.append(""); print("\n".join(L[-14:]), flush=True)
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--backbone", choices=["3B", "7B"]); ap.add_argument("--out"); ap.add_argument("--json")
    ap.add_argument("--boot", type=int, default=2000)
    main(ap.parse_args())
