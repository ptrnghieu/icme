"""Table 5b, Figures 5c and 10c: EW-F by rate, and parameters tuned on the other benchmarks."""

import numpy as np

from common import (
    arguments,
    average,
    cells,
    load_cell,
    MODEL_NAMES,
    MULTIMER_FILE,
    OPEN_VOCABULARY,
    parallel,
    run_files,
    save,
    wheel,
    with_full_set,
)
from balance import bootstrap_weights, interval, Scorer

from balance import decoders as D
from balance.answers import CandidateSets
from balance.wheel import popcount
from evidence import entropy
from main_table import BETAS, LAMBDAS, TAUS

RATES = (0.25, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0)
ONE = RATES.index(1.0)


def job(task):
    """Precision and recall per clip along lambda, beta and tau for one run."""
    data, model, benchmark, run = task
    W = wheel()
    normalize = D.load_multimer_normalizer(MULTIMER_FILE) if MULTIMER_FILE.exists() else None
    ids, references, runs = load_cell(data, model, benchmark)
    S, scorer = [r["samples"] for r in runs[run]], Scorer(references, W)
    sets = [CandidateSets(s, W) for s in S]
    out = dict(valid=scorer.valid)
    out["lambda"] = [scorer.per_clip([D.balance(s, W, lam, t) for s, t in zip(S, sets)])[:2] for lam in RATES]
    out["beta"] = [scorer.per_clip([D.clip_f(s, W, b) for s in S])[:2] for b in BETAS]
    if normalize:
        out["tau"] = [scorer.per_clip([D.weighted_threshold(s, t, normalize) for s in S])[:2] for t in TAUS]
    if run == 0:
        A = np.array([[W.masks(a) for a in s] for s in S])
        per_answer = [
            np.mean([popcount(a[j]).mean() for j, x in enumerate(s) if x]) if any(s) else 0
            for a, s in zip(A, S)
        ]
        out["features"] = np.stack(
            [
                np.ones(len(S)),
                per_answer,
                popcount(np.bitwise_or.reduce(A, axis=1)).mean(1),
                [entropy(a) for a in A],
            ],
            1,
        )
        out["reference_size"] = popcount(scorer.ref).mean(1)
    return out


def ew_f(pr, valid, weights):
    d = np.maximum(weights @ valid, 1e-12)
    P, R = weights @ pr[0] / d, weights @ pr[1] / d
    return 100 * np.where(P + R > 0, 2 * P * R / np.maximum(P + R, 1e-12), 0).mean(1)


def transfer(E):
    """Gain over rate 1 with the rate chosen on the other benchmarks; E is benchmark x rate."""
    chosen = [int(np.delete(E, i, 0).mean(0).argmax()) for i in range(len(E))]
    return chosen, np.array([E[i, k] - E[i, ONE] for i, k in enumerate(chosen)])


