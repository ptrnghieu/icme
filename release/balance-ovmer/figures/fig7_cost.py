"""Figure 7: EW-F by number of answers and by latency (Qwen2.5-Omni-7B, first run)."""

import numpy as np

from page import Page
from style import DARK, GREEN, NAVY, OPEN_VOCABULARY, ORANGE, RED, results

SIZES = ("1", "2", "4", "8", "16")
DASH, LARGE = (0, (3.4, 1.4)), {"o": 4.6, "s": 4.1, "D": 3.9, "^": 5, "v": 5}
DECODERS = (  # key, label, color, marker, dashed, marker size, position of the legend key
    ("majority", "Majority voting", RED, "v", True, 4.24, (117.4, 121.8)),
    ("top_k", "Top-$k$ voting", RED, "^", False, 4.24, (48.6, 121.8)),
    ("mbr", "MBR", ORANGE, "D", False, 3.3, (156.9, 131.8)),
    ("clip_f", "CLIP-F", GREEN, "s", True, 3.5, (105.8, 131.8)),
    ("balance", "BALANCE", NAVY, "o", False, 3.9, (41.5, 131.8)),
)


def main():
    by_n, latency, first_run = (
        results("n_answers")["omni7b"],
        results("latency")["omni7b"]["seconds"],
        results("main_table")["omni7b"]["OV"]["first_run"],
    )
    page = Page(219, 136)
    a = page.axes(14, 36, 88, 74, (-0.2, 4.2), (53, 72), range(5), (55, 60, 65, 70))
    b = page.axes(126, 36, 91, 74, (12, 31.5), (53, 72), (15, 20, 25, 30), (55, 60, 65, 70))

    # (a) mean over the open-vocabulary benchmarks
    for z, (key, name, color, marker, dashed, ms, (x, y)) in enumerate(DECODERS):
        a.plot(
            range(5),
            [np.mean([by_n[d][n][key] for d in OPEN_VOCABULARY]) for n in SIZES],
            color=color,
            marker=marker,
            ms=ms,
            mew=1,
            lw=1.1,
            ls=DASH if dashed else "-",
            zorder=3 + 0.1 * z,
        )
        page.under.plot(
            [x - 7.2, x + 7.2],
            [y, y],
            color=color,
            lw=1.2,
            ls=(0, (3.7, 1.6)) if dashed else "-",
            solid_capstyle="butt",
        )
        page.under.plot(x, y, marker, ms=LARGE[marker], color=color, mew=0.9)
        page.text(x + 10, y - 2.8, name)
    for i, n in enumerate(SIZES):
        page.text(18 + 20 * i, 25.7, n, ha="center")

    # (b) one clip at a time on two T4 GPUs
    for key, color, marker in (
        ("majority", RED, "v"),
        ("top_k", RED, "^"),
        ("clip_f", GREEN, "s"),
        ("mbr", ORANGE, "D"),
    ):
        b.plot(latency[key], first_run[key], marker, ms=LARGE[marker], color=color, mew=0.9, zorder=4)
    b.plot(
        [latency[f"balance, N = {n}"] for n in (4, 8, 16)],
        [by_n["OV"][n]["balance"] for n in ("4", "8", "16")],
        color=NAVY,
        marker="o",
        ms=4.6,
        mew=1,
        lw=1.2,
        zorder=5,
    )
    for key in ("greedy", "fusion", "usc_text", "usc"):
        b.plot(latency[key], first_run[key], "o", ms=3.7, mfc="white", mec=DARK, mew=0.9, zorder=6)
    for text, x, y in (
        ("$N$=4", 138.6, 92.3),
        ("8", 159.9, 103.4),
        ("16", 175.9, 103.7),
        ("greedy", 128.1, 62.2),
        ("LLM fusion", 178.4, 87.2),
        ("USC$^\\dagger$", 174.9, 65.8),
        ("USC", 199.9, 53.8),
    ):
        page.text(x, y, text, 7.4)
    for i, n in enumerate((15, 20, 25, 30)):
        page.text(140 + 23.33 * i, 25.7, str(n), ha="center")
        for x in (9.7, 121.7):
            page.text(x, 40.8 + 19.47 * i, str(55 + 5 * i), ha="right")
    page.text(57.9, 15.4, "Sampled answers $N$", 8.6, "center")
    page.text(171.5, 15.2, "Seconds per clip", 8.6, "center")
    page.title(58, 5, "a", "EW-F by $N$", 8.8)
    page.title(171.5, 5, "b", "EW-F by latency", 8.8)
    page.save("fig7_cost")


if __name__ == "__main__":
    main()
