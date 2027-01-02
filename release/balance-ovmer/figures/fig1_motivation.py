"""Figure 1 (Qwen2.5-Omni-7B, first run)."""

import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle

from page import Page
from style import BENCHMARKS, DARK, GREEN, LONG_NAMES, NAVY, ORANGE, RED, results

COLORS, MARKERS, SIZES = (NAVY, RED, GREEN, ORANGE), "os^D", (4.6, 4.1, 5.0, 3.9)
LINES, LINE_SIZES = ("-", "-", (0, (3.4, 1.4)), "-"), (3.9, 3.5, 4.24, 3.3)
DIAGONAL = dict(color=DARK, lw=0.6, ls=(0, (4, 2.5)), zorder=1)


def main():
    size, evidence = results("size")["omni7b"], results("evidence")
    page = Page(219, 180)
    blues = LinearSegmentedColormap.from_list("blues", ["white", NAVY])
    for i, (x, text_x) in enumerate(((3.2, 29.9), (60.15, 86.9), (117.2, 141.9), (170.1, 196.2))):
        page.under.plot(x, 176.3, MARKERS[i], ms=SIZES[i], color=COLORS[i], mew=0.9)
        page.text(text_x, 173.5, LONG_NAMES[i], ha="center")

    # (a) EW-F of the k most frequent words, relative to the best k
    ax = page.axes(31, 110, 74, 45, (0.5, 8.5), (4, 0), box=True, line=0.5)
    for i, b in enumerate(BENCHMARKS):
        v = np.array([size[b]["top_k"][str(k)]["ew_f"] for k in range(1, 9)])
        v -= v.max()
        for k in range(8):
            ax.add_patch(
                Rectangle(
                    (k + 0.5, i),
                    1,
                    1,
                    fc=blues(np.clip(1 + v[k] / 8, 0, 1)),
                    ec="none",
                    lw=0,
                    antialiased=False,
                )
            )
        ax.plot(v.argmax() + 1, i + 0.5, "o", ms=4.4, color="white", mew=1, zorder=5)
        page.text(29, 147.4 - 11.25 * i, b, ha="right")
        if i:
            ax.axhline(i, color="white", lw=0.9, zorder=3)
    for k in (2, 4, 6, 8):
        page.text(31 + 9.25 * (k - 0.5), 102, str(k), ha="center")
    page.title(68, 92, "a", "Words kept ($k$)", 8)
    page.text(26, 160, "EW-F")
    page.text(59.6, 160, "$-8$", ha="right")
    page.text(94.4, 160, "0")
    page.under.imshow(
        np.linspace(0, 1, 84)[None], extent=(62, 92, 159, 165), cmap=blues, aspect="auto", zorder=1
    )
    page.under.set(xlim=(0, 219), ylim=(0, 180))
    page.under.add_patch(Rectangle((62, 159), 30, 6, fc="none", ec=DARK, lw=0.5, zorder=2))

    # (b) groups per wheel in one answer and in the reference
    ax = page.axes(141, 110, 77, 57, (0.8, 2.35), (0.8, 2.35), (1, 1.5, 2), (1, 1.5, 2), box=True, line=0.5)
    ax.plot([0.8, 2.35], [0.8, 2.35], **DIAGONAL)
    for filled, model in enumerate(("minicpmo", "omni7b")):
        for i, b in enumerate(BENCHMARKS):
            ax.plot(
                evidence["omni7b"][b]["statistics"]["groups_per_reference"],
                evidence[model][b]["statistics"]["groups_per_answer"],
                MARKERS[i],
                ms=SIZES[i],
                mfc=COLORS[i] if filled else "white",
                mec=COLORS[i],
                mew=0.9,
                zorder=3 + filled,
            )
    for v, x, y in ((1, 150.9, 114.4), (1.5, 175.8, 132.7), (2, 200.6, 151.1)):
        page.text(x, 99.7, f"{v:.1f}", ha="center")
        page.text(136.7, y, f"{v:.1f}", ha="right")
    for y, fill, name in ((161.5, "black", "Qwen2.5"), (153.8, "white", "MiniCPM")):
        page.over.plot(146, y, "o", ms=3.7, mfc=fill, mec="black", mew=0.9)
        page.text(149.9, y - 2, name)
    page.title(179.5, 89.7, "b", "Groups per reference", 8)
    page.vertical(122.7, 138.5, "Groups per answer")

    # (c) reference groups covered by one answer and by all 16
    ax = page.axes(28, 25, 77, 57, (-0.5, 3.5), (0, 132), (), (0, 50, 100), box=True, line=0.5)
    for i, b in enumerate(BENCHMARKS):
        one, all_ = (evidence["omni7b"][b]["coverage"]["by_n"][n] for n in ("1", "16"))
        ax.bar(i, all_, 0.7, fc="white", ec=COLORS[i], lw=1, zorder=2)
        ax.bar(i, one, 0.7, fc=COLORS[i], ec=COLORS[i], lw=1, zorder=3)
    for v, y in ((0, 22), (50, 43.6), (100, 65.2)):
        page.text(23.7, y, str(v), ha="right")
    for x, fill, name in ((35.9, DARK, "1"), (53.5, "white", "16 answers")):
        page.over.add_patch(Rectangle((x, 71.1), 5.6, 5.6, fc=fill, ec=DARK, lw=0.8))
        page.text(x + 8, 71.1, name)
    page.vertical(7.7, 53.5, "Coverage (%)")
    page.title(66.5, 5, "c", "One or more answers", 8)

    # (d) how often a group is in the reference, by the share of answers that name it
    ax = page.axes(141, 25, 77, 57, (0, 1.03), (0, 1.03), (0, 0.5, 1), (0, 0.5, 1), box=True, line=0.5)
    ax.plot([0, 1.03], [0, 1.03], **DIAGONAL)
    for i, b in enumerate(BENCHMARKS):
        r = np.array(evidence["omni7b"][b]["support"]["reliability"])
        ax.plot(
            r[:, 1],
            r[:, 2],
            color=COLORS[i],
            marker=MARKERS[i],
            ms=LINE_SIZES[i],
            mew=1,
            lw=1,
            ls=LINES[i],
            zorder=3 + i * 0.1,
        )
    for v, x, y in (("0", 141, 22), ("0.5", 178.4, 49.7), ("1", 215.8, 77.3)):
        page.text(x, 14.7, v, ha="center")
        page.text(136.7, y, v, ha="right")
    page.title(179.5, 4.7, "d", "Share of answers", 8)
    page.vertical(122.7, 53.5, "Share correct")
    page.save("fig1_motivation")


if __name__ == "__main__":
    main()
