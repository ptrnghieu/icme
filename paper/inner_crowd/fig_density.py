"""Figure (density section, one column, two panels): the hyperparameter each method selects on the evaluated set, against reference density.
(a) recall weight lambda of BALANCE (explore/ovmer/v40_balance_paper.py, word-level thinning), (b) tau of the MultiMER rule. Lines: MER2025-FG references thinned to at most k words (k = 1..6, mean
over 20 draws; explore/ovmer/v17_density.py). Markers: the four sets (explore/ovmer/v16_tables.py, Table B). Qwen2.5-Omni-7B only. Aggregate numbers only.
Usage: python fig_density.py --out fig_density
"""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

THIN_X = [1.00, 2.00, 2.99, 3.94, 4.78, 5.41]
THIN = {"7B": {"beta": [0.93, 1.17, 1.66, 1.76, 1.96, 2.00], "tau": [0.475, 0.333, 0.278, 0.235, 0.178, 0.120]},
        "3B": {"beta": [0.81, 0.90, 1.01, 1.22, 1.34, 1.68], "tau": [0.443, 0.280, 0.223, 0.185, 0.160, 0.150]}}
NAT_X = {"MER2025-FG": 6.23, "MER2026-FG": 5.07, "OV-MERD+": 3.84, "EmoS-MELD": 1.31}
NAT = {"7B": {"beta": {"MER2025-FG": 2.0, "MER2026-FG": 1.5, "OV-MERD+": 1.5, "EmoS-MELD": 0.8},
              "tau": {"MER2025-FG": 0.10, "MER2026-FG": 0.25, "OV-MERD+": 0.35, "EmoS-MELD": 0.45}},
       "3B": {"beta": {"MER2025-FG": 2.0, "MER2026-FG": 1.5, "OV-MERD+": 1.5, "EmoS-MELD": 0.7},
              "tau": {"MER2025-FG": 0.15, "MER2026-FG": 0.30, "OV-MERD+": 0.35, "EmoS-MELD": 0.35}}}
SHORT = {"MER2025-FG": "MER25", "MER2026-FG": "MER26", "OV-MERD+": "OV", "EmoS-MELD": "EmoS"}
BLUE, VERM = "#0072B2", "#D55E00"


def main(a):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                         "legend.fontsize": 7, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    fig, axes = plt.subplots(1, 2, figsize=(3.03, 1.85))
    for ax, key, lab, title in ((axes[0], "beta", r"selected $\lambda$", r"(a) BALANCE-$\lambda$"), (axes[1], "tau", r"selected $\tau$", "(b) MultiMER")):
        for bb, lw, alpha, mk in (("7B", 1.6, 1.0, "D"),):  # main backbone only (user, 2026-12-12)
            ax.plot(THIN_X, THIN[bb][key], color=BLUE, lw=lw, alpha=alpha, marker="o", ms=2.2 if bb == "3B" else 3,
                    label="MER2025-FG thinned" if key == "beta" else None)
            xs = [NAT_X[d] for d in NAT_X]; ys = [NAT[bb][key][d] for d in NAT_X]
            ax.scatter(xs, ys, marker=mk, s=22 if bb == "7B" else 16, color=VERM, edgecolor="black", lw=0.5, alpha=alpha, zorder=5,
                       label="four benchmarks" if key == "beta" else None)
        if key == "tau":
            for d in NAT_X:
                y = NAT["7B"][key][d]
                ax.annotate(SHORT[d], (NAT_X[d], y), xytext=(3, 3), textcoords="offset points", fontsize=6.5)
        ax.set_title(title, fontsize=8, pad=3); ax.set_xlabel("Words per reference", fontsize=7.5); ax.set_ylabel(lab, fontsize=7.5, labelpad=1)
        ax.set_xlim(0.5, 6.8); ax.grid(color="#E6E6E6", lw=0.5); ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].set_ylim(0.6, 2.5); axes[1].set_ylim(0.05, 0.52)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.02), handlelength=1.3, columnspacing=1.0)
    fig.tight_layout(pad=0.25, rect=(0, 0, 1, 0.83), w_pad=0.6)
    fig.savefig(a.out + ".pdf"); fig.savefig(a.out + ".png", dpi=300)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); main(ap.parse_args())
