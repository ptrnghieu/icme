"""Figures for RQ1 and RQ2 (one column each, two panels), Qwen2.5-Omni-7B.
Data: data/crowd_7b.json, aggregate output of explore/ovmer/v9_extra.py (addendum 6; reliability bins, entropy and diversity
quintiles). Same visual style as fig_teaser.py and fig_density.py (Times, Okabe-Ito colours, >= 8 pt).
Usage: python fig_crowd.py --data data/crowd_7b.json --out_rq1 fig_rq1 --out_rq2 fig_rq2
"""
import argparse, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SETS = [("MER2025-FG", "MER2025-FG", "#999999", "s", "--"), ("OV-MERD+", "OV-MERD+", "#0072B2", "o", "-"),
        ("EmoS-MELD", "EmoS-MELD", "#D55E00", "D", "-")]


def style():
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 7.5, "axes.linewidth": 0.8, "pdf.fonttype": 42,
                         "axes.spines.top": False, "axes.spines.right": False})


def main(a):
    style(); d = json.load(open(a.data)); q = [1, 2, 3, 4, 5]
    # RQ1: reliability of group frequency and accuracy by crowd entropy
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(3.15, 1.75), gridspec_kw={"wspace": 0.42})
    ax1.plot([0, 1], [0, 1], color="#bbbbbb", lw=0.8, ls=":")
    for key, name, col, mk, ls in SETS:
        rel = [r for r in d[key]["reliability"] if r[1] > 0]
        ax1.plot([r[2] for r in rel], [r[3] for r in rel], color=col, marker=mk, ms=2.6, lw=1.2, ls=ls, label=name)
        ax2.plot(q, [100 * x for x in d[key]["fc_by_entropy_q"]], color=col, marker=mk, ms=2.6, lw=1.2, ls=ls)
    ax1.set_xlabel("Group frequency in crowd"); ax1.set_ylabel("Share correct")
    ax1.set_xlim(0, 1); ax1.set_ylim(0, 1); ax1.set_xticks([0, .5, 1]); ax1.set_yticks([0, .5, 1])
    ax2.set_xlabel("Crowd entropy (quintile)"); ax2.set_ylabel("Per-clip EW-F"); ax2.set_xticks(q)
    ax2.set_xticklabels(["low", "", "", "", "high"])
    ax1.set_title("(a) calibration", fontsize=8, loc="left"); ax2.set_title("(b) uncertainty", fontsize=8, loc="left")
    fig.legend(*ax1.get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.10), handlelength=1.6)
    fig.savefig(a.out_rq1 + ".pdf", bbox_inches="tight", pad_inches=0.02); fig.savefig(a.out_rq1 + ".png", dpi=300, bbox_inches="tight"); plt.close(fig)
    # RQ2: novelty and gain over MBR by crowd diversity
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(3.15, 1.75), gridspec_kw={"wspace": 0.45})
    for key, name, col, mk, ls in SETS:
        ax1.plot(q, [100 * x for x in d[key]["novel_by_div_q"]], color=col, marker=mk, ms=2.6, lw=1.2, ls=ls, label=name)
        ax2.plot(q, [100 * x for x in d[key]["gain_by_div_q"]], color=col, marker=mk, ms=2.6, lw=1.2, ls=ls)
    ax2.axhline(0, color="#bbbbbb", lw=0.8)
    for ax in (ax1, ax2):
        ax.set_xticks(q); ax.set_xticklabels(["low", "", "", "", "high"]); ax.set_xlabel("Crowd diversity (quintile)")
    ax1.set_ylabel("Novel clips (%)"); ax2.set_ylabel("Gain over MBR (per clip)")
    ax1.set_title("(a) new sets", fontsize=8, loc="left"); ax2.set_title("(b) gain", fontsize=8, loc="left")
    fig.legend(*ax1.get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.10), handlelength=1.6)
    fig.savefig(a.out_rq2 + ".pdf", bbox_inches="tight", pad_inches=0.02); fig.savefig(a.out_rq2 + ".png", dpi=300, bbox_inches="tight"); plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("data", "out_rq1", "out_rq2"):
        ap.add_argument("--" + x)
    main(ap.parse_args())
