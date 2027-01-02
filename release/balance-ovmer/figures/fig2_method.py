"""Figure 2: BALANCE on one clip.

    python figures/fig2_method.py [example.json]

Without a file from example.py, a made-up clip is drawn. Arrows and labels are placed by hand for this layout.
"""

import json
import sys

import numpy as np
from matplotlib.patches import FancyBboxPatch, PathPatch, Polygon, Rectangle, Wedge
from matplotlib.path import Path

from page import Page, text_width
from style import DARK, GREEN, NAVY, ORANGE, RED

OTHER = "#8A8A8A"
GROUP_COLOR = {
    **dict.fromkeys(("mad", "angry", "anger"), ORANGE),
    "sad": NAVY,
    **dict.fromkeys(("scared", "fearful", "fear"), RED),
    **dict.fromkeys(("peaceful", "joy", "happy", "joyful"), GREEN),
    **dict.fromkeys(("disgusted", "disgust", "surprised", "bad", "genius", "powerful"), OTHER),
}
GROUPS = dict(
    wheel1=("mad", "happy", "surprised", "scared", "sad", "disgusted"),
    wheel2=("angry", "happy", "surprised", "bad", "fearful", "sad", "disgusted"),
    wheel3=("mad", "peaceful", "joyful", "scared", "powerful", "sad"),
    wheel4=("anger", "joy", "genius", "fear", "sad", "disgust"),
    wheel5=("mad", "peaceful", "joyful", "scared", "powerful", "sad"),
)
MADE_UP = dict(
    subtitle="Subtitle of the clip.",
    more=13,
    answers=[
        [["word", "mad"], ["word", "mad"], ["word", "sad"]],
        [["word", "sad"], ["word", "scared"]],
        [["word", "scared"], ["word", "scared"], ["word", ""], ["word", "scared"]],
    ],
    wheels={
        w: [[g, (3 * i + 2 * j) % 9, int((3 * i + 2 * j) % 9 > 5)] for j, g in enumerate(v)]
        for i, (w, v) in enumerate(GROUPS.items())
    },
    subsets=[[0.5, 0.4], [0.5, 0.7], [0.46, 0.8]],
    balance=dict(p=0.42, r=0.9, words=[["word", "scared"], ["word", "sad"], ["word", "mad"], ["word", ""]]),
    mbr=dict(p=0.45, r=0.6, words=[["word", "sad"], ["word", "scared"]]),
)
DOTS = dict(
    mad=(196.7, 128.8), sad=(177.9, 86.4), scared=(196.7, 66.2)
)  # where the curves from the answers reach wheel 1


def arrow(page, x0, y0, x1, y1):
    head = (
        [(x1 - 2.4, y1 + 1.2), (x1, y1), (x1 - 2.4, y1 - 1.2)]
        if y0 == y1
        else [(x1 + 1.2, y1 + 2.4), (x1, y1), (x1 - 1.2, y1 + 2.4)]
    )
    page.under.plot([x0, x1], [y0, y1], color=DARK, lw=0.9, solid_capstyle="butt", zorder=4)
    page.under.add_patch(Polygon(head, fc=DARK, ec=DARK, lw=0.9, zorder=4))


def chips(page, x, y, words, max_width, edge=None, line=12):
    """Rows of word chips; returns the right end of every row."""
    at, ends = x, []
    for word, group in words:
        w, color = text_width(word, 8) + 5.9, GROUP_COLOR.get(group)
        if at > x and at + w > x + max_width:
            ends.append(at - 2)
            at, y = x, y - line
        special = edge and not color
        page.over.add_patch(
            FancyBboxPatch(
                (at + 2, y - 3.4),
                w - 4,
                6.8,
                boxstyle="round,pad=2,rounding_size=2",
                fc=color or "white",
                ec=edge if special else DARK,
                lw=1 if special else 0.5,
                ls="-" if color else (0, (2, 1.4)),
                zorder=6,
            )
        )
        page.text(
            at + w / 2,
            y - 2.3,
            word,
            ha="center",
            color="white" if color in (NAVY, RED) else "black",
            zorder=7,
        )
        at += w + 2
    return ends + [at - 2]


def wheel(page, x, y, radius, votes, names, line):
    """One wheel: groups of the prediction filled, with the number of answers that name them."""
    votes = {g: (v, chosen) for g, v, chosen in votes}
    for j, g in enumerate(names):
        angle, step = 90 - 360 * j / len(names), 180 / len(names)
        (v, chosen), u = votes.get(g, (0, 0)), np.radians(angle)
        page.under.add_patch(
            Wedge(
                (x, y),
                radius,
                angle - step,
                angle + step,
                fc=GROUP_COLOR[g] if chosen else "white",
                ec=DARK,
                lw=line,
                zorder=3,
            )
        )
        color = "white" if chosen and GROUP_COLOR[g] != ORANGE else "black"
        if radius > 20:
            a, b = x + 0.635 * radius * np.cos(u), y + 0.635 * radius * np.sin(u)
            page.text(a - 0.3 * (g == "disgusted"), b + 1.9, g, 6.1, "center", color=color)
            page.text(a, b - 6.4, str(v), 8, "center", color=color, weight="bold")
        elif chosen:
            page.text(
                x + 0.62 * radius * np.cos(u),
                y + 0.62 * radius * np.sin(u) - 2.2,
                str(v),
                7.6,
                "center",
                color=color,
                weight="bold",
            )


