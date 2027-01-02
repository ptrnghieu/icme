"""Figure 9: best rate after correcting the support or thinning the references."""

import numpy as np

from style import (
    AXES,
    DARK,
    MODEL_NAMES,
    MODELS,
    NAVY,
    OPEN_VOCABULARY,
    bar,
    canvas,
    legend,
    model_handles,
    plt,
    results,
    save,
)


def main():
    calibration, density = results("calibration"), results("density")
    plt.rcParams.update(AXES)
    fig, place = canvas(219, 104)
    ax, positions = place(27, 23, 190, 66), (0, 1, 2, 3, 4.25)
    for m, model in enumerate(MODELS):
        values = [
            [calibration[model][b][k]["best_rate"] for b in OPEN_VOCABULARY]
            for k in ("sampled", "density", "relative", "calibrated")
        ]
        values.append([density[model][b]["thinned"]["1"]["best_rate"] for b in OPEN_VOCABULARY])
        for p, v in zip(positions, values):
            x, mean = p + (m - 1) * 0.28, np.mean(v)
            bar(ax, x, mean, 0.25, m, NAVY)
            ax.errorbar(
                x,
                mean,
                [[mean - min(v)], [max(v) - mean]],
                color=DARK,
                lw=0.9,
                capsize=1.6,
                capthick=0.9,
                zorder=3,
            )
    ax.axhline(1, color="black", lw=0.9, ls=(0, (1, 1.6)), zorder=4)
    ax.set(xlim=(-0.55, 4.8), ylim=(0, 3.2), yticks=(0, 1, 2, 3), xticks=positions)
    ax.set_xticklabels(
        ["as\nsampled", "density\nonly", "relative\nonly", "both", "one\nemotion"], linespacing=0.9
    )
    ax.set_ylabel("Best rate $\\lambda$")
    legend(fig, model_handles("bar"), MODEL_NAMES, 0.5, 1.0, spacing=0.75, pad=0)
    save(fig, "fig9_calibration")


if __name__ == "__main__":
    main()
