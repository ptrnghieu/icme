"""Figure 3: gains over Clip-F and MBR, with paired 95% intervals."""

from matplotlib.patches import Patch

from style import AXES, BENCHMARKS, DARK, GREEN, MODELS, ORANGE, bar, error, plt, results, save, title


def main():
    main_table, objective, other = results("main_table"), results("objective"), results("other_models")
    plt.rcParams.update({**AXES, "axes.labelpad": 2, "xtick.major.pad": 3.5, "ytick.major.pad": 3.5})
    fig = plt.figure(figsize=(456 / 72, 112 / 72))
    grid = fig.add_gridspec(
        1, 3, width_ratios=[1.12, 1.12, 1.42], left=0.048, right=0.998, bottom=0.325, top=0.865, wspace=0.17
    )
    axes = [fig.add_subplot(g) for g in grid]

    for ax, baseline, color, limits, ticks in (
        (axes[0], "clip_f", GREEN, (-0.34, 3.3), (0, 1, 2, 3)),
        (axes[1], "mbr", ORANGE, (-0.62, 6), (0, 2, 4, 6)),
    ):
        for m, model in enumerate(MODELS):
            for i, b in enumerate(BENCHMARKS):
                value, low, high = main_table[model][b]["difference"][f"balance - {baseline}"]
                bar(ax, i + (m - 1) * 0.28, value, 0.25, m, color)
                error(ax, i + (m - 1) * 0.28, value, low, high)
        ax.axhline(0, color=DARK, lw=0.7, zorder=1)
        ax.set(ylim=limits, xlim=(-0.55, 3.55), yticks=ticks, xticks=range(4))
        ax.set_xticklabels(BENCHMARKS)
    axes[0].set_ylabel("EW-F points", labelpad=2)

    def ov(model, baseline):
        return other[model]["OV"]["difference"][f"balance - {baseline}"][0]

    def setting(baseline):
        return (
            [objective[m]["average"][f"first_run | level2 | balance - {baseline}"][0] for m in MODELS],
            [ov("omni7b_short", baseline), ov("minicpmo_short", baseline)],
            [main_table["omni3b"]["average"][f"balance - {baseline}"][0]],
            [ov("affectgpt", baseline)],
            [ov("affectgpt_rl", baseline)],
        )

    labels, width = ("Level-2\ngroups", "Short\nanswers", "Omni-3B", "Affect-\nGPT", "Affect-\nGPT-RL"), 0.145
    for x, (clip_f, mbr) in enumerate(zip(setting("clip_f"), setting("mbr"))):
        bars = [(v, m, GREEN) for m, v in enumerate(clip_f)] + [(v, m, ORANGE) for m, v in enumerate(mbr)]
        for j, (v, m, color) in enumerate(bars):
            bar(axes[2], x + (j + 0.5 - len(bars) / 2) * width, v, width * 0.88, m, color)
    axes[2].set(ylim=(0, 3.8), yticks=(0, 1, 2, 3), xlim=(-0.55, 4.45), xticks=range(5))
    axes[2].set_xticklabels(labels, linespacing=0.9)

    for ax, text, letter in zip(axes, ("Gain over CLIP-F", "Gain over MBR", "Other settings"), "abc"):
        title(fig, ax, letter, text, y=0.02)
    handles = [Patch(facecolor=f, edgecolor="black") for f in ("black", "white", "#B8B8B8")] + [
        Patch(facecolor=c, edgecolor=c) for c in (GREEN, ORANGE)
    ]
    fig.legend(
        handles=handles,
        labels=["Qwen2.5-Omni", "MiniCPM-o-2.6", "Gemma 4 E4B", "over CLIP-F", "over MBR"],
        ncol=5,
        loc="upper center",
        bbox_to_anchor=(0.52, 1.03),
        frameon=False,
        handlelength=0.8,
        handleheight=0.8,
        handletextpad=0.4,
        columnspacing=1.8,
        fontsize=8.5,
    )
    save(fig, "fig3_gains")


if __name__ == "__main__":
    main()
