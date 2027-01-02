"""Tables 7, 17 and 21, Figures 1b-d, 4 and 5a: agreement, coverage and support in the sampled answers (first run)."""

from itertools import combinations

import numpy as np

from common import arguments, cells, load_cell, MODEL_NAMES, parallel, save, wheel
from balance import Scorer

from balance import decoders as D
from balance.answers import subsets, ranked_words
from balance.stats import auroc, quintile, reliability
from balance.wheel import N_WHEELS, popcount

BITS = 8  # at most seven groups per wheel


def jaccard(a, b):
    union = len(a | b)
    return len(a & b) / union if union else None


def mask_jaccard(a, b):
    union = popcount(a | b).sum()
    return popcount(a & b).sum() / union if union else None


def clip_f(masks, reference):
    """Per-clip F-score of each row of `masks`."""
    valid = reference > 0
    f = 2 * popcount(masks & reference) / np.maximum(popcount(masks) + popcount(reference), 1)
    return f[:, valid].sum(1) / max(valid.sum(), 1)


def best_combination(answers, reference, W):
    """Best set of at most six sampled words in hindsight (four if more than 22 words are useful)."""
    target, words = W.masks(reference), {}
    for x in ranked_words(answers):
        if W.known(x):
            words.setdefault(W.word_mask(x), x)
    words = [x for x in words.values() if (W.masks([x]) & target).any()]
    if not words:
        return []
    rows = subsets(len(words), 6 if len(words) <= 22 else 4)
    unit = np.array([W.masks([x]) for x in words] + [[0] * N_WHEELS], dtype=np.int64)
    f = clip_f(np.bitwise_or.reduce(unit[rows], axis=1), target)
    return [words[i] for i in rows[int(np.flatnonzero(f >= f.max() - 1e-9)[0])] if i < len(words)]


def entropy(answer_masks):
    """Entropy of the group votes, averaged over the wheels."""
    votes = ((answer_masks[:, :, None] >> np.arange(BITS)) & 1).sum(0).astype(float)
    share = votes / np.maximum(votes.sum(1, keepdims=True), 1)
    return float(-(share * np.log(np.where(share > 0, share, 1))).sum(1).mean())


def another_clip(n, rng):
    other = rng.permutation(n)
    return np.array([j if j != i else (i + 1) % n for i, j in enumerate(other)])


def overlap(S, A):
    """Jaccard similarity of answers to the same clip and to different clips."""
    rng = np.random.default_rng(3)
    other, out = another_clip(len(S), rng), {}
    same, different = ([], []), ([], [])
    for i in range(len(S)):
        per_clip = [[], []]
        for a, b in combinations(range(len(S[i])), 2):
            for store, v in zip(
                per_clip, (jaccard(set(S[i][a]), set(S[i][b])), mask_jaccard(A[i, a], A[i, b]))
            ):
                store += [] if v is None else [v]
        for store, v in zip(same, per_clip):
            store += [np.mean(v)] if v else []
        j = other[i]
        for a, b in rng.integers(0, len(S[i]), (2, 12, 2))[0]:  # the second half of each draw is not used
            for store, v in zip(
                different, (jaccard(set(S[i][a]), set(S[j][b])), mask_jaccard(A[i, a], A[j, b]))
            ):
                store += [] if v is None else [v]
    for key, pair in (("same", same), ("different", different)):
        out.update({f"{unit}_{key}": 100 * float(np.mean(v)) for unit, v in zip(("words", "groups"), pair)})
    return out


