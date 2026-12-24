"""The two composite figures of section 5 (2026-12-24). Aggregate numbers only; style, colours and helpers come from figures_v3.py and figures_v4.py.
Encoding, the same in every panel: colour = decoder (or grey/black for words/groups and references), filled marker = Qwen2.5-Omni-7B, open marker = MiniCPM-o-2.6;
where benchmarks are shown separately, marker shape = benchmark. Every other value is the mean of the three benchmarks (first sampling run unless the data file says otherwise).
Inputs: data/{analyses_v48,analyses_v49,fixed_size_v82,thinned_decoders_v81,calibrated_rate_v77,calibration_effect_v87,thinned_mer_v78,reference_size_v58}.json. Usage: python figures_v5.py"""
import json
import numpy as np
from matplotlib.lines import Line2D
import figures_v4 as V4
from figures_v4 import plt, C, LS, INK, SUB, TEXT, SETS, SH, MK, RAMP, save

L = lambda f: json.load(open(f"data/{f}.json"))  # noqa: E731
A8, A9, FX, TD, CAL, CE, TH, RS = (L(f) for f in ("analyses_v48", "analyses_v49", "fixed_size_v82", "thinned_decoders_v81", "calibrated_rate_v77", "calibration_effect_v87", "thinned_mer_v78", "reference_size_v58"))
BB = (("7B", "Qwen2.5-Omni-7B", True), ("MC", "MiniCPM-o-2.6", False)); GREY = "#a8a8a8"
mean = lambda f: np.mean([f(s) for s in SETS], 0)  # noqa: E731


def mk(col, full, ms=4.2):
    """Marker style: filled for the main backbone, open for the second model family."""
    return dict(ms=ms, mfc=col if full else "white", mec=col if not full else "white", mew=1.0 if not full else 0.5)


def title(ax, letter, text):
    ax.set_title(rf"$\bf{{({letter})}}$ {text}", loc="left", fontsize=7.5, x=0.0, pad=4)


def axes(fig, W, H, l, b, w, h):
    return fig.add_axes([l / W, b / H, w / W, h / H])


def ref_line(ax, y=None, x=None):
    (ax.axhline(y, color=SUB, lw=0.7, ls=(0, (1, 1.5)), zorder=1) if x is None else ax.axvline(x, color=SUB, lw=0.7, ls=(0, (1, 1.5)), zorder=1))


