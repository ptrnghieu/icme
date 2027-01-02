"""Tables 20, 22 and 23, Figures 5d, 9 and 10b: the preferred rate under references of different density (first run).

thinned  at most k distinct emotions per reference, chosen at random (20 draws)
votes    EmoS-MELD emotions chosen by at least one, two or three annotators
answers  references drawn from the sampled answers: one emotion, one answer, or the union of two to four answers
"""

from pathlib import Path

import numpy as np

from common import (
    arguments,
    cells,
    load_cell,
    MODEL_NAMES,
    OPEN_VOCABULARY,
    paired,
    parallel,
    save,
    wheel,
    with_full_set,
)
from balance import bootstrap_weights

from balance import decoders as D
from balance.answers import CandidateSets, read_jsonl
from balance.stats import best_rate
from balance.wheel import N_WHEELS, popcount

RATES = (0.25, 0.35, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 5.0)
ONE, DRAWS = RATES.index(1.0), 20
KINDS = ("one emotion", "one answer", "two answers", "three answers", "four answers")


class Predictions:
    """EW-F of fixed predictions (all rates, then the baselines) against any references."""

    def __init__(self, stack, weights=None):
        self.y, self.size = stack, np.maximum(popcount(stack), 1)
        self.weights = np.ones((1, stack.shape[1])) if weights is None else weights

    def ew_f(self, reference):
        valid, inter = reference > 0, popcount(self.y & reference)
        d = np.maximum(self.weights @ valid, 1e-12)
        P, R = (
            np.stack([self.weights @ (x * valid) / d for x in v])
            for v in (inter / self.size, inter / np.maximum(popcount(reference), 1))
        )
        return 100 * np.where(P + R > 0, 2 * P * R / np.maximum(P + R, 1e-12), 0).mean(
            2
        )  # predictions x rows of weights


def distinct_emotions(words, W):
    """Words with the same groups on all wheels count once."""
    found = {}
    for x in words:
        if W.known(x):
            found.setdefault(tuple((g,) if g else () for g in W.groups(x)), W.masks([x]))
    return np.array([found[k] for k in sorted(found)], dtype=np.int64).reshape(-1, N_WHEELS)


def thinned(predictions, references, W):
    emotions, out = [distinct_emotions(y, W) for y in references], {}
    rng, grid = np.random.default_rng(7), [i for i, v in enumerate(RATES) if v <= 4]
    for k in (1, 2, 3, 4, 5, 6, None):
        scores, groups = [], []
        for _ in range(1 if k is None else DRAWS):
            kept = [e if k is None or len(e) <= k else e[rng.permutation(len(e))[:k]] for e in emotions]
            L = np.array(
                [
                    np.bitwise_or.reduce(e, axis=0) if len(e) else np.zeros(N_WHEELS, dtype=np.int64)
                    for e in kept
                ]
            )
            scores.append(predictions.ew_f(L)[:, 0])
            groups.append(popcount(L).mean())
        s = np.array(scores)
        best = [grid[int(v[grid].argmax())] for v in s]
        mean = s.mean(0)
        out["all" if k is None else k] = dict(
            groups=float(np.mean(groups)),
            best_rate=best_rate([RATES[i] for i in grid], mean[grid]),
            mean_best_rate=float(np.mean([RATES[i] for i in best])),
            gain_of_best=float(np.mean([v[i] - v[ONE] for v, i in zip(s, best)])),
            change={str(RATES[i]): float(mean[i] - mean[ONE]) for i in grid},
            balance_minus={
                m: float(mean[ONE] - mean[len(RATES) + j]) for j, m in enumerate(("clip_f", "mbr"))
            },
        )
    return out


def votes(stack, ids, counts, W):
    weights, out = with_full_set(bootstrap_weights(len(ids))), {}
    grid = [i for i, v in enumerate(RATES) if v <= 4 and v != 0.35]
    for need in (1, 2, 3):
        words = [[e for e, c in counts[i].items() if c >= need] for i in ids]
        L = np.array([W.masks(y) for y in words])
        used = [i for i, y in enumerate(words) if y]
        s = Predictions(stack, weights).ew_f(L)
        best = grid[int(s[grid, 0].argmax())]
        out[need] = dict(
            clips=len(used),
            words=float(np.mean([len(words[i]) for i in used])),
            groups=float(popcount(L[used]).mean()),
            best_rate=RATES[best],
            change={
                str(RATES[i]): paired(s[i], s[ONE])
                for i in (RATES.index(0.8), RATES.index(1.25), RATES.index(1.5), RATES.index(2.0))
            },
            balance_minus_clip_f=paired(s[ONE], s[len(RATES)]),
        )
    return out


