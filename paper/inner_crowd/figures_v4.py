"""Composite figures of the main text (2026-12-22, figure plan of the checklist of 14/12). Aggregate numbers only; vector PDF, one style (rcParams,
decoder colours and helpers come from figures_v3.py, which still draws the per-benchmark appendix figures).
Encoding: decoder = colour of figures_v3.C; benchmark = ordinal ramp from the densest to the sparsest references, plus its own marker.
Inputs: data/analyses_v48.json, data/analyses_v49.json, data/votes_v62.json, data/frontier.json, data/reference_size_v58.json, app_ncurve.tex. Usage: python figures_v4.py"""
import json, re
import numpy as np
import figures_v3 as V3
from figures_v3 import plt, C, LS, INK, SUB, COL, TEXT, save

A8, A9, FR, RS = V3.A, json.load(open("data/analyses_v49.json")), V3.F, json.load(open("data/reference_size_v58.json"))
SETS = ["MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"]
SH = dict(zip(SETS, ("MER25", "MER26", "OV", "EmoS")))
RAMP = dict(zip(SETS, ("#4a0d3f", "#8f2a74", "#cc5a9f", "#e58abf"))); MK = dict(zip(SETS, ("o", "s", "^", "D")))
LAB = {"BALANCE": "BALANCE", "CLIPF": "CLIP-F", "MBR": "MBR", "TOPK": "Top-$k$", "VOTE": "Majority", "MULTIMER": "MultiMER", "KOFN": "Agent-MER", "GREEDY": "Greedy"}
W = dict(mec="white", mew=0.5)
plt.rcParams.update({"axes.titlelocation": "left", "axes.titlesize": 7.5, "axes.titlepad": 5})
g = lambda bb, s: A9[f"{bb}/{s}"]  # noqa: E731


T2 = ["MER\n25", "MER\n26", "OV", "EmoS"]


def row(total, height, lefts, widths):
    """One row of axes with explicit left edges and widths in inches (keeps tick labels of a panel clear of its neighbour)."""
    fig = plt.figure(figsize=(total, height)); return fig, [fig.add_axes([l / total, 0.16, w / total, 0.74]) for l, w in zip(lefts, widths)]


def title(ax, letter, text):
    ax.set_title(rf"$\bf{{({letter})}}$ {text}", loc="left", fontsize=7.5, x=0.0)


def set_lines(ax, fn, **k):
    for s in SETS:
        x, y = fn(s); ax.plot(x, y, color=RAMP[s], marker=MK[s], ms=3.2, lw=1.4, label=SH[s], **{**W, **k})


def legend(fig, ax, n, y, **k):
    h, l = ax.get_legend_handles_labels(); return fig.legend(h, l, loc="upper center", ncol=n, bbox_to_anchor=(0.5, y), handlelength=2.0, columnspacing=1.2, handletextpad=0.4, fontsize=7, **k)