def coverage(S, A, references, L):
    """Share of the reference named by the answers to the same clip or to another clip, and by N answers."""
    n = len(S)
    ref_words = [{x.lower().strip() for x in y} for y in references]
    union = np.bitwise_or.reduce(A, axis=1)
    words_of = [{x for a in s for x in a} for s in S]
    valid, size = L > 0, np.maximum(popcount(L), 1)

    def groups(u):
        v, k = (popcount(u & L) / size * valid).sum(1), valid.sum(1)
        return 100 * float((v[k > 0] / k[k > 0]).mean())

    def words(u):
        return 100 * float(np.mean([len(a & b) / len(b) for a, b in zip(u, ref_words)]))

    other = another_clip(n, np.random.default_rng(3))
    out = dict(
        words_same=words(words_of),
        groups_same=groups(union),
        words_other=words([words_of[j] for j in other]),
        groups_other=groups(union[other]),
        by_n={},
    )
    rng = np.random.default_rng(7)
    for k in (1, 2, 4, 8, 16):
        v = []
        for _ in range(1 if k == 16 else 5):
            pick = [rng.choice(16, k, replace=False) for _ in range(n)]
            v.append(groups(np.array([np.bitwise_or.reduce(A[i, p], axis=0) for i, p in enumerate(pick)])))
        out["by_n"][k] = float(np.mean(v))
    return out


def support(S, A, L, W):
    """AUROC and calibration of word and group support."""
    correct, word_share, group_share = [], [], []
    unit_correct, unit_share, unit_key = [], [], []
    prior = ((A.reshape(-1, N_WHEELS)[:, :, None] >> np.arange(BITS)) & 1).sum(0)
    for i, s in enumerate(S):
        full = [j for j, a in enumerate(s) if a]
        if not full:
            continue
        M = A[i, full]
        votes = ((M[:, :, None] >> np.arange(BITS)) & 1).mean(0)
        for x in sorted({x for a in s for x in a if W.known(x)}):
            share = float(np.mean([x in s[j] for j in full]))
            for w, b in enumerate(W.word_mask(x)):
                if b and L[i, w]:
                    correct.append(bool(b & int(L[i, w])))
                    word_share.append(share)
                    group_share.append(votes[w, int(b).bit_length() - 1])
        for w in range(N_WHEELS):
            if L[i, w]:
                for g in np.flatnonzero(votes[w]):
                    unit_correct.append(bool((int(L[i, w]) >> int(g)) & 1))
                    unit_share.append(votes[w, g])
                    unit_key.append(prior[w, g])
    rows, error = reliability(unit_correct, unit_share)
    return dict(
        auroc_words=auroc(correct, word_share),
        auroc_groups=auroc(correct, group_share),
        calibration_error=error,
        auroc_groups_once=auroc(unit_correct, unit_share),
        auroc_frequency=auroc(unit_correct, unit_key),
        reliability=rows,
    )


def pairs(prediction, A, L):
    """Pairs of groups predicted on the same wheel (Table 21)."""
    count = np.zeros((2, 3))
    for i, m in enumerate(prediction):
        for w in range(N_WHEELS):
            if L[i, w]:
                for a, b in combinations([g for g in range(BITS) if (int(m[w]) >> g) & 1], 2):
                    together = (((A[i, :, w] >> a) & 1) & ((A[i, :, w] >> b) & 1)).sum() >= 2
                    count[int(together), ((int(L[i, w]) >> a) & 1) + ((int(L[i, w]) >> b) & 1)] += 1
    total = count.sum()
    return dict(
        per_clip_and_wheel=total / len(prediction) / N_WHEELS,
        together=100 * count[1].sum() / total,
        both=100 * count[:, 2].sum() / total,
        both_if_together=100 * count[1, 2] / max(count[1].sum(), 1),
        both_otherwise=100 * count[0, 2] / max(count[0].sum(), 1),
        one=100 * count[:, 1].sum() / total,
    )


