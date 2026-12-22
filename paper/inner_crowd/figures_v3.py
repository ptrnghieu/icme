"""All data figures of the F1 paper in one style (2026-12-22). Aggregate numbers only.
Inputs: data/frontier.json (explore/ovmer/v47), data/analyses_v48.json (explore/ovmer/v48_paper_analyses.py), app_ncurve.tex (per-N table).
Colour follows the decoder (or the backbone) in every figure; categorical colours in fixed order, validated for colour-vision deficiency
on white; every line also has its own dash pattern or marker. Usage: python figures_v3.py"""
import json, re
import matplotlib
import matplotlib.ticker
import matplotlib.legend_handler
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, SUB, GRID = "#191919", "#5c5c5c", "#e6e6e6"
C = {"BALANCE": "#257de0", "CLIPF": "#f47230", "MULTIMER": "#00b894", "KOFN": "#f2a600", "TOPK": "#ee7fac", "VOTE": "#6a4ce2", "MBR": "#4a4a4a", "GREEDY": "#9a9a9a"}
LS = {"BALANCE": "-", "CLIPF": (0, (5, 1.6)), "MULTIMER": (0, (5, 1.2, 1.2, 1.2)), "KOFN": (0, (1.2, 1.2)), "TOPK": (0, (3, 1.2, 1, 1.2, 1, 1.2)), "VOTE": (0, (2.5, 1.2)), "MBR": "-"}
NAME = {"BALANCE": "BALANCE ($\\lambda$)", "CLIPF": "CLIP-F ($\\beta$)", "MULTIMER": "MultiMER ($\\tau$)", "KOFN": "Agent-MER ($k$)", "TOPK": "Top-$k$"}
SETS = [("MER2025-FG", 6.2), ("MER2026-FG", 5.1), ("OV-MERD+", 3.8), ("EmoS-MELD", 1.3)]
BB = [("7B", "Qwen2.5-Omni-7B", "#333333", "-", "o"), ("MC", "MiniCPM-o-2.6", "#008a17", (0, (5, 1.6)), "s")]  # backbones: own colours, not used by a decoder
COL, TEXT = 3.03, 6.30
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Liberation Sans", "Arimo", "DejaVu Sans"], "mathtext.fontset": "custom",
                     "mathtext.it": "Liberation Sans:italic", "mathtext.rm": "Liberation Sans", "font.size": 7.5, "axes.labelsize": 7.5, "axes.titlesize": 8, "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "legend.fontsize": 7, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.7, "axes.edgecolor": SUB,
                     "axes.labelcolor": INK, "text.color": INK, "xtick.color": SUB, "ytick.color": SUB, "xtick.labelcolor": INK, "ytick.labelcolor": INK,
                     "xtick.major.width": 0.7, "ytick.major.width": 0.7, "xtick.major.size": 2.5, "ytick.major.size": 2.5, "legend.frameon": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True, "pdf.fonttype": 42, "lines.linewidth": 1.5})
F = json.load(open("data/frontier.json")); A = json.load(open("data/analyses_v48.json"))


def save(fig, name):
    fig.savefig(name + ".pdf", bbox_inches="tight", pad_inches=0.02); plt.close(fig)


def head(ax, s, d):
    ax.set_title(f"{s}", pad=11, fontsize=8); ax.text(0.5, 1.02, f"{d} words per reference", transform=ax.transAxes, ha="center", va="bottom", fontsize=6.5, color=SUB)


def curves(ax, d, xmax):
    for k in ("TOPK", "KOFN", "MULTIMER", "CLIPF", "BALANCE"):
        if k in d:
            p = [q for q in d[k] if q[0] <= xmax]; ax.plot([q[0] for q in p], [q[1] for q in p], color=C[k], ls=LS[k], lw=2.0 if k == "BALANCE" else 1.4, label=NAME[k])


