"""Figure 10: calibration, thinned references and parameter transfer."""

import numpy as np
from matplotlib.colors import LinearSegmentedColormap

from style import (
    AXES,
    BENCHMARKS,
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

DASH = (0, (4, 1.5))


def main():
    calibration, density, rates = results("calibration"), results("density"), results("rates")
    plt.rcParams.update(AXES)
    width, height = 456, 132
    fig, place = canvas(width, height)

    # (a) EW-F by rate, as sampled and calibrated, three runs
    a, grid = place(18, 37, 113, 80), calibration["rates"]
    a.axvline(1, color="black", lw=0.6, ls=DOTTED, zorder=1)
    for m, model in enumerate(MODELS):
        for kind, style in (("sampled", "-"), ("calibrated", DASH)):
            y = np.mean([calibration[model][b][kind]["ew_f"] for b in OPEN_VOCABULARY], axis=0)
            y, k = y - y[grid.index(1.0)], int(y.argmax())
            a.plot(
                grid, y, ls=style, color=NAVY if m < 2 else tint(NAVY, 0.6), lw=(1.3, 0.8, 1.1)[m], zorder=2
            )
            dot(a, [grid[k]], [y[k]], m, NAVY, size=5)
    log_rate_axis(a, (0.24, 4.2))
    a.set(ylim=(-6, 2.9), yticks=(-6, -4, -2, 0, 2))
    a.text(4.1, 2.25, "as sampled", ha="right")
    a.text(1.05, -5.6, "calibrated")
    title(fig, a, "a", "EW-F relative to $\\lambda=1$")

    # (b) gain of BALANCE when every reference keeps at most 1, 2, 3, 4 or all emotions
    b_, levels = place(154, 37, 113, 80), ("1", "2", "3", "4", "all")
    b_.axhline(0, color="black", lw=0.6, ls=DOTTED, zorder=1)
    for m, model in enumerate(MODELS):
        rows = [[density[model][b]["thinned"][k] for k in levels] for b in OPEN_VOCABULARY]
        x = np.mean([[v["groups"] for v in r] for r in rows], axis=0)
        for decoder, color, marker, style in (("mbr", ORANGE, "D", "-"), ("clip_f", GREEN, "s", DASH)):
            y = np.mean([[v["balance_minus"][decoder] for v in r] for r in rows], axis=0)
            b_.plot(
                x, y, ls=style, color=color if m < 2 else tint(color, 0.62), lw=(1.3, 0.8, 1.1)[m], zorder=2
            )
            dot(b_, x, y, m, color, marker, 3.8)
    b_.set(
        xlim=(0.65, 2),
        ylim=(-0.4, 4.3),
        yticks=(0, 1, 2, 3, 4),
        xticks=(1, 1.5),
        xlabel="Groups per reference",
    )
    b_.text(0.74, 2.75, "over MBR")
    b_.text(1.98, 0.28, "over CLIP-F", ha="right")
    title(fig, b_, "b", "Gain with thinned references")

    # (c) parameter tuned on the benchmark of the row, applied to the benchmark of the column; change relative to rate 1
    matrix, symbol = rates["omni7b"]["matrix"], {"lambda": "\\lambda", "tau": "\\tau"}
    colors = LinearSegmentedColormap.from_list("change", [RED, "#FFFFFF", GREEN])
    left, cell, top, row_height = 340, 29, 124, 10.6
    c = fig.add_axes([0, 0, 1, 1])
    c.set(xlim=(0, width), ylim=(0, height))
    c.axis("off")
    for i, (name, tuned) in enumerate((p, b) for p in ("lambda", "tau") for b in BENCHMARKS):
        entry, y = matrix[name][tuned], top - row_height * (i + 1) - (3 if i > 3 else 0)
        c.text(
            left - 2.5,
            y + row_height / 2,
            f"{tuned}, ${symbol[name]}={entry['value']:g}$",
            ha="right",
            va="center",
        )
        for j, b in enumerate(BENCHMARKS):
            v = round(entry["change"][b], 1)
            c.add_patch(
                plt.Rectangle(
                    (left + j * cell, y),
                    cell,
                    row_height,
                    facecolor=colors(0.5 + max(-0.5, min(0.5, v / 7.2))),
                    lw=0,
                )
            )
            sign = "+" if v > 0 else "−" if v < 0 else ""
            c.text(
                left + (j + 0.5) * cell,
                y + row_height / 2 - 0.3,
                f"{sign}{abs(v):.1f}",
                ha="center",
                va="center",
                weight="bold" if i % 4 == j else "normal",
            )
    for j, b in enumerate(BENCHMARKS):
        c.text(left + (j + 0.5) * cell, 32.5, b, ha="center", va="top")
    c.text(left + 2 * cell, 22.5, "Evaluated on", ha="center", va="top")
    title(fig, c, "c", "Transfer", x=(left + 2 * cell) / width)
    legend(fig, model_handles("dot"), MODEL_NAMES, 0.31, 1.03, spacing=1.4)
    save(fig, "fig10_conditions")


if __name__ == "__main__":
    main()
