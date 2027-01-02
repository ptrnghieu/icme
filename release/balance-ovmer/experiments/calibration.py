"""Table 5a, Figures 9 and 10a: BALANCE with calibrated group support (Appendix A.4.5).

The support of a group is the share of the answers covering a wheel that name it. Groups are treated as independent.
    sampled      BALANCE as in the paper
    independent  support as sampled
    calibrated   isotonic regression on the references of the other four folds
    density      support rescaled per wheel to the mean reference size
    relative     calibrated support rescaled per wheel to the sampled size
"""

import numpy as np

from common import (
    arguments,
    average,
    cells,
    load_cell,
    MODEL_NAMES,
    OPEN_VOCABULARY,
    paired,
    parallel,
    run_files,
    save,
    wheel,
    with_full_set,
)
from balance import bootstrap_weights, Scorer

from balance import decoders as D
from balance.answers import CandidateSets
from balance.stats import best_rate, isotonic
from balance.wheel import N_WHEELS, popcount

RATES = (0.25, 0.35, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0)
ONE = RATES.index(1.0)
MAIN = ("independent", "density", "relative", "calibrated")
EPS = 1e-4


def bits(masks, n_groups):
    return (masks[..., None] >> np.arange(n_groups)) & 1


class Beliefs:
    """Support `q` of every group and whether it is in the reference, `y`, per wheel and clip."""

    def __init__(self, S, references, W):
        A = np.array([[W.masks(a) for a in s] for s in S])
        L = np.array([W.masks(y) for y in references])
        self.covered = A > 0  # clip x answer x wheel
        self.q = [
            bits(A[:, :, w], k).sum(1) / np.maximum(self.covered[:, :, w].sum(1), 1)[:, None]
            for w, k in enumerate(W.n_groups)
        ]
        self.y = [bits(L[:, w], k) for w, k in enumerate(W.n_groups)]
        self.usable = [(L[:, w] > 0) & self.covered[:, :, w].any(1) for w in range(N_WHEELS)]
        self.n = len(S)

    def cross_fitted(self, fit, seed=3):
        """Apply `fit(q, y)` from four folds of clips to the fifth."""
        fold = np.random.default_rng(seed).permutation(self.n) % 5
        out = []
        for q, y, ok in zip(self.q, self.y, self.usable):
            z = np.zeros_like(q)
            for f in range(5):
                train = ok & (fold != f)
                z[fold == f] = fit(q[train], y[train])(q[fold == f])
            out.append(z)
        return out


def isotonic_fit(q, y):
    u, v = isotonic(q.ravel(), y.ravel())
    return lambda t: np.interp(t, u, v)


def logistic_fit(q, y):
    def features(t):
        s = (np.ravel(t) * 16 + 0.5) / 17
        return np.stack([np.ones(s.size), np.log(s / (1 - s))], 1)

    X, b = features(q), np.zeros(2)
    for _ in range(30):
        p = 1 / (1 + np.exp(-X @ b))
        b += np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X + 1e-9 * np.eye(2), X.T @ (y.ravel() - p))
    return lambda t: np.clip(1 / (1 + np.exp(-features(t) @ b)), EPS, 1 - EPS).reshape(np.shape(t))


def scale_to(b, target):
    """Factor c for which the rows of min(c b, 1) sum to `target` on average."""
    low, high = 0.0, 50.0
    for _ in range(60):
        c = (low + high) / 2
        low, high = (c, high) if np.minimum(b * c, 1 - EPS).sum(1).mean() < target else (low, c)
    return (low + high) / 2


def density_fit(q, y):
    c = scale_to(q, y.sum(1).mean())
    return lambda t: np.minimum(t * c, 1 - EPS)


def relative_only(beliefs, calibrated):
    out = []
    for w, c in enumerate(calibrated):
        ok = beliefs.covered[:, :, w].any(1)
        out.append(np.minimum(c * scale_to(c[ok], beliefs.q[w][ok].sum(1).mean()), 1 - EPS))
    return out


def unconditional(b):
    """Undo the conditioning on a non-empty reference; also returns P(reference non-empty)."""
    z = np.ones(len(b))
    for _ in range(60):
        z = 1 - np.prod(1 - np.minimum(b * z[:, None], 1 - 1e-9), 1)
    return np.minimum(b * z[:, None], 1 - 1e-9), np.maximum(z, 1e-12)


def other_groups(p, g):
    """Distribution of the number of other groups in the reference."""
    d = np.zeros(p.shape)
    d[:, 0] = 1
    for h in range(p.shape[1]):
        if h != g:
            d[:, 1:] = d[:, 1:] * (1 - p[:, [h]]) + d[:, :-1] * p[:, [h]]
            d[:, 0] *= 1 - p[:, h]
    return d


def sum_over_masks(v):
    a = np.zeros(1)
    for x in v:
        a = np.concatenate([a, a + x])
    return a


