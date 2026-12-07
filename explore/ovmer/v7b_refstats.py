"""Addendum 4b (2026-12-07; reviewer item 24): description of the REFERENCE label sets only (no prediction is scored).
Per set: clips, words per reference, share of reference words (tokens and types) covered by the official wheel mapping, clips whose
reference maps to no level-1 group on each wheel (skipped on that wheel by the metric), clips skipped on all five wheels.
Usage: python -I v7b_refstats.py --spec spec.json --mapping npz --report out.md
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from v7_addendum4 import load_set  # noqa: E402


def main(a):
    ew = EW(a.mapping); spec = json.load(open(a.spec)); L = ["# Addendum 4b: reference label sets (aggregate only)", "",
        "| set | clips | words/ref | in-vocab tokens | in-vocab types | skipped per wheel (1..5) | skipped on all wheels |", "|---|---|---|---|---|---|---|"]
    for ds in ("MER2025-FG", "OV-MERD+", "EmoS-MELD"):
        keys, _, _, GT = load_set(ds, spec, ew, 0)
        tok = [ew.in_vocab(x) for g in GT for x in g]; types = sorted({x for g in GT for x in g})
        sk = [int(sum(not ew.groups(g, w) for g in GT)) for w in WHEELS]
        allsk = int(sum(all(not ew.groups(g, w) for w in WHEELS) for g in GT))
        L.append(f"| {ds} | {len(GT)} | {np.mean([len(g) for g in GT]):.2f} | {100 * np.mean(tok):.1f}% | "
                 f"{100 * np.mean([ew.in_vocab(x) for x in types]):.1f}% of {len(types)} | {', '.join(map(str, sk))} | {allsk} |")
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("spec", "mapping", "report"):
        ap.add_argument("--" + x)
    main(ap.parse_args())
