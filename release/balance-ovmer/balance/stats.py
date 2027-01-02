"""Rank statistics, calibration and curve helpers."""

import numpy as np


def ranks(x):
    """Ranks from 1, ties averaged."""
    _, inverse, count = np.unique(np.asarray(x, float), return_inverse=True, return_counts=True)
    return (np.cumsum(count) - (count - 1) / 2)[inverse]


def auroc(positive, score):
    """Area under the ROC curve; ties count one half."""
    y = np.asarray(positive, bool)
    n1, n0 = y.sum(), (~y).sum()
    return float((ranks(score)[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def reliability(positive, score, bins=10):
    """[count, mean score, share of positives] per bin, and the expected calibration error."""
    y, s = np.asarray(positive, float), np.asarray(score, float)
    b = np.minimum((s * bins).astype(int), bins - 1)
    rows = [
        [int((b == k).sum()), float(s[b == k].mean()), float(y[b == k].mean())]
        for k in range(bins)
        if (b == k).any()
    ]
    return rows, float(sum(c * abs(m - o) for c, m, o in rows) / len(y))


def quintile(x):
    """Quintile (0-4) of every value."""
    x = np.asarray(x, float)
    return np.digitize(x, np.quantile(x, [0.2, 0.4, 0.6, 0.8]))


def best_rate(grid, value):
    """Maximizer of a curve over rates, refined by a parabola in log-rate around the best grid point."""
    i, x = int(np.argmax(value)), np.log(grid)
    if 0 < i < len(grid) - 1:
        a, b, _ = np.polyfit(x[i - 1 : i + 2], np.asarray(value)[i - 1 : i + 2], 2)
        return float(np.exp(-b / (2 * a)))
    return float(grid[i])


def isotonic(x, y, weight=None):
    """Isotonic regression (pool adjacent violators): distinct x and fitted values, clipped to (0, 1)."""
    weight = np.ones(len(x)) if weight is None else np.asarray(weight, float)
    u, inverse = np.unique(x, return_inverse=True)
    w = np.bincount(inverse, weight).astype(float)
    v = np.bincount(inverse, np.asarray(y, float) * weight) / w
    blocks = []
    for value, mass in zip(v, w):
        blocks.append([value, mass, 1])
        while len(blocks) > 1 and blocks[-2][0] >= blocks[-1][0]:
            v2, m2, k2 = blocks.pop()
            v1, m1, k1 = blocks.pop()
            blocks.append([(v1 * m1 + v2 * m2) / (m1 + m2), m1 + m2, k1 + k2])
    return u, np.clip(np.concatenate([[value] * k for value, _, k in blocks]), 1e-4, 1 - 1e-4)