def evidence():
    W, H = TEXT, 1.72; fig = plt.figure(figsize=(W, H)); b0, h0 = 0.36, 1.12
    a, b, c1, c2, d = (axes(fig, W, H, *p) for p in ((0.40, b0, 1.12, h0), (1.86, b0, 1.12, h0), (3.34, b0 + 0.62, 0.96, 0.50), (3.34, b0, 0.96, 0.50), (5.36, b0, 0.92, h0)))
    # (a) discrimination of single candidates: word support against group support
    for i, s in enumerate(SETS):
        for k, _, full in BB:
            g, w = A8[f"{k}/{s}/seed1"]["agree"]["auroc_group"], A8[f"{k}/{s}/seed1"]["agree"]["auroc_word"]; y = 2 - i + (0.14 if full else -0.14)
            a.plot([w, g], [y, y], color="#d9d9d9", lw=1.6, zorder=1, solid_capstyle="butt"); a.plot([w], [y], "o", **mk(GREY, full), zorder=3); a.plot([g], [y], "o", **mk(INK, full), zorder=3)
    a.set_yticks([2, 1, 0]); a.set_yticklabels([SH[s] for s in SETS]); a.set_ylim(-0.5, 2.75); a.set_xlim(0.5, 0.9); a.set_xticks([0.5, 0.6, 0.7, 0.8, 0.9]); a.set_xticklabels([".5", ".6", ".7", ".8", ".9"]); a.set_xlabel("AUROC", labelpad=1.5); a.grid(axis="y", visible=False)
    a.text(0.60, 2.42, "words", fontsize=6.5, color=SUB, ha="center"); a.text(0.80, 2.42, "groups", fontsize=6.5, ha="center", fontweight="bold"); title(a, "a", "Separating candidates")
    # (b) calibration of group support
    b.plot([0, 1], [0, 1], color=SUB, lw=0.7, ls=(0, (1, 1.5)), zorder=1)
    for s in SETS:
        r = A9[f"7B/{s}"]["I"]["reliability"]; b.plot([z[2] for z in r], [z[3] for z in r], color=RAMP[s], lw=1.3, marker=MK[s], ms=3.2, mec="white", mew=0.4, label=SH[s])
    b.set_xlim(0, 1.02); b.set_ylim(0, 1.02); b.set_xticks([0, 0.5, 1]); b.set_xticklabels(["0", ".5", "1"]); b.set_yticks([0, 0.5, 1]); b.set_yticklabels(["0", ".5", "1"]); b.set_xlabel("Group support", labelpad=1.5); title(b, "b", "Share in reference"); b.text(0.03, 0.72, "under-\nstated", fontsize=6.3, color=SUB, linespacing=0.95)
    b.legend(loc="lower right", fontsize=6.3, handlelength=1.3, handletextpad=0.3, labelspacing=0.15, borderaxespad=0.1)
    # (c) new sets and gain over MBR by the diversity of the answers
    for k, _, full in BB:
        n = mean(lambda s: [100 * v for v in A8[f"{k}/{s}/seed1"]["novel"]["by_q"]]); g = mean(lambda s: [100 * v for v in A8[f"{k}/{s}/seed1"]["novel"]["gain_by_q"]])
        for ax, v in ((c1, n), (c2, g)):
            ax.plot(range(1, 6), v, "-o", color=C["BALANCE"], lw=1.4 if full else 1.0, **mk(C["BALANCE"], full, 3.8), zorder=3 if full else 4)
    for ax in (c1, c2): ax.set_xlim(0.6, 5.4); ax.set_xticks(range(1, 6))
    c1.set_xticklabels([]); c1.set_ylim(-6, 108); c1.set_yticks([0, 50, 100]); c2.set_ylim(-1.0, 6.6); c2.set_yticks([0, 3, 6]); c2.set_xlabel("Diversity quintile", labelpad=1.5); title(c1, "c", "New sets, gain over MBR")
    c1.text(0.75, 82, "new sets (%)", fontsize=6.3, color=SUB); c2.text(0.75, 4.9, "gain (points)", fontsize=6.3, color=SUB)
    # (d) replacing one component of BALANCE
    rows = (("one answer", "one sampled"), ("per-clip F", "per-clip"), ("both (MBR)", "both"), ("exact words", "words instead"), ("no co-occurrence", "groups treated"))
    T = ablation()
    for i, (lab, key) in enumerate(rows):
        for k, _, full in BB:
            for s, v in zip(SETS, T[k][key]):
                d.plot([v], [4 - i + (0.19 if full else -0.19)], MK[s], **mk(INK, full, 3.5), zorder=3)
    ref_line(d, x=0); d.set_yticks([4, 3, 2, 1, 0]); d.set_yticklabels([r[0] for r in rows]); d.set_ylim(-0.6, 4.6); d.set_xlim(-5.3, 1.1); d.set_xticks([-4, -2, 0]); d.grid(axis="y", visible=False); d.set_xlabel("Change in EW-F", labelpad=1.5); title(d, "d", "Components")
    h = [Line2D([], [], ls="none", marker="o", **mk(INK, f, 4.4)) for _, _, f in BB]; fig.legend(h, [n for _, n, _ in BB], loc="upper center", ncol=2, bbox_to_anchor=(0.5, 0.03), handletextpad=0.2, columnspacing=1.6, fontsize=7)
    save(fig, "fig_evidence")


def ablation():
    """Rows of tab_ablation.tex as numbers: model -> row -> three benchmarks."""
    import re
    T, cur = {}, None
    for l in open("tab_ablation.tex"):
        if "Qwen2.5-Omni-7B" in l: cur = T.setdefault("7B", {})
        elif "MiniCPM-o-2.6" in l: cur = T.setdefault("MC", {})
        elif l.startswith("\\quad"):
            n, *v = l.split("&"); f = lambda z: float(re.sub(r"[^0-9.+-]", "", z.replace("$-$", "-")).replace("+", "")); n = n.replace("\\quad", "").strip()  # noqa: E731
            cur[next(k for k in ("one sampled", "per-clip", "both", "words instead", "groups treated", "greedy") if n.startswith(k))] = [f(z) for z in v]
    return T


