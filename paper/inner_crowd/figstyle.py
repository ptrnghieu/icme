"""House style for the data figures of the F1 paper (Figures 2-3 and appendix plots).
Follows the conventions documented in github.com/ChenLiu-1996/figures4papers (CC BY-NC 4.0; conventions only, own code):
sans-serif text, top/right spines off, frameless legends, few lines per axis, blue = proposed method, red = baselines,
neutral grey = reference lines; vector PDF export. Sizes are set for a figure printed at ACL column width (7.7 cm) or
text width (16 cm), so fonts stay 7-9 pt after placement.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

PALETTE = {
    "ours": "#0F4D92", "ours_light": "#3775BA",
    "base_strong": "#B64342", "base_mid": "#E9A6A1", "base_light": "#F6CFCB",
    "alt_green": "#8BCF8B", "alt_teal": "#42949E", "alt_violet": "#9A4D8E",
    "neutral": "#CFCECE", "neutral_dark": "#767676", "ink": "#272727", "highlight": "#FFD700",
}
# fixed colour per decision rule, so every figure uses the same mapping
RULE_COLORS = {"U0": PALETTE["ours"], "MBR": PALETTE["base_strong"], "USC-self": PALETTE["base_mid"],
               "USC-text": PALETTE["alt_violet"], "VOTE": PALETTE["alt_teal"], "TOPK": PALETTE["alt_green"],
               "GREEDY": PALETTE["neutral_dark"], "U2m3": PALETTE["highlight"]}
COLUMN_W, TEXT_W = 3.03, 6.30  # inches (ACL column 7.7 cm, text 16 cm)


def apply(font_size=8):
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "Arial", "Nimbus Sans", "TeX Gyre Heros", "DejaVu Sans"],
        "font.size": font_size, "axes.labelsize": font_size, "axes.titlesize": font_size + 1,
        "xtick.labelsize": font_size - 1, "ytick.labelsize": font_size - 1, "legend.fontsize": font_size - 1,
        "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.9,
        "xtick.major.width": 0.9, "ytick.major.width": 0.9, "lines.linewidth": 1.6, "lines.markersize": 4,
        "legend.frameon": False, "axes.edgecolor": PALETTE["ink"], "text.color": PALETTE["ink"],
        "axes.labelcolor": PALETTE["ink"], "xtick.color": PALETTE["ink"], "ytick.color": PALETTE["ink"],
        "pdf.fonttype": 42, "svg.fonttype": "none", "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    })


def save(fig, path_no_ext):
    """Vector PDF for the paper, PNG (300 dpi) for previews."""
    fig.savefig(path_no_ext + ".pdf"); fig.savefig(path_no_ext + ".png")
    plt.close(fig)
