"""Figure 4: agreement between the sampled answers, and selection versus combination (first run)."""

import numpy as np

from style import (
    AXES,
    DARK,
    GREEN,
    MODEL_NAMES,
    MODELS,
    NAVY,
    OPEN_VOCABULARY,
    ORANGE,
    bar,
    canvas,
    dot,
    legend,
    model_handles,
    plt,
    results,
    save,
    title,
)


def main():
    evidence = results("evidence")
    plt.rcParams.update(AXES)
    fig, place = canvas(440, 126)

    def mean(model, get):
        return np.mean([get(evidence[model][b]) for b in OPEN_VOCABULARY], axis=0)

    # (a) share of the reference covered by the answers to the same clip and to another clip
    a, positions = place(21, 38, 103, 75), (0, 1, 2.25, 3.25)
    for x, (kind, clip) in zip(
        positions, (("words", "same"), ("words", "other"), ("groups", "same"), ("groups", "other"))
    ):
        for m, model in enumerate(MODELS):
            bar(
                a,
                x + (m - 1) * 0.275,
                mean(model, lambda e: e["coverage"][f"{kind}_{clip}"]),
                0.25,
                m,
                NAVY if kind == "groups" else GREEN,
            )
    a.set(xlim=(-0.55, 3.8), ylim=(0, 113), yticks=(0, 25, 50, 75, 100), xticks=positions)
    a.set_xticklabels(["same\nclip", "other\nclip"] * 2, linespacing=0.9)
    a.text(0.5, 103, "words", ha="center")
    a.text(2.75, 103, "groups", ha="center", weight="bold")
    title(fig, a, "a", "Reference covered (%)")

    # (b) AUROC of word support and of group support; (c) best single answer and best combination
    def pairs(ax, get, step, horizontal):
        for i, b in enumerate(OPEN_VOCABULARY):
            for m, model in enumerate(MODELS):
                low, high = get(evidence[model][b])
                at = (-i if horizontal else i) + (-1 if horizontal else 1) * (m - 1) * step
                line = ([low, high], [at, at]) if horizontal else ([at, at], [low, high])
                ax.plot(*line, "-", color=DARK, lw=0.8, zorder=1)
                for v, color in ((low, GREEN), (high, NAVY)):
                    dot(ax, [v] if horizontal else [at], [at] if horizontal else [v], m, color, size=4)

    b_ = place(161, 38, 68, 75)
    pairs(b_, lambda e: (e["support"]["auroc_words"], e["support"]["auroc_groups"]), 0.27, True)
    b_.set(
        xlim=(0.5, 0.9),
        ylim=(-2.5, 0.85),
        xticks=(0.5, 0.6, 0.7, 0.8, 0.9),
        yticks=(0, -1, -2),
        xlabel="AUROC",
    )
    b_.set_xticklabels([".5", ".6", ".7", ".8", ".9"])
    b_.set_yticklabels(OPEN_VOCABULARY)
    b_.text(0.585, 0.5, "words", ha="center")
    b_.text(0.775, 0.5, "groups", ha="center", weight="bold")
    title(fig, b_, "b", "Separating candidates")
    c = place(253, 38, 80, 75)
    pairs(c, lambda e: (e["hindsight"]["one_answer"], e["hindsight"]["combination"]), 0.26, False)
    c.set(xlim=(-0.5, 2.5), ylim=(70, 99), yticks=(70, 80, 90), xticks=range(3))
    c.set_xticklabels(OPEN_VOCABULARY)
    c.text(-0.42, 95.6, "best combination")
    c.text(2.5, 71.2, "best single answer", ha="right")
    title(fig, c, "c", "Attainable EW-F")

    # (d) clips on which BALANCE returns groups that no single answer has, and the gain over MBR, by diversity of the answers
    top, bottom, quintiles = place(364, 80.5, 74, 32.5), place(364, 38, 74, 32.5), np.arange(1, 6)
    for m, model in enumerate(MODELS):
        bar(
            top,
            quintiles + (m - 1) * 0.28,
            100 * mean(model, lambda e: e["new_sets"]["by_diversity"]),
            0.25,
            m,
            NAVY,
        )
        bar(
            bottom,
            quintiles + (m - 1) * 0.28,
            100 * mean(model, lambda e: e["new_sets"]["gain_over_mbr_by_diversity"]),
            0.25,
            m,
            ORANGE,
        )
    for ax in (top, bottom):
        ax.axhline(0, color=DARK, lw=0.6, zorder=3)
        ax.set(xlim=(0.5, 5.5), xticks=quintiles)
    top.set(ylim=(-5, 113), yticks=(0, 50, 100))
    top.set_xticklabels([])
    bottom.set(ylim=(-0.9, 7.4), yticks=(0, 3, 6), xlabel="Diversity quintile")
    top.text(0.62, 92, "New sets (%)")
    bottom.text(0.62, 5.9, "Gain over MBR")
    title(fig, bottom, "d", "Effect of diversity")
    legend(fig, model_handles("dot"), MODEL_NAMES, 0.5)
    save(fig, "fig4_evidence")


if __name__ == "__main__":
    main()
