"""Teaser: the enumeration dilemma on OV-MERD+ (Qwen2.5-Omni-7B, first sampling run). EW-F against words per prediction for
every decoder with a label-count knob (data/frontier.json from explore/ovmer/v47_analyze.py), with the published AffectGPT-RL score."""
import json
import figstyle as fs
import matplotlib.pyplot as plt

fs.apply(8)
d = json.load(open("data/frontier.json"))["Qwen2.5-Omni-7B"]["OV-MERD+"]
fig, ax = plt.subplots(figsize=(fs.COLUMN_W, 2.25))
STY = [("KOFN", "Agent-MER ($k$)", fs.PALETTE["alt_teal"], ":", 1.5),
       ("TOPK", "Top-$k$", fs.PALETTE["alt_green"], (0, (5, 1, 1, 1)), 1.3),
       ("MULTIMER", "MultiMER ($\\tau$)", fs.PALETTE["alt_violet"], "-.", 1.3),
       ("BALANCE", "BALANCE ($\\lambda$)", fs.PALETTE["ours"], "-", 2.0)]
for key, lab, col, ls, lw in STY:
    pts = [p for p in d[key] if p[0] <= 7.0]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], ls=ls, color=col, lw=lw, label=lab)
ax.axhline(68.05, color=fs.PALETTE["neutral_dark"], lw=0.9, ls="--")
ax.text(6.95, 68.25, "AffectGPT-RL (trained)", ha="right", va="bottom", fontsize=6.5, color=fs.PALETTE["neutral_dark"])
e0, w0 = d["BAL1"]
ax.plot([w0], [e0], marker="*", ms=10, color=fs.PALETTE["ours"], mec="white", mew=0.6, ls="none", zorder=5)
ax.annotate("BALANCE, $\\lambda=1$\n(no labels)", xy=(w0, e0), xytext=(3.9, 61.6), fontsize=6.5, color=fs.PALETTE["ours"],
            arrowprops=dict(arrowstyle="-", lw=0.6, color=fs.PALETTE["ours"]))
ax.plot([d["MBR"][1]], [d["MBR"][0]], marker="X", ms=5, color=fs.PALETTE["base_strong"], ls="none", label="MBR")
ax.plot([d["GREEDY"][1]], [d["GREEDY"][0]], marker="o", ms=3.5, color=fs.PALETTE["neutral_dark"], ls="none", label="Greedy")
ax.text(1.08, 71.8, "too few:\nrecall lost", fontsize=6.5, color=fs.PALETTE["ink"], va="top")
ax.text(6.95, 66.6, "too many:\nprecision lost", fontsize=6.5, color=fs.PALETTE["ink"], ha="right", va="top")
ax.set_xlim(1, 7); ax.set_ylim(55, 72)
ax.set_xlabel("emotion words per prediction"); ax.set_ylabel("EW-F on OV-MERD+")
ax.legend(loc="lower right", ncol=2, fontsize=6.3, handlelength=2.0, columnspacing=0.8, bbox_to_anchor=(1.0, 0.0))
fs.save(fig, "fig_teaser_dilemma")
