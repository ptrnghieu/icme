"""Composite figures of the main text (2026-12-22, figure plan of the checklist of 14/12). Aggregate numbers only; vector PDF, one style (rcParams,
decoder colours and helpers come from figures_v3.py, which still draws the per-benchmark appendix figures).
Encoding: decoder = colour of figures_v3.C; benchmark = ordinal ramp from the densest to the sparsest references, plus its own marker.
Inputs: data/analyses_v48.json, data/analyses_v49.json, data/votes_v62.json, data/frontier.json, data/reference_size_v58.json, app_ncurve.tex. Usage: python figures_v4.py"""
import json, re
import numpy as np
import figures_v3 as V3
from figures_v3 import plt, C, LS, INK, SUB, COL, TEXT, save

A8, A9, FR, RS = V3.A, json.load(open("data/analyses_v49.json")), V3.F, json.load(open("data/reference_size_v58.json"))
SETS = ["MER2025-FG", "MER2026-FG", "OV-MERD+"]
SH = dict(zip(SETS, ("MER25", "MER26", "OV")))
RAMP = dict(zip(SETS, ("#4a0d3f", "#a03683", "#e07ab6"))); MK = dict(zip(SETS, ("o", "s", "^")))
LAB = {"BALANCE": "BALANCE", "CLIPF": "CLIP-F", "MBR": "MBR", "TOPK": "Top-$k$", "VOTE": "Majority", "MULTIMER": "MultiMER", "KOFN": "Agent-MER", "GREEDY": "Greedy"}
W = dict(mec="white", mew=0.5)
plt.rcParams.update({"axes.titlelocation": "left", "axes.titlesize": 7.5, "axes.titlepad": 5})
g = lambda bb, s: A9[f"{bb}/{s}"]  # noqa: E731


T2 = ["MER\n25", "MER\n26", "OV"]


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
    X = np.arange(3); cw = [100 * g("7B", s)["I"]["coverage"]["16"][0] for s in SETS]; cg = [100 * g("7B", s)["I"]["coverage"]["16"][1] for s in SETS]
    b.bar(X - 0.2, cw, 0.36, color="#bdbdbd"); b.bar(X + 0.2, cg, 0.36, color=INK); b.set_xticks(X); b.set_xticklabels(T2, fontsize=6.3, linespacing=0.9); b.set_ylim(0, 118); b.set_yticks([0, 50, 100]); b.grid(axis="x", visible=False); title(b, "b", "Reference covered (%)")
    b.text(-0.42, 101, "words", fontsize=6.5, color=SUB); b.text(2.42, 101, "groups", fontsize=6.5, ha="right", fontweight="bold")
    for i, s in enumerate(SETS):
        o = g("7B", s)["O"]; c.plot([i, i], [o["sel"], o["con"]], color="#bdbdbd", lw=3, solid_capstyle="butt", zorder=1); c.plot([i], [o["sel"]], "o", ms=5, color="white", mec=INK, mew=1, zorder=3); c.plot([i], [o["con"]], "o", ms=5, color=INK, zorder=3)
    c.set_xlim(-0.6, 2.6); c.set_ylim(75, 98.5); c.set_xticks(X); c.set_xticklabels(T2, fontsize=6.3, linespacing=0.9); c.set_yticks([80, 90]); c.grid(axis="x", visible=False); title(c, "c", "Best attainable EW-F")
    c.text(-0.45, 95.2, "best combination", fontsize=6.5, fontweight="bold"); c.text(2.5, 76.3, "best single answer", fontsize=6.5, ha="right")
    an = [g("7B", s)["D"]["answer"] for s in SETS]; rf = [g("7B", s)["D"]["ref"] for s in SETS]
    d.bar(X - 0.2, an, 0.36, color="#bdbdbd"); d.bar(X + 0.2, rf, 0.36, color=INK); d.set_xticks(X); d.set_xticklabels(T2, fontsize=6.3, linespacing=0.9); d.set_ylim(0, 2.95); d.set_yticks([0, 1, 2]); d.grid(axis="x", visible=False); title(d, "d", "Groups per wheel")
    d.text(-0.42, 2.52, "one answer", fontsize=6.5, color=SUB); d.text(2.42, 2.52, "reference", fontsize=6.5, ha="right", fontweight="bold")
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