def job(task):
    data, model, benchmark = task
    W = wheel()
    ids, references, runs = load_cell(data, model, benchmark, first_run_only=True)
    records, n = runs[0], len(ids)
    S = [r["samples"] for r in records]
    scorer = Scorer(references, W)
    L = scorer.ref
    A = np.array([[W.masks(a) for a in s] for s in S])
    balance = [D.balance(s, W) for s in S]
    mbr = [D.mbr(r["samples"], W, r["greedy"]) for r in records]
    per_clip_objective = [D.clip_f(s, W) for s in S]
    B, M = (np.array([W.masks(y) for y in v]) for v in (balance, mbr))
    f_b, f_m = (np.array([clip_f(m[None], y)[0] for m, y in zip(v, L)]) for v in (B, M))

    # hindsight: the best single answer, and the best combination of words from all answers
    pool = [[a for a in r["samples"] if a] + ([r["greedy"]] if r["greedy"] else []) for r in records]
    single = [
        max(p, key=lambda a, y=y: float(clip_f(W.masks(a)[None], y)[0])) if p else [] for p, y in zip(pool, L)
    ]
    combined = [best_combination(p, y, W) for p, y in zip(pool, references)]

    # disagreement (entropy of the group votes) and diversity (mean distance between answers)
    H = np.array([entropy(a) for a in A])
    full = [[j for j, a in enumerate(s) if a] for s in S]
    diversity = np.array(
        [
            (
                np.mean(
                    [
                        1 - (mask_jaccard(A[i, a], A[i, b]) or 0) if popcount(A[i, a] | A[i, b]).sum() else 0
                        for a, b in combinations(j, 2)
                    ]
                )
                if len(j) > 1
                else 0
            )
            for i, j in enumerate(full)
        ]
    )
    new = np.array([all((B[i] != A[i, j]).any() for j in full[i]) for i in range(n)])
    qh, qd = quintile(H), quintile(diversity)

    def by(v, q):
        return [float(np.asarray(v, float)[q == k].mean()) for k in range(5)]

    order = np.argsort(np.where([bool(j) for j in full], H, np.inf), kind="stable")
    precision = []
    for part in np.array_split(order, 5):
        weight = np.zeros(n)
        weight[part] = 1
        precision.append(100 * float(scorer.averages(scorer.per_clip(balance), weight)[0].mean()))

    def size(v):
        return float(np.mean([len(x) for x in v]))

    answers = [a for s in S for a in s if a]
    return dict(
        clips=n,
        overlap=overlap(S, A),
        coverage=coverage(S, A, references, L),
        support=support(S, A, L, W),
        pairs=pairs(B, A, L),
        statistics=dict(
            words_per_answer=size(answers),
            groups_per_answer=float(np.mean([popcount(W.masks(a)).mean() for a in answers])),
            words_per_reference=size(references),
            groups_per_reference=float(popcount(L).mean()),
            reference_words=len({x.lower().strip() for y in references for x in y}),
            reference_words_mapped=100 * float(np.mean([W.known(x) for y in references for x in y])),
        ),
        hindsight=dict(
            one_answer=scorer.score(single),
            combination=scorer.score(combined),
            balance=scorer.score(balance),
            mbr=scorer.score(mbr),
        ),
        new_sets=dict(
            share=float(new.mean()), by_diversity=by(new, qd), gain_over_mbr_by_diversity=by(f_b - f_m, qd)
        ),
        by_disagreement=dict(
            words_balance=by([len(y) for y in balance], qh),
            words_clip_f=by([len(y) for y in per_clip_objective], qh),
            precision_balance=precision,
        ),
        identical=float(
            np.mean([len(j) == len(s) and len({tuple(a[k]) for k in j}) == 1 for j, s, a in zip(full, S, A)])
        ),
    )


def main():
    args = arguments(__doc__)
    tasks = [(args.data, m, b) for m, b in cells(args)]
    result = {}
    for (_, model, benchmark), r in zip(tasks, parallel(job, tasks, args.workers, chunk=1)):
        result.setdefault(model, {})[benchmark] = r
        o, c, s, h = r["overlap"], r["coverage"], r["support"], r["hindsight"]
        print(f"\n{MODEL_NAMES[model]}, {benchmark}")
        print(f"  two answers share {o['words_same']:.1f}% of words and {o['groups_same']:.1f}% of groups")
        print(f"  different clips   {o['words_different']:.1f}% and {o['groups_different']:.1f}%")
        print(f"  reference covered {c['words_same']:.1f}% of words and {c['groups_same']:.1f}% of groups")
        print(f"  AUROC             {s['auroc_words']:.3f} (words), {s['auroc_groups']:.3f} (groups)")
        print(f"  hindsight EW-F    {h['one_answer']:.1f} (one answer), {h['combination']:.1f} (combination)")
    save(result, args)


if __name__ == "__main__":
    main()
