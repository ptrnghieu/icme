"""Addendum 7, item 06(a): reliability over independent sampling runs (Omni-7B; seed 1000 = original run, seeds 2000 and 3000 = notebook 40).
For every set and run: EW-F of GREEDY, TOPK, VOTE, MBR, CONSTRUCT (same decoders as Table A, p13_mbr.decode + t4_score.decode_all U0);
paired bootstrap CI (2,000 draws, seed 7) of CONSTRUCT - MBR and CONSTRUCT - GREEDY per run; mean +- SD over the runs.
Label-free checks: greedy answers identical across runs (greedy is deterministic), share of clips whose 16 answers differ between runs.
Aggregate numbers only. Usage: python -I v28_seeds.py --sp SP --spec spec.json --out report.md --json out.json
spec: {set: [labels path of run 1, run 2, run 3]}; sets with fewer runs are reported as partial.
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402
import v20_score as V  # noqa: E402

ROWS = ("GREEDY", "TOPK", "VOTE", "MBR", "CONSTRUCT")


def run_one(ds, path, a4, ew, G, boot):
    keys, X, Xs, GT = V.load_set(ds, path, None if ds != "MER2026-FG" else a4["mer26_items"], a4)
    P = {m: {} for m in ROWS}
    for k in keys:
        d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
        for m in ("GREEDY", "TOPK", "VOTE", "MBR"):
            P[m][k] = d[m]
    P["CONSTRUCT"] = decode_all(Xs, keys, ew, G, "U0", {})
    fast = Fast(ew, GT); n = len(keys); one = np.ones(n)
    PR = {m: fast.pr([P[m][k] for k in keys]) for m in ROWS}
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(boot)]
    r = {"n": n, "ewf": {m: Fast.f(PR[m], one) for m in ROWS}, "words": {m: float(np.mean([len(P[m][k]) for k in keys])) for m in ROWS}}
    for b in ("MBR", "GREEDY"):
        d = [Fast.f(PR["CONSTRUCT"], w) - Fast.f(PR[b], w) for w in BW]
        r["C-" + b] = (r["ewf"]["CONSTRUCT"] - r["ewf"][b], *map(float, np.percentile(d, [2.5, 97.5])))
    return r, keys, X


def main(a):
    ew = EW(f"{a.sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew)
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); a4.update(json.load(open(a.spec)).get("_extra", {}))
    spec = {k: v for k, v in json.load(open(a.spec)).items() if not k.startswith("_")}
    out, L = {}, ["# Addendum 7, item 06(a): independent sampling runs, Omni-7B (v28_seeds.py; aggregate only)", ""]
    for ds, paths in spec.items():
        runs = [run_one(ds, p, a4, ew, G, a.boot) for p in paths]
        keys0 = runs[0][1]
        assert all(r[1] == keys0 for r in runs), [len(r[1]) for r in runs]
        X0 = runs[0][2]
        same_g = [float(np.mean([(r[2][k].get("greedy") or "") == (X0[k].get("greedy") or "") for k in keys0])) for r in runs[1:]]
        same_s = [float(np.mean([r[2][k]["samples"][:16] == X0[k]["samples"][:16] for k in keys0])) for r in runs[1:]]
        R = [r[0] for r in runs]; o = {"n": R[0]["n"], "runs": R, "greedy_identical": same_g, "samples_identical": same_s}
        L += [f"## {ds} ({R[0]['n']} clips; {len(R)} runs{'' if len(R) == 3 else ', PARTIAL'})", "",
              f"Label-free checks vs run 1: greedy answer identical {', '.join(f'{x:.1%}' for x in same_g)}; 16 answers identical {', '.join(f'{x:.1%}' for x in same_s)}", "",
              "| decoder | " + " | ".join(f"run {i + 1}" for i in range(len(R))) + " | mean +- SD | words (mean) |", "|---" * (len(R) + 3) + "|"]
        for m in ROWS:
            v = np.array([r["ewf"][m] for r in R]); o[m] = (float(v.mean()), float(v.std(ddof=1)) if len(v) > 1 else 0.0)
            L.append(f"| {m} | " + " | ".join(f"{x:.2f}" for x in v) + f" | {o[m][0]:.2f} +- {o[m][1]:.2f} | {np.mean([r['words'][m] for r in R]):.2f} |")
        for b in ("MBR", "GREEDY"):
            L.append(f"- CONSTRUCT - {b} per run: " + "; ".join("{:+.2f} [{:+.2f}, {:+.2f}]".format(*r["C-" + b]) for r in R))
        L.append("")
        out[ds] = o
        print("\n".join(L[-14:]), flush=True)
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1, default=float)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--spec"); ap.add_argument("--out"); ap.add_argument("--json"); ap.add_argument("--boot", type=int, default=2000)
    main(ap.parse_args())
