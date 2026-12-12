"""Figure (one column): EW-F on OV-MERD+ against latency per clip on two T4 GPUs, every label-free decoder of the cost table.
Latency: data/v18_cost.json (notebook 34, 48 clips, one clip per request, caches reset; explore/ovmer/v18_report_2026-12-12.md).
EW-F: data/v16_7B.json (Table A); CONSTRUCT at N = 4 and 8: mean over 20 subsets of the 16 answers (explore/ovmer/v12_budget.py).
AffectGPT-RL: notebook 31 (2.29 s, published EW-F 68.05). MiniCPM-o-2.6 points are drawn once data/v16_MC.json exists. Aggregate only.
Usage: python fig_tradeoff.py --out fig_tradeoff
"""
import argparse, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BLUE, GREY, PURP, ORNG = "#0072B2", "#8A8A8A", "#CC79A7", "#E69F00"
SUBSET_EWF = {"O7": {4: 66.51, 8: 68.19}}  # v12_budget.py, OV-MERD+, Omni-7B


def series(b, cost, ew):
    lat = cost[b]["latency"]
    con = [(lat[f"CONSTRUCT N={n}"], SUBSET_EWF.get(b, {}).get(n) if n < 16 else ew["CONSTRUCT"], n) for n in (4, 8, 16)]
    con = [c for c in con if c[1] is not None]
    others = [(lat["Greedy"], ew["GREEDY"], "Greedy"), (lat["MBR"], ew["MBR"], "MBR"), (lat["USC-text"], ew["USC-text"], "USC-text"),
              (lat["USC-self"], ew["USC-self"], "USC-self")]
    return con, others


def main(a):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Nimbus Roman", "Times New Roman", "Times", "DejaVu Serif"],
                         "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 7, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    cost = json.load(open("data/v18_cost.json"))
    ews = {"O7": json.load(open("data/v16_7B.json"))["OV-MERD+"]["ew"]}
    if os.path.exists("data/v16_MC.json"):
        ews["MC"] = json.load(open("data/v16_MC.json"))["OV-MERD+"]["ew"]
    fig, ax = plt.subplots(figsize=(3.03, 2.15))
    for b, mk, alpha, lab in (("O7", "*", 1.0, "Omni-7B"), ("MC", "P", 0.85, "MiniCPM-o")):
        if b not in ews or b not in cost:
            continue
        con, others = series(b, cost, ews[b])
        ax.plot([c[0] for c in con], [c[1] for c in con], color=BLUE, lw=1.6, marker=mk, ms=8 if mk == "*" else 5, mec="black", mew=0.5,
                alpha=alpha, label=f"CONSTRUCT, {lab}")
        for x, y, n in con:
            ax.annotate(f"N={n}", (x, y), textcoords="offset points", xytext=(-22, 3) if n < 16 else (-8, 7), fontsize=6.5, color=BLUE)
        for x, y, name in others:
            ax.scatter([x], [y], marker="o" if name != "Greedy" else "s", s=20, color=GREY, edgecolor="black", lw=0.4, zorder=5, alpha=alpha)
            ax.annotate(name, (x, y), textcoords="offset points", xytext=(3, -9), fontsize=6.5, color="#555555")
    ax.scatter([2.29], [68.05], marker="^", s=36, color=PURP, edgecolor="black", lw=0.5, zorder=5, label="AffectGPT-RL (SFT + RL)")
    ax.axhline(68.05, color=PURP, ls=(0, (4, 3)), lw=0.8, alpha=0.7)
    ax.set_xlabel("Latency per clip on two T4 GPUs (s)"); ax.set_ylabel("EW-F on OV-MERD+")
    ax.set_xlim(0, 35); ax.set_ylim(58.0, 69.8)
    ax.grid(axis="y", color="#E3E3E3", lw=0.6); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower center", frameon=False, handlelength=1.6, ncol=2, bbox_to_anchor=(0.45, 1.0), columnspacing=0.8)
    fig.tight_layout(pad=0.3)
    fig.savefig(a.out + ".pdf"); fig.savefig(a.out + ".png", dpi=300)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); main(ap.parse_args())
