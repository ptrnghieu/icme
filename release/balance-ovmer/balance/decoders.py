"""Decoders: from the sampled answers of a clip (a list of word lists) to one set of emotion words."""

import ast
import re
from collections import defaultdict

import numpy as np

from .answers import CandidateSets, MAX_WORDS, N_CANDIDATES, TIE, expected_pr, ranked_words, word_counts
from .answers import subsets
from .wheel import N_WHEELS, popcount


def balance(answers, wheel, lam=1.0, sets=None):
    """The candidate set that maximizes expected precision + lam * expected recall, summed over the wheels."""
    sets = CandidateSets(answers, wheel) if sets is None else sets
    return sets.best(sets.p.sum(1) + lam * sets.r.sum(1)) if sets else []


def shared_rate_optimum(all_answers, wheel, iterations=40, all_sets=None):
    """J*: predictions that maximize J, the EW-F of the sampled answers themselves (Proposition 1).

    Alternates between the averages P, R and the sets that maximize a p + b r, where b / a = (P / R)^2. Each step also gives an
    upper bound on J (Appendix A.1.4). Returns the predictions, J, the smallest bound and the rate on every wheel.
    """
    T = [CandidateSets(a, wheel) for a in all_answers] if all_sets is None else all_sets
    share = sum(np.array([wheel.masks(x) != 0 for x in a]).mean(0) for a, t in zip(all_answers, T) if t)
    # start from the predictions of BALANCE
    choice = [t.argmax(t.p.sum(1) + t.r.sum(1)) if t else None for t in T]
    best, bound = (-1.0, None, None), np.inf
    for _ in range(iterations):
        P = sum(t.p[i] for t, i in zip(T, choice) if t) / share
        R = sum(t.r[i] for t, i in zip(T, choice) if t) / share
        J = float((2 * P * R / (P + R)).mean())
        if J > best[0]:
            best = (J, choice, (P / R) ** 2)
        if bound - best[0] < 1e-7:
            break
        a, b = 2 * R**2 / (P + R) ** 2 / share, 2 * P**2 / (P + R) ** 2 / share
        value = [t.p @ a + t.r @ b if t else None for t in T]
        choice = [t.argmax(v) if t else None for t, v in zip(T, value)]
        bound = min(bound, sum(v.max() for v in value if v is not None) / N_WHEELS)
    return [t.set_at(i) if t else [] for t, i in zip(T, best[1])], 100 * best[0], 100 * bound, best[2]


def label_free_objective(predictions, all_answers, wheel):
    """J of a list of predictions, in percent."""
    P, R, share = np.zeros(N_WHEELS), np.zeros(N_WHEELS), np.zeros(N_WHEELS)
    for y, a in zip(predictions, all_answers):
        p, r = expected_pr(wheel.masks(y or [])[None], a, wheel)
        P, R, share = P + p[0], R + r[0], share + np.array([wheel.masks(x) != 0 for x in a]).mean(0)
    P, R = P / share, R / share
    return 100 * float((2 * P * R / np.maximum(P + R, 1e-12)).mean())


def _mean_f(masks, refs, beta=1.0):
    """Per-clip F-score of each row of `masks`, averaged over the reference answers."""
    b2 = beta * beta
    size = popcount(masks)
    f = np.zeros((len(masks), len(refs)))
    for j, m in enumerate(refs):
        n = popcount(m)
        ok = n > 0
        if ok.any():
            v = (1 + b2) * popcount(masks & m) / np.maximum(b2 * n + size, 1e-12)
            f[:, j] = v[:, ok].sum(1) / ok.sum()
    return f.mean(1)


def mbr(answers, wheel, greedy=()):
    """The sampled or greedy answer with the highest mean F-score against the sampled answers."""
    pool = list(answers) + [list(greedy)]
    u = _mean_f(np.array([wheel.masks(a) for a in pool]), [wheel.masks(a) for a in answers])
    return pool[int(np.argmax([v if a else -1.0 for v, a in zip(u, pool)]))]


def clip_f(answers, wheel, beta=1.0):
    """Greedy search for the set with the highest mean per-clip F-score against the sampled answers."""
    words = [x for x in ranked_words(answers) if wheel.known(x)][:N_CANDIDATES]
    refs = [wheel.masks(a) for a in answers if a]
    chosen, covered, best = [], np.zeros(N_WHEELS, dtype=np.int64), -1.0
    unit = np.array([wheel.masks([x]) for x in words])
    while len(chosen) < MAX_WORDS:
        left = [i for i, x in enumerate(words) if x not in chosen]
        if not left:
            break
        u = _mean_f(covered | unit[left], refs, beta)
        k = int(np.argmax(u))
        if u[k] <= best:
            break
        best, covered = u[k], covered | unit[left[k]]
        chosen.append(words[left[k]])
    return chosen


def clip_f_exhaustive(answers, wheel, sets=None, sum_wheels=False):
    """Clip-F over all candidate sets; `sum_wheels` sums over the wheels of an answer, as BALANCE does, instead of averaging."""
    sets = CandidateSets(answers, wheel) if sets is None else sets
    if not sets:
        return []
    size, value = popcount(sets.masks), np.zeros(len(sets.masks))
    for a in answers:
        m = wheel.masks(a)
        n = popcount(m)
        if n.any():
            f = (2 * popcount(sets.masks & m) / np.maximum(size + n, 1)).sum(1)
            value += f if sum_wheels else f / (n > 0).sum()
    return sets.best(value)


def top_k(answers):
    """The k most frequent words, with k the median answer length."""
    k = int(round(np.median([len(a) for a in answers if a]))) if any(answers) else 1
    return ranked_words(answers)[:k]