def from_answers(stack, S, W):
    """EW-F by rate against references drawn from the sampled answers."""
    rng, A = np.random.default_rng(11), np.array([[W.masks(a) for a in s] for s in S])
    hits, count, size = np.zeros((5, len(RATES), 2, N_WHEELS)), np.zeros((5, N_WHEELS)), np.zeros(5)
    for i, s in enumerate(S):
        Y = stack[: len(RATES), i]
        draws = np.array([rng.permutation(16)[:4] for _ in range(DRAWS)])
        for kind in range(5):
            if kind == 0:
                L = np.array(
                    [
                        (
                            W.masks([s[d[0]][rng.integers(len(s[d[0]]))]])
                            if s[d[0]]
                            else np.zeros(N_WHEELS, dtype=np.int64)
                        )
                        for d in draws
                    ]
                )
            else:
                L = np.bitwise_or.reduce(A[i, draws[:, :kind]], axis=1)
            n, inter = popcount(L), popcount(Y[:, None] & L[None])
            hits[kind, :, 0] += (inter / np.maximum(popcount(Y)[:, None], 1) * (n > 0)).sum(1)
            hits[kind, :, 1] += (inter / np.maximum(n, 1)[None] * (n > 0)).sum(1)
            count[kind] += (n > 0).sum(0)
            size[kind] += n.mean()
    P, R = (hits[:, :, j] / count[:, None] for j in (0, 1))
    curve = 100 * (2 * P * R / np.maximum(P + R, 1e-12)).mean(2)
    return dict(
        groups=(size / len(S)).tolist(), ew_f=curve.tolist(), best_rate=[best_rate(RATES, c) for c in curve]
    )


def job(task):
    data, model, benchmark = task
    W = wheel()
    ids, references, runs = load_cell(data, model, benchmark, first_run_only=True)
    S = [r["samples"] for r in runs[0]]
    sets = [CandidateSets(s, W) for s in S]

    def masks(v):
        return np.array([W.masks(y) for y in v], dtype=np.int64)

    stack = np.stack(
        [masks([D.balance(s, W, lam, t) for s, t in zip(S, sets)]) for lam in RATES]
        + [masks([D.clip_f(s, W) for s in S]), masks([D.mbr(r["samples"], W, r["greedy"]) for r in runs[0]])]
    )
    out = dict(from_answers=from_answers(stack, S, W))
    if benchmark in OPEN_VOCABULARY:
        out["thinned"] = thinned(Predictions(stack), references, W)
    count_file = Path(data) / "references" / f"{benchmark}_votes.jsonl"
    if count_file.exists():
        out["votes"] = votes(stack, ids, {r["id"]: r["votes"] for r in read_jsonl(count_file)}, W)
    return out


def unknown_density(curves, sizes):
    """Table 20: the fixed rate with the smallest worst-case loss over a range of densities."""
    out = {}
    for name, kinds in (
        ("one to two answers", (1, 2)),
        ("one emotion to two answers", (0, 1, 2)),
        ("one to three answers", (1, 2, 3)),
        ("one emotion to three answers", (0, 1, 2, 3)),
        ("one emotion to four answers", (0, 1, 2, 3, 4)),
    ):
        C = np.concatenate([np.array(c)[list(kinds)] for c in curves])
        loss, groups = (C.max(1, keepdims=True) - C).max(0), [
            float(np.mean([s[k] for s in sizes])) for k in kinds
        ]
        out[name] = dict(
            groups=[min(groups), max(groups)],
            rate=RATES[int(loss.argmin())],
            retained_by_rate_one=100 * float((C[:, ONE] / C.max(1)).min()),
        )
    return out


def main():
    args = arguments(__doc__)
    tasks = [(args.data, m, b) for m, b in cells(args)]
    result, built = dict(rates=RATES, kinds=KINDS), []
    for (_, model, benchmark), r in zip(tasks, parallel(job, tasks, args.workers, chunk=1)):
        result.setdefault(model, {})[benchmark] = r
        print(f"\n{MODEL_NAMES[model]}, {benchmark}")
        print(
            "  references built from answers: best rate "
            + ", ".join(f"{k} {v:.2f}" for k, v in zip(KINDS, r["from_answers"]["best_rate"]))
        )
        for k, v in r.get("thinned", {}).items():
            gain = v["balance_minus"]
            print(
                f"  at most {k} emotions: {v['groups']:.2f} groups, best rate {v['mean_best_rate']:.2f},",
                f"BALANCE - Clip-F {gain['clip_f']:+.2f}, - MBR {gain['mbr']:+.2f}",
            )
        for k, v in r.get("votes", {}).items():
            print(
                f"  at least {k} annotators: {v['clips']} clips, {v['groups']:.2f} groups, best rate {v['best_rate']}",
                flush=True,
            )
        if benchmark in OPEN_VOCABULARY:
            built.append(r["from_answers"])
    if built:
        result["unknown_density"] = unknown_density([b["ew_f"] for b in built], [b["groups"] for b in built])
        for k, v in result["unknown_density"].items():
            print(f"{k}: rate {v['rate']}, rate 1 retains {v['retained_by_rate_one']:.1f}%")
    save(result, args)


if __name__ == "__main__":
    main()
