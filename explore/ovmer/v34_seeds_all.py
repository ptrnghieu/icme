"""Checklist item 06(a), extended (user request 2026-12-19): every Table 1 / Table B decoder over the independent sampling runs of
Omni-7B (seed 1000 = original run; seeds 2000 and 3000 = notebook 40). Descriptive; aggregate numbers only.

Rows per run (same code as the single-run tables):
  Table A (label-free, v16_tables.score_one): GREEDY, TOPK, VOTE, MBR, USC-text, USC-self, CONSTRUCT
  Checklist baselines (v23_baselines): GROUP-TOPK, GROUP-MAJ, MARGINAL-EF, WORD-CONSTRUCT, AGENT-MER-PUB (k = 7 of 16), MULTIMER-PUB (tau 0.29)
  Table B (parameter selected with the labels of that run and set, v16_tables.score_one): KOFN*, THR*, CONSTRUCT-beta*
A USC row is used only when its file covers every clip of that run (need_full_usc); otherwise that run is reported as pending for USC.
spec: {"_extra": {...}, set: [run, ...]}, run = labels path (str) or {"labels": path, "usc_text": path, "usc_self": path}.
Usage: python -I v34_seeds_all.py --sp SP --spec spec.json --out report.md --json out.json [--sets A,B] [--boot 200]
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups  # noqa: E402
from v7_addendum4 import kofn  # noqa: E402
from v16_tables import score_one  # noqa: E402
from v23_baselines import GW, group_vote, marginal_ef, word_construct, K_PUB, TAU_PUB  # noqa: E402
import v20_score as V  # noqa: E402

ROWS = [("Table A", ["GREEDY", "TOPK", "VOTE", "MBR", "USC-text", "USC-self", "CONSTRUCT"]),
        ("Checklist baselines", ["GROUP-TOPK", "GROUP-MAJ", "MARGINAL-EF", "WORD-CONSTRUCT", "AGENT-MER-PUB", "MULTIMER-PUB"]),
        ("Table B (selected on the run itself)", ["KOFN*", "THR*", "CONSTRUCT-beta*"])]


def run_one(ds, run, a4, ew, G, NM, gw, boot, keep=None):
    run = {"labels": run} if isinstance(run, str) else run
    keys, X, Xs, GT = V.load_set(ds, run["labels"], None if ds != "MER2026-FG" else a4["mer26_items"], a4)
    if keep is not None:  # score every run on the clips present in all runs (a clip excluded after retry in one run is dropped)
        sel = [i for i, k in enumerate(keys) if k in keep]; keys = [keys[i] for i in sel]; GT = [GT[i] for i in sel]
    o, P, pt, _ = score_one(keys, X, Xs, GT, run, ds, ew, G, NM, boot, need_full_usc=True)
    fast = Fast(ew, GT); one = np.ones(len(keys))
    extra = {"GROUP-TOPK": {}, "GROUP-MAJ": {}, "MARGINAL-EF": {}, "WORD-CONSTRUCT": {}, "AGENT-MER-PUB": {}, "MULTIMER-PUB": {}}
    for k in keys:
        S = Xs[k]; SN = [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in S]
        extra["GROUP-TOPK"][k] = group_vote(S, ew, gw, "topk"); extra["GROUP-MAJ"][k] = group_vote(S, ew, gw, "maj")
        extra["MARGINAL-EF"][k] = marginal_ef(S, ew, gw); extra["WORD-CONSTRUCT"][k] = word_construct(S, ew)
        extra["AGENT-MER-PUB"][k] = kofn(S, K_PUB); extra["MULTIMER-PUB"][k] = multimer_rule(SN, TAU_PUB)
    ewf = dict(pt); words = dict(o["words"])
    for m, p in extra.items():
        ewf[m] = Fast.f(fast.pr([p[k] for k in keys]), one); words[m] = float(np.mean([len(p[k]) for k in keys]))
    return {"n": len(keys), "ewf": ewf, "words": words, "best": o["best"]}, keys


def main(a):
    ew = EW(f"{a.sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew); gw = GW(ew)
    NM = load_norm_map(f"{a.sp}/multimer/track2/build_ensemble_v16.py")
    raw = json.load(open(a.spec)); a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); a4.update(raw.get("_extra", {}))
    spec = {k: v for k, v in raw.items() if not k.startswith("_") and (not a.sets or k in a.sets.split(","))}
    out, L = {}, ["# Item 06(a) extended: all decoders over independent sampling runs, Omni-7B (v34_seeds_all.py; aggregate only)", "",
                  "Run 1 = seed 1000 (original), runs 2-3 = seeds 2000, 3000. Table B rows choose their parameter with the labels of the same run and set.", ""]
    for ds, runs in spec.items():
        keep = set.intersection(*[set(V.load_set(ds, (r if isinstance(r, str) else r["labels"]), None if ds != "MER2026-FG" else a4["mer26_items"], a4)[0])
                                  for r in runs])
        R, K = zip(*[run_one(ds, r, a4, ew, G, NM, gw, a.boot, keep) for r in runs])
        assert all(k == K[0] for k in K), [len(k) for k in K]
        L += [f"## {ds} ({R[0]['n']} clips; {len(R)} runs)", "",
              "| decoder | " + " | ".join(f"run {i + 1}" for i in range(len(R))) + " | mean +- SD | CONSTRUCT - row, mean +- SD | words |",
              "|---" * (len(R) + 4) + "|"]
        o = {"n": R[0]["n"], "runs": list(R)}
        for title, rows in ROWS:
            L.append(f"| *{title}* |" + " |" * (len(R) + 3))
            for m in rows:
                v = [r["ewf"].get(m) for r in R]; ok = [x for x in v if x is not None]
                d = [r["ewf"]["CONSTRUCT-beta*" if m.endswith("*") and m != "CONSTRUCT-beta*" else "CONSTRUCT"] - r["ewf"][m] for r in R if m in r["ewf"]]
                sd = lambda z: float(np.std(z, ddof=1)) if len(z) > 1 else 0.0  # noqa: E731
                o[m] = dict(mean=float(np.mean(ok)) if ok else None, sd=sd(ok) if ok else None, n_runs=len(ok),
                            diff_mean=float(np.mean(d)) if d else None, diff_sd=sd(d) if d else None,
                            params=[r["best"].get(m.rstrip("*")) for r in R] if m.endswith("*") else None)
                cells = " | ".join("pending" if x is None else f"{x:.2f}" for x in v)
                ms = f"{o[m]['mean']:.2f} +- {o[m]['sd']:.2f}" + ("" if len(ok) == len(R) else f" ({len(ok)} runs)") if ok else "pending"
                ds_ = "" if m == "CONSTRUCT" or not d else f"{o[m]['diff_mean']:+.2f} +- {o[m]['diff_sd']:.2f}"
                if m.endswith("*") and m != "CONSTRUCT-beta*" and d:
                    ds_ += " (vs CONSTRUCT-beta*)"
                w = np.mean([r["words"][m] for r in R if m in r["words"]]) if ok else float("nan")
                prm = f" [{', '.join(str(p) for p in o[m]['params'])}]" if o[m]["params"] else ""
                L.append(f"| {m}{prm} | {cells} | {ms} | {ds_} | {w:.2f} |")
        L.append(""); out[ds] = o
        print("\n".join(L[-(len(sum([r for _, r in ROWS], [])) + 8):]), flush=True)
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1, default=float)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--spec"); ap.add_argument("--out"); ap.add_argument("--json")
    ap.add_argument("--sets", default=""); ap.add_argument("--boot", type=int, default=200)
    main(ap.parse_args())
