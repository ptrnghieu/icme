"""EW-F of every sample-based decoder as a function of the sample budget N (descriptive, 2026-12-09; appendix of the F1 paper).
Decoders as in Table 1 (v7_addendum4.decoders): CONSTRUCT, MBR (+ greedy answer), Top-k, Majority, k-of-N (k = 2) and Threshold
(tau = 0.10 for 7B, 0.15 for 3B), with k and tau fixed at their development values for N = 16. For N < 16, 20 random subsets of the
16 answers per clip (seed 3, as v5_crowd.py); N = 16 uses all answers. USC needs new LLM calls and is not included.
Sets: MER2025-FG, OV-MERD+, EmoS-MELD (spec of addendum 4) and MER2026-FG (spec of prereg 3). Aggregate only.
Usage: python v12_budget.py --spec spec_a4.json --spec3 spec_p3.json --mapping npz --backbone 7B --multimer_src dir --out out.json
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from t3_score import Groups  # noqa: E402
from v7_addendum4 import decoders, load_norm_map, load_set  # noqa: E402
from v9_extra import load_items_set  # noqa: E402

NS, DRAWS = (1, 2, 4, 8, 16), 20
ROWS = ("MBR", "TOPK", "VOTE", "KOFN", "THR", "CONSTRUCT")


def main(a):
    ew = EW(a.mapping); G = Groups(ew); NM = load_norm_map(a.multimer_src)
    spec, spec3 = json.load(open(a.spec)), json.load(open(a.spec3))
    tau = {"7B": 0.10, "3B": 0.15}[a.backbone]; out = {}
    for ds in ("MER2025-FG", "OV-MERD+", "EmoS-MELD", "MER2026-FG"):
        keys, Xs, Gr, GT = load_items_set(ds, spec3) if ds == "MER2026-FG" else load_set(ds, spec, ew, 0)
        rng = np.random.default_rng(3); res = {}
        for N in NS:
            scores = {m: [] for m in ROWS}
            for d in range(DRAWS if N < 16 else 1):
                P = {m: [] for m in ROWS}
                for q in keys:
                    S = Xs[q] if N == 16 else [Xs[q][i] for i in sorted(rng.choice(16, N, replace=False))]
                    D = decoders(S, Gr[q], G, ew, NM, 2, tau)
                    for m in ROWS:
                        P[m].append(D[m])
                for m in ROWS:
                    scores[m].append(100 * ew.corpus(GT, P[m])[0])
            res[N] = {m: [float(np.mean(v)), float(np.std(v))] for m, v in scores.items()}
            print(a.backbone, ds, N, {m: round(v[0], 2) for m, v in res[N].items()}, flush=True)
        res["GREEDY"] = 100 * ew.corpus(GT, [Gr[q] for q in keys])[0]
        out[ds] = res
    json.dump(out, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("spec", "spec3", "mapping", "backbone", "multimer_src", "out"):
        ap.add_argument("--" + x)
    main(ap.parse_args())