def main():
    args = arguments(__doc__)
    runs_of = {(m, b): len(run_files(args.data, m, b)) for m, b in cells(args)}
    tasks = [(args.data, m, b, i) for (m, b), k in runs_of.items() for i in range(k)]
    done = dict(zip([t[1:] for t in tasks], parallel(job, tasks, args.workers, chunk=1)))
    result = dict(rates=RATES, betas=BETAS, thresholds=TAUS)
    for model in args.models:
        have = [b for b in args.benchmarks if (model, b) in runs_of]
        if not have:
            continue
        out = result.setdefault(model, {})

        def one_row(b):
            return np.ones((1, len(done[model, b, 0]["valid"])))

        def curves(b, name, weights, runs):
            return np.mean(
                [
                    [ew_f(pr, done[model, b, i]["valid"], weights) for pr in done[model, b, i][name]]
                    for i in range(runs)
                ],
                axis=0,
            )

        for b in have:
            first, every = (
                curves(b, "lambda", one_row(b), 1)[:, 0],
                curves(b, "lambda", one_row(b), runs_of[model, b])[:, 0],
            )
            out[b] = dict(
                runs=runs_of[model, b],
                ew_f_first_run=first.tolist(),
                ew_f=every.tolist(),
                best_rate=RATES[int(every.argmax())],
                best_rate_first_run=RATES[int(first.argmax())],
            )
            print(
                f"{MODEL_NAMES[model]}, {b}: best rate {out[b]['best_rate']},",
                f"EW-F {every.max():.2f} ({every[ONE]:.2f} at rate 1)",
            )

        if len(have) == 4:
            # rate from three benchmarks, applied to the fourth
            runs, rng = min(runs_of[model, b] for b in have), np.random.default_rng(5)
            n = [len(done[model, b, 0]["valid"]) for b in have]
            resamples = [[np.bincount(rng.integers(0, k, k), minlength=k) for k in n] for _ in range(1000)]
            E = [
                curves(b, "lambda", np.vstack([np.ones(k), [r[j] for r in resamples]]), runs)
                for j, (b, k) in enumerate(zip(have, n))
            ]
            E = np.array(E)  # benchmark x rate x resample
            chosen, gain = transfer(E[:, :, 0])
            draws = np.array([transfer(E[:, :, i])[1] for i in range(1, E.shape[2])])
            out["transfer"] = dict(
                runs=runs,
                rate={b: RATES[k] for b, k in zip(have, chosen)},
                gain={b: [float(g), *interval(draws[:, j])] for j, (b, g) in enumerate(zip(have, gain))},
                mean_gain=[float(gain.mean()), *interval(draws.mean(1))],
                best_common_rate=RATES[int(E[:, :, 0].mean(0).argmax())],
            )
            for b in have:
                moved = out["transfer"]
                print(
                    f"  {b}: rate {moved['rate'][b]} from the other three, change {moved['gain'][b][0]:+.2f}"
                )
            # rows: benchmark used for tuning, columns: change relative to rate 1 (first run)
            at_one = {b: out[b]["ew_f_first_run"][ONE] for b in have}
            out["matrix"] = {}
            for name, grid in (("lambda", RATES), ("tau", TAUS)):
                if name in done[model, have[0], 0]:
                    C = {b: curves(b, name, one_row(b), 1)[:, 0] for b in have}
                    allowed = [i for i, v in enumerate(grid) if name == "tau" or v in LAMBDAS]
                    pick = {b: allowed[int(C[b][allowed].argmax())] for b in have}
                    out["matrix"][name] = {
                        b: dict(
                            value=grid[pick[b]], change={c: float(C[c][pick[b]] - at_one[c]) for c in have}
                        )
                        for b in have
                    }

        if all(b in have for b in OPEN_VOCABULARY):
            # lambda and beta chosen on the other two open-vocabulary benchmarks, all runs
            W = {
                b: with_full_set(bootstrap_weights(len(done[model, b, 0]["valid"]))) for b in OPEN_VOCABULARY
            }
            C = {
                (b, name): curves(b, name, one_row(b), runs_of[model, b])[:, 0]
                for b in OPEN_VOCABULARY
                for name in ("lambda", "beta")
            }
            d, parameters = [], {}
            for b in OPEN_VOCABULARY:
                rest = [c for c in OPEN_VOCABULARY if c != b]
                i, j = (
                    int(np.mean([C[c, name] for c in rest], axis=0).argmax()) for name in ("lambda", "beta")
                )
                parameters[b] = dict(rate=RATES[i], beta=BETAS[j])
                d.append(
                    np.mean(
                        [
                            ew_f(done[model, b, r]["lambda"][i], done[model, b, r]["valid"], W[b])
                            - ew_f(done[model, b, r]["beta"][j], done[model, b, r]["valid"], W[b])
                            for r in range(runs_of[model, b])
                        ],
                        axis=0,
                    )
                )
            out["tuned_elsewhere"] = dict(
                parameters=parameters,
                balance_minus_clip_f={b: [float(v[0]), *interval(v[1:])] for b, v in zip(OPEN_VOCABULARY, d)},
                average=average(d),
            )
            print(
                "  lambda and beta tuned on the other two open-vocabulary benchmarks, BALANCE minus Clip-F:",
                [round(x, 2) for x in out["tuned_elsewhere"]["average"]],
            )
            # size of a reference predicted from the answers, fitted on the other two benchmarks
            out["reference_size_r2"] = {}
            for b in OPEN_VOCABULARY:
                rest = [done[model, c, 0] for c in OPEN_VOCABULARY if c != b]
                coefficients, *_ = np.linalg.lstsq(
                    np.concatenate([x["features"] for x in rest]),
                    np.concatenate([x["reference_size"] for x in rest]),
                    rcond=None,
                )
                y, p = done[model, b, 0]["reference_size"], done[model, b, 0]["features"] @ coefficients
                out["reference_size_r2"][b] = float(1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum())
            print(
                "  held-out R2 of reference size:",
                {b: round(v, 2) for b, v in out["reference_size_r2"].items()},
                flush=True,
            )
    save(result, args)


if __name__ == "__main__":
    main()
