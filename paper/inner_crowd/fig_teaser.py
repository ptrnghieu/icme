"""Figure 1 (teaser, one column, top right of page 1), modelled on Figure 1 of Mei et al. (ACL 2026, GDWM): one result plot.
Main comparison: frozen Qwen2.5-Omni-7B with CONSTRUCT, as the inner crowd grows (N = 1..16 sampled answers), against trained
OV-MER models that answer once. MBR (7B, select one answer) dotted; CONSTRUCT with the 3B backbone as a thin line.
Numbers (aggregate, OV-MERD+, EW-F):
  7B CONSTRUCT and MBR by N: explore/ovmer/v9b_report_7b_2026-12-08.md (v5_crowd.py on Omni-7B; N = 16: 68.52 / 68.21);
  3B CONSTRUCT by N: explore/ovmer/v6_report_addendum2_2026-12-06.md (N = 16: 67.65);
  AffectGPT (SFT) 62.52 and AffectGPT-RL 68.05: arXiv 2605.06126, Table 3 (audio + video + text) [Table 4: 68.05 +- 0.33 over runs];
  MER-R1 removed from all figures and tables (user, 2026-12-07: preprint, no code). Labels give the training recipe only.
Colours: Okabe-Ito (colour-blind safe); every series also differs by marker. Font: Times, >= 8 pt at column width.
Usage: python fig_teaser.py --out fig_teaser
"""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

N = [1, 2, 4, 8, 16]
U0 = [59.92, 64.76, 66.90, 68.15, 68.52]      # 7B
MBR = [59.82, 61.51, 65.44, 67.06, 68.21]     # 7B
U03 = [58.2, 63.3, 65.5, 66.8, 67.65]         # 3B
AGPT, AGRL = 62.52, 68.05
BLUE, VERM, PURP, GREY = "#0072B2", "#D55E00", "#CC79A7", "#7A7A7A"


def main(a):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 8, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(3.03, 2.5))
    x = list(range(len(N)))
    # trained models: answer once; dashed guide lines across
    for y, col, mk, lab, sub in ((AGRL, PURP, "^", "AffectGPT-RL", "SFT + RL"),
                                 (AGPT, GREY, "s", "AffectGPT", "SFT")):
        ax.axhline(y, color=col, ls=(0, (4, 3)), lw=0.9, alpha=0.8, zorder=1)
        ax.scatter([0], [y], marker=mk, s=42, color=col, edgecolor="black", lw=0.5, zorder=4)
        if lab == "AffectGPT":
            ax.text(4.25, y - 0.3, f"{lab} ({sub})", color="#555555", fontsize=8, va="top", ha="right")
        else:
            ax.text(0.14, y + 0.25, f"{lab} ({sub})", color=col, fontsize=8, va="bottom")
    ax.plot(x, MBR, color="#9A9A9A", ls=":", lw=1.0, marker="o", ms=3, mfc="white", zorder=2)
    ax.text(2.05, MBR[2] - 0.45, "MBR (7B)", color="#7A7A7A", fontsize=8, va="top", ha="left")
    ax.plot(x, U03, color=BLUE, ls="-", lw=0.9, alpha=0.45, marker="o", ms=3, zorder=3)
    ax.text(4.12, U03[-1] - 0.35, "3B", color=BLUE, alpha=0.7, fontsize=8, va="top", ha="right")
    ax.plot(x, U0, color=BLUE, ls="-", lw=2.0, marker="*", ms=11, mec="black", mew=0.6, zorder=5)
    ax.text(1.95, 67.35, "CONSTRUCT (7B)", color=BLUE, fontsize=8.5, fontweight="bold", va="center", ha="right")
    ax.set_xticks(x); ax.set_xticklabels([str(n) for n in N])
    ax.set_xlabel("Size of the inner crowd (sampled answers $N$)")
    ax.set_ylabel("EW-F on OV-MERD+")
    ax.set_ylim(57, 69.6); ax.set_xlim(-0.3, 4.3)
    ax.grid(axis="y", color="#E3E3E3", lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout(pad=0.3)
    fig.savefig(a.out + ".pdf"); fig.savefig(a.out + ".png", dpi=300)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); main(ap.parse_args())