PARTS = [("Preprocessing", (5.62, 0, 0, 0), "#4a4a4a"), ("Media loading", (0.09, 0.56, 0.56, 0.56), "#9a9a9a"), ("Encoding, prefill", (0.44, 3.56, 3.56, 3.56), "#84b9f3"), ("Generation", (1.08, 1.76, 2.91, 3.68), "#257de0"), ("Extraction", (0.52, 0.46, 0.84, 1.13), "#0f4a96")]


def curves_n():
    """Appendix C.1: EW-F against the number of sampled answers, mean of the three benchmarks."""
    N = ncurve(); fig, (a,) = row(COL, 1.9, (0.42,), (2.5,))
    for key, k, m in (("\\balance{}", "BALANCE", "o"), ("\\textsc{Clip-F}", "CLIPF", "s"), ("MBR", "MBR", "D"), ("Top-$k$", "TOPK", "^"), ("Majority", "VOTE", "v")):
        a.plot(range(5), np.mean([N[s][key] for s in SETS], 0), color=C[k], ls=LS[k], marker=m, ms=3.4, lw=2 if k == "BALANCE" else 1.3, label=LAB[k], **W)
    a.set_xticks(range(5)); a.set_xticklabels([1, 2, 4, 8, 16]); a.set_ylim(53, 72.5); a.set_xlabel("Sampled answers $N$", labelpad=2); a.set_ylabel("EW-F", labelpad=1)
    legend(fig, a, 3, 0.0); save(fig, "fig_ncurve")


def efficiency():
    """Section 4.4: accuracy against latency on OV-MERD+ (description prompt)."""
    N = ncurve(); fig, (b,) = row(COL, 1.85, (0.42,), (2.5,))
    lat = [18.30, 19.67, 22.09]; bal = N["OV-MERD+"]["\\balance{}"][2:]; b.plot(lat, bal, color=C["BALANCE"], marker="o", ms=4.2, lw=2, zorder=4, **W)
    for x, y, n, o, ha in zip(lat, bal, (4, 8, 16), ((-5, -2), (-5, 1), (5, 1)), ("right", "right", "left")):
        b.annotate(f"$N={n}$", (x, y), xytext=o, textcoords="offset points", ha=ha, fontsize=7)
    b.annotate("BALANCE", (lat[1], bal[1]), xytext=(4, 9), textcoords="offset points", ha="center", fontsize=7, fontweight="bold")
    for x, y, k, m, t, o, ha in ((13.96, 61.89, "GREEDY", "o", "Greedy", (6, -2.5), "left"), (23.23, 68.21, "MBR", "D", "MBR", (6, -2), "left"), (22.13, 64.62, "TOPK", "^", "Top-$k$", (6, -2.5), "left"),
                                 (22.13, 57.20, "VOTE", "v", "Majority", (6, -2.5), "left"), (22.09, 68.52, "CLIPF", "s", "CLIP-F", (-6, -2.5), "right")):
        b.plot([x], [y], m, ms=4.4, color=C[k], **W); b.annotate(t, (x, y), xytext=o, textcoords="offset points", ha=ha, fontsize=7)
    for x, y, t, o, ha in ((24.43, 59.59, "USC$^\\dagger$", (0, 5), "center"), (29.37, 59.74, "USC", (0, 5), "center"), (22.53, 67.71, "LLM fusion", (4, -9), "left")):
        b.plot([x], [y], "P", ms=4.6, color="#ec4647", **W); b.annotate(t, (x, y), xytext=o, textcoords="offset points", ha=ha, fontsize=7)
    b.set_xlim(12.5, 30.8); b.set_xticks([15, 20, 25, 30]); b.set_ylim(55.5, 72.3); b.set_yticks([56, 60, 64, 68, 72]); b.set_xlabel("Latency (s per clip)", labelpad=2); b.set_ylabel("EW-F", labelpad=1)
    save(fig, "fig_efficiency")