def motivation():
    fig, axs = plt.subplots(2, 2, figsize=(COL, 2.75), gridspec_kw={"wspace": 0.42, "hspace": 0.66}); (a, b), (c, d) = axs
    k = g("7B", "OV-MERD+")["D"]["k"]; pts = sorted((v["words"], v["p"], v["r"], v["ew"]) for v in k.values() if v["words"] >= 0.8)
    x = [p[0] for p in pts]
    a.plot(x, [p[1] for p in pts], color=SUB, ls=(0, (4, 1.5)), lw=1.2); a.plot(x, [p[2] for p in pts], color=SUB, ls=(0, (1.2, 1.2)), lw=1.2); a.plot(x, [p[3] for p in pts], color=INK, lw=1.8)
    a.set_xlim(0.8, 8.6); a.set_ylim(38, 97); a.set_xticks([2, 4, 6, 8]); a.set_yticks([40, 60, 80]); a.set_xlabel("Words per prediction", labelpad=2); title(a, "a", "Prediction size")
    a.text(8.5, 90.5, "recall", ha="right", fontsize=6.5); a.text(8.5, 49.5, "precision", ha="right", fontsize=6.5); a.text(8.5, 70.3, "EW-F", ha="right", fontsize=6.5, fontweight="bold")
    X = np.arange(4); cw = [100 * g("7B", s)["I"]["coverage"]["16"][0] for s in SETS]; cg = [100 * g("7B", s)["I"]["coverage"]["16"][1] for s in SETS]
    b.bar(X - 0.2, cw, 0.36, color="#bdbdbd"); b.bar(X + 0.2, cg, 0.36, color=INK); b.set_xticks(X); b.set_xticklabels(T2, fontsize=6.3, linespacing=0.9); b.set_ylim(0, 118); b.set_yticks([0, 50, 100]); b.grid(axis="x", visible=False); title(b, "b", "Reference covered (%)")
    b.text(-0.42, 101, "words", fontsize=6.5, color=SUB); b.text(3.42, 101, "groups", fontsize=6.5, ha="right", fontweight="bold")
    for i, s in enumerate(SETS):
        o = g("7B", s)["O"]; c.plot([i, i], [o["sel"], o["con"]], color="#bdbdbd", lw=3, solid_capstyle="butt", zorder=1); c.plot([i], [o["sel"]], "o", ms=5, color="white", mec=INK, mew=1, zorder=3); c.plot([i], [o["con"]], "o", ms=5, color=INK, zorder=3)
    c.set_xlim(-0.6, 3.6); c.set_ylim(75, 98.5); c.set_xticks(X); c.set_xticklabels(T2, fontsize=6.3, linespacing=0.9); c.set_yticks([80, 90]); c.grid(axis="x", visible=False); title(c, "c", "Best attainable EW-F")
    c.text(-0.45, 95.2, "best combination", fontsize=6.5, fontweight="bold"); c.text(3.5, 76.3, "best single answer", fontsize=6.5, ha="right")
    for s in ("MER2025-FG", "EmoS-MELD"):
        kk = g("7B", s)["D"]["k"]; q = sorted((v["words"], v["ew"]) for v in kk.values() if v["words"] >= 0.8); m = max(z[1] for z in q); d.plot([z[0] for z in q], [z[1] - m for z in q], color=RAMP[s], lw=1.6); z = max(q, key=lambda t: t[1]); d.plot([z[0]], [0], MK[s], ms=5.5, color=RAMP[s], zorder=4, **W)
    d.set_xlim(0.8, 11.5); d.set_ylim(-21, 6.5); d.set_yticks([-20, -10, 0]); d.set_xticks([3, 6, 9]); d.set_xlabel("Words per prediction", labelpad=2); title(d, "d", "EW-F below best")
    d.text(1.2, 2.2, "1.3 words\nper ref.", fontsize=6.2, ha="left", linespacing=0.95); d.text(8.4, 2.2, "6.2 words\nper ref.", fontsize=6.2, ha="center", linespacing=0.95)
    save(fig, "fig_motivation")


def ncurve():
    t = open("app_ncurve.tex").read().split("\\caption")[0]; D = {}; cur = None
    for line in t.splitlines():
        m = re.match(r"\s*(MER2025-FG|MER2026-FG|OV-MERD\+|EmoS-MELD)?\s*&\s*(.+?)\s*&(.+)\\\\", line)
        if m:
            cur = m.group(1) or cur; v = [float(x) for x in re.findall(r"\d+\.\d+", m.group(3))]
            if len(v) == 5:
                D.setdefault(cur, {})[m.group(2)] = v
    return D


