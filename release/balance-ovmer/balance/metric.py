"""EW-F (Section 3.1) and the paired bootstrap."""

import numpy as np

from .wheel import popcount


def f_score(p, r, beta=1.0):
    b2 = beta * beta
    return np.where(p + r > 0, (1 + b2) * p * r / np.maximum(b2 * p + r, 1e-12), 0.0)


class Scorer:
    """Scores predicted word sets against the references of a fixed list of clips."""

    def __init__(self, references, wheel):
        self.wheel = wheel
        self.ref = np.array([wheel.masks(y) for y in references], dtype=np.int64)
        self.valid = self.ref != 0  # a clip counts on a wheel only if its reference has a group there
        self.n = len(references)

    def per_clip(self, predictions):
        """Precision, recall and number of predicted groups per clip and wheel."""
        pred = np.array([self.wheel.masks(y or []) for y in predictions], dtype=np.int64)
        inter, size = popcount(pred & self.ref), popcount(pred)
        return (
            inter / np.maximum(size, 1) * self.valid,
            inter / np.maximum(popcount(self.ref), 1) * self.valid,
            size,
        )

    def averages(self, pr, weights=None):
        """Mean precision and recall on every wheel. `weights`: one row of clip weights per resample."""
        w = np.ones((1, self.n)) if weights is None else np.atleast_2d(weights).astype(float)
        d = np.maximum(w @ self.valid, 1e-12)
        return w @ pr[0] / d, w @ pr[1] / d

    def ew_f(self, pr, weights=None):
        """EW-F in percent, or one value per row of `weights`."""
        v = 100 * f_score(*self.averages(pr, weights)).mean(1)
        return float(v[0]) if weights is None else v

    def score(self, predictions, weights=None):
        return self.ew_f(self.per_clip(predictions), weights)

    def clip_f(self, pr):
        """F-score of every clip, averaged over the wheels on which its reference has a group."""
        k = self.valid.sum(1)
        return np.where(k > 0, 100 * f_score(pr[0], pr[1]).sum(1) / np.maximum(k, 1), np.nan)


def bootstrap_weights(n, draws=2000, seed=7, separate=False):
    """Clip counts of `draws` resamples; `separate` seeds every resample on its own."""
    rng = np.random.default_rng(seed)
    return np.array(
        [
            np.bincount((np.random.default_rng(seed + i) if separate else rng).integers(0, n, n), minlength=n)
            for i in range(draws)
        ],
        dtype=float,
    )


def interval(values, level=95):
    a = (100 - level) / 2
    return [float(x) for x in np.percentile(values, [a, 100 - a])]
