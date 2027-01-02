"""Numbers of Figure 2 for one clip of a run.

python figures/example.py --clip 0_11 --subtitle "..." --out example.json
python figures/fig2_method.py example.json
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from balance import EmotionWheel, decoders
from balance.answers import CandidateSets, expected_pr, read_jsonl, parse_answer
from balance.wheel import N_WHEELS


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--data", type=Path, default=Path("demo"))
    a.add_argument("--model", default="omni7b")
    a.add_argument("--benchmark", default="EmoS")
    a.add_argument("--clip", required=True)
    a.add_argument("--subtitle", default="Subtitle of the clip.")
    a.add_argument("--wheel", type=Path, default=Path("data/external/wheel_mapping.npz"))
    a.add_argument("--out", type=Path, required=True)
    args = a.parse_args()
    W = EmotionWheel(args.wheel)
    record = next(
        r
        for r in read_jsonl(args.data / "runs" / args.model / args.benchmark / "run1.jsonl")
        if r["id"] == args.clip
    )
    S, greedy = [parse_answer(x) for x in record["samples"]], parse_answer(record["greedy"])

    def group(x):  # with its group on wheel 1, if any
        return [x, W.groups(x)[0] or ""]

    def pr(y):
        return [float(np.mean(v)) for v in expected_pr(W.masks(y)[None], S, W)]

    sets = CandidateSets(S, W)
    value, size = sets.p.sum(1) + sets.r.sum(1), (sets.rows < len(sets.words)).sum(1)
    best = []
    for k in range(1, int(size.max()) + 1):
        rows = np.flatnonzero(size == k)
        best.append(rows[sets.argmax(value[rows])])
    chosen, baseline = decoders.balance(S, W), decoders.mbr(S, W, greedy)
    shown = sorted(range(len(S)), key=lambda i: (S[i] != baseline, -len(set(S[i]))))[:3]
    named = [[W.groups(x) for x in s] for s in S]
    wheels = {
        f"wheel{w + 1}": [
            [g, sum(any(x[w] == g for x in s) for s in named), int(any(W.groups(x)[w] == g for x in chosen))]
            for g in W.all_groups(w)
        ]
        for w in range(N_WHEELS)
    }
    out = dict(
        subtitle=args.subtitle,
        answers=[[group(x) for x in S[i]] for i in shown],
        more=len(S) - len(shown),
        wheels=wheels,
        subsets=[[float(sets.p[i].mean()), float(sets.r[i].mean())] for i in best[: len(chosen) - 1]],
        balance=dict(zip("pr", pr(chosen)), words=[group(x) for x in chosen]),
        mbr=dict(zip("pr", pr(baseline)), words=[group(x) for x in baseline]),
    )
    args.out.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print("BALANCE", chosen, "MBR", baseline, "->", args.out)


if __name__ == "__main__":
    main()