def efficiency():
    N = ncurve(); fig, (a, b, c) = row(TEXT, 2.0, (0.36, 2.02, 4.62), (1.22, 1.62, 1.6))
    for key, k, m in (("\\balance{}", "BALANCE", "o"), ("\\textsc{Clip-F}", "CLIPF", "s"), ("MBR", "MBR", "D"), ("Top-$k$", "TOPK", "^"), ("Majority", "VOTE", "v")):
        a.plot(range(5), np.mean([N[s][key] for s in SETS], 0), color=C[k], ls=LS[k], marker=m, ms=3.4, lw=2 if k == "BALANCE" else 1.3, label=LAB[k], **W)
    a.set_xticks(range(5)); a.set_xticklabels([1, 2, 4, 8, 16]); a.set_ylim(52, 72.5); a.set_xlabel("Sampled answers $N$", labelpad=2); a.set_ylabel("EW-F", labelpad=1); title(a, "a", "Mean of four benchmarks")
    h, l = a.get_legend_handles_labels(); fig.legend(h, l, loc="upper left", ncol=3, bbox_to_anchor=(0.03, 0.0), handlelength=2.2, columnspacing=1.0, handletextpad=0.4, fontsize=7)
    lat = [18.30, 19.67, 22.09]; bal = N["OV-MERD+"]["\\balance{}"][2:]; b.plot(lat, bal, color=C["BALANCE"], marker="o", ms=4.2, lw=2, zorder=4, **W)
    for x, y, n, o, ha in zip(lat, bal, (4, 8, 16), ((-5, -1), (-5, 1), (4, 2)), ("right", "right", "left")):
        b.annotate(f"$N={n}$", (x, y), xytext=o, textcoords="offset points", ha=ha, fontsize=6.5)
    b.annotate("BALANCE", (lat[2], bal[2]), xytext=(-19, 8), textcoords="offset points", ha="center", fontsize=6.5, fontweight="bold")
    for x, y, k, m, t, o, ha in ((13.96, 61.89, "GREEDY", "o", "Greedy", (0, -9), "center"), (23.23, 68.21, "MBR", "D", "MBR", (5, -1), "left"), (22.13, 64.62, "TOPK", "^", "Top-$k$", (-5, -2.5), "right"),
                                 (22.13, 57.20, "VOTE", "v", "Majority", (-5, -2.5), "right")):
        b.plot([x], [y], m, ms=4.4, color=C[k], **W); b.annotate(t, (x, y), xytext=o, textcoords="offset points", ha=ha, fontsize=6.5)
    b.plot([22.09], [68.52], "s", ms=4.4, color=C["CLIPF"], **W); b.annotate("CLIP-F", (22.09, 68.52), xytext=(17.2, 66.1), textcoords="data", ha="center", va="center", fontsize=6.5, arrowprops=dict(arrowstyle="-", color=SUB, lw=0.5, shrinkA=1, shrinkB=2.5))
    for x, y, t, o, ha in ((24.43, 59.59, "USC$^\\dagger$", (0, 5), "center"), (29.37, 59.74, "USC", (0, 5), "center"), (22.53, 67.71, "LLM fusion", (3, -9), "left")):
        b.plot([x], [y], "P", ms=4.6, color="#ec4647", **W); b.annotate(t, (x, y), xytext=o, textcoords="offset points", ha=ha, fontsize=6.5)
    b.set_xlim(12, 31); b.set_ylim(55, 72.5); b.set_xlabel("Latency (s per clip)", labelpad=2); b.set_ylabel("EW-F", labelpad=1); title(b, "b", "Accuracy and latency, OV-MERD+")
    rows = ["AffectGPT-RL", "Greedy", "BALANCE, $N=8$", "BALANCE, $N=16$"]; parts = [("Preprocessing", (5.62, 0, 0, 0), "#4a4a4a"), ("Media loading", (0.09, 0.56, 0.56, 0.56), "#9a9a9a"), ("Encoding, prefill", (0.44, 3.56, 3.56, 3.56), "#84b9f3"), ("Generation", (1.08, 1.76, 2.91, 3.68), "#257de0"), ("Extraction", (0.52, 0.46, 0.84, 1.13), "#0f4a96")]
    y = np.arange(4)[::-1]; left = np.zeros(4)
    for n, v, col in parts:
        c.barh(y, v, 0.56, left=left, color=col, edgecolor="white", linewidth=0.8, label=n); left += np.array(v)
    for yy, tt in zip(y, (7.75, 6.34, 7.87, 8.93)):
        c.text(tt + 0.15, yy, f"{tt:.1f}", va="center", fontsize=6.8)
    c.set_yticks(y); c.set_yticklabels(rows); c.set_xlim(0, 10.6); c.set_xticks([0, 3, 6, 9]); c.grid(axis="y", visible=False); c.set_xlabel("Seconds per clip", labelpad=2); title(c, "c", "Latency from the raw video")
    h, l = c.get_legend_handles_labels(); fig.legend(h, l, loc="upper right", ncol=3, bbox_to_anchor=(1.0, 0.0), handlelength=1.0, columnspacing=1.0, handletextpad=0.4, fontsize=7, labelspacing=0.3)
    save(fig, "fig_efficiency")