def teaser():
    d = dict(F["Qwen2.5-Omni-7B"]["OV-MERD+"]); d.pop("CLIPF")
    fig, ax = plt.subplots(figsize=(COL, 2.2)); curves(ax, d, 6.6)
    ax.axhline(68.05, color=SUB, lw=0.8, ls=(0, (4, 2))); ax.text(6.95, 68.25, "AffectGPT-RL (trained)", ha="right", va="bottom", fontsize=6.5, color=SUB)
    e, w = d["BAL1"]; ax.plot([w], [e], "*", ms=11, color=C["BALANCE"], mec="white", mew=0.8, zorder=6)
    ax.annotate("BALANCE, $\\lambda=1$\n(no labels)", (w, e), xytext=(3.95, 71.9), fontsize=6.5, va="top", arrowprops=dict(arrowstyle="-", lw=0.6, color=SUB, shrinkB=4))
    for k, lab, m, off in (("MBR", "MBR", "D", (-8, -11)), ("GREEDY", "Greedy", "o", (4, -7))):
        ax.plot([d[k][1]], [d[k][0]], m, ms=4.5, color=C[k], mec="white", mew=0.6, zorder=5); ax.annotate(lab, (d[k][1], d[k][0]), xytext=off, textcoords="offset points", fontsize=6.5)
    ax.set_xlim(1, 7); ax.set_ylim(55, 72.4); ax.set_xlabel("Emotion words per prediction"); ax.set_ylabel("EW-F on OV-MERD+")
    h, l = ax.get_legend_handles_labels(); o = [3, 2, 1, 0]
    ax.legend([h[i] for i in o], [l[i] for i in o], loc="lower right", handlelength=2.6, labelspacing=0.3, borderaxespad=0.2)
    save(fig, "fig_teaser_dilemma")


def frontier():
    fig, axs = plt.subplots(2, 4, figsize=(TEXT, 3.15), gridspec_kw={"wspace": 0.28, "hspace": 0.22}, sharex=True)
    for r, bb in enumerate(("Qwen2.5-Omni-7B", "MiniCPM-o-2.6")):
        for c, (s, dens) in enumerate(SETS):
            ax = axs[r, c]; d = F[bb][s]; curves(ax, d, 8.0)
            for k, m in (("MBR", "D"), ("GREEDY", "o")):
                ax.plot([d[k][1]], [d[k][0]], m, ms=4.2, color=C[k], mec="white", mew=0.6, zorder=5, label={"MBR": "MBR", "GREEDY": "Greedy"}[k], ls="none")
            e, w = d["BAL1"]; ax.plot([w], [e], "*", ms=9.5, color=C["BALANCE"], mec="white", mew=0.7, zorder=6, ls="none", label="BALANCE, $\\lambda=1$")
            top = max(q[1] for k in LS if k in d and k != "MBR" for q in d[k]); ax.set_ylim(top - 17, top + 1.2); ax.set_xlim(1, 8); ax.set_xticks([2, 4, 6, 8])
            if r == 0:
                head(ax, s, dens)
            else:
                ax.set_xlabel("Words per prediction")
        axs[r, 0].set_ylabel(f"{bb}\nEW-F")
    h, l = axs[0, 0].get_legend_handles_labels(); o = [4, 7, 3, 2, 1, 0, 5, 6]
    fig.legend([h[i] for i in o], [l[i] for i in o], loc="upper center", ncol=8, bbox_to_anchor=(0.5, 0.01), handlelength=2.0, columnspacing=0.8, handletextpad=0.3, fontsize=6.2)
    save(fig, "fig_frontier")


def two_rows(name, top, bottom, topax, botax, h=2.75):
    fig, axs = plt.subplots(2, 4, figsize=(TEXT, h), gridspec_kw={"wspace": 0.16, "hspace": 0.42})
    for c, (s, dens) in enumerate(SETS):
        for b, lab, col, ls, m in BB:
            r = A[f"{b}/{s}/seed1"]
            for ax, fn in ((axs[0, c], top), (axs[1, c], bottom)):
                x, y = fn(r); ax.plot(x, y, color=col, ls=ls, marker=m, ms=3.2, mec="white", mew=0.4, lw=1.5, label=lab)
        topax(axs[0, c], c); botax(axs[1, c], c); head(axs[0, c], s, dens)
        if c:
            axs[0, c].set_yticklabels([]); axs[1, c].set_yticklabels([])
    hd, l = axs[0, 0].get_legend_handles_labels(); fig.legend(hd, l, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 0.0), handlelength=2.6)
    save(fig, name)