def latency():
    """Appendix B.5: latency from the raw video file with the short-answer prompt."""
    fig, (c,) = row(COL, 1.45, (0.98,), (1.9,))
    rows = ["AffectGPT-RL", "Greedy", "BALANCE, $N=8$", "BALANCE, $N=16$"]; parts = PARTS
    y = np.arange(4)[::-1]; left = np.zeros(4)
    for n, v, col in parts:
        c.barh(y, v, 0.56, left=left, color=col, edgecolor="white", linewidth=0.8, label=n); left += np.array(v)
    for yy, tt in zip(y, (7.75, 6.34, 7.87, 8.93)):
        c.text(tt + 0.15, yy, f"{tt:.1f}", va="center", fontsize=6.8)
    c.set_yticks(y); c.set_yticklabels(rows); c.set_xlim(0, 10.6); c.set_xticks([0, 3, 6, 9]); c.grid(axis="y", visible=False); c.set_xlabel("Seconds per clip", labelpad=2)
    h, l = c.get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 0.0), handlelength=1.0, columnspacing=1.0, handletextpad=0.4, fontsize=7, labelspacing=0.3)
    save(fig, "fig_latency")


def agreement():
    fig, (a, b, c, d) = row(TEXT, 1.85, (0.44, 1.98, 3.52, 5.06), (1.16, 1.16, 1.16, 1.16))
    for i, s in enumerate(SETS):
        y = 2 - i
        for bb, o, fill in (("7B", 0.15, True), ("MC", -0.17, False)):
            w, gr = A8[f"{bb}/{s}/seed1"]["agree"]["auroc_word"], A8[f"{bb}/{s}/seed1"]["agree"]["auroc_group"]; a.plot([w, gr], [y + o] * 2, color="#cfcfcf", lw=1.4, zorder=1)
            for v, col, m in ((w, C["VOTE"], "v"), (gr, C["BALANCE"], "o")):
                a.plot([v], [y + o], m, ms=4.2, color=col if fill else "white", mec=col if not fill else "white", mew=1.0 if not fill else 0.5, zorder=3)
    a.set_xlim(0.5, 0.9); a.set_ylim(-0.6, 3.1); a.set_xticks([0.5, 0.6, 0.7, 0.8, 0.9]); a.set_xticklabels([".5", ".6", ".7", ".8", ".9"]); a.set_yticks([2, 1, 0]); a.set_yticklabels([SH[s] for s in SETS]); a.grid(axis="y", visible=False); a.set_xlabel("AUROC", labelpad=2); title(a, "a", "Discrimination")
    a.text(0.585, 2.55, "words", fontsize=6.5, ha="center"); a.text(0.77, 2.55, "groups", fontsize=6.5, ha="center")
    set_lines(b, lambda s: ([q[2] for q in g("7B", s)["I"]["reliability"]], [q[3] for q in g("7B", s)["I"]["reliability"]])); b.plot([0, 1], [0, 1], color=SUB, lw=0.8, ls=(0, (1, 1.5)), zorder=1)
    b.set_xlim(0, 1); b.set_ylim(0, 1); b.set_xticks([0, .5, 1]); b.set_xticklabels(["0", ".5", "1"]); b.set_yticks([0, .5, 1]); b.set_yticklabels(["0", ".5", "1"]); b.set_xlabel("Group support", labelpad=2); title(b, "b", "Share correct")
    NN = ["1", "2", "4", "8", "16"]
    for s in SETS:
        cv = g("7B", s)["I"]["coverage"]; c.plot(range(5), [100 * cv[n][1] for n in NN], color=RAMP[s], marker=MK[s], ms=3.2, lw=1.4, **W); c.plot(range(5), [100 * cv[n][0] for n in NN], color=RAMP[s], marker=MK[s], ms=3.2, lw=1.1, ls=(0, (3, 1.4)), **W)
    c.set_xticks(range(5)); c.set_xticklabels(NN); c.set_ylim(0, 100); c.set_yticks([0, 50, 100]); c.set_xlabel("Sampled answers $N$", labelpad=2); title(c, "c", "Coverage (%)"); c.text(1.5, 88, "groups", fontsize=6.5, ha="center"); c.text(1.5, 32, "words", fontsize=6.5, ha="center")
    for s in SETS:
        r = g("7B", s)["I"]["risk"]; x = [100 * v for v in r["grid"]]; d.plot(x, r["entropy"], color=RAMP[s], lw=1.5); d.plot([100], [r["entropy"][-1]], MK[s], color=RAMP[s], ms=4, clip_on=False, zorder=5, **W)
    d.set_xlim(10, 100); d.set_xticks([25, 50, 75, 100]); d.set_ylim(55, 90); d.set_yticks([60, 70, 80, 90]); d.set_xlabel("Clips kept (%)", labelpad=2); title(d, "d", "F-score of kept clips")
    legend(fig, b, 3, -0.02); save(fig, "fig_evidence")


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
    for ax, s, l in zip(axs, ("MER2025-FG", "OV-MERD+"), "ab"):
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
    CAL, TH = json.load(open("data/calibrated_rate_v77.json")), json.load(open("data/thinned_mer_v78.json"))
    fig, (a, b, c, d) = row(TEXT, 2.0, (0.3, 1.74, 3.3, 4.98), (1.1, 1.26, 1.26, 1.3)); X = np.arange(3)
    for k, col, m, ls in (("ref", INK, "D", "-"), ("balance", C["BALANCE"], "o", "-"), ("answer", C["GREEDY"], "o", (0, (3, 1.4)))):
        a.plot(X, [g("7B", s)["D"][k] for s in SETS], color=col, marker=m, ms=4, lw=1.4, ls=ls, **W)
    a.set_xticks(X); a.set_xticklabels(T2, fontsize=6.5, linespacing=0.9); a.set_ylim(1.0, 2.5); a.set_yticks([1, 1.5, 2, 2.5]); a.set_xlim(-0.3, 2.3); a.grid(axis="x", visible=False); title(a, "a", "Groups per wheel")
    a.text(0.08, 2.27, "reference", fontsize=6.3); a.text(2.2, 2.0, "BALANCE", fontsize=6.3, ha="right"); a.text(-0.2, 1.15, "sampled answer", fontsize=6.3)
    for ax, key, l, t in ((b, "joint", "b", "EW-F, support as sampled"), (c, "cal", "c", "EW-F, calibrated support")):
        for s in SETS:
            r = CAL[f"7B/{s}/run1"]; x, e = np.array(r["grid"]), np.array(r[key]["ewf"]); e = e - e[list(x).index(1.0)]; i = int(e.argmax()); ax.plot(x, e, color=RAMP[s], lw=1.5); ax.plot([x[i]], [e[i]], MK[s], ms=4.8, color=RAMP[s], label=SH[s], ls="-", zorder=4, **W)
        ax.set_xscale("log", base=2); ax.set_xticks([0.25, 0.5, 1, 2, 4]); ax.set_xticklabels(["¼", "½", "1", "2", "4"]); ax.minorticks_off(); ax.axvline(1, color=SUB, lw=0.7, ls=(0, (1, 1.5))); ax.set_ylim(-6, 3); ax.set_yticks([-6, -4, -2, 0, 2]); ax.set_xlabel("Rate $\\lambda$", labelpad=2); title(ax, l, t)
    q = [RS[f"7B/{s}"] for s in SETS]
    d.plot(np.mean([z["size"] for z in q], 0), np.exp(np.mean(np.log([z["best"] for z in q]), 0)), color=C["GREEDY"], marker="o", ms=4, lw=1.4, ls=(0, (3, 1.4)), **W)
    for s in SETS:
        r = TH[f"7B/{s}"]["rows"]; k = ("1", "2", "3", "4", "6", "all"); d.plot([r[z]["groups"] for z in k], [r[z]["best"] for z in k], color=RAMP[s], marker=MK[s], ms=3.0, lw=1.4, **W); d.plot([r["all"]["groups"]], [r["all"]["best"]], MK[s], ms=5.4, color=RAMP[s], zorder=5, **W)
    d.axhline(1, color=SUB, lw=0.7, ls=(0, (1, 1.5))); d.set_xlim(0.55, 2.65); d.set_ylim(0.4, 3.0); d.set_yticks([0.5, 1, 1.5, 2, 2.5]); d.set_xlabel("Groups per reference", labelpad=2); title(d, "d", "Best rate $\\lambda$"); d.text(2.36, 2.72, "built from\nanswers", fontsize=6.3, ha="right", linespacing=0.95, va="center"); d.text(0.62, 1.55, "thinned", fontsize=6.3)
    legend(fig, b, 3, -0.02); save(fig, "fig_transfer")


if __name__ == "__main__":
    for f in (motivation, efficiency, curves_n, latency, agreement, combination, size, density):
        f()