def majority(answers, max_words=MAX_WORDS):
    """Words in at least half of the answers, or the most frequent word."""
    n, c = ranked_words(answers), word_counts(answers)
    return [x for x in n if c[x] >= len(answers) / 2][:max_words] or n[:1]


def k_of_n(answers, k):
    """Agent-MER (Lai et al., 2025): words in at least k answers, or the most frequent word."""
    n, c = ranked_words(answers), word_counts(answers)
    return [x for x in n if c[x] >= k] or n[:1]


def weighted_threshold(answers, tau, normalize=None, low=3, high=6):
    """MultiMER (Bao et al., 2026): rank-weighted votes above tau times the best score, between 3 and 6 words."""
    score = defaultdict(float)
    for a in answers:
        a = [y for y in map(normalize, a) if y] if normalize else a
        for rank, x in enumerate(a[:8]):
            score[x] += 1.0 / (0.5 * rank + 1)
    order = sorted(score.items(), key=lambda z: (-z[1], z[0]))
    keep = []
    for x, v in order:
        if len(keep) >= low and (v < tau * order[0][1] or len(keep) >= high):
            break
        keep.append(x)
    return keep


def load_multimer_normalizer(source_file):
    """Word normalization of MultiMER, parsed from its script without running it."""
    with open(source_file, encoding="utf-8") as f:
        table = next(
            ast.literal_eval(n.value)
            for n in ast.parse(f.read()).body
            if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "NORM_MAP"
        )

    def normalize(word):
        word = word.strip().lower()
        if " " in word:
            return None
        if word in table:
            return table[word]
        c = re.sub(r"[^a-z_-]", "", word)
        for v in (c, c.replace("-", "_"), c.replace("-", "")) if c else ():
            if v in table:
                return table[v]
        c = c.replace("-", "_")
        return c if 2 <= len(c) <= 20 else None

    return normalize


def group_vote(answers, wheel, mode):
    """Group Top-k ("topk") and Group majority ("majority"): votes per emotion group instead of per word.

    Words with the same groups on all wheels form one emotion. Its support is averaged over the wheels it is on.
    """
    answers = [a for a in answers if a]
    if not answers:
        return []
    masks = np.array([wheel.masks(a) for a in answers])
    count = word_counts(answers)
    emotion = {}
    for x in ranked_words(answers):
        if wheel.known(x):
            emotion.setdefault(wheel.word_mask(x), x)

    def share(x):  # added up answer by answer, which fixes how near-ties are resolved
        v = [
            np.cumsum(((masks[:, w] & b) > 0) / len(answers))[-1]
            for w, b in enumerate(wheel.word_mask(x))
            if b
        ]
        return float(np.mean(v)) if v else 0.0

    support = {x: share(x) for x in emotion.values()}
    order = sorted(emotion.values(), key=lambda x: (-support[x], -count[x], x))
    if mode == "majority":
        return [x for x in order if support[x] >= 0.5] or order[:1]
    k = int(np.median([len({wheel.word_mask(x) for x in a if wheel.known(x)}) or 1 for a in answers]))
    return order[: max(k, 1)]


# Ablations of BALANCE (Section 4.3)


def select_one(answers, wheel, greedy=()):
    """The objective of BALANCE over the sampled and greedy answers only."""
    pool = [[x for x in a if wheel.known(x)] for a in list(answers) + [list(greedy)]]
    p, r = expected_pr(np.array([wheel.masks(a) for a in pool]), answers, wheel)
    return pool[int(np.argmax([v if a else -1.0 for v, a in zip((p + r).sum(1), pool)]))]


def greedy_search(answers, wheel):
    """The objective of BALANCE, adding one word at a time."""
    sets = CandidateSets(answers, wheel)
    chosen, best = [], -1.0
    while sets and len(chosen) < MAX_WORDS:
        left = [x for x in sets.words if x not in chosen]
        if not left:
            break
        p, r = expected_pr(np.array([wheel.masks(chosen + [x]) for x in left]), answers, wheel)
        u = (p + r).sum(1)
        k = int(np.argmax(u))
        if u[k] <= best + TIE:
            break
        best = u[k]
        chosen.append(left[k])
    return chosen


def words_only(answers, wheel):
    """Precision + recall on words instead of groups."""
    words = [x for x in ranked_words(answers) if wheel.known(x)][:N_CANDIDATES]
    if not words:
        return []
    rows = subsets(len(words), MAX_WORDS)
    refs = [r for r in ({x for x in a if wheel.known(x)} for a in answers) if r]
    has = np.array([[x in r for r in refs] for x in words] + [[False] * len(refs)], float)
    inter = has[rows].sum(1)
    value = (inter / (rows < len(words)).sum(1)[:, None] + inter / np.array([len(r) for r in refs])).mean(1)
    return [words[i] for i in rows[int(np.flatnonzero(value >= value.max() - TIE)[0])] if i < len(words)]


def _count_distribution(shares):
    d = np.zeros(len(shares) + 1)
    d[0] = 1.0
    for q in shares:
        d[1:] = d[1:] * (1 - q) + d[:-1] * q
        d[0] *= 1 - q
    return d


def independent(answers, wheel):
    """Expected recall as if the groups occurred independently."""
    sets = CandidateSets(answers, wheel)
    if not sets:
        return []
    masks = np.array([wheel.masks(a) for a in answers])
    r = np.zeros(len(sets.p))
    for w in range(N_WHEELS):
        share = {
            b: float(((masks[:, w] >> b) & 1).mean()) for b in range(64) if ((masks[:, w] >> b) & 1).any()
        }
        for b, q in share.items():
            others = _count_distribution([v for c, v in share.items() if c != b])
            r += ((sets.masks[:, w] >> b) & 1) * q * float((others / np.arange(1, len(others) + 1)).sum())
    return sets.best(sets.p.sum(1) + r)