def quint(ax):
    ax.set_xticks([1, 2, 3, 4, 5]); ax.set_xlim(0.7, 5.3)


def agreement():
    def t(ax, c):
        ax.plot([0, 1], [0, 1], color=SUB, lw=0.8, ls=(0, (1, 1.5)), zorder=1); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xticks([0, .5, 1]); ax.set_xticklabels(["0", "0.5", "1"]); ax.set_yticks([0, .5, 1])
        if c == 0:
            ax.set_ylabel("Share correct")
        ax.set_xlabel("Group support", labelpad=2)
    def b(ax, c):
        quint(ax); ax.set_ylim(20, 85); ax.set_yticks([20, 40, 60, 80]); ax.set_xlabel("Disagreement quintile", labelpad=2)
        if c == 0:
            ax.set_ylabel("Per-clip F-score")
    two_rows("fig_agreement", lambda r: ([q[2] for q in r["agree"]["reliability"]], [q[3] for q in r["agree"]["reliability"]]),
             lambda r: ([1, 2, 3, 4, 5], [100 * v for v in r["disagree"]["f_by_q"]]), t, b)


def novel():
    def t(ax, c):
        quint(ax); ax.set_ylim(0, 100); ax.set_yticks([0, 50, 100])
        if c == 0:
            ax.set_ylabel("New sets (%)")
    def b(ax, c):
        quint(ax); ax.axhline(0, color=SUB, lw=0.8); ax.set_ylim(-2, 8); ax.set_yticks([0, 4, 8]); ax.set_xlabel("Diversity quintile", labelpad=2)
        if c == 0:
            ax.set_ylabel("Gain over MBR")
    two_rows("fig_novel", lambda r: ([1, 2, 3, 4, 5], [100 * v for v in r["novel"]["by_q"]]), lambda r: ([1, 2, 3, 4, 5], [100 * v for v in r["novel"]["gain_by_q"]]), t, b)


def size():
    fig, axs = plt.subplots(1, 4, figsize=(TEXT, 1.35), gridspec_kw={"wspace": 0.16}, sharey=True)
    for c, (s, dens) in enumerate(SETS):
        d = A[f"7B/{s}/seed1"]["disagree"]; ax = axs[c]
        ax.plot(range(1, 6), d["words_clipf"], color=C["CLIPF"], ls=LS["CLIPF"], marker="s", ms=3.2, mec="white", mew=0.4, label="CLIP-F")
        ax.plot(range(1, 6), d["words_balance"], color=C["BALANCE"], marker="o", ms=3.2, mec="white", mew=0.4, lw=2, label="BALANCE")
        quint(ax); ax.set_ylim(1, 5.5); ax.set_yticks([1, 2, 3, 4, 5]); head(ax, s, dens); ax.set_xlabel("Disagreement quintile", labelpad=2)
    axs[0].set_ylabel("Words predicted"); h, l = axs[0].get_legend_handles_labels()
    fig.legend(h[::-1], l[::-1], loc="upper center", ncol=2, bbox_to_anchor=(0.5, -0.16), handlelength=2.6); save(fig, "fig_size")


