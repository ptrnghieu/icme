"""Tables 4, 16 and 19, Figures 1a, 5b and 8: predictions with an imposed number of words (first run).

Every clip gets its best set of k words under the objective of BALANCE, with one k for all clips, a mix of k and k + 1
that matches the average size of BALANCE, or the sizes of BALANCE shuffled across clips.
"""

import numpy as np

from common import arguments, cells, load_cell, MODEL_NAMES, paired, parallel, save, wheel, with_full_set
from balance import bootstrap_weights, interval, Scorer

from balance import decoders as D
from balance.answers import MAX_WORDS, CandidateSets, ranked_words
from balance.wheel import N_WHEELS, popcount

BETAS = (0.8, 1.0, 1.25, 1.5, 1.75, 2.0)
DRAWS = 20


def job(task):
    data, model, benchmark = task
    W = wheel()
    ids, references, runs = load_cell(data, model, benchmark, first_run_only=True)
    S, n = [r["samples"] for r in runs[0]], len(ids)
    scorer = Scorer(references, W)

    # the best set of exactly k words under the objective of BALANCE, for every clip
    masks, words, chosen = (
        np.zeros((MAX_WORDS + 1, n, N_WHEELS), dtype=np.int64),
        np.zeros((MAX_WORDS + 1, n)),
        np.zeros(n, int),
    )
    for i, s in enumerate(S):
        t = CandidateSets(s, W)
        if t:
            value, size = t.p.sum(1) + t.r.sum(1), (t.rows < len(t.words)).sum(1)
            chosen[i] = size[t.argmax(value)]
            for k in range(1, MAX_WORDS + 1):
                rows = np.flatnonzero(size == min(k, len(t.words)))
                masks[k, i], words[k, i] = t.masks[rows[t.argmax(value[rows])]], min(k, len(t.words))

    weights = with_full_set(bootstrap_weights(n, draws=1000, seed=100, separate=True))

    def score(size):
        pred = masks[size, np.arange(n)]
        inter, groups = popcount(pred & scorer.ref), popcount(pred)
        pr = (
            inter / np.maximum(groups, 1) * scorer.valid,
            inter / np.maximum(popcount(scorer.ref), 1) * scorer.valid,
        )
        return scorer.ew_f(pr, weights), float(groups.mean()), float(words[size, np.arange(n)].mean())

    adaptive, groups, mean_words = score(chosen)
    fixed = {k: score(np.full(n, k)) for k in range(1, MAX_WORDS + 1)}

    def repeated(draw):
        runs_ = [score(draw()) for _ in range(DRAWS)]
        return dict(
            words=float(np.mean([r[2] for r in runs_])),
            groups=float(np.mean([r[1] for r in runs_])),
            difference=paired(adaptive, np.mean([r[0] for r in runs_], axis=0)),
        )

    def mixture(target, column, rng):
        """Mix sizes k and k + 1 at random so that the average words or groups equal `target`."""
        k = np.interp(target, [fixed[q][column] for q in fixed], list(fixed))
        return lambda: np.where(chosen > 0, int(k) + (rng.random(n) < k - int(k)), 0)

    rng = np.random.default_rng(7)
    out = dict(
        balance=dict(ew_f=float(adaptive[0]), words=mean_words, groups=groups),
        fixed={
            k: dict(ew_f=float(v[0][0]), words=v[2], groups=v[1], difference=paired(adaptive, v[0]))
            for k, v in fixed.items()
        },
        equal_words=repeated(mixture(mean_words, 2, rng)),
        shuffled=repeated(lambda: np.where(chosen > 0, np.maximum(rng.permutation(chosen), 1), 0)),
        equal_groups=repeated(mixture(groups, 1, np.random.default_rng(7))),
    )

    # Clip-F along beta, interpolated at the size of BALANCE inside every resample
    weights = with_full_set(bootstrap_weights(n))

    def curve(prediction):
        pr = scorer.per_clip(prediction)
        return (
            scorer.ew_f(pr, weights),
            weights @ np.array([len(y) for y in prediction]) / n,
            weights @ pr[2].mean(1) / n,
        )

    balance = curve([D.balance(s, W) for s in S])
    clip_f = [curve([D.clip_f(s, W, b) for s in S]) for b in BETAS]
    out["clip_f"] = {}
    for name, column in (("equal_words", 1), ("equal_groups", 2)):
        d, outside = [], 0
        for i in range(len(weights)):
            x, y = np.array([c[column][i] for c in clip_f]), np.array([c[0][i] for c in clip_f])
            o = np.argsort(x, kind="stable")
            outside += not x[o][0] <= balance[column][i] <= x[o][-1]
            d.append(balance[0][i] - np.interp(balance[column][i], x[o], y[o]))
        out["clip_f"][name] = dict(difference=[float(d[0]), *interval(d[1:])], outside=outside / len(weights))

    # curves over the number of words: the k most frequent words, and words named by at least k answers
    def point(prediction):
        pr = scorer.per_clip(prediction)
        P, R = scorer.averages(pr)
        return dict(
            words=float(np.mean([len(y) for y in prediction])),
            precision=100 * float(P.mean()),
            recall=100 * float(R.mean()),
            ew_f=scorer.ew_f(pr),
        )

    order = [ranked_words(s) for s in S]
    out["top_k"] = {k: point([o[:k] for o in order]) for k in range(1, 9)}
    out["k_of_n"] = {k: point([D.k_of_n(s, k) for s in S]) for k in range(1, 17)}
    return out


def main():
    args = arguments(__doc__)
    tasks = [(args.data, m, b) for m, b in cells(args)]
    result = {}
    for (_, model, benchmark), r in zip(tasks, parallel(job, tasks, args.workers, chunk=1)):
        result.setdefault(model, {})[benchmark] = r
        print(f"\n{MODEL_NAMES[model]}, {benchmark}: BALANCE minus predictions of the same average size")
        for name, d in (
            ("one size, equal words", r["equal_words"]),
            ("one size, equal groups", r["equal_groups"]),
            ("shuffled sizes", r["shuffled"]),
            ("Clip-F (beta), equal words", r["clip_f"]["equal_words"]),
            ("Clip-F (beta), equal groups", r["clip_f"]["equal_groups"]),
        ):
            print(
                f"  {name:28s} {d['difference'][0]:+.2f} [{d['difference'][1]:.2f}, {d['difference'][2]:.2f}]",
                flush=True,
            )
    save(result, args)


if __name__ == "__main__":
    main()
