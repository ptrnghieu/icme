"""POST-HOC (2026-11-30, after the main tier-3 run): rerun the 16 X2 x U2 cells with the fixed U2 reference construction
(commit 182bab1) and compare each with its X0 counterpart. Labelled post-hoc; it changes no tier-3 decision.
Same clips, same bootstrap draws (seed 7) as t3_score.py. Aggregate scores only.
Usage: python t3_x2u2_posthoc.py --labels_dir DIR --gt_csv CSV --mapping npz --oov_map json --report md [--boot 2000]
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups, load_labels, decode_set  # noqa: E402


def main(a):
    ew = EW(a.mapping); G = Groups(ew); omap = json.load(open(a.oov_map))
    files = {(S, X): os.path.join(a.labels_dir, f"labels_{S}_{X}.jsonl") for S in ("S0", "S1", "S2") for X in ("X0", "X1", "X2")}
    files = {k: p for k, p in files.items() if os.path.exists(p)}
    keys = sorted(set.intersection(*[set(json.loads(l)["key"] for l in open(p)) for p in files.values()]))
    rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
    n = len(keys); fast = Fast(ew, [rows[k.split(":", 1)[1]] for k in keys]); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]

    def cell(S, X, O, W, U):
        dec = decode_set(load_labels(files[(S, X)], omap if O == "O1" else None, 16), keys, ew, G, W, U)
        prm = fast.pr([dec[k] for k in keys])
        return Fast.f(prm, one), np.array([Fast.f(prm, w) for w in BW]), float(np.mean([len(dec[k]) for k in keys]))

    L = ["# POST-HOC: X2 x U2 cells with the fixed U2 references (dev MER2025-FG)", "",
         "| cell | EW-F (fixed) | labels/set | X2 - X0 [95% CI] |", "|---|---|---|---|"]
    for S in ("S0", "S1"):
        for O in ("O0", "O1"):
            for W in ("W0", "W2"):
                for U in ("U2m2", "U2m3"):
                    f2, b2, sz = cell(S, "X2", O, W, U); f0, b0, _ = cell(S, "X0", O, W, U); d = b2 - b0
                    L.append(f"| {S}/X2/{O}/{W}/{U} | {f2:.2f} | {sz:.2f} | {f2 - f0:+.2f} [{np.percentile(d, 2.5):+.2f}, {np.percentile(d, 97.5):+.2f}] |")
                    print(L[-1], flush=True)
    open(a.report, "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels_dir", "gt_csv", "mapping", "oov_map", "report"):
        ap.add_argument("--" + k)
    ap.add_argument("--boot", type=int, default=2000)
    main(ap.parse_args())