def agreement():
    fig, (a, b, c, d) = row(TEXT, 1.85, (0.44, 1.98, 3.52, 5.06), (1.16, 1.16, 1.16, 1.16))
    for i, s in enumerate(SETS):
        y = 3 - i
        for bb, o, fill in (("7B", 0.15, True), ("MC", -0.17, False)):
            w, gr = A8[f"{bb}/{s}/seed1"]["agree"]["auroc_word"], A8[f"{bb}/{s}/seed1"]["agree"]["auroc_group"]; a.plot([w, gr], [y + o] * 2, color="#cfcfcf", lw=1.4, zorder=1)
            for v, col, m in ((w, C["VOTE"], "v"), (gr, C["BALANCE"], "o")):
                a.plot([v], [y + o], m, ms=4.2, color=col if fill else "white", mec=col if not fill else "white", mew=1.0 if not fill else 0.5, zorder=3)
    a.set_xlim(0.5, 0.9); a.set_ylim(-0.6, 4.2); a.set_xticks([0.5, 0.6, 0.7, 0.8, 0.9]); a.set_xticklabels([".5", ".6", ".7", ".8", ".9"]); a.set_yticks([3, 2, 1, 0]); a.set_yticklabels([SH[s] for s in SETS]); a.grid(axis="y", visible=False); a.set_xlabel("AUROC", labelpad=2); title(a, "a", "Discrimination")
    a.text(0.585, 3.62, "words", fontsize=6.5, ha="center"); a.text(0.77, 3.62, "groups", fontsize=6.5, ha="center")
    set_lines(b, lambda s: ([q[2] for q in g("7B", s)["I"]["reliability"]], [q[3] for q in g("7B", s)["I"]["reliability"]])); b.plot([0, 1], [0, 1], color=SUB, lw=0.8, ls=(0, (1, 1.5)), zorder=1)
    b.set_xlim(0, 1); b.set_ylim(0, 1); b.set_xticks([0, .5, 1]); b.set_xticklabels(["0", ".5", "1"]); b.set_yticks([0, .5, 1]); b.set_yticklabels(["0", ".5", "1"]); b.set_xlabel("Group support", labelpad=2); title(b, "b", "Share correct")
    NN = ["1", "2", "4", "8", "16"]
    for s in SETS:
        cv = g("7B", s)["I"]["coverage"]; c.plot(range(5), [100 * cv[n][1] for n in NN], color=RAMP[s], marker=MK[s], ms=3.2, lw=1.4, **W); c.plot(range(5), [100 * cv[n][0] for n in NN], color=RAMP[s], marker=MK[s], ms=3.2, lw=1.1, ls=(0, (3, 1.4)), **W)
    c.set_xticks(range(5)); c.set_xticklabels(NN); c.set_ylim(0, 100); c.set_yticks([0, 50, 100]); c.set_xlabel("Sampled answers $N$", labelpad=2); title(c, "c", "Coverage (%)"); c.text(1.5, 88, "groups", fontsize=6.5, ha="center"); c.text(1.5, 32, "words", fontsize=6.5, ha="center")
    for s in SETS:
        r = g("7B", s)["I"]["risk"]; x = [100 * v for v in r["grid"]]; d.plot(x, r["entropy"], color=RAMP[s], lw=1.5); d.plot([100], [r["entropy"][-1]], MK[s], color=RAMP[s], ms=4, clip_on=False, zorder=5, **W)
    d.set_xlim(10, 100); d.set_xticks([25, 50, 75, 100]); d.set_ylim(45, 90); d.set_yticks([50, 60, 70, 80, 90]); d.set_xlabel("Clips kept (%)", labelpad=2); title(d, "d", "F-score of kept clips")
    legend(fig, b, 4, -0.02); save(fig, "fig_evidence")


