"""Figure 1 (teaser, one column, top right of page 1), modelled on Figure 1 of Mei et al. (ACL 2026, GDWM): one result plot that
carries the paper's message. EW-F on OV-MERD+ against the size N of the inner crowd (number of sampled answers), for CONSTRUCT
(build a new set) and MBR (select one answer), with greedy decoding and RL-trained models as reference levels.
All numbers are aggregate test results already reported in the repo (no per-clip data):
  U0 / MBR by N: explore/ovmer/v6_report_addendum2_2026-12-06.md (OV-MERD+ column); GREEDY: explore/ovmer/v2_report_2026-12-06.md;
  AffectGPT-R1 68.39 and MER-R1 70.68 as published (ideas/F1_experiment_plan_2026-12-06.md).
Colours: Okabe-Ito (colour-blind safe); every series also differs by marker and line style. Font: Times, 8 pt at column width.
Usage: python fig_teaser.py --out fig_teaser   (writes fig_teaser.pdf and fig_teaser.png)
"""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

N = [1, 2, 4, 8, 16]
U0 = [58.2, 63.3, 65.5, 66.8, 67.7]
MBR = [58.2, 60.2, 63.7, 65.5, 66.6]
GREEDY, AGR1, MERR1 = 62.16, 68.39, 70.68
BLUE, VERM, GREY, GREEN = "#0072B2", "#D55E00", "#666666", "#009E73"


def main(a):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 7.5, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(3.03, 2.45))
    x = range(len(N))
    ax.axhspan(AGR1, MERR1, color=GREEN, alpha=0.10, lw=0)
    ax.text(0.05, (AGR1 + MERR1) / 2, "RL-trained MLLMs", color="#00704F", va="center", fontsize=8)
    ax.axhline(GREEDY, color=GREY, ls=":", lw=1.2)
    ax.text(4.08, GREEDY - 0.45, "greedy", color=GREY, ha="right", va="top", fontsize=8)
    ax.plot(x, MBR, color=VERM, ls="--", lw=1.4, marker="o", ms=5, mfc="white", mew=1.3, label="MBR (select one answer)", zorder=3)
    ax.plot(x, U0, color=BLUE, ls="-", lw=1.8, marker="*", ms=10, mec="black", mew=0.6, label="CONSTRUCT (ours)", zorder=4)
    ax.annotate("", xy=(3, U0[3]), xytext=(4, MBR[4]), arrowprops=dict(arrowstyle="->", color="black", lw=0.9,
                connectionstyle="arc3,rad=-0.35"))
    ax.text(3.5, 64.55, "same score with\nhalf the answers", ha="center", va="top", fontsize=8)
    ax.set_xticks(list(x)); ax.set_xticklabels([str(n) for n in N])
    ax.set_xlabel("Size of the inner crowd (sampled answers $N$)")
    ax.set_ylabel("EW-F on OV-MERD+")
    ax.set_ylim(57, 71.2); ax.set_xlim(-0.25, 4.25)
    ax.grid(axis="both", color="#DDDDDD", lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower right", frameon=True, edgecolor="#999999", fancybox=False, borderpad=0.5)
    ax.set_title("One frozen 3B MLLM, no training", fontsize=8.5)
    fig.tight_layout(pad=0.3)
    fig.savefig(a.out + ".pdf"); fig.savefig(a.out + ".png", dpi=300)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); main(ap.parse_args())