def samples():
    t = open("app_ncurve.tex").read().split("\\caption")[0]; D = {}; cur = None
    for line in t.splitlines():
        m = re.match(r"\s*(MER2025-FG|MER2026-FG|OV-MERD\+|EmoS-MELD)?\s*&\s*(.+?)\s*&(.+)\\\\", line)
        if m:
            cur = m.group(1) or cur; v = [float(x) for x in re.findall(r"\d+\.\d+", m.group(3))]
            if len(v) == 5:
                D.setdefault(cur, {})[m.group(2)] = v
    fig, axs = plt.subplots(1, 4, figsize=(TEXT, 1.55), gridspec_kw={"wspace": 0.3}); X = [0, 1, 2, 3, 4]
    for ax, (s, dens) in zip(axs, SETS):
        for key, k, m in (("Majority", "VOTE", "v"), ("Top-$k$", "TOPK", "^"), ("MBR", "MBR", "D"), ("\\textsc{Clip-F}", "CLIPF", "s"), ("\\balance{}", "BALANCE", "o")):
            ax.plot(X, D[s][key], color=C[k], ls=LS[k], marker=m, ms=3.2, mec="white", mew=0.4, lw=2 if k == "BALANCE" else 1.3, label={"VOTE": "Majority", "TOPK": "Top-$k$", "MBR": "MBR", "CLIPF": "CLIP-F", "BALANCE": "BALANCE"}[k])
        ax.set_xticks(X); ax.set_xticklabels([1, 2, 4, 8, 16]); ax.set_xlabel("Sampled answers $N$", labelpad=2); head(ax, s, dens); lo = min(min(v) for v in D[s].values()); ax.set_ylim(lo - 1, max(max(v) for v in D[s].values()) + 1)
    [ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(5, integer=True)) for ax in axs]; axs[0].set_ylabel("EW-F"); h, l = axs[0].get_legend_handles_labels()
    fig.legend(h[::-1], l[::-1], loc="upper center", ncol=5, bbox_to_anchor=(0.5, -0.12), handlelength=2.6); save(fig, "fig_samples")


def density():
    tx = [1.00, 2.00, 2.99, 3.94, 4.78, 5.41]; lam = [0.93, 1.17, 1.66, 1.76, 1.96, 2.00]; tau = [0.475, 0.333, 0.278, 0.235, 0.178, 0.120]
    nat = {"MER2025-FG": (6.23, 2.0, 0.10), "MER2026-FG": (5.07, 1.5, 0.25), "OV-MERD+": (3.84, 1.5, 0.35), "EmoS-MELD": (1.31, 0.8, 0.45)}
    off = {0: {"MER2025-FG": (-2, 6, "right"), "MER2026-FG": (3, -9, "left"), "OV-MERD+": (0, -10, "center"), "EmoS-MELD": (6, -3, "left")},
           1: {"MER2025-FG": (0, -9, "center"), "MER2026-FG": (0, 6, "left"), "OV-MERD+": (5, 3, "left"), "EmoS-MELD": (6, 2, "left")}}
    fig, axs = plt.subplots(1, 2, figsize=(TEXT * 0.8, 1.75), gridspec_kw={"wspace": 0.38})
    for i, (ax, y, lab) in enumerate(zip(axs, (lam, tau), ("Selected $\\lambda$ (BALANCE)", "Selected $\\tau$ (MultiMER)"))):
        k = ("BALANCE", "MULTIMER")[i]; ax.plot(tx, y, color=C[k], ls="-", marker="o", ms=3.4, mec="white", mew=0.4, label="MER2025-FG, thinned references")
        for s, v in nat.items():
            ax.plot([v[0]], [v[1 + i]], "D", ms=5, color=INK, mec="white", mew=0.7, zorder=5, ls="none", label="Benchmark" if s == "MER2025-FG" else None)
            o = off[i][s]; ax.annotate(s, (v[0], v[1 + i]), xytext=o[:2], textcoords="offset points", fontsize=6.5, ha=o[2])
        ax.set_xlabel("Words per reference"); ax.set_ylabel(lab); ax.set_xlim(0.6, 7)
    axs[0].set_ylim(0.4, 2.4); axs[1].set_ylim(0, 0.55)
    (h0, h1), l = axs[0].get_legend_handles_labels(); h2 = axs[1].get_legend_handles_labels()[0][0]
    fig.legend([(h0, h2), h1], ["MER2025-FG with thinned references", "Benchmark"], loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.02), handlelength=3.4,
               handler_map={tuple: matplotlib.legend_handler.HandlerTuple(ndivide=None)}); save(fig, "fig_density")


if __name__ == "__main__":
    for f in (teaser, frontier, agreement, novel, size, samples, density):
        f()