def combination():
    fig, (a, b, c, d) = row(TEXT, 1.85, (0.28, 1.6, 3.12, 4.96), (1.02, 1.02, 1.3, 1.3)); q = [1, 2, 3, 4, 5]
    set_lines(a, lambda s: (q, [100 * v for v in A8[f"7B/{s}/seed1"]["novel"]["by_q"]])); a.set_ylim(0, 100); a.set_yticks([0, 50, 100]); title(a, "a", "New sets (%)")
    set_lines(b, lambda s: (q, g("7B", s)["R"]["16"]["sel_by_div"])); b.set_ylim(-0.4, 8); b.set_yticks([0, 2, 4, 6, 8]); title(b, "b", "Selection regret")
    for ax in (a, b):
        ax.set_xticks(q); ax.set_xlim(0.7, 5.3); ax.set_xlabel("Diversity quintile", labelpad=2)
    kinds = (("single", "single answer", "o", C["GREEDY"], True), ("mbr", "MBR", "D", C["MBR"], True), ("ours", "BALANCE", "o", C["BALANCE"], True), ("sel", "best answer (oracle)", "o", INK, False), ("con", "best combination (oracle)", "s", INK, False))

    def dots(ax, rows, names):
        for i, r in enumerate(rows):
            y = len(rows) - 1 - i; v = [r[k] for k, *_ in kinds if r.get(k) is not None]; ax.plot([min(v), max(v)], [y, y], color="#dcdcdc", lw=1.4, zorder=1)
            for k, lab, m, col, fill in kinds:
                if r.get(k) is not None:
                    ax.plot([r[k]], [y], m, ms=4.6 if k != "ours" else 5.4, color=col if fill else "white", mec="white" if fill else col, mew=0.5 if fill else 1.0, zorder=3 + (k == "ours"), label=lab if i == 0 else None, ls="none")
        ax.set_yticks(range(len(rows))[::-1]); ax.set_yticklabels(names); ax.set_ylim(-0.6, len(rows) - 0.4); ax.set_xlim(52, 97); ax.set_xticks([60, 70, 80, 90]); ax.grid(axis="y", visible=False); ax.set_xlabel("EW-F", labelpad=2)
    gr = {s: FR["Qwen2.5-Omni-7B"][s]["GREEDY"][0] for s in SETS}; O = {s: g("7B", s)["O"] for s in SETS}
    dots(c, [dict(single=gr[s], mbr=O[s]["mbr"], ours=O[s]["balance"], sel=O[s]["sel"], con=O[s]["con"]) for s in SETS], [SH[s] for s in SETS]); title(c, "c", "Oracle headroom")
    T = A9["trained"]; r = [dict(single=T[k]["single"], mbr=T[k]["mbr"], ours=T[k]["balance"], sel=T[k]["oracle_sel"], con=T[k]["oracle_con"]) for k in ("Qwen2.5-Omni-7B", "AffectGPT-RL")]
    s = T["AffectGPT"]; r.insert(1, dict(single=s["single"], mbr=s["mbr"], sel=s["oracle_sel"], con=s["oracle_con"])); dots(d, r, ["Frozen", "SFT", "SFT + RL"]); d.plot([s["clipf"]], [1], "s", ms=4.6, color=C["CLIPF"], zorder=4, label="CLIP-F", ls="none", **W); title(d, "d", "Trained models, OV-MERD+")
    h1, l1 = a.get_legend_handles_labels(); fig.legend(h1, l1, loc="upper left", ncol=2, bbox_to_anchor=(0.06, -0.02), handlelength=1.8, columnspacing=0.9, handletextpad=0.4, fontsize=7)
    h2, l2 = d.get_legend_handles_labels(); hc, lc = c.get_legend_handles_labels(); fig.legend(hc + [h2[-1]], lc + ["CLIP-F"], loc="upper right", ncol=3, bbox_to_anchor=(1.0, -0.02), handlelength=1.0, columnspacing=0.9, handletextpad=0.3, fontsize=7, labelspacing=0.3)
    save(fig, "fig_combination")


