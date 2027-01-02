"""Gain of BALANCE over Clip-F and MBR with three model families; same layout, colors and font as the two-model figure of the paper. Aggregate numbers only.
Usage: python fig_gains_gemma.py CHECKS.json OUT.pdf   (CHECKS: output of explore/ovmer/v99_gemma_checks.py join, kept in data/gemma_checks_v99.json)"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
H = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(f"{H}/data/gemma_runs_v98.json")); K = json.load(open(sys.argv[1]))
plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .7, "axes.edgecolor": "#333333", "xtick.major.width": .7, "ytick.major.width": .7, "xtick.major.size": 2.3, "ytick.major.size": 2.3, "hatch.linewidth": .7, "pdf.fonttype": 42})
GR, OR, DK = "#5B9A8B", "#D9A54F", "#333333"; S = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"); N = ("MER25", "MER26", "OV", "EmoS")
# paired differences and 95% intervals of the first two models: Tables tab:ci and tab:emos
CF = [[(2.53, 2.06, 3.04), (1.38, .92, 1.86), (1.13, .62, 1.69), (.32, -.01, .65)], [(2.58, 2.09, 3.03), (1.12, .71, 1.53), (1.32, .76, 1.90), (.31, -.21, .85)], [G[s]["ci"]["BALANCE-CLIP-F"] for s in S]]
MB = [[(4.59, 3.94, 5.28), (3.00, 2.35, 3.67), (1.97, 1.24, 2.75), (1.04, .63, 1.46)], [(5.00, 4.36, 5.62), (3.64, 3.03, 4.23), (3.26, 2.50, 4.09), (1.22, .50, 1.88)], [G[s]["ci"]["BALANCE-MBR"] for s in S]]
avg = lambda a, b: sum(x - y for x, y in zip(a, b)) / 3  # noqa: E731
L2 = {"over Clip-F": [avg((46.35, 61.75, 54.43), (44.71, 60.30, 53.77)), avg((43.45, 55.50, 44.26), (41.74, 54.58, 43.54)), K["first run"]["level2|BALANCE-CLIP-F"]], "over MBR": [avg((46.35, 61.75, 54.43), (43.74, 59.05, 52.71)), avg((43.45, 55.50, 44.26), (40.93, 52.60, 42.63)), K["first run"]["level2|BALANCE-MBR"]]}
OTH = [("Short\nanswers", [1.08, 1.86], [67.66 - 66.11, 67.30 - 64.12]), ("Omni-3B", [avg((68.37, 73.48, 69.09), (65.25, 72.37, 67.65))], [avg((68.37, 73.48, 69.09), (63.36, 70.54, 66.57))]), ("Affect-\nGPT", [.99], [67.02 - 65.60]), ("Affect-\nGPT-RL", [.34], [68.69 - 68.29])]
st = lambda m, c: dict(facecolor=(c, "white", c)[m], edgecolor=c, linewidth=.9, alpha=None) if m < 2 else dict(facecolor=tint(c), edgecolor=c, linewidth=.9)  # noqa: E731


def tint(c, a=.42): r = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return tuple(a * x + 1 - a for x in r)


fig = plt.figure(figsize=(456 / 72, 112 / 72)); gs = fig.add_gridspec(1, 3, width_ratios=[1.12, 1.12, 1.42], left=.048, right=.998, bottom=.325, top=.865, wspace=.17); A = [fig.add_subplot(gs[i]) for i in range(3)]
for ax, D, c, lim, tk in ((A[0], CF, GR, (-.34, 3.3), (0, 1, 2, 3)), (A[1], MB, OR, (-.62, 6), (0, 2, 4, 6))):
    for m in range(3):
        for i, (v, lo, hi) in enumerate(D[m]): ax.bar(i + (m - 1) * .28, v, .25, **st(m, c), zorder=2); ax.errorbar(i + (m - 1) * .28, v, [[v - lo], [hi - v]], color=DK, lw=.9, capsize=1.7, capthick=.9, zorder=3)
    ax.axhline(0, color=DK, lw=.7, zorder=1); ax.set(ylim=lim, xlim=(-.55, 3.55), yticks=tk, xticks=range(4)); ax.set_xticklabels(N)
A[0].set_ylabel("EW-F points", labelpad=2)
C = [("Level-2\ngroups", L2["over Clip-F"], L2["over MBR"])] + OTH; w = .145
for x, (lab, cf, mb) in enumerate(C):
    B = [(v, m, GR) for m, v in enumerate(cf)] + [(v, m, OR) for m, v in enumerate(mb)]
    for j, (v, m, c) in enumerate(B): A[2].bar(x + (j + .5 - len(B) / 2) * w, v, w * .88, **st(m, c), zorder=2)
A[2].set(ylim=(0, 3.8), yticks=(0, 1, 2, 3), xlim=(-.55, 4.45), xticks=range(5)); A[2].set_xticklabels([c[0] for c in C], linespacing=.9)
for ax, t, n in zip(A, ("Gain over CLIP-F", "Gain over MBR", "Other settings"), "abc"): b = ax.get_position(); fig.text((b.x0 + b.x1) / 2, .02, f"$\\bf{{({n})}}$ {t}", ha="center", va="bottom", fontsize=8.5)
fig.legend(handles=[Patch(facecolor="black", edgecolor="black"), Patch(facecolor="white", edgecolor="black"), Patch(facecolor="#B8B8B8", edgecolor="black"), Patch(facecolor=GR, edgecolor=GR), Patch(facecolor=OR, edgecolor=OR)], labels=["Qwen2.5-Omni", "MiniCPM-o-2.6", "Gemma 4 E4B", "over CLIP-F", "over MBR"], ncol=5, loc="upper center", bbox_to_anchor=(.52, 1.03), frameon=False, handlelength=.8, handleheight=.8, handletextpad=.4, columnspacing=1.8, fontsize=8.5)
fig.savefig(sys.argv[2])
