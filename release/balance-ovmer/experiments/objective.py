"""Tables 2, 3, 6, 12, 16 and 18, Figure 3c: objectives, decision spaces and optimality bounds.

The utility-based decoders use all runs; the ablations of BALANCE and the bounds on J use the first.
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

PAIRS = (("balance", "mbr"), ("balance", "clip_f"), ("shared_rate", "clip_f"), ("balance", "shared_rate"))


def job(task):
    data, model, benchmark, run = task
    W, W2 = wheel(), wheel(level=2)
    ids, references, runs = load_cell(data, model, benchmark)
    records = runs[run]
    S = [r["samples"] for r in records]
    sets = [CandidateSets(a, W) for a in S]
    y = dict(
        mbr=[D.mbr(r["samples"], W, r["greedy"]) for r in records],
        clip_f=[D.clip_f(a, W) for a in S],
        balance=[D.balance(a, W, sets=t) for a, t in zip(S, sets)],
    )
    y["shared_rate"], j_star, bound, rate = D.shared_rate_optimum(S, W, all_sets=sets)
    if run == 0:
        y["one_answer"] = [D.select_one(r["samples"], W, r["greedy"]) for r in records]
        y["words"] = [D.words_only(a, W) for a in S]
        y["independent"] = [D.independent(a, W) for a in S]
        y["greedy_search"] = [D.greedy_search(a, W) for a in S]
        y["clip_f_exhaustive"] = [D.clip_f_exhaustive(a, W, t) for a, t in zip(S, sets)]
        y["clip_f_exhaustive_sum"] = [D.clip_f_exhaustive(a, W, t, True) for a, t in zip(S, sets)]
    weights = with_full_set(bootstrap_weights(len(ids)))
    one, two = Scorer(references, W), Scorer(references, W2)
    out = dict(ew_f={}, level2={}, clip={}, profile={})
    for m, v in y.items():
        pr = one.per_clip(v)
        out["ew_f"][m], out["level2"][m] = one.ew_f(pr, weights), two.score(v, weights)
        f = one.clip_f(pr)
        ok = ~np.isnan(f)
        out["clip"][m] = weights[:, ok] @ f[ok] / weights[:, ok].sum(1)
        P, R = one.averages(pr)
        out["profile"][m] = dict(
            precision=100 * float(P.mean()),
            recall=100 * float(R.mean()),
            groups=float(pr[2].mean()),
            words=float(np.mean([len(x) for x in v])),
        )
    P, R = one.averages(one.per_clip(y["balance"]))
    share = sum(np.array([W.masks(x) != 0 for x in a]).mean(0) for a in S)
    chosen = [(t, t.argmax(t.p.sum(1) + t.r.sum(1))) for t in sets if t]
    p, r = sum(t.p[i] for t, i in chosen) / share, sum(t.r[i] for t, i in chosen) / share
    arithmetic = (
        100 * sum(((t.p + t.r) / share).sum(1).max() for t, _ in chosen) / 10
    )  # max of A_J over all joint choices
    j_balance = D.label_free_objective(y["balance"], S, W)
    out["J"] = dict(
        balance=j_balance,
        shared_rate=j_star,
        upper_bound=bound,
        rate=[float(x) for x in rate],
        bound_answers=arithmetic - j_balance,
        bound_references=100 * float(((P - R) ** 2 / (2 * (P + R))).mean()),
        share=[float(x) for x in share / len(S)],
        precision_over_recall=[float(x) for x in p / r],
    )
    return out


def main():
    args = arguments(__doc__)
    tasks = [(args.data, m, b, i) for m, b in cells(args) for i in range(len(run_files(args.data, m, b)))]
    done = dict(zip([t[1:] for t in tasks], parallel(job, tasks, args.workers, chunk=1)))
    result = {}
    for model in args.models:
        kept = {}
        for benchmark in args.benchmarks:
            runs = [done[k] for k in done if k[:2] == (model, benchmark)]
            if not runs:
                continue
            out = dict(runs=len(runs), J=[r["J"] for r in runs], profile={}, first_run={})
            for score in ("ew_f", "level2", "clip"):
                mean = {
                    m: np.mean([r[score][m] for r in runs], axis=0)
                    for m in runs[-1][score]
                    if all(m in r[score] for r in runs)
                }
                out[score] = {m: float(v[0]) for m, v in mean.items()}
                out[score + "_difference"] = {f"{a} - {b}": paired(mean[a], mean[b]) for a, b in PAIRS}
                for a, b in PAIRS:
                    kept.setdefault((score, f"{a} - {b}"), {})[benchmark] = mean[a] - mean[b]
                first = runs[0][score]
                out["first_run"][score] = {m: float(v[0]) for m, v in first.items()}
                out["first_run"][score + "_difference"] = {
                    f"balance - {m}": paired(first["balance"], v) for m, v in first.items() if m != "balance"
                }
                for m in first:
                    kept.setdefault(("first_run", score, f"balance - {m}"), {})[benchmark] = (
                        first["balance"] - first[m]
                    )
            for m in ("mbr", "clip_f", "shared_rate", "balance"):
                out["profile"][m] = {
                    k: float(np.mean([r["profile"][m][k] for r in runs])) for k in runs[0]["profile"][m]
                }
            result.setdefault(model, {})[benchmark] = out
            print(f"\n{MODEL_NAMES[model]}, {benchmark}, {len(runs)} run(s)")
            for m, q in out["profile"].items():
                print(
                    f"  {m:12s} P {q['precision']:.1f}  R {q['recall']:.1f}  groups {q['groups']:.2f}",
                    f" EW-F {out['ew_f'][m]:.2f}  level 2 {out['level2'][m]:.2f}  per clip {out['clip'][m]:.2f}",
                )
            for m, d in out["first_run"]["ew_f_difference"].items():
                print(f"  first run, {m:34s} {d[0]:+.2f} [{d[1]:.2f}, {d[2]:.2f}]")
            j = out["J"][0]
            print(
                f"  J {j['balance']:.2f}, J* {j['shared_rate']:.3f} (upper bound {j['upper_bound']:.3f})",
                flush=True,
            )
        if model in result:
            result[model]["average"] = {
                " | ".join(k): average([d[b] for b in OPEN_VOCABULARY])
                for k, d in kept.items()
                if all(b in d for b in OPEN_VOCABULARY)
            }
    save(result, args)


if __name__ == "__main__":
    main()
