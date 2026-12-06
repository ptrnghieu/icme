"""Exploratory (dev only): how much EW-F would better label evidence buy, under the two-stage design proposed by the user
(stage 1: probability that a candidate label's group is in the reference; stage 2: maximise expected EW-F under that estimate).
Evidence p_l = (1 - a) * f_l + a * c_l, with f_l = share of the 16 samples containing a label of l's wheel-1 group (crowd evidence)
and c_l = 1 if l's wheel-1 group is in the GT (oracle evidence); a in A (a = 0: crowd only; a = 1: oracle).
Stage 2 (independence plug-in): R pseudo-references drawn by keeping each candidate label independently with probability p_l
(seed 5); CONSTRUCT (t3_score.construct_cell) against those references. Also reported for a = 0 with the real samples as references
(= U0), to show the cost of the independence assumption, and the AUROC of p_l at each a (within the candidate pool).
Usage: python evidence_bound.py --labels labels_V_A.jsonl --gt_csv mer2025ov1000-emotion.csv --mapping npz [--R 64]
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ovmer"))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402
from t3_score import Groups, construct_cell  # noqa: E402
from v6_analysis import auroc  # noqa: E402

A = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0)


def main(a):
    ew = EW(a.mapping); G = Groups(ew); rng = np.random.default_rng(5)
    if a.emos:  # EmoS-MELD-2 (v2_emos_split) with the EmoS GT; otherwise a MER csv
        from v2_emos_split import emos2_keys
        from v2_score import emos_gt
        keep = set(emos2_keys(a.emos)[0]); eg = emos_gt(a.emos); rows = {k.split(":", 1)[1]: eg[k] for k in keep}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
    R = [json.loads(l) for l in open(a.labels)]; R = [r for r in R if r.get("ok") and len(r["samples"]) >= 16 and r["key"].split(":", 1)[1] in rows]
    GT = [rows[r["key"].split(":", 1)[1]] for r in R]
    preds = {x: [] for x in A}; u0 = []; ys = []; fs = []
    for r, gt in zip(R, GT):
        S = [parse(t) for t in r["samples"][:16]]; ne = [s for s in S if s]
        u0.append(construct_cell(S, [], G, ew))
        cnt = {}
        for s in S:
            for x in set(s):
                cnt[x] = cnt.get(x, 0) + 1
        cands = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)][:12]
        g1 = ew.groups(gt, "wheel1"); sg = [ew.groups(s, "wheel1") for s in ne]
        f = np.array([np.mean([bool(ew.groups([x], "wheel1") & q) for q in sg]) if sg else 0.0 for x in cands])
        c = np.array([float(bool(ew.groups([x], "wheel1") & g1)) for x in cands])
        ys += list(c); fs += list(f)
        for al in A:
            p = (1 - al) * f + al * c
            refs = []
            for _ in range(a.R):
                keep = [x for x, pp in zip(cands, p) if rng.random() < pp]
                if keep:
                    refs.append((G.masks(keep), 1.0))
            preds[al].append(construct_cell(ne, [], G, ew, refs=refs) if refs else (cands[:1] or parse(r.get("greedy") or "")))
    ys, fs = np.array(ys), np.array(fs)
    print(f"dev clips {len(R)} | U0 (real samples as references): EW-F {ew.corpus(GT, u0)[0]:.2f}")
    for al in A:
        F, P, Rr = ew.corpus(GT, preds[al])[:3]
        print(f"a = {al:.2f}: evidence AUROC {auroc(ys, (1 - al) * fs + al * ys):.3f} | stage-2 EW-F {F:.2f} (P {P:.2f}, R {Rr:.2f}) | "
              f"labels/set {np.mean([len(x) for x in preds[al]]):.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "gt_csv", "mapping"):
        ap.add_argument("--" + k)
    ap.add_argument("--emos", default="")
    ap.add_argument("--R", type=int, default=64)
    main(ap.parse_args())
