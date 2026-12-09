"""Figure (RQ3, one column): effect of reference density on the decoder tuned on the development set.
y = EW-F of U2m3 (recall-oriented scoring tuned on dev) minus EW-F of CONSTRUCT (U0), for Qwen2.5-Omni-7B (main) and 3B.
Controlled: dev references thinned to at most k words (20 random draws): 3B explore/f1rq/e5_density_dev_2026-12-06.md;
7B explore/ovmer/v9b_report_7b_2026-12-08.md (e5_density.py on Omni-7B).
Natural points: 3B explore/ovmer/v2_report_2026-12-06.md; 7B explore/ovmer/v8_report_prereg2_2026-12-08.md;
MER2026-FG and E3mo (both backbones) explore/ovmer/v10_report_prereg3_2026-12-09.md. Aggregate only.
Usage: python fig_density.py --out fig_density
"""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

CX = [1.00, 2.00, 2.99, 3.94, 4.78, 5.41, 6.23]
CY7 = [-0.75, -0.08, 0.85, 2.14, 2.88, 3.45, 4.09]
CY3 = [-1.31, -0.61, 0.47, 1.68, 2.60, 3.22, 3.88]
NAT7 = [("MER2025-FG", 6.23, 4.09, None, None), ("OV-MERD+", 3.84, 1.20, -0.14, 2.58), ("EmoS-MELD", 1.31, -3.85, -4.66, -3.04),
        ("MER2026-FG", 5.07, 2.11, 1.07, 3.15), ("E$^3$mo", 4.47, 3.29, 2.25, 4.35)]
NAT3 = [("MER2025-FG", 6.23, 3.88, None, None), ("OV-MERD+", 3.84, 0.53, -0.80, 1.89), ("EmoS-MELD", 1.31, -4.03, -4.85, -3.19),
        ("MER2026-FG", 5.07, 0.59, -0.41, 1.64), ("E$^3$mo", 4.47, 3.84, 2.61, 5.00)]
BLUE, VERM = "#0072B2", "#D55E00"


def main(a):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 7.5, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(3.03, 2.1))
    ax.axhline(0, color="#999999", lw=0.8)
    ax.plot(CX, CY3, color=BLUE, lw=0.9, alpha=0.45, marker="o", ms=2.5, label="dev thinned, 3B")
    ax.plot(CX, CY7, color=BLUE, lw=1.7, marker="o", ms=3.5, label="dev thinned, 7B")
    for nat, dx, mk, alpha, lab in ((NAT3, 0.09, "o", 0.5, "benchmarks, 3B"), (NAT7, -0.09, "D", 1.0, "benchmarks, 7B")):
        for i, (name, x, y, lo, hi) in enumerate(nat):
            if lo is not None:
                ax.errorbar([x + dx], [y], yerr=[[y - lo], [hi - y]], fmt="none", ecolor=VERM, elinewidth=1, capsize=2.2, alpha=alpha)
            ax.scatter([x + dx], [y], marker=mk, s=26, color=VERM, edgecolor="black", lw=0.5, zorder=5, alpha=alpha, label=lab if i == 1 else None)
    for name, x, y, ha, dx, dy in (("MER2025-FG", 6.23, 4.09, "right", -0.1, 0.75), ("OV-MERD+", 3.84, 1.2, "right", -0.3, 0.35),
                                   ("EmoS-MELD", 1.31, -3.85, "left", 0.22, 0.0), ("MER2026-FG", 5.07, 2.11, "left", 0.2, -0.75),
                                   ("E$^3$mo", 4.47, 3.29, "right", -0.25, 0.55)):
        ax.text(x + dx, y + dy, name, fontsize=7.5, ha=ha, va="center")
    ax.set_xlabel("Words per reference")
    ax.set_ylabel("EW-F: dev-tuned $-$ CONSTRUCT")
    ax.set_xlim(0.6, 6.8); ax.set_ylim(-5.3, 5.4)
    ax.grid(axis="y", color="#E3E3E3", lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower right", frameon=False, ncol=1, handlelength=1.4)
    fig.tight_layout(pad=0.3)
    fig.savefig(a.out + ".pdf"); fig.savefig(a.out + ".png", dpi=300)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); main(ap.parse_args())
