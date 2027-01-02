"""Official emotion wheels: free-form emotion words -> groups on five wheels (Section 3.1, Figure 6).

A set of words is stored as one bitmask per wheel, one bit per group.
"""

import numpy as np

N_WHEELS = 5


class EmotionWheel:
    def __init__(self, mapping_file, level=1):
        d = np.load(mapping_file, allow_pickle=True)
        self._spelling = d["format_mapping"].tolist()  # written form -> base forms
        self._synonyms = d["raw_mapping"].tolist()  # base form -> words on the wheels
        wheels = d["wheel_map_whole"].tolist()
        self._group = [wheels[f"wheel{w + 1}"][f"level{level}"] for w in range(N_WHEELS)]
        self.n_groups = [len(set(g.values())) for g in self._group]
        self._bit = [{} for _ in range(N_WHEELS)]
        self._cache = {}

    def groups(self, word):
        """Group of a word on every wheel, None where it has none."""
        word = str(word).lower().strip()
        names = sorted(x for form in self._spelling.get(word, ()) for x in self._synonyms[form])
        return [next((g[x] for x in names if x in g), None) for g in self._group]

    def word_mask(self, word):
        if word not in self._cache:
            self._cache[word] = tuple(
                0 if g is None else 1 << self._bit[w].setdefault(g, len(self._bit[w]))
                for w, g in enumerate(self.groups(word))
            )
        return self._cache[word]

    def masks(self, words):
        """Groups covered by a set of words, as one bitmask per wheel."""
        m = [0] * N_WHEELS
        for x in words:
            for w, b in enumerate(self.word_mask(x)):
                m[w] |= b
        return np.array(m, dtype=np.int64)

    def known(self, word):
        return any(self.word_mask(word))

    def all_groups(self, w):
        return sorted(set(self._group[w].values()))


def popcount(x):
    return np.bitwise_count(np.asarray(x, dtype=np.int64)).astype(float)