def answers_panel(page, example):
    under = page.under
    for i in range(3):
        under.add_patch(
            Rectangle((1 + 5 * i, 125 - 6 * i), 36, 27, fc="white", ec=DARK, lw=0.8, zorder=2 + i)
        )
    under.add_patch(Polygon([(25, 120.5), (25, 132.5), (35.5, 126.5)], fc=NAVY, ec="none", zorder=5))
    for i, v in enumerate((2, 5, 9, 4, 10, 7, 3, 8, 11, 6, 3, 9, 5, 2)):
        under.plot(
            [9.5 + 2.2 * i] * 2, [102 - v / 2, 102 + v / 2], color=NAVY, lw=1, solid_capstyle="projecting"
        )
    lines = [""]
    for w in example["subtitle"].split():
        if lines[-1] and text_width(lines[-1] + " " + w, 8, style="italic") > 36:
            lines.append(w)
        else:
            lines[-1] = (lines[-1] + " " + w).strip()
    for i, t in enumerate(lines[:4]):
        page.text(
            24,
            (88.9, 82.1, 73.8, 65.5)[i],
            "\u201c" * (i == 0) + t + "\u201d" * (i == len(lines) - 1),
            ha="center",
            style="italic",
        )
    arrow(page, 24, 69, 24, 62)
    under.add_patch(
        FancyBboxPatch((6, 38), 36, 20, boxstyle="round,pad=2,rounding_size=2", fc="white", ec=NAVY, lw=1)
    )
    page.text(24, 49.5, "frozen", ha="center")
    page.text(24, 41.2, "MLLM", ha="center")
    under.plot([44, 52, 52], [48, 48, 143], color=DARK, lw=0.9, solid_joinstyle="miter", zorder=3)
    ends = []
    for y, answer in zip((143, 109, 88), example["answers"]):
        arrow(page, 52, y, 56, y)
        ends.append((y, max(chips(page, 59, y, answer, 68, line=13))))
    arrow(page, 52, 48, 56, 48)
    page.text(60, 46, f"\u2026 {example['more']} more answers")
    page.title(66, 2.6, "a", "Sampled evidence", 8.8)
    return ends


def wheels_panel(page, example, ends):
    under, votes = page.under, example["wheels"]
    wheel(page, 210, 97.5, 34, votes["wheel1"], GROUPS["wheel1"], 0.7)
    page.text(253.9, 70.1, "wheel 1", 7.6, "center")
    arrow(page, 248, 96, 260, 96)
    for (y, end), answer in zip(ends, example["answers"]):
        named = [g for g in DOTS if any(g == q for _, q in answer)]
        for j, g in enumerate(named):
            start = (end + 4, y - 6.5 * (len(answer) > 2) + 1.7 * (len(named) - 1) - 3.4 * j)
            x1, y1 = DOTS[g]
            middle = (start[0] + x1) / 2 + (x1 - start[0]) * 0.044
            under.add_patch(
                PathPatch(
                    Path([start, (middle, start[1]), (middle, y1), (x1, y1)], [1, 4, 4, 4]),
                    fc="none",
                    ec=GROUP_COLOR[g],
                    lw=1.15,
                    zorder=4,
                )
            )
            under.plot(*start, "o", ms=2, color=GROUP_COLOR[g], mew=1, zorder=5)
    for g, at in DOTS.items():
        under.plot(*at, "o", ms=3.4, mfc=GROUP_COLOR[g], mec="white", mew=0.6, zorder=6)
    for i, x in enumerate((153.6, 186.6, 219.6, 252.6)):
        name = f"wheel{i + 2}"
        wheel(page, x, 37.8, 15.6, votes[name], GROUPS[name], 0.5)
        page.text(x, 15.3, f"wheel {i + 2}", 7.6, "center")
        happy = [g for g, _, chosen in votes[name] if chosen and GROUP_COLOR[g] == GREEN]
        if happy:
            page.text(x, 55.9, happy[0], 7.6, "center", color="#3D7A6B")
    page.text(150, 150, "support $q_i(g)$: answer count / 16", 7.6)
    page.text(150, 139.8, "credit $c_i(g)=\\frac{1}{16}\\,\\Sigma_{L:\\,g\\in G(L)}\\,1/|G(L)|$", 7.6)
    page.title(207, 2.6, "b", "Semantic evidence", 8.8)