def size():
    fig, axs = row(TEXT, 2.0, (0.36, 2.52, 4.76), (1.82, 1.82, 1.46))
    for ax, s, l in zip(axs, ("MER2025-FG", "EmoS-MELD"), "ab"):
        D = FR["Qwen2.5-Omni-7B"][s]
        for k in ("TOPK", "KOFN", "MULTIMER", "CLIPF", "BALANCE"):
            p = [z for z in D[k] if z[0] <= 8]; ax.plot([z[0] for z in p], [z[1] for z in p], color=C[k], ls=LS[k], lw=2 if k == "BALANCE" else 1.4, label=V3.NAME[k])
        for k, m in (("MBR", "D"), ("GREEDY", "o")):
            ax.plot([D[k][1]], [D[k][0]], m, ms=4.4, color=C[k], ls="none", label=LAB[k], zorder=5, **W)
        ax.plot([D["BAL1"][1]], [D["BAL1"][0]], "*", ms=10, color=C["BALANCE"], ls="none", label="BALANCE, $\\lambda=1$", zorder=6, **W); top = max(z[1] for k in ("TOPK", "KOFN", "MULTIMER", "CLIPF", "BALANCE") for z in D[k]); ax.set_ylim(top - 17, top + 1.2); ax.set_xlim(1, 8); ax.set_xticks([2, 4, 6, 8]); ax.set_xlabel("Words per prediction", labelpad=2)
        title(ax, l, f"{s} ({dict(V3.SETS)[s]} words/ref.)")
    axs[0].set_ylabel("EW-F"); c = axs[2]; f = lambda k: np.mean([A8[f"7B/{s}/seed1"]["disagree"][k] for s in SETS], 0)  # noqa: E731
    c.plot(range(1, 6), f("words_balance"), color=C["BALANCE"], marker="o", ms=3.6, lw=2, **W); c.plot(range(1, 6), f("words_clipf"), color=C["CLIPF"], ls=LS["CLIPF"], marker="s", ms=3.6, lw=1.4, **W)
    c.set_xticks(range(1, 6)); c.set_xlim(0.7, 5.3); c.set_ylim(1, 5); c.set_yticks([1, 2, 3, 4, 5]); c.set_xlabel("Disagreement quintile", labelpad=2); c.set_ylabel("Words per prediction"); title(c, "c", "Size and disagreement"); c.text(4.0, 4.15, "BALANCE", fontsize=6.5, ha="right"); c.text(4.6, 2.35, "CLIP-F", fontsize=6.5, ha="left")
    h, l = axs[0].get_legend_handles_labels(); o = [4, 7, 3, 2, 1, 0, 5, 6]; fig.legend([h[i] for i in o], [l[i] for i in o], loc="upper center", ncol=8, bbox_to_anchor=(0.5, 0.0), handlelength=2.0, columnspacing=0.8, handletextpad=0.3, fontsize=6.4); save(fig, "fig_number")


