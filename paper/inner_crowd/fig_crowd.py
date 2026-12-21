"""Figures for RQ1 and RQ2 (full width, one small panel per dataset, one row), Qwen2.5-Omni-7B by default.
Data: data/crowd_7b.json, aggregate output of explore/ovmer/v9_extra.py (addendum 6 for MER2025-FG, OV-MERD+, EmoS-MELD;
2026-12-09 run with --sets for MER2026-FG and E3mo of prereg 3, descriptive). Same visual style as fig_teaser.py and
fig_density.py (Times, Okabe-Ito colours, >= 7.5 pt).
  fig_rq1         : reliability of wheel-1 group frequency (share of candidate words whose group is in the reference), with
                    AUROC of group vs exact-word frequency and ECE printed in each panel.
  fig_rq1_entropy : per-clip EW-F of the decoder (BALANCE from 2026-12-21, data/crowd_7b_balance.json) by quintile of crowd entropy (appendix).
  fig_rq2         : bars = share of novel clips, line = per-clip EW-F gain of the decoder (BALANCE) over MBR, by crowd-diversity quintile.
Usage: python fig_crowd.py --data data/crowd_7b.json --out_rq1 fig_rq1 --out_rq2 fig_rq2 --out_ent fig_rq1_entropy
"""
import argparse, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SETS = [("MER2025-FG", "MER2025-FG", 6.2), ("MER2026-FG", "MER2026-FG", 5.1), ("OV-MERD+", "OV-MERD+", 3.8),
        ("EmoS-MELD", "EmoS-MELD", 1.3)]  # densest to sparsest, as in the tables  # E3mo removed 2026-12-09 (user)
BLUE, VERM, SKY, GREY = "#0072B2", "#D55E00", "#56B4E9", "#BBBBBB"
Q = [1, 2, 3, 4, 5]


def style():
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                         "legend.fontsize": 7.5, "axes.linewidth": 0.8, "pdf.fonttype": 42,
                         "axes.spines.top": False, "axes.spines.right": False})


def row(n=4, h=1.5, wspace=0.28):
    return plt.subplots(1, n, figsize=(6.3, h), gridspec_kw={"wspace": wspace})


def title(ax, name, dens):
    ax.set_title(f"{name}\n{dens:.1f} words/ref", fontsize=8, linespacing=1.1)


def save(fig, out):
    fig.savefig(out + ".pdf", bbox_inches="tight", pad_inches=0.02); fig.savefig(out + ".png", dpi=300, bbox_inches="tight"); plt.close(fig)


def main(a):
    style(); d = json.load(open(a.data))
    # RQ1: calibration of group frequency, one panel per dataset
    fig, axs = row()
    for i, (ax, (key, name, dens)) in enumerate(zip(axs, SETS)):
        r = d[key]; rel = [x for x in r["reliability"] if x[1] > 0]
        ax.plot([0, 1], [0, 1], color=GREY, lw=0.8, ls=":")
        ax.plot([x[2] for x in rel], [x[3] for x in rel], color=BLUE, marker="o", ms=2.6, lw=1.3)
        ax.text(0.04, 0.97, f"AUROC {r['auroc_group']:.2f}\n(word {r['auroc_word']:.2f})\nECE {r['ece']:.2f}",
                transform=ax.transAxes, fontsize=7, va="top", ha="left", linespacing=1.15)
        ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xticks([0, .5, 1]); ax.set_yticks([0, .5, 1])
        ax.set_xticklabels(["0", ".5", "1"]); ax.set_yticklabels(["0", ".5", "1"] if i == 0 else [])
        title(ax, name, dens)
    axs[0].set_ylabel("Share correct")
    fig.supxlabel("Group frequency in the inner crowd", fontsize=8, y=-0.10)
    save(fig, a.out_rq1)
    # RQ1 (appendix): per-clip EW-F of CONSTRUCT by crowd-entropy quintile
    if a.out_ent:
        fig, axs = plt.subplots(2, 2, figsize=(3.1, 2.9), gridspec_kw={"wspace": 0.12, "hspace": 0.75})  # one column (appendix)
        for i, (ax, (key, name, dens)) in enumerate(zip(axs.flat, SETS)):
            ax.plot(Q, [100 * x for x in d[key]["fc_by_entropy_q"]], color=BLUE, marker="o", ms=2.6, lw=1.3)
            ax.set_ylim(30, 85); ax.set_xticks(Q); ax.set_xticklabels(["low", "", "", "", "high"])
            if i % 2:
                ax.set_yticklabels([])
            title(ax, name, dens)
        for ax in axs[:, 0]:
            ax.set_ylabel("Per-clip EW-F")
        fig.supxlabel("Crowd entropy (quintile)", fontsize=8, y=-0.02)
        save(fig, a.out_ent)
    # RQ2: novel clips (bars) and gain over MBR (line) by crowd-diversity quintile
    fig, axs = row(wspace=0.55)
    for i, (ax, (key, name, dens)) in enumerate(zip(axs, SETS)):
        r = d[key]
        ax.bar(Q, [100 * x for x in r["novel_by_div_q"]], color=SKY, width=0.7, label="novel clips (%)")
        ax.set_ylim(0, 100); ax.set_xticks(Q); ax.set_xticklabels(["low", "", "", "", "high"])
        ax2 = ax.twinx(); ax2.spines["right"].set_visible(True); ax2.spines["top"].set_visible(False)
        ax2.axhline(0, color=GREY, lw=0.8)
        ax2.plot(Q, [100 * x for x in r["gain_by_div_q"]], color=VERM, marker="D", ms=2.6, lw=1.3, label="gain over MBR")
        ax2.set_ylim(-1.5, 5.5)
        if i:
            ax.set_yticklabels([])
        if i < len(SETS) - 1:
            ax2.set_yticklabels([])
        title(ax, name, dens)
        if i == 0:
            hs = ax.get_legend_handles_labels(); hs2 = ax2.get_legend_handles_labels()
    axs[0].set_ylabel("Novel clips (%)", color="#1f6f99")
    ax2.set_ylabel("Gain over MBR (EW-F pts)", color=VERM)
    fig.supxlabel("Crowd diversity (quintile)", fontsize=8, y=-0.10)
    fig.legend(hs[0] + hs2[0], hs[1] + hs2[1], loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.22), handlelength=1.6)
    save(fig, a.out_rq2)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("data", "out_rq1", "out_rq2", "out_ent"):
        ap.add_argument("--" + x)
    main(ap.parse_args())