def decision_panel(page, example):
    over, ours, mbr = page.over, example["balance"], example["mbr"]
    ax = page.axes(292, 37, 162, 97, (0.35, 1), (0.29, 0.70), (0.4, 0.6, 0.8, 1), (0.3, 0.5, 0.7), zorder=1)
    sum_ours, sum_mbr = ours["p"] + ours["r"], mbr["p"] + mbr["r"]

    def at(p, r):
        return 292 + 162 * (r - 0.35) / 0.65, 37 + 97 * (p - 0.29) / 0.41

    def level(s, **style):
        ax.plot([s - 0.29, s - 0.70], [0.29, 0.70], **style)

    for s in np.arange(0.7, 1.65, 0.1):
        level(s, color="#D6DBE2", lw=0.4, zorder=1)
    level(sum_ours, color=NAVY, lw=1.15, zorder=2)
    level(sum_mbr, color=DARK, lw=0.75, ls=(0, (3.4, 1.4)), zorder=2)
    (x, y), (mx, my), pale, warm = at(ours["p"], ours["r"]), at(mbr["p"], mbr["r"]), "#DFE8F1", "#E8E5E0"
    for v in (0.4, 0.6, 0.8, 1):
        page.text(at(0, v)[0], 26.7, f"{v:.1f}"[1:] if v < 1 else "1", ha="center")
    for v in (0.3, 0.5, 0.7):
        page.text(287.7, at(v, 0)[1] - 3, f"{v:.1f}"[1:], ha="right")
    page.text(372.8, 17.4, "Expected recall $r$", 8.6, "center")
    page.vertical(278.4, 85.5, "Expected precision $p$", 8.6)
    over.add_patch(Polygon([(409, 122), (x, y + 1.5), (449, 122)], fc=pale, ec="none", zorder=2))
    over.add_patch(Polygon([(318, 63), (mx, my + 2.3), (366, 63)], fc=warm, ec="none", zorder=2))
    over.text(
        357,
        111.6,
        "$p+r$ = const. ($\\lambda=1$)",
        fontsize=7.15,
        ha="center",
        va="center",
        rotation=-45,
        zorder=1.5,
        bbox=dict(fc="white", ec="none", pad=0.5),
    )
    label = dict(zorder=4, bbox=dict(fc="white", ec="none", pad=0.3))
    for (p, r), (dx, dy) in zip(example["subsets"], ((6, -1.9), (-7.5, -12.9), (-9.5, -12.9))):
        over.plot(*at(p, r), "D", ms=6, mfc="white", mec=DARK, mew=1, zorder=5)
        page.text(at(p, r)[0] + dx, at(p, r)[1] + dy, f"{round(p, 2) + round(r, 2):.2f}", 7.4, **label)
    over.plot(mx, my, "s", ms=5.6, mfc=DARK, mec="white", mew=0.7, zorder=5)
    page.text(mx + 4.7, my + 3.5, f"{sum_mbr:.2f}", 8, weight="bold", **label)
    over.plot(x, y, "*", ms=15.5, mfc=NAVY, mec="white", mew=0.9, zorder=5)
    page.text(x + 6.2, y + 5.45, f"{sum_ours:.2f}", 8, weight="bold", color=NAVY, **label)

    def short(v):
        return f"{v:.2f}"[1:]

    page.text(394.5, 53.2, f"$p$ = {short(ours['p'])}", color=NAVY)
    page.text(395, 44.3, f"$r$ = {short(ours['r'])}", color=NAVY)
    over.plot(284, 153, "D", ms=5.2, mfc="white", mec=DARK, mew=0.9)
    page.text(289, 151, "subsets of 1, 2, and 3", 7.4)
    page.text(289, 143.6, "words, with $p+r$", 7.4)
    for box_x, box_y, w, h, color in ((371.5, 123, 81.5, 32.4, pale), (295.5, 41, 78, 20.4, warm)):
        over.add_patch(
            FancyBboxPatch(
                (box_x, box_y), w, h, boxstyle="round,pad=2,rounding_size=2", fc=color, ec="none", zorder=3
            )
        )
    page.text(372.5, 149.2, "BALANCE", weight="bold")
    page.text(413.2, 149.2, f"{short(ours['p'])}+{short(ours['r'])}={sum_ours:.2f}", 7)
    chips(page, 371.5, 139.4, ours["words"], 76, edge=GREEN)
    page.text(296.5, 55.3, "MBR", 7.6)
    page.text(373, 55.3, f"$p+r=${sum_mbr:.2f}", 7, "right")
    chips(page, 295.5, 45.4, mbr["words"], 76, edge=GREEN)
    page.title(365.9, 3, "c", "Set decision: $\\mathrm{max}_Y\\;\\Sigma_w[p_{i,w}(Y)+r_{i,w}(Y)]$", 8.8)


def main():
    example = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else MADE_UP
    page = Page(456, 158)
    wheels_panel(page, example, answers_panel(page, example))
    decision_panel(page, example)
    page.save("fig2_method")


if __name__ == "__main__":
    main()