def expected(belief, sets, share, n_groups):
    """Expected precision, recall and F-score of every candidate set, one column per wheel."""
    recall, f_score = [], []
    for b in belief:
        p, z = unconditional(b)
        k = b.shape[1]
        r, f = np.zeros((len(b), k)), np.zeros((len(b), k + 1, k))
        for g in range(k):
            d = other_groups(p, g)
            r[:, g] = p[:, g] * (d / (1 + np.arange(k))).sum(1) / z
            for size in range(1, k + 1):
                f[:, size, g] = 2 * p[:, g] * (d / (size + 1 + np.arange(k))).sum(1) / z
        recall.append(r)
        f_score.append(f)
    out = []
    for i, t in enumerate(sets):
        if not t:
            out.append(None)
            continue
        n = popcount(t.masks).astype(int)
        P = np.stack(
            [sum_over_masks(belief[w][i])[t.masks[:, w]] / np.maximum(n[:, w], 1) for w in range(N_WHEELS)], 1
        )
        R = np.stack([sum_over_masks(recall[w][i])[t.masks[:, w]] for w in range(N_WHEELS)], 1)
        F = np.stack(
            [
                np.stack([sum_over_masks(f_score[w][i][s]) for s in range(n_groups[w] + 1)])[
                    n[:, w], t.masks[:, w]
                ]
                for w in range(N_WHEELS)
            ],
            1,
        )
        out.append(tuple((x * share[i]).sum(1) for x in (P, R, F)))
    return out


def job(task):
    data, model, benchmark, run = task
    W = wheel()
    ids, references, runs = load_cell(data, model, benchmark)
    S = [r["samples"] for r in runs[run]]
    sets = [CandidateSets(s, W) for s in S]
    scorer, weights = Scorer(references, W), with_full_set(
        bootstrap_weights(len(ids), draws=1000, seed=100, separate=True)
    )
    beliefs = Beliefs(S, references, W)
    share = beliefs.covered.mean(1)
    calibrated = beliefs.cross_fitted(isotonic_fit)
    support = dict(
        independent=beliefs.q,
        density=beliefs.cross_fitted(density_fit),
        relative=relative_only(beliefs, calibrated),
        calibrated=calibrated,
        other_folds=beliefs.cross_fitted(isotonic_fit, seed=11),
        logistic=beliefs.cross_fitted(logistic_fit),
    )
    elsewhere = [b for b in OPEN_VOCABULARY if b != benchmark and run_files(data, model, b)]
    if benchmark in OPEN_VOCABULARY and len(elsewhere) == 2:
        fitted = []
        for b in elsewhere:
            _, y, r = load_cell(data, model, b, first_run_only=True)
            fitted.append(Beliefs([x["samples"] for x in r[0]], y, W))
        support["other_benchmarks"] = [
            isotonic_fit(
                np.concatenate([b.q[w][b.usable[w]].ravel() for b in fitted]),
                np.concatenate([b.y[w][b.usable[w]].ravel() for b in fitted]),
            )(beliefs.q[w])
            for w in range(N_WHEELS)
        ]
    out = dict(
        sampled=dict(
            curve=[scorer.score([D.balance(s, W, lam, t) for s, t in zip(S, sets)]) for lam in RATES]
        )
    )
    for name, b in support.items():
        E = expected(b, sets, share, W.n_groups)
        by_rate = [[t.best(e[0] + lam * e[1]) if t else [] for t, e in zip(sets, E)] for lam in RATES]
        out[name] = dict(
            curve=[scorer.score(y) for y in by_rate],
            balance=scorer.score(by_rate[ONE], weights),
            clip_f=scorer.score([t.best(e[2]) if t else [] for t, e in zip(sets, E)], weights),
        )
    rare = [(q[ok] > 0) & (q[ok] <= 1 / 8 + 1e-9) for q, ok in zip(beliefs.q, beliefs.usable)]

    def rare_mean(v):
        return float(np.concatenate([x[ok][k] for x, ok, k in zip(v, beliefs.usable, rare)]).mean())

    out["rare_groups"] = dict(support=rare_mean(beliefs.q), in_reference=rare_mean(beliefs.y))
    return out


def main():
    args = arguments(__doc__)
    tasks = [(args.data, m, b, i) for m, b in cells(args) for i in range(len(run_files(args.data, m, b)))]
    done = dict(zip([t[1:] for t in tasks], parallel(job, tasks, args.workers, chunk=1)))
    result, gaps = dict(rates=RATES), {}
    for model, benchmark in cells(args):
        runs = [done[k] for k in done if k[:2] == (model, benchmark)]
        out = {}
        for name in runs[0]:
            if name == "rare_groups":
                out[name] = runs[0][name]
                continue
            curve = np.mean([r[name]["curve"] for r in runs], axis=0)
            out[name] = dict(ew_f=curve.tolist(), best_rate=best_rate(RATES, curve))
            if name != "sampled":
                v = {m: np.mean([r[name][m] for r in runs], axis=0) for m in ("balance", "clip_f")}
                base = {m: np.mean([r["independent"][m] for r in runs], axis=0) for m in v}
                out[name].update(
                    balance_minus_clip_f=paired(v["balance"], v["clip_f"]),
                    gain_of_balance=paired(v["balance"], base["balance"]),
                    gain_of_clip_f=paired(v["clip_f"], base["clip_f"]),
                )
                gaps.setdefault((model, name), {})[benchmark] = v["balance"] - v["clip_f"]
        result.setdefault(model, {})[benchmark] = out
        print(
            f"{MODEL_NAMES[model]}, {benchmark}: best rate "
            + ", ".join(f"{k} {v['best_rate']:.2f}" for k, v in out.items() if "best_rate" in v),
            flush=True,
        )
    for (model, name), d in gaps.items():
        if all(b in d for b in OPEN_VOCABULARY):
            result[model].setdefault("average", {})[name] = average([d[b] for b in OPEN_VOCABULARY])
            if name in MAIN:
                print(
                    f"{MODEL_NAMES[model]}, BALANCE minus Clip-F, support {name}:",
                    [round(x, 2) for x in result[model]["average"][name]],
                )
    save(result, args)


if __name__ == "__main__":
    main()
