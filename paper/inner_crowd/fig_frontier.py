"""EW-F versus words per prediction for every decoder with a label-count knob (data: data/frontier.json from v47_analyze.py)."""
import json
import figstyle as fs
import matplotlib.pyplot as plt

fs.apply(8)
D = json.load(open("data/frontier.json"))
SETS = ["MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"]
STY = [("BALANCE", "BALANCE ($\\lambda$)", fs.PALETTE["ours"], "-", 2.0),
       ("CLIPF", "Clip-F ($\\beta$)", fs.PALETTE["base_strong"], "--", 1.4),
       ("MULTIMER", "MultiMER ($\\tau$)", fs.PALETTE["alt_violet"], "-.", 1.4),
       ("KOFN", "Agent-MER ($k$)", fs.PALETTE["alt_teal"], ":", 1.6),
       ("TOPK", "Top-$k$", fs.PALETTE["alt_green"], (0, (5, 1, 1, 1)), 1.4)]
fig, axes = plt.subplots(2, 4, figsize=(fs.TEXT_W, 3.3))
for r, bb in enumerate(["Qwen2.5-Omni-7B", "MiniCPM-o-2.6"]):
    for c, ds in enumerate(SETS):
        ax = axes[r, c]; d = D[bb][ds]
        for key, lab, col, ls, lw in STY:
            pts = [p for p in d[key] if p[0] <= 8.0]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], ls=ls, color=col, lw=lw, label=lab)
        e0, w0 = d["BAL1"]
        ax.plot([w0], [e0], marker="*", ms=9, color=fs.PALETTE["ours"], mec="white", mew=0.6, ls="none", zorder=5, label="BALANCE, $\\lambda=1$")
        ax.plot([d["MBR"][1]], [d["MBR"][0]], marker="X", ms=5.5, color=fs.PALETTE["base_strong"], ls="none", label="MBR", zorder=4)
        ax.plot([d["GREEDY"][1]], [d["GREEDY"][0]], marker="o", ms=4, color=fs.PALETTE["neutral_dark"], ls="none", label="Greedy", zorder=4)
        top = max(p[1] for key, *_ in STY for p in d[key] if p[0] <= 8.0)
        ax.set_ylim(top - 15, top + 1.0); ax.set_xlim(1, 8)
        if r == 0:
            ax.set_title(ds)
        if c == 0:
            ax.set_ylabel(f"{bb.split('-')[0] if bb.startswith('Qwen') else 'MiniCPM-o'}\nEW-F")
        if r == 1:
            ax.set_xlabel("words per prediction")
h, l = axes[0, 0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=8, bbox_to_anchor=(0.5, -0.06), handlelength=2.2, columnspacing=1.0)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fs.save(fig, "fig_frontier")
