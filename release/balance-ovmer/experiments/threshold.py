"""Table 13: the label-free frequency threshold of Kotte (2026), on words and on emotion groups."""

import numpy as np

from common import arguments, cells, load_cell, MODEL_NAMES, paired, parallel, save, wheel, with_full_set
from balance import bootstrap_weights, Scorer

from balance import decoders as D
from balance.answers import ranked_words, word_counts


def word_support(S, W):
    """[(share of answers, word)] of one clip, most frequent first."""
    count = word_counts(S)
    return [(count[x] / len(S), x) for x in ranked_words(S) if W.known(x)]


def group_support(S, W):
    """The same per emotion, with the share averaged over its wheels."""
    masks = np.array([W.masks(a) for a in S if a])
    emotion = {}
    for x in ranked_words(S):
        if W.known(x):
            emotion.setdefault(W.word_mask(x), x)

    def share(bits):
        named = [(masks[:, w] & b) > 0 for w, b in enumerate(bits) if b]
        return float(np.mean([np.cumsum(v / len(masks))[-1] for v in named]))

    return sorted(((share(bits), x) for bits, x in emotion.items()), key=lambda z: (-z[0], z[1]))


def label_free_threshold(candidates):
    """The threshold that maximizes the expected micro F-score."""
    f = np.array([v for c in candidates for v, _ in c])
    levels = np.unique(f)[::-1]
    value = [f[f >= t - 1e-9].sum() / ((f >= t - 1e-9).sum() + f.sum()) for t in levels]
    return float(levels[int(np.argmax(value))])


def keep(candidates, theta):
    return [[x for v, x in c if v >= theta - 1e-9] or [x for _, x in c[:1]] for c in candidates]


def job(task):
    data, model, benchmark = task
    W = wheel()
    ids, references, runs = load_cell(data, model, benchmark)
    scorer, weights = Scorer(references, W), with_full_set(bootstrap_weights(len(ids)))
    value, theta = {}, {}
    for r in runs:
        S = [x["samples"] for x in r]
        y = dict(balance=[D.balance(s, W) for s in S])
        for name, support in (("words", word_support), ("groups", group_support)):
            c = [support(s, W) if any(s) else [] for s in S]
            t = label_free_threshold(c)
            theta.setdefault(name, []).append(t)
            y[name] = keep(c, t)
        for m, v in y.items():
            value.setdefault(m, []).append(scorer.score(v, weights))
    mean = {m: np.mean(v, axis=0) for m, v in value.items()}
    return dict(
        runs=len(runs),
        threshold={m: float(np.mean(t)) for m, t in theta.items()},
        ew_f={m: float(v[0]) for m, v in mean.items()},
        difference={f"balance - {m}": paired(mean["balance"], mean[m]) for m in ("words", "groups")},
    )


def main():
    args = arguments(__doc__)
    tasks = [(args.data, m, b) for m, b in cells(args)]
    result = {}
    for (_, model, benchmark), r in zip(tasks, parallel(job, tasks, args.workers, chunk=1)):
        result.setdefault(model, {})[benchmark] = r
        print(
            f"{MODEL_NAMES[model]}, {benchmark}: " + ", ".join(f"{m} {v:.2f}" for m, v in r["ew_f"].items()),
            {k: [round(x, 2) for x in v] for k, v in r["difference"].items()},
            flush=True,
        )
    save(result, args)


if __name__ == "__main__":
    main()
