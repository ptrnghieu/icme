"""Figure 7a: EW-F by the number of sampled answers (first run; mean over 20 random subsets for N < 16)."""

import numpy as np

from common import arguments, cells, load_cell, MODEL_NAMES, parallel, save, wheel
from balance import Scorer

from balance import decoders as D

SIZES, DRAWS = (1, 2, 4, 8, 16), 20


def job(task):
    data, model, benchmark, size, draw = task
    W = wheel()
    ids, references, runs = load_cell(data, model, benchmark, first_run_only=True)
    records, scorer, rng = runs[0], Scorer(references, W), np.random.default_rng(3)
    # one generator per benchmark: skip the subsets that belong to other (N, draw) pairs
    for n in SIZES[: SIZES.index(size)]:
        [rng.choice(16, n, replace=False) for _ in range(DRAWS * len(ids))]
    [rng.choice(16, size, replace=False) for _ in range(draw * len(ids))]
    S = [
        r["samples"] if size == 16 else [r["samples"][i] for i in sorted(rng.choice(16, size, replace=False))]
        for r in records
    ]
    y = dict(
        mbr=[D.mbr(s, W, r["greedy"]) for s, r in zip(S, records)],
        top_k=[D.top_k(s) for s in S],
        majority=[D.majority(s) for s in S],
        clip_f=[D.clip_f(s, W) for s in S],
        balance=[D.balance(s, W) for s in S],
    )
    return {m: scorer.score(v) for m, v in y.items()}


def main():
    args = arguments(__doc__)
    tasks = [
        (args.data, m, b, n, d) for m, b in cells(args) for n in SIZES for d in range(DRAWS if n < 16 else 1)
    ]
    values = {}
    for (_, model, benchmark, n, _), r in zip(tasks, parallel(job, tasks, args.workers, chunk=1)):
        values.setdefault((model, benchmark, n), []).append(r)
    result = {}
    for (model, benchmark, n), v in values.items():
        row = {m: float(np.mean([x[m] for x in v])) for m in v[0]}
        result.setdefault(model, {}).setdefault(benchmark, {})[n] = row
        print(
            f"{MODEL_NAMES[model]}, {benchmark}, N = {n}: "
            + ", ".join(f"{m} {x:.2f}" for m, x in row.items()),
            flush=True,
        )
    save(result, args)


if __name__ == "__main__":
    main()
