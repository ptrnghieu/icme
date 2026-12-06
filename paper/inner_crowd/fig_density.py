"""Figure 3 (RQ3, one column): effect of reference density on a decoder tuned on dev.
y = EW-F of U2m3 (the dev-tuned, recall-leaning variant of CONSTRUCT) minus EW-F of CONSTRUCT (U0).
Controlled: dev references thinned to at most k words (20 random draws), explore/f1rq/e5_density_dev_2026-12-06.md.
Natural: dev +3.88 (e5 table, 'all'), OV-MERD+ +0.53 [-0.80, +1.89] and EmoS-MELD-2 -4.03 [-4.85, -3.19] (pre-registered H3),
explore/ovmer/v2_report_2026-12-06.md. Aggregate numbers only. Okabe-Ito colours, Times >= 8 pt.
Usage: python fig_density.py --out fig_density
"""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

CX = [1.00, 2.00, 2.99, 3.94, 4.78, 5.41, 6.23]
CY = [-1.31, -0.61, 0.47, 1.68, 2.60, 3.22, 3.88]
NAT = [("MER2025-FG (dev)", 6.23, 3.88, None, None), ("OV-MERD+", 3.84, 0.53, -0.80, 1.89), ("EmoS-MELD-2", 1.31, -4.03, -4.85, -3.19)]
BLUE, VERM = "#0072B2", "#D55E00"


def main(a):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 8, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(3.03, 2.05))
    ax.axhline(0, color="#999999", lw=0.8)
    ax.plot(CX, CY, color=BLUE, lw=1.6, marker="o", ms=4, label="dev, references thinned")
    for i, (name, x, y, lo, hi) in enumerate(NAT):
        if lo is not None:
            ax.errorbar([x], [y], yerr=[[y - lo], [hi - y]], fmt="none", ecolor=VERM, elinewidth=1, capsize=2.5)
        ax.scatter([x], [y], marker="D", s=30, color=VERM, edgecolor="black", lw=0.5, zorder=5, label="test sets, natural" if i == 1 else None)
        if name.startswith("MER2025"):
            ax.text(x + 0.05, y - 0.75, "dev", fontsize=8, ha="center", va="top")
        else:
            ax.text(x + 0.15, y, name, fontsize=8, ha="left", va="center")
    ax.set_xlabel("Reference density (words per clip)")
    ax.set_ylabel("EW-F: tuned $-$ parameter-free")
    ax.set_xlim(0.6, 6.8); ax.set_ylim(-5.2, 5.0)
    ax.grid(axis="y", color="#E3E3E3", lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower right", frameon=False)
    fig.tight_layout(pad=0.3)
    fig.savefig(a.out + ".pdf"); fig.savefig(a.out + ".png", dpi=300)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); main(ap.parse_args())
