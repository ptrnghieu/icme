"""E5 (RQ3, controlled density; dev MER2025-FG only, free analysis): thin the reference label sets of dev to at most k labels per
clip (k = 1..6; uniform random subset of the GT words, 20 draws, seeds 0..19; clips with <= k labels unchanged) and re-score the
same predictions. Reported per k: mean GT labels per clip, EW-F of GREEDY, U0, U2m3, M (U2m3 + VF), the F_beta family
CD(beta) and its best beta (oracle on the thinned references), U2m3 - U0. Natural points (OV-MERD+ 3.84, EmoS-MELD-2 1.31) are
copied from the reports for comparison, not recomputed here. Aggregate numbers only.
Usage: python e5_density.py --labels labels_V_A.jsonl --verify v0.jsonl,v1.jsonl --gt_csv mer2025ov1000-emotion.csv --mapping npz
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ovmer"))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p16_density import Fast, construct_beta  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402

BETAS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
    X = {}
    for l in open(a.labels):
        r = json.loads(l)
        if r.get("ok") and len(r["samples"]) >= 16:
            X[r["key"]] = r
    keys = sorted(X); S = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    pmap = {}
    for f in [x for x in (a.verify or "").split(",") if x]:
        for l in open(f):
            r = json.loads(l)
            if r.get("ok"):
                pmap[r["key"]] = {c: p for c, p in zip(r["cands"], r["p_yes"]) if p is not None}
    GT = [rows[k.split(":", 1)[1]] for k in keys]; fast0 = Fast(ew, GT)
    P = {"GREEDY": [parse(X[k].get("greedy") or "") for k in keys],
         "U0": [decode_all(S, [k], ew, G, "U0", {})[k] for k in keys],
         "U2m3": [decode_all(S, [k], ew, G, "U2m3", {})[k] for k in keys],
         "M": [decode_all(S, [k], ew, G, "U2m3", pmap, tau=0.1)[k] for k in keys]}  # without --verify, M equals U2m3
    for b in BETAS:
        P[f"CD{b}"] = [construct_beta(S[k], parse(X[k].get("greedy") or ""), ew, fast0, b) for k in keys]
    print("| max GT labels k | mean GT labels/clip | GREEDY | U0 | U2m3 | M | U2m3 - U0 | best beta | CD(best) | CD(1.0) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for kmax in (1, 2, 3, 4, 5, 6, 99):
        res = {m: [] for m in P}; dens = []; best = []
        for seed in (range(20) if kmax < 99 else [0]):
            rng = np.random.default_rng(seed)
            gt = [list(rng.choice(g, kmax, replace=False)) if len(g) > kmax else g for g in GT]
            dens.append(np.mean([len(g) for g in gt]))
            for m in P:
                res[m].append(ew.corpus(gt, P[m])[0])
            best.append(max(BETAS, key=lambda b: res[f"CD{b}"][-1]))
        mean = {m: float(np.mean(v)) for m, v in res.items()}; bb = float(np.median(best))
        print(f"| {'all' if kmax == 99 else kmax} | {np.mean(dens):.2f} | {mean['GREEDY']:.2f} | {mean['U0']:.2f} | {mean['U2m3']:.2f} | {mean['M']:.2f} | "
              f"{mean['U2m3'] - mean['U0']:+.2f} | {bb} | {max(mean[f'CD{b}'] for b in BETAS):.2f} | {mean['CD1.0']:.2f} |", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "verify", "gt_csv", "mapping"):
        ap.add_argument("--" + k)
    main(ap.parse_args())
