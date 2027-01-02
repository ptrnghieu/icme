"""Sizes, fonts, colors and markers shared by the figures."""

import json
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parent.parent
RESULTS = Path(os.environ.get("RESULTS", ROOT / "results"))
OUT = Path(os.environ.get("FIGURES", ROOT / "figures" / "pdf"))

NAVY, GREEN, ORANGE, RED, DARK = "#2F4B6E", "#5B9A8B", "#D9A54F", "#A8505A", "#333333"
MODELS = ("omni7b", "minicpmo", "gemma4")
MODEL_NAMES = ("Qwen2.5-Omni-7B", "MiniCPM-o-2.6", "Gemma 4 E4B")
OPEN_VOCABULARY = ("MER25", "MER26", "OV")
BENCHMARKS = OPEN_VOCABULARY + ("EmoS",)
LONG_NAMES = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD")
DOTTED = (0, (1, 1.6))

AXES = {
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.7,
    "axes.edgecolor": DARK,
    "xtick.major.width": 0.7,
    "ytick.major.width": 0.7,
    "xtick.major.size": 2.3,
    "ytick.major.size": 2.3,
    "axes.labelpad": 1.5,
    "xtick.major.pad": 2,
    "ytick.major.pad": 2,
}
plt.rcParams.update(
    {
        "font.family": "STIXGeneral",
        "mathtext.fontset": "stix",
        "font.size": 8,
        "pdf.fonttype": 42,
        "lines.dash_capstyle": "butt",
    }
)


def results(name):
    return json.loads((RESULTS / f"{name}.json").read_text())


def tint(color, a=0.42):
    rgb = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(a * x + 1 - a for x in rgb)


def face(model, color):
    return (color, "white", tint(color))[model]


def bar(ax, x, value, width, model, color):
    ax.bar(x, value, width, facecolor=face(model, color), edgecolor=color, linewidth=0.9, zorder=2)


def dot(ax, x, y, model, color, marker="o", size=4.2, zorder=4):
    ax.plot(x, y, marker, ms=size, mfc=face(model, color), mec=color, mew=0.9, zorder=zorder, clip_on=False)


def error(ax, x, value, low, high):
    ax.errorbar(
        x, value, [[value - low], [high - value]], color=DARK, lw=0.9, capsize=1.7, capthick=0.9, zorder=3
    )


def canvas(width, height):
    """Figure of width x height points, and a function that adds axes in points."""
    fig = plt.figure(figsize=(width / 72, height / 72))
    return fig, lambda x, y, w, h: fig.add_axes([x / width, y / height, w / width, h / height])


def title(fig, ax, letter, text, y=0.012, x=None):
    if x is None:
        box = ax.get_position()
        x = (box.x0 + box.x1) / 2
    fig.text(x, y, f"$\\bf{{({letter})}}$ {text}", ha="center", va="bottom", fontsize=8.5)


def model_handles(kind):
    fills = ("black", "white", "#B8B8B8")
    if kind == "bar":
        return [Patch(facecolor=f, edgecolor="black", lw=0.9) for f in fills]
    return [Line2D([], [], marker="o", ls="", ms=4.6, mfc=f, mec="black", mew=0.9) for f in fills]


def legend(fig, handles, labels, x, y=1.03, loc="upper center", handle=0.8, spacing=1.8, pad=0.5):
    fig.legend(
        handles=handles,
        labels=labels,
        ncol=len(labels),
        loc=loc,
        bbox_to_anchor=(x, y),
        frameon=False,
        handlelength=handle,
        handleheight=0.8,
        handletextpad=0.4,
        columnspacing=spacing,
        fontsize=8.5,
        borderaxespad=pad,
    )


def log_rate_axis(ax, limits):
    ax.set_xscale("log")
    ax.minorticks_off()
    ax.set(xlim=limits, xticks=(0.25, 0.5, 1, 2, 4), xlabel="Rate $\\lambda$")
    ax.set_xticklabels(["¼", "½", "1", "2", "4"])


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf")
    plt.close(fig)
    print("wrote", OUT / f"{name}.pdf")
