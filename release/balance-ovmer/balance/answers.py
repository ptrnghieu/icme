"""Parsing of sampled answers, and expected precision and recall of candidate sets (Section 3.2)."""

import itertools
import json
import re
from collections import Counter
from functools import lru_cache

import numpy as np

from .wheel import N_WHEELS, popcount

N_SAMPLES = 16  # sampled answers per clip
MAX_WORDS = 6  # largest predicted set
N_CANDIDATES = 12  # candidate words: the most frequent ones that are on the wheels
TIE = 1e-9  # values closer than this are ties; the first (smallest) set wins


def parse_answer(text, max_words=8):
    """'1. Happy, excited' -> ['happy', 'excited'] (first line only)."""
    words = []
    for x in re.split(r"[,;\n、，]+", (text or "").strip().split("\n")[0]):
        x = re.sub(r"^[\s\-\*\d\.\)\[\]'\"]+", "", x).strip().strip(".[]'\"").strip().lower()
        if x and len(x) < 40 and x not in words:
            words.append(x)
    return words[:max_words]


def word_counts(answers):
    return Counter(x for a in answers for x in set(a))


def ranked_words(answers):
    """Words by frequency over the answers, ties alphabetically."""
    return [x for x, _ in sorted(word_counts(answers).items(), key=lambda z: (-z[1], z[0]))]


@lru_cache(None)
def subsets(m, size):
    """Index rows of the non-empty subsets of range(m) with at most `size` elements, smallest first, padded with m."""
    return np.array(
        [
            c + (m,) * (size - len(c))
            for r in range(1, min(size, m) + 1)
            for c in itertools.combinations(range(m), r)
        ],
        dtype=np.int64,
    )


def expected_pr(masks, answers, wheel):
    """Expected precision and recall of each row of `masks` on every wheel, averaged over the answers."""
    n = popcount(masks)
    p, r = np.zeros(masks.shape), np.zeros(masks.shape)
    for a in answers:
        m = wheel.masks(a)
        size, inter = popcount(m), popcount(masks & m)
        p += np.where(n > 0, inter / np.maximum(n, 1), 0) * (size > 0)
        r += inter / np.maximum(size, 1) * (size > 0)
    return p / len(answers), r / len(answers)


class CandidateSets:
    """All sets of at most `max_words` candidate words of one clip.

    Words with the same groups on all five wheels count as one candidate, named by the most frequent of them.
    """

    def __init__(self, answers, wheel, n_candidates=N_CANDIDATES, max_words=MAX_WORDS):
        representative = {}
        for x in [x for x in ranked_words(answers) if wheel.known(x)][:n_candidates]:
            representative.setdefault(wheel.word_mask(x), x)
        self.words = list(representative.values())
        if self.words:
            self.rows = subsets(len(self.words), max_words)
            unit = np.array([wheel.masks([x]) for x in self.words] + [[0] * N_WHEELS], dtype=np.int64)
            self.masks = np.bitwise_or.reduce(unit[self.rows], axis=1)
            self.p, self.r = expected_pr(self.masks, answers, wheel)

    def __bool__(self):
        return bool(self.words)

    def argmax(self, value):
        return int(np.flatnonzero(value >= value.max() - TIE)[0])

    def set_at(self, i):
        return [self.words[j] for j in self.rows[i] if j < len(self.words)]

    def best(self, value):
        return self.set_at(self.argmax(value)) if self.words else []


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_references(path):
    """{clip id: [emotion words]}"""
    return {r["id"]: r["emotions"] for r in read_jsonl(path) if r["emotions"]}


def load_run(path, references=None, n_samples=N_SAMPLES):
    """{clip id: record} of one sampling run, with the answers parsed into word lists."""
    run = {}
    for r in read_jsonl(path):
        if len(r["samples"]) < n_samples or (references is not None and r["id"] not in references):
            continue
        r["samples"] = [parse_answer(x) for x in r["samples"][:n_samples]]
        r["greedy"] = parse_answer(r.get("greedy"))
        if r.get("fusion") is not None:
            r["fusion"] = parse_answer(r["fusion"])
        run[r["id"]] = r
    return dict(sorted(run.items()))
