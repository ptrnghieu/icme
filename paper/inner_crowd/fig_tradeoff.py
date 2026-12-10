"""Figure (one column): EW-F on OV-MERD+ against latency per clip, Qwen2.5-Omni-7B on two T4 GPUs (vLLM 0.34) and the released
AffectGPT-RL on the same GPUs (official inference loop). Aggregate numbers only.
Latency per clip = media reading + generation of N answers in one request (prefill shared) + per-clip label extraction:
  explore/ovmer/v11_report_2026-12-10.md (notebook 30, 48 OV-MERD+ clips, single-clip requests B=1, caches reset before every call);
  AffectGPT-RL: explore/ovmer/v13_report_2026-12-10.md (notebook 31; load + encode + generate + extraction = 2.29 s).
MBR needs the greedy answer as well, so its latency adds the greedy request (sequential).
EW-F: CONSTRUCT / MBR by N from explore/ovmer/v12_budget.py (7B, OV-MERD+); greedy 61.89; AffectGPT-RL 68.05 (published; our run 67.96).
Usage: python fig_tradeoff.py --out fig_tradeoff
"""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

MEDIA = 0.53
GEN = {1: 13.61, 2: 15.15, 4: 16.38, 8: 17.85, 16: 19.39}      # s/clip, B=1, 7B, two T4
EXT = {1: 0.53, 2: 0.70, 4: 0.99, 8: 1.41, 16: 2.31}
GREEDY_LAT = MEDIA + 12.94 + 0.49
CON = {1: 59.75, 2: 64.85, 4: 66.51, 8: 68.19, 16: 68.52}
MBR = {1: 60.00, 2: 61.18, 4: 65.19, 8: 66.82, 16: 68.21}
BLUE, GREY, PURP = "#0072B2", "#8A8A8A", "#CC79A7"


def main(a):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 7.5, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(3.03, 2.1))
    lat = {n: MEDIA + GEN[n] + EXT[n] for n in GEN}
    ax.plot([lat[n] + GREEDY_LAT - MEDIA for n in GEN], [MBR[n] for n in GEN], color=GREY, ls=":", lw=1.0, marker="o", ms=3, mfc="white",
            label="MBR (N answers + greedy)")
    ax.plot([lat[n] for n in GEN], [CON[n] for n in GEN], color=BLUE, lw=1.8, marker="*", ms=9, mec="black", mew=0.5, label="CONSTRUCT")
    off = {1: (-24, -2), 2: (-24, -2), 4: (-24, -2), 8: (-26, 3), 16: (3, 5)}
    for n in GEN:
        ax.annotate(f"N={n}", (lat[n], CON[n]), textcoords="offset points", xytext=off[n], fontsize=7, color=BLUE)
    ax.scatter([GREEDY_LAT], [61.89], marker="s", s=28, color=GREY, edgecolor="black", lw=0.5, zorder=5, label="Greedy (same backbone)")
    ax.scatter([2.29], [68.05], marker="^", s=40, color=PURP, edgecolor="black", lw=0.5, zorder=5, label="AffectGPT-RL (SFT + RL)")
    ax.axhline(68.05, color=PURP, ls=(0, (4, 3)), lw=0.8, alpha=0.7)
    ax.set_xlabel("Latency per clip on two T4 GPUs (s)")
    ax.set_ylabel("EW-F on OV-MERD+")
    ax.set_xlim(0, 39); ax.set_ylim(58.5, 69.8)
    ax.grid(axis="y", color="#E3E3E3", lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower center", frameon=False, handlelength=1.6, ncol=2, bbox_to_anchor=(0.45, 1.0), columnspacing=0.8, fontsize=7)
    fig.tight_layout(pad=0.3)
    fig.savefig(a.out + ".pdf"); fig.savefig(a.out + ".png", dpi=300)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); main(ap.parse_args())