def density():
    fig, (a, b, c, d) = row(TEXT, 2.05, (0.3, 1.72, 3.1, 5.06), (1.1, 1.1, 1.1, 1.2)); X = np.arange(4)
    for k, lab, m, col, ls in (("ref", "references", "D", INK, "-"), ("balance", "BALANCE", "o", C["BALANCE"], "-"), ("answer", "sampled answer", "o", C["GREEDY"], (0, (3, 1.4)))):
        a.plot(X, [g("7B", s)["D"][k] for s in SETS], color=col, marker=m, ms=4, lw=1.4, ls=ls, **W)
    a.set_xticks(X); a.set_xticklabels(T2, fontsize=6.5, linespacing=0.9); a.set_ylim(0.6, 2.6); a.set_yticks([1, 1.5, 2, 2.5]); a.set_xlim(-0.3, 3.4); a.grid(axis="x", visible=False); title(a, "a", "Groups per wheel")
    a.text(3.3, 0.72, "references", fontsize=6.3, ha="right"); a.text(3.3, 2.28, "BALANCE", fontsize=6.3, ha="right"); a.text(-0.2, 1.17, "sampled answer", fontsize=6.3)
    for s in SETS:
        L = g("7B", s)["D"]["lam"]; x = sorted(float(z) for z in L); e = {z: L[f"{z}"]["ew"] - L["1.0"]["ew"] for z in x}; b.plot(x, [e[z] for z in x], color=RAMP[s], lw=1.5); m = max(x, key=e.get); b.plot([m], [e[m]], MK[s], ms=4.8, color=RAMP[s], label=SH[s], ls="-", zorder=4, **W)
    b.set_xscale("log", base=2); b.set_xticks([0.25, 0.5, 1, 2, 4]); b.set_xticklabels(["¼", "½", "1", "2", "4"]); b.minorticks_off(); b.axvline(1, color=SUB, lw=0.7, ls=(0, (1, 1.5))); b.set_ylim(-7, 3); b.set_xlabel("Rate $\\lambda$", labelpad=2); title(b, "b", "Change in EW-F")
    th = g("7B", "MER2025-FG")["D"]["thin"]; t = [th[f"group{k}"] for k in range(1, 7)]; c.plot([z["groups"] for z in t], [z["lam"] for z in t], color=C["BALANCE"], marker="o", ms=3.4, lw=1.6, **W)
    q = [RS[f"7B/{s}"] for s in SETS]; c.plot(np.mean([z["size"] for z in q], 0), np.exp(np.mean(np.log([z["best"] for z in q]), 0)), color=C["GREEDY"], marker="o", ms=4, lw=1.4, ls=(0, (3, 1.4)), **W)  # references built from the answers
    vt = json.load(open("data/votes_v62.json"))["7B"]; c.plot([0.91, 0.98, 1.57], [vt[k]["best"] for k in ("three", "two", "one")], color=RAMP["EmoS-MELD"], marker="D", ms=2.8, lw=1.3, **W)  # references with three, two, one vote (groups per wheel: v62)
    for s in SETS:
        r = g("7B", s)["D"]; L = r["lam"]; c.plot([r["ref"]], [float(max(L, key=lambda z: L[z]["ew"]))], MK[s], ms=5, color=RAMP[s], zorder=5, **W)
    c.set_xlim(0.55, 2.65); c.set_ylim(0.4, 3.0); c.set_yticks([0.5, 1, 1.5, 2, 2.5]); c.set_xlabel("Groups per reference", labelpad=2); title(c, "c", "Best rate $\\lambda$"); c.text(1.02, 1.72, "MER25,\nthinned", fontsize=6.3, ha="center", linespacing=0.95); c.text(1.93, 2.62, "built from\nanswers", fontsize=6.3, ha="center", linespacing=0.95)
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list("d", ["#d95b18", "#f8b794", "#f3f3f3", "#9cc4f5", "#1c66bd"]); M, rows = [], []
    for m, nm in (("BALANCE", "$\\lambda$"), ("MULTIMER", "$\\tau$")):
        for s in SETS:
            t = A9["transfer"][m][s]; M.append([t["delta"][z] for z in SETS]); rows.append(f"{SH[s]}, {nm}$=${t['value']:g}")
    M = np.array(M); d.imshow(M, cmap=cm, vmin=-5.1, vmax=5.1, aspect="auto"); d.set_xticks(range(4)); d.set_xticklabels(T2, fontsize=6.3, linespacing=0.9); d.set_yticks(range(8)); d.set_yticklabels(rows, fontsize=6.3); d.grid(False); d.tick_params(length=0); d.axhline(3.5, color="white", lw=2.5)
    for i in range(8):
        for j in range(4):
            d.text(j, i, f"{M[i, j]:+.1f}".replace("-", "−"), ha="center", va="center", fontsize=6.2, color=INK, fontweight="bold" if i % 4 == j else "normal")
    [d.spines[z].set_visible(False) for z in d.spines]; title(d, "d", "Transfer"); d.set_xlabel("Evaluated on", labelpad=1); legend(fig, b, 4, -0.02); save(fig, "fig_transfer")


if __name__ == "__main__":
    for f in (motivation, efficiency, agreement, combination, size, density):
        f()
