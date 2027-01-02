"""Tables 1, 9, 10 and 11, Figure 3: EW-F of all decoders on the same answers, with paired bootstrap intervals.

The label-informed decoders (k, tau, beta, lambda) are tuned on the benchmark being scored.
"""

import numpy as np

from common import (
    arguments,
    average,
    cells,
    load_cell,
    MODEL_NAMES,
    MULTIMER_FILE,
    OPEN_VOCABULARY,
    parallel,
    save,
    wheel,
    with_full_set,
)
from balance import bootstrap_weights, interval, Scorer

from balance.answers import CandidateSets
from balance import decoders as D

LAMBDAS = (0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0)
BETAS = (0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0)
TAUS = tuple(round(0.05 * i, 2) for i in range(1, 21))
LABEL_FREE = (
    "greedy",
    "top_k",
    "majority",
    "group_top_k",
    "group_majority",
    "usc",
    "usc_text",
    "fusion",
    "mbr",
    "clip_f",
    "balance",
)
TUNED = ("agent_mer", "multimer", "clip_f_beta", "balance_lambda")


def setup():
    global W, NORMALIZE
    W = wheel()
    NORMALIZE = D.load_multimer_normalizer(MULTIMER_FILE) if MULTIMER_FILE.exists() else None


def decode(record):
    """Predictions of one clip: {decoder: set} and {decoder: {parameter: set}}."""
    S, greedy = record["samples"], record["greedy"]
    sets = CandidateSets(S, W)
    by_rate = {lam: D.balance(S, W, lam, sets) for lam in LAMBDAS}
    y = dict(
        greedy=greedy,
        top_k=D.top_k(S),
        majority=D.majority(S),
        group_top_k=D.group_vote(S, W, "topk"),
        group_majority=D.group_vote(S, W, "majority"),
        mbr=D.mbr(S, W, greedy),
        clip_f=D.clip_f(S, W),
        balance=by_rate[1.0],
    )
    for name in ("usc", "usc_text"):
        if name in record:
            y[name] = S[record[name]]
    if "fusion" in record:
        y["fusion"] = record["fusion"]
    grids = dict(
        agent_mer={k: D.k_of_n(S, k) for k in range(1, len(S) + 1)},
        clip_f_beta={b: D.clip_f(S, W, b) for b in BETAS},
        balance_lambda=by_rate,
    )
    if NORMALIZE:
        grids["multimer"] = {t: D.weighted_threshold(S, t, NORMALIZE) for t in TAUS}
    return y, grids


def score_run(records, references, weights, workers):
    decoded = parallel(decode, records, workers, setup)
    scorer = Scorer(references, wheel())
    predictions = {m: [y[m] for y, _ in decoded] for m in LABEL_FREE if all(m in y for y, _ in decoded)}
    selected = {}
    for m in TUNED:
        if m in decoded[0][1]:
            options = {q: [g[m][q] for _, g in decoded] for q in decoded[0][1][m]}
            value = {q: scorer.score(v) for q, v in options.items()}
            selected[m] = max(value, key=value.get)
            predictions[m] = options[selected[m]]
    return (
        {m: scorer.score(v, weights) for m, v in predictions.items()},
        {m: float(np.mean([len(y) for y in v])) for m, v in predictions.items()},
        selected,
    )


def main():
    args = arguments(__doc__)
    result, kept = {}, {}
    for model, benchmark in cells(args):
        ids, references, runs = load_cell(args.data, model, benchmark)
        weights = with_full_set(bootstrap_weights(len(ids)))
        scored = [score_run(r, references, weights, args.workers) for r in runs]
        out = dict(
            clips=len(ids),
            runs=len(runs),
            ew_f={},
            sd={},
            words={},
            runs_used={},
            selected=[s[2] for s in scored],
            difference={},
        )
        out["first_run"] = {m: float(v[0]) for m, v in scored[0][0].items()}
        for m in LABEL_FREE + TUNED:
            use = [s for s in scored if m in s[0]]
            if not use:
                continue
            values = [float(s[0][m][0]) for s in use]
            out["ew_f"][m], out["runs_used"][m], out["words"][m] = (
                float(np.mean(values)),
                len(use),
                float(np.mean([s[1][m] for s in use])),
            )
            out["sd"][m] = float(np.std(values, ddof=1)) if len(use) > 1 else None
            if m != "balance":
                d = np.mean([s[0]["balance"] - s[0][m] for s in use], axis=0)
                out["difference"][f"balance - {m}"] = [float(d[0]), *interval(d[1:])]
                kept.setdefault((model, m), {})[benchmark] = d
            if m in TUNED[:-1]:
                d = np.mean([s[0]["balance_lambda"] - s[0][m] for s in use], axis=0)
                out["difference"][f"balance_lambda - {m}"] = [float(d[0]), *interval(d[1:])]
        result.setdefault(model, {})[benchmark] = out
        print(f"\n{MODEL_NAMES[model]}, {benchmark}: {len(ids)} clips, {len(runs)} run(s)")
        for m, v in out["ew_f"].items():
            sd = f" ± {out['sd'][m]:.2f}" if out["sd"][m] is not None else ""
            d = out["difference"].get(f"balance - {m}")
            print(
                f"  {m:15s} {v:6.2f}{sd:8s} {out['words'][m]:5.2f} words"
                + (f"   BALANCE - this: {d[0]:+.2f} [{d[1]:.2f}, {d[2]:.2f}]" if d else ""),
                flush=True,
            )
    for (model, m), d in kept.items():
        if all(b in d for b in OPEN_VOCABULARY):
            result[model].setdefault("average", {})[f"balance - {m}"] = average(
                [d[b] for b in OPEN_VOCABULARY]
            )
    save(result, args)


if __name__ == "__main__":
    main()