def number():
    W, H = TEXT, 3.32; fig = plt.figure(figsize=(W, H)); X, wd, hh = (0.36, 2.52, 4.72), 1.52, 1.12; Y = (1.98, 0.36)
    (a, b, c), (d, e, f) = [[axes(fig, W, H, x, y, wd, hh) for x in X] for y in Y]
    # (a) size of a prediction against the disagreement of the answers
    for k, _, full in BB:
        for key, n, m in (("words_clipf", "CLIPF", "s"), ("words_balance", "BALANCE", "o")):
            a.plot(range(1, 6), mean(lambda s: A8[f"{k}/{s}/seed1"]["disagree"][key]), color=C[n], ls=LS[n], marker=m, lw=1.6 if full else 1.0, **mk(C[n], full, 3.8))
    a.set_xticks(range(1, 6)); a.set_xlim(0.7, 5.3); a.set_ylim(1, 5); a.set_yticks([1, 2, 3, 4, 5]); a.set_xlabel("Disagreement quintile", labelpad=1.5); title(a, "a", "Words per prediction")
    a.text(4.05, 4.35, "BALANCE", fontsize=6.5, ha="right"); a.text(5.2, 2.35, "CLIP-F", fontsize=6.5, ha="right")
    # (b) one size for all clips, relative to BALANCE
    for k, _, full in BB:
        g = lambda z: float(mean(lambda s: z(FX[f"{k}/{s}/seed1"])))  # noqa: E731,B023
        top = g(lambda r: r["balance"]["ewf"]); x = [g(lambda r, q=q: r["fixed"][str(q)]["words"]) for q in range(2, 7)]; y = [g(lambda r, q=q: r["fixed"][str(q)]["ewf"]) - top for q in range(2, 7)]
        b.plot(x, y, color=SUB, marker="o", lw=1.4 if full else 1.0, **mk(SUB, full, 3.6)); b.plot([g(lambda r: r["balance"]["words"])], [0], "*", **mk(C["BALANCE"], full, 9), zorder=5)
        b.plot([g(lambda r: r["permuted"]["words"])], [g(lambda r: r["permuted"]["ewf"]) - top], "X", **mk(C["BALANCE"], full, 5), zorder=5)
    ref_line(b, y=0); b.set_xlim(1.7, 6.1); b.set_ylim(-5, 1.3); b.set_xticks(range(2, 7)); b.set_yticks([-4, -2, 0]); b.set_xlabel("Words per prediction", labelpad=1.5); title(b, "b", "EW-F relative to BALANCE")
    b.text(2.85, 0.55, "BALANCE", fontsize=6.5, ha="center"); b.text(3.35, -3.25, "sizes shuffled", fontsize=6.5, va="center"); b.text(6.0, -2.55, "same size for every clip", fontsize=6.5, ha="right", va="center", color=SUB)
    # (c) lead over the utility-based decoders when references are thinned
    ks = ("1", "2", "3", "4", "6", "all")
    for k, _, full in BB:
        x = mean(lambda s: [TD[f"{k}/{s}/seed1"]["rows"][q]["groups"] for q in ks])
        for n, key, m in (("MBR", "MBR", "D"), ("CLIPF", "CLIP-F", "s")):
            c.plot(x, mean(lambda s: [TD[f"{k}/{s}/seed1"]["rows"][q]["minus"][key][0] for q in ks]), color=C[n], ls=LS[n], marker=m, lw=1.4 if full else 1.0, **mk(C[n], full, 3.6))
    ref_line(c, y=0); c.set_xlim(0.65, 2.0); c.set_ylim(-0.4, 4.3); c.set_yticks([0, 1, 2, 3, 4]); c.set_xticks([1, 1.5]); c.set_xlabel("Groups per reference", labelpad=1.5); title(c, "c", "Advantage of BALANCE")
    c.text(1.08, 2.75, "over MBR", fontsize=6.5, ha="right"); c.text(1.93, 0.62, "over CLIP-F", fontsize=6.5, ha="right")
    # (d) rate, support as sampled and calibrated
    for k, _, full in BB:
        for key, ls in (("joint", "-"), ("cal", (0, (2.2, 1.2)))):
            x = np.array(CAL[f"{k}/{SETS[0]}/run1"]["grid"]); y = mean(lambda s: np.array(CAL[f"{k}/{s}/run1"][key]["ewf"]) - CAL[f"{k}/{s}/run1"][key]["ewf"][list(x).index(1.0)]); i = int(y.argmax())
            d.plot(x, y, color=C["BALANCE"], ls=ls, lw=1.5 if full else 1.0); d.plot([x[i]], [y[i]], "o", **mk(C["BALANCE"], full, 4.6), zorder=5)
    ref_line(d, x=1); d.set_xscale("log", base=2); d.set_xticks([0.25, 0.5, 1, 2, 4]); d.set_xticklabels(["¼", "½", "1", "2", "4"]); d.minorticks_off(); d.set_xlim(0.24, 4.2); d.set_ylim(-6, 2.6); d.set_yticks([-6, -4, -2, 0, 2]); d.set_xlabel("Rate $\\lambda$", labelpad=1.5)
    title(d, "d", "EW-F relative to $\\lambda=1$"); d.text(4.1, 1.95, "as sampled", fontsize=6.5, ha="right", va="center"); d.text(1.12, -4.6, "calibrated", fontsize=6.5, ha="left", va="center")
    # (e) what calibration adds to each decoder
    lab = []
    for i, (k, n, full) in enumerate(BB):
        for j, (key, col, m, dn) in enumerate((("bal", "BALANCE", "o", "BALANCE"), ("clipf", "CLIPF", "s", "CLIP-F"))):
            y = 3.35 - 1.95 * i - 0.8 * j; r, z = CE[k][f"raw_{key}"]["mean"], CE[k][f"cal_{key}"]["mean"]
            e.annotate("", (z, y), (r, y), arrowprops=dict(arrowstyle="-|>", color=C[col], lw=1.4 if full else 1.0, shrinkA=2, shrinkB=0, mutation_scale=6)); e.plot([r], [y], m, **mk(C[col], full, 4.2), zorder=4); e.text(z + 0.25, y, f"+{z - r:.1f}", va="center", fontsize=6.5); lab.append((y, dn))
    e.set_yticks([y for y, _ in lab]); e.set_yticklabels([t for _, t in lab]); e.set_ylim(0.1, 3.9); e.set_xlim(64, 73.4); e.set_xticks([64, 66, 68, 70, 72]); e.grid(axis="y", visible=False); e.set_xlabel("EW-F", labelpad=1.5); title(e, "e", "Effect of calibrated support")
    # (f) best rate against the density of the references
    for k, _, full in BB:
        q = [RS[f"{k}/{s}"] for s in SETS if f"{k}/{s}" in RS]
        if q: f.plot(np.mean([z["size"] for z in q], 0), np.exp(np.mean(np.log([z["best"] for z in q]), 0)), color=GREY, marker="o", ls=(0, (3, 1.4)), lw=1.4 if full else 1.0, **mk(GREY, full, 3.8))
        t = lambda key: mean(lambda s: [TH[f"{k}/{s}"]["rows"][z][key] for z in ks])  # noqa: E731,B023
        f.plot(t("groups"), np.exp(mean(lambda s: [np.log(TH[f"{k}/{s}"]["rows"][z]["best"]) for z in ks])), color=INK, marker="o", lw=1.4 if full else 1.0, **mk(INK, full, 3.8))
    ref_line(f, y=1); f.set_xlim(0.5, 2.65); f.set_ylim(0.4, 2.95); f.set_yticks([0.5, 1, 1.5, 2, 2.5]); f.set_xticks([1, 1.5, 2, 2.5]); f.set_xlabel("Groups per reference", labelpad=1.5); title(f, "f", "Best rate $\\lambda$")
    f.text(0.6, 2.05, "human references,\nthinned", fontsize=6.5, va="center", linespacing=0.95); f.text(2.6, 0.62, "built from answers", fontsize=6.5, ha="right", color=SUB)
    h = [Line2D([], [], ls="none", marker="o", **mk(INK, fl, 4.4)) for _, _, fl in BB]; fig.legend(h, [n for _, n, _ in BB], loc="upper center", ncol=2, bbox_to_anchor=(0.5, 0.02), handletextpad=0.2, columnspacing=1.6, fontsize=7)
    save(fig, "fig_number")


if __name__ == "__main__":
    evidence(); number()
