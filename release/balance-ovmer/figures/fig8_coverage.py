"""Figure 8: precision, recall and EW-F by prediction size (Qwen2.5-Omni-7B on OV-MERD+)."""

import numpy as np

from page import Page
from style import GREEN, NAVY, results


def main():
    points = np.array(
        sorted(
            (v["words"], v["precision"], v["recall"], v["ew_f"])
            for v in results("size")["omni7b"]["OV"]["k_of_n"].values()
        )
    ).T
    page = Page(114, 109)
    ax = page.axes(21, 30, 82, 72, (0.8, 8.6), (40, 82.45), (2, 4, 6, 8), (40, 60, 80))
    x = np.append(points[0][points[0] < 8.6], 8.6)
    for row, color, dash in ((1, GREEN, (0, (3, 1.2))), (2, NAVY, (0, (1.2, 1))), (3, "black", "-")):
        ax.plot(x, np.interp(x, points[0], points[row]), color=color, lw=1.4, ls=dash)
    for i, n in enumerate((2, 4, 6, 8)):
        page.text(33.62 + 21.02 * i, 19.7, str(n), ha="center")
    for i, n in enumerate((40, 60, 80)):
        page.text(16.7, 27 + 33.95 * i, str(n), ha="right")
    page.text(62, 9.2, "Words per prediction", 8.6, "center")
    page.text(102, 103.2, "recall", ha="right")
    page.text(102, 80.1, "EW-F", ha="right", weight="bold")
    page.text(74.7, 47.2, "precision", ha="center")
    page.save("fig8_coverage")


if __name__ == "__main__":
    main()
