"""Figure 5: prediction size and rate (first run)."""

import numpy as np
from matplotlib.lines import Line2D

from style import (
    AXES,
    BENCHMARKS,
    DARK,
    DOTTED,
    GREEN,
    MODEL_NAMES,
    MODELS,
    NAVY,
    OPEN_VOCABULARY,
    ORANGE,
    RED,
    canvas,
    dot,
    legend,
    log_rate_axis,
    model_handles,
    plt,
    results,
    save,
    tint,
    title,
)

COLORS, MARKERS, DASH = (NAVY, RED, GREEN, ORANGE), ("o", "s", "^", "D"), (0, (4, 1.5))


def main():
    evidence, size, rates, density = (
        results("evidence"),
        results("size"),
        results("rates"),
        results("density"),
    )
    plt.rcParams.update(AXES)
    fig, place = canvas(455, 130)
    bottom, height = 38, 76

    # (a) words per prediction by disagreement between the answers
    a, quintiles = place(11, bottom, 96, height), np.arange(1, 6)
    for m, model in enumerate(MODELS):
        words = {
            k: np.mean([evidence[model][b]["by_disagreement"][f"words_{k}"] for b in OPEN_VOCABULARY], axis=0)
            for k in ("balance", "clip_f")
        }
        x = quintiles + (m - 1) * 0.27
        for i in range(5):
            a.plot([x[i]] * 2, [words["clip_f"][i], words["balance"][i]], "-", color=DARK, lw=0.7, zorder=1)
        dot(a, x, words["clip_f"], m, GREEN, "s", 3.6, 3)
        dot(a, x, words["balance"], m, NAVY, "o", 4, 4)
    a.set(
        xlim=(0.45, 5.55),
        ylim=(1, 5),
        yticks=(1, 2, 3, 4, 5),
        xticks=quintiles,
        xlabel="Disagreement quintile",
    )
    for y, color, marker, s, name in ((4.68, NAVY, "o", 4.6, "BALANCE"), (4.12, GREEN, "s", 4.2, "CLIP-F")):
        dot(a, [0.85], [y], 0, color, marker, s)
        a.text(1.1, y, name, va="center")
    title(fig, a, "a", "Prediction size")

    # (b) the same number of words for every clip, relative to BALANCE
    b_ = place(130, bottom, 92, height)
    b_.axhline(0, color="black", lw=0.6, ls=DOTTED, zorder=1)
    for m, model in enumerate(MODELS):
        fixed = [[size[model][b]["fixed"][str(k)] for k in range(2, 7)] for b in OPEN_VOCABULARY]
        x, y = np.mean([[v["words"] for v in f] for f in fixed], axis=0), -np.mean(
            [[v["difference"][0] for v in f] for f in fixed], axis=0
        )
        b_.plot(x, y, "-", color=RED if m < 2 else tint(RED, 0.62), lw=(1.3, 0.8, 1)[m], zorder=2)
        dot(b_, x, y, m, RED, size=4)
        dot(
            b_, [np.mean([size[model][b]["balance"]["words"] for b in OPEN_VOCABULARY])], [0], m, NAVY, size=5
        )
    b_.set(
        xlim=(1.7, 6.15),
        ylim=(-5, 1.3),
        yticks=(-4, -2, 0),
        xticks=(2, 3, 4, 5, 6),
        xlabel="Words per prediction",
    )
    b_.text(2.85, 0.42, "adaptive", ha="center")
    b_.text(4.1, -2.7, "one size")
    title(fig, b_, "b", "Adaptive or one size")

    # (c) EW-F by rate, mean and range over the models
    c = place(248, bottom, 92, height)
    keep = [i for i, v in enumerate(rates["rates"]) if v != 0.4]
    grid, best = [rates["rates"][i] for i in keep], {}
    c.axvline(1, color="black", lw=0.6, ls=DOTTED, zorder=1)
    for i, b in enumerate(BENCHMARKS):
        change = []
        for model in MODELS:
            e = np.array(rates[model][b]["ew_f_first_run"])[keep]
            best[model, b] = grid[int(e.argmax())]
            change.append(e - e[grid.index(1.0)])
        y = np.mean(change, axis=0)
        k = int(y.argmax())
        c.fill_between(
            grid, np.min(change, axis=0), np.max(change, axis=0), color=COLORS[i], alpha=0.13, lw=0, zorder=1
        )
        c.plot(grid, y, ls=DASH if i == 2 else "-", color=COLORS[i], lw=1.1, zorder=3)
        dot(c, grid, y, 0, COLORS[i], MARKERS[i], 2.4, 3)
        dot(c, [grid[k]], [y[k]], 0, COLORS[i], MARKERS[i], 5.4, 5)
    log_rate_axis(c, (0.23, 4.35))
    c.set(ylim=(-7, 3.4), yticks=(-6, -4, -2, 0, 2))
    title(fig, c, "c", "EW-F relative to $\\lambda=1$")

    # (d) best rate against the density of the references
    d = place(363, bottom, 90, height)

    def line(x, values, color, marker, style="-"):
        values = np.array(values, float)
        y = values.mean(0)
        d.errorbar(
            x,
            y,
            [y - values.min(0), values.max(0) - y],
            fmt="none",
            ecolor=color,
            elinewidth=0.7,
            capsize=1.2,
            capthick=0.6,
            alpha=0.75,
            zorder=2,
        )
        d.plot(x, y, ls=style, color=color, lw=1.1, zorder=3)
        dot(d, x, y, 0, color, marker, 3.2, 4)

    thinned = [density[m]["MER25"]["thinned"] for m in MODELS]
    levels = ("1", "2", "3", "4", "all")
    line(
        [thinned[0][k]["groups"] for k in levels],
        [[t[k]["mean_best_rate"] for k in levels] for t in thinned],
        NAVY,
        "o",
    )
    votes = [density[m]["EmoS"]["votes"] for m in MODELS]
    line(
        [votes[0][k]["groups"] for k in "123"],
        [[v[k]["best_rate"] for k in "123"] for v in votes],
        ORANGE,
        "D",
    )
    for i in (1, 2):
        b = BENCHMARKS[i]
        line(
            [evidence["omni7b"][b]["statistics"]["groups_per_reference"]],
            [[best[m, b]] for m in MODELS],
            COLORS[i],
            MARKERS[i],
            "",
        )
    built = [[density[m][b]["from_answers"] for b in BENCHMARKS] for m in MODELS]
    line(
        np.mean([[v["groups"] for v in row] for row in built], axis=(0, 1)),
        [np.mean([v["best_rate"] for v in row], axis=0) for row in built],
        DARK,
        "o",
        (0, (3.5, 1.5)),
    )
    d.set(
        xlim=(0.52, 2.62),
        ylim=(0.4, 3.2),
        yticks=(0.5, 1, 1.5, 2, 2.5, 3),
        xticks=(1, 2),
        xlabel="Groups per reference",
    )
    d.text(0.56, 2.28, "thinned")
    d.text(2.64, 0.47, "built from\nanswers", linespacing=0.9, va="bottom", ha="right")
    title(fig, d, "d", "Best rate by density")

    legend(fig, model_handles("dot"), MODEL_NAMES, 0.003, loc="upper left", spacing=1.1, pad=0)
    handles = [
        Line2D([], [], marker=MARKERS[i], ls=DASH if i == 2 else "-", color=COLORS[i], ms=4, lw=1.1)
        for i in range(4)
    ]
    legend(fig, handles, BENCHMARKS, 0.998, loc="upper right", handle=1.7, spacing=1.1, pad=0)
    save(fig, "fig5_number")


if __name__ == "__main__":
    main()
