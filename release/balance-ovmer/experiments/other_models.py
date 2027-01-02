"""Table 14, Figure 3c: decoders on OV-MERD+ with short answers and with models trained for emotion recognition."""

import numpy as np

from common import (
    arguments,
    cells,
    load_cell,
    MODEL_NAMES,
    MODELS,
    paired,
    parallel,
    save,
    wheel,
    with_full_set,
)
from balance import bootstrap_weights, Scorer

from balance import decoders as D

SOURCES = ("omni7b", "minicpmo", "omni7b_short", "minicpmo_short", "affectgpt", "affectgpt_rl")


def job(task):
    data, model, benchmark = task
    W = wheel()
    ids, references, runs = load_cell(data, model, benchmark, first_run_only=True)
    S, scorer, weights = (
        [r["samples"] for r in runs[0]],
        Scorer(references, W),
        with_full_set(bootstrap_weights(len(ids))),
    )
    value = dict(
        one_answer=np.mean([scorer.score([s[j] for s in S], weights) for j in range(16)], axis=0),
        mbr=scorer.score([D.mbr(s, W) for s in S], weights),
        clip_f=scorer.score([D.clip_f(s, W) for s in S], weights),
        balance=scorer.score([D.balance(s, W) for s in S], weights),
    )
    single = [scorer.score([s[j] for s in S]) for j in range(16)]
    same = [all(s) and len({tuple(W.masks(a)) for a in s}) == 1 for s in S]
    return (
        ids,
        dict(
            clips=len(ids),
            ew_f={m: float(v[0]) for m, v in value.items()},
            one_answer_sd=float(np.std(single, ddof=1)),
            same_groups=100 * float(np.mean(same)),
            difference={
                f"balance - {m}": paired(value["balance"], v) for m, v in value.items() if m != "balance"
            },
        ),
        value,
    )


def main():
    args = arguments(__doc__)
    if args.models == list(MODELS[:3]):
        args.models = list(SOURCES)
    tasks = [(args.data, m, b) for m, b in cells(args) if b == "OV" or "OV" not in args.benchmarks]
    done = {t[1:]: r for t, r in zip(tasks, parallel(job, tasks, args.workers, chunk=1))}
    result = {}
    for (model, benchmark), (ids, r, value) in done.items():
        trained = done.get(("affectgpt_rl", benchmark))
        if trained and trained[0] == ids:
            r["balance minus one answer of AffectGPT-RL"] = paired(value["balance"], trained[2]["one_answer"])
        result.setdefault(model, {})[benchmark] = r
        print(f"{MODEL_NAMES[model]:32s}", "  ".join(f"{m} {v:.2f}" for m, v in r["ew_f"].items()))
    save(result, args)


if __name__ == "__main__":
    main()
