"""Figures of the analysis section with three model families (main text: evidence, number; appendix: density, conditions). Same size, font and colors as the figures of the
paper's current version; filled = Qwen2.5-Omni-7B, hollow = MiniCPM-o-2.6, light = Gemma 4 E4B. Aggregate numbers only (data/*.json).
Usage: python fig_analysis_three.py OUTDIR"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from three_runs import best_rate
H = os.path.dirname(os.path.abspath(__file__)); J = lambda f: json.load(open(f"{H}/data/{f}.json"))  # noqa: E731
OUT = sys.argv[1]; S = ("MER2025-FG", "MER2026-FG", "OV-MERD+"); S4 = (*S, "EmoS-MELD"); N = ("MER25", "MER26", "OV", "EmoS"); G = J("gemma_analysis_v101"); BB = ("7B", "MC", "G4")
NV, GR, OR, RD, DK = "#2F4B6E", "#5B9A8B", "#D9A54F", "#A8505A", "#333333"; NAMES = ("Qwen2.5-Omni-7B", "MiniCPM-o-2.6", "Gemma 4 E4B")
plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .7, "axes.edgecolor": DK, "xtick.major.width": .7, "ytick.major.width": .7, "xtick.major.size": 2.3, "ytick.major.size": 2.3, "pdf.fonttype": 42, "axes.labelpad": 1.5, "xtick.major.pad": 2, "ytick.major.pad": 2})
A8, A9, E67, FX, TD, TH, CAL, RS, U = (J(f) for f in ("analyses_v48", "analyses_v49", "equal_size_v67", "fixed_size_v82", "thinned_decoders_v81", "thinned_mer_v78", "calibrated_rate_v77", "reference_size_v58", "universal_rate_v57"))
CS, VT, T7, TM = J("count_or_spread_v95"), J("votes_v62"), J("thinned_transfer_v69"), J("thinned_transfer_v69_MC")
get = lambda d, g: (lambda b, s: G[g][s] if b == "G4" else d[f"{b}/{s}/seed1"])  # noqa: E731
an, eq, fx, td = get(A8, "analyses"), get(E67, "equal_size"), get(FX, "fixed_size"), get(TD, "thinned_decoders")
orc = lambda b, s: G["checklist"][s]["O"] if b == "G4" else A9[f"{b}/{s}"]["O"]  # noqa: E731
mean = lambda f: np.mean([f(s) for s in S], 0)  # noqa: E731


def tint(c, a=.42): r = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return tuple(a * x + 1 - a for x in r)
def face(m, c): return (c, "white", tint(c))[m]  # noqa: E302
def bar(ax, x, v, w, m, c, **k): ax.bar(x, v, w, facecolor=face(m, c), edgecolor=c, linewidth=.9, zorder=2, **k)  # noqa: E302
def dot(ax, x, y, m, c, mk="o", s=4.2, z=4, **k): ax.plot(x, y, mk, ms=s, mfc=face(m, c), mec=c, mew=.9, zorder=z, clip_on=False, **k)  # noqa: E302
def models(kind): return [Patch(facecolor=f, edgecolor="black", lw=.9) if kind == "bar" else Line2D([], [], marker="o", ls="", ms=4.6, mfc=f, mec="black", mew=.9) for f in ("black", "white", "#B8B8B8")]  # noqa: E302
def title(fig, ax, n, t, y=.012): b = ax.get_position() if not isinstance(ax, tuple) else None; x = (b.x0 + b.x1) / 2 if b else ax[0]; fig.text(x, y, f"$\\bf{{({n})}}$ {t}", ha="center", va="bottom", fontsize=8.5)  # noqa: E302
def legend(fig, h, l, x, y=1.03, ha="upper center", **k): fig.legend(handles=h, labels=l, ncol=len(l), loc=ha, bbox_to_anchor=(x, y), frameon=False, handlelength=k.pop("hl", .8), handleheight=.8, handletextpad=.4, columnspacing=k.pop("cs", 1.8), fontsize=8.5, borderaxespad=k.pop("bp", .5), **k)  # noqa: E302


def evidence():
    W_, H_ = 440, 126; fig = plt.figure(figsize=(W_ / 72, H_ / 72)); bx = lambda x, y, w, h: fig.add_axes([x / W_, y / H_, w / W_, h / H_])  # noqa: E731
    a = bx(21, 38, 103, 75); pos = (0, 1, 2.25, 3.25); ks = (("own", "words"), ("other", "words"), ("own", "groups"), ("other", "groups"))
    for i, (o, k) in enumerate(ks):
        for m, b in enumerate(BB): bar(a, pos[i] + (m - 1) * .275, mean(lambda s: eq(b, s)["coverage"][o][k]), .25, m, (GR, NV)[k == "groups"])
    a.set(xlim=(-.55, 3.8), ylim=(0, 113), yticks=(0, 25, 50, 75, 100), xticks=pos); a.set_xticklabels(["same\nclip", "other\nclip"] * 2, linespacing=.9); a.text(.5, 103, "words", ha="center"); a.text(2.75, 103, "groups", ha="center", weight="bold"); title(fig, a, "a", "Reference covered (%)")
    b_ = bx(161, 38, 68, 75)
    for i, s in enumerate(S):
        for m, b in enumerate(BB): y = -i - (m - 1) * .27; w, g = an(b, s)["agree"]["auroc_word"], an(b, s)["agree"]["auroc_group"]; b_.plot([w, g], [y, y], "-", color=DK, lw=.8, zorder=1); dot(b_, [w], [y], m, GR, s=4); dot(b_, [g], [y], m, NV, s=4)
    b_.set(xlim=(.5, .9), ylim=(-2.5, .85), xticks=(.5, .6, .7, .8, .9), yticks=(0, -1, -2), xlabel="AUROC"); b_.set_xticklabels([".5", ".6", ".7", ".8", ".9"]); b_.set_yticklabels(N[:3]); b_.text(.585, .5, "words", ha="center"); b_.text(.775, .5, "groups", ha="center", weight="bold"); title(fig, b_, "b", "Separating candidates")
    c = bx(253, 38, 80, 75)
    for i, s in enumerate(S):
        for m, b in enumerate(BB): x = i + (m - 1) * .26; o = orc(b, s); c.plot([x, x], [o["sel"], o["con"]], "-", color=DK, lw=.8, zorder=1); dot(c, [x], [o["sel"]], m, GR, s=4); dot(c, [x], [o["con"]], m, NV, s=4)
    c.set(xlim=(-.5, 2.5), ylim=(70.5, 99), yticks=(70, 80, 90), xticks=range(3)); c.set_ylim(70, 99); c.set_xticklabels(N[:3]); c.text(-.42, 95.6, "best combination"); c.text(2.5, 71.2, "best single answer", ha="right"); title(fig, c, "c", "Attainable EW-F")
    d, e = bx(364, 80.5, 74, 32.5), bx(364, 38, 74, 32.5); q = np.arange(1, 6)
    for m, b in enumerate(BB):
        bar(d, q + (m - 1) * .28, 100 * mean(lambda s: an(b, s)["novel"]["by_q"]), .25, m, NV); bar(e, q + (m - 1) * .28, 100 * mean(lambda s: an(b, s)["novel"]["gain_by_q"]), .25, m, OR)
    for ax in (d, e): ax.axhline(0, color=DK, lw=.6, zorder=3); ax.set(xlim=(.5, 5.5), xticks=q)
    d.set(ylim=(-5, 113), yticks=(0, 50, 100)); d.set_xticklabels([]); e.set(ylim=(-.9, 7.4), yticks=(0, 3, 6), xlabel="Diversity quintile"); d.text(.62, 92, "New sets (%)"); e.text(.62, 5.9, "Gain over MBR"); title(fig, d, "d", "Effect of diversity")
    legend(fig, models("dot"), NAMES, .5); fig.savefig(f"{OUT}/fig_evidence.pdf"); plt.close(fig)


def number():
    W_, H_ = 455, 130; fig = plt.figure(figsize=(W_ / 72, H_ / 72)); bx = lambda x, y, w, h: fig.add_axes([x / W_, y / H_, w / W_, h / H_])  # noqa: E731
    Y0, HH = 38, 76; a = bx(11, Y0, 96, HH); q = np.arange(1, 6)
    for m, b in enumerate(BB):
        d = {k: mean(lambda s: an(b, s)["disagree"][k]) for k in ("words_balance", "words_clipf")}; x = q + (m - 1) * .27
        for i in range(5): a.plot([x[i]] * 2, [d["words_clipf"][i], d["words_balance"][i]], "-", color=DK, lw=.7, zorder=1)
        dot(a, x, d["words_clipf"], m, GR, "s", 3.6, 3); dot(a, x, d["words_balance"], m, NV, "o", 4, 4)
    a.set(xlim=(.45, 5.55), ylim=(1, 5), yticks=(1, 2, 3, 4, 5), xticks=q, xlabel="Disagreement quintile"); dot(a, [.85], [4.68], 0, NV, "o", 4.6); dot(a, [.85], [4.12], 0, GR, "s", 4.2); a.text(1.1, 4.68, "BALANCE", va="center"); a.text(1.1, 4.12, "CLIP-F", va="center"); title(fig, a, "a", "Prediction size")
    b_ = bx(130, Y0, 92, HH); b_.axhline(0, color="black", lw=.6, ls=(0, (1, 1.6)), zorder=1)
    for m, b in enumerate(BB):
        ks = [str(i) for i in range(2, 7)]; x = [mean(lambda s: fx(b, s)["fixed"][k]["words"]) for k in ks]; y = [-mean(lambda s: fx(b, s)["fixed"][k]["minus"][0]) for k in ks]
        b_.plot(x, y, "-", color=RD if m < 2 else tint(RD, .62), lw=(1.3, .8, 1)[m], zorder=2); dot(b_, x, y, m, RD, s=4); dot(b_, [mean(lambda s: fx(b, s)["balance"]["words"])], [0], m, NV, s=5)
    b_.set(xlim=(1.7, 6.15), ylim=(-5, 1.3), yticks=(-4, -2, 0), xticks=(2, 3, 4, 5, 6), xlabel="Words per prediction"); b_.text(2.85, .42, "adaptive", ha="center"); b_.text(4.1, -2.7, "one size"); title(fig, b_, "b", "Adaptive or one size")
    c = bx(248, Y0, 92, HH); g = G["rate_first_run"]["grid"]; keep = [i for i, v in enumerate(g) if v != .4]; lam = [g[i] for i in keep]; col, mk = (NV, RD, GR, OR), ("o", "s", "^", "D"); c.axvline(1, color="black", lw=.6, ls=(0, (1, 1.6)), zorder=1); best = {}
    for i, s in enumerate(S4):
        E = []
        for b in BB:
            e = np.array([G["rate_first_run"]["ewf"][s][j] for j in keep]) if b == "G4" else np.array([A9[f"{b}/{s}"]["D"]["lam"][str(float(v))]["ew"] for v in lam]); best[b, s] = lam[int(e.argmax())]; E.append(e - e[lam.index(1.0)])
        y = np.mean(E, 0); k = int(y.argmax()); c.fill_between(lam, np.min(E, 0), np.max(E, 0), color=col[i], alpha=.13, lw=0, zorder=1); c.plot(lam, y, ls="-" if i != 2 else (0, (4, 1.5)), color=col[i], lw=1.1, zorder=3); dot(c, lam, y, 0, col[i], mk[i], 2.4, 3); dot(c, [lam[k]], [y[k]], 0, col[i], mk[i], 5.4, 5)
    c.set_xscale("log"); c.minorticks_off(); c.set(xlim=(.23, 4.35), ylim=(-7, 3.4), yticks=(-6, -4, -2, 0, 2), xticks=(.25, .5, 1, 2, 4), xlabel="Rate $\\lambda$"); c.set_xticklabels(["¼", "½", "1", "2", "4"]); title(fig, c, "c", "EW-F relative to $\\lambda=1$")
    d = bx(363, Y0, 90, HH); D_ = []
    def line(x, Y, cl, m, ls="-", **k):  # noqa: E306
        Y = np.array(Y, float); y = Y.mean(0); d.errorbar(x, y, [y - Y.min(0), Y.max(0) - y], fmt="none", ecolor=cl, elinewidth=.7, capsize=1.2, capthick=.6, alpha=.75, zorder=2); d.plot(x, y, ls=ls, color=cl, lw=1.1, zorder=3); dot(d, x, y, 0, cl, m, 3.2, 4); return y
    R69 = (T7["rows"], TM["rows"], G["thinned_rate"]["rows"]); ks = [f"group{i}" for i in (1, 2, 3, 4)] + ["full"]; line([R69[0][k]["groups"] for k in ks], [[r[k]["lam"] for k in ks] for r in R69], NV, "o")
    V = (VT["7B"], VT["MC"], G["votes"]); line([1.57, .98, .91], [[v[k]["best"] for k in ("one", "two", "three")] for v in V], OR, "D")
    for s, x, i in (("MER2026-FG", 1.744, 1), ("OV-MERD+", 1.661, 2)): line([x], [[best[b, s]] for b in BB], col[i], mk[i], "")
    Z = [[RS[f"{b}/{s}"] for s in S4] for b in ("7B", "MC")] + [[dict(size=G["reference_size"][s]["all"]["size"], best=G["reference_size"][s]["all"]["best"]) for s in S4]]; x = np.mean([[z["size"] for z in r] for r in Z], (0, 1)); line(x, [np.mean([z["best"] for z in r], 0) for r in Z], DK, "o", (0, (3.5, 1.5)))
    d.set(xlim=(.52, 2.62), ylim=(.4, 3.2), yticks=(.5, 1, 1.5, 2, 2.5, 3), xticks=(1, 2), xlabel="Groups per reference"); d.text(.56, 2.28, "thinned"); d.text(2.64, .47, "built from\nanswers", linespacing=.9, va="bottom", ha="right"); title(fig, d, "d", "Best rate by density")
    legend(fig, models("dot"), NAMES, .003, ha="upper left", cs=1.1, bp=0); legend(fig, [Line2D([], [], marker=mk[i], ls="-" if i != 2 else (0, (4, 1.5)), color=col[i], ms=4, lw=1.1) for i in range(4)], N, .998, ha="upper right", hl=1.7, cs=1.1, bp=0); fig.savefig(f"{OUT}/fig_number.pdf"); plt.close(fig); return best


DENS = {}


def joint(b, s, key="joint"):   # grid and EW-F by rate, mean of the three runs
    r = [G["calibrated_rate"][f"{s}/run{i}"] if b == "G4" else CAL[f"{b}/{s}/run{i}"] for i in (1, 2, 3)]; return r[0]["grid"], np.mean([z[key]["ewf"] for z in r], 0)


def density():
    W_, H_ = 219, 104; fig = plt.figure(figsize=(W_ / 72, H_ / 72)); ax = fig.add_axes([27 / W_, 23 / H_, 190 / W_, 66 / H_]); ps = (0, 1, 2, 3, 4.25)
    th = lambda b, s: (G["thinned"][s] if b == "G4" else TH[f"{b}/{s}"])["rows"]["1"]["best"]  # noqa: E731
    for m, b in enumerate(BB):
        src = G["count_or_spread"] if b == "G4" else CS; V = [[best_rate(*joint(b, s)) for s in S]] + [[src[f"{b}/{s}"][k]["best"] for s in S] for k in ("count", "spread", "cal")] + [[th(b, s) for s in S]]; DENS[b] = V
        for p, v in zip(ps, V): x = p + (m - 1) * .28; bar(ax, x, np.mean(v), .25, m, NV); ax.errorbar(x, np.mean(v), [[np.mean(v) - min(v)], [max(v) - np.mean(v)]], color=DK, lw=.9, capsize=1.6, capthick=.9, zorder=3)
    ax.axhline(1, color="black", lw=.9, ls=(0, (1, 1.6)), zorder=4); ax.set(xlim=(-.55, 4.8), ylim=(0, 3.2), yticks=(0, 1, 2, 3), xticks=ps); ax.set_xticklabels(["as\nsampled", "density\nonly", "relative\nonly", "both", "one\nemotion"], linespacing=.9); ax.set_ylabel("Best rate $\\lambda$")
    legend(fig, models("bar"), NAMES, .5, 1.0, cs=.75, bp=0); print({b: [(round(float(np.mean(v)), 2), round(min(v), 2), round(max(v), 2)) for v in V] for b, V in DENS.items()}); fig.savefig(f"{OUT}/fig_density.pdf"); plt.close(fig)


def conditions(heat):
    W_, H_ = 456, 132; fig = plt.figure(figsize=(W_ / 72, H_ / 72)); bx = lambda x, y, w, h: fig.add_axes([x / W_, y / H_, w / W_, h / H_])  # noqa: E731
    a = bx(18, 37, 113, 80); a.axvline(1, color="black", lw=.6, ls=(0, (1, 1.6)), zorder=1)
    for m, b in enumerate(BB):
        for key, ls in (("joint", "-"), ("cal", (0, (4, 1.5)))):
            r = [[(G["calibrated_rate"][f"{s}/run{i}"] if b == "G4" else CAL[f"{b}/{s}/run{i}"]) for i in (1, 2, 3)] for s in S]; g = r[0][0]["grid"]; y = np.mean([[z[key]["ewf"] for z in q] for q in r], (0, 1)); y = y - y[g.index(1.0)]; k = int(y.argmax())
            a.plot(g, y, ls=ls, color=NV if m < 2 else tint(NV, .6), lw=(1.3, .8, 1.1)[m], zorder=2); dot(a, [g[k]], [y[k]], m, NV, s=5)
    a.set_xscale("log"); a.minorticks_off(); a.set(xlim=(.24, 4.2), ylim=(-6, 2.9), yticks=(-6, -4, -2, 0, 2), xticks=(.25, .5, 1, 2, 4), xlabel="Rate $\\lambda$"); a.set_xticklabels(["¼", "½", "1", "2", "4"]); a.text(4.1, 2.25, "as sampled", ha="right"); a.text(1.05, -5.6, "calibrated"); title(fig, a, "a", "EW-F relative to $\\lambda=1$")
    b_ = bx(154, 37, 113, 80); b_.axhline(0, color="black", lw=.6, ls=(0, (1, 1.6)), zorder=1); ks = ("1", "2", "3", "4", "all")
    for m, b in enumerate(BB):
        x = mean(lambda s: [td(b, s)["rows"][k]["groups"] for k in ks])
        for d, c, mk, ls in (("MBR", OR, "D", "-"), ("CLIP-F", GR, "s", (0, (4, 1.5)))): y = mean(lambda s: [td(b, s)["rows"][k]["minus"][d][0] for k in ks]); b_.plot(x, y, ls=ls, color=c if m < 2 else tint(c, .62), lw=(1.3, .8, 1.1)[m], zorder=2); dot(b_, x, y, m, c, mk, 3.8)
    b_.set(xlim=(.65, 2), ylim=(-.4, 4.3), yticks=(0, 1, 2, 3, 4), xticks=(1, 1.5), xlabel="Groups per reference"); b_.text(.74, 2.75, "over MBR"); b_.text(1.98, .28, "over CLIP-F", ha="right"); title(fig, b_, "b", "Gain with thinned references")
    rows, M = heat; cm = LinearSegmentedColormap.from_list("d", [RD, "#FFFFFF", GR]); x0, cw, y1, rh = 340, 29, 124, 10.6
    c = fig.add_axes([0, 0, 1, 1]); c.set(xlim=(0, W_), ylim=(0, H_)); c.axis("off")
    for i, (r, v) in enumerate(zip(rows, M)):
        y = y1 - rh * (i + 1) - (3 if i > 3 else 0); c.text(x0 - 2.5, y + rh / 2, r, ha="right", va="center")
        for j, z in enumerate(v): c.add_patch(plt.Rectangle((x0 + j * cw, y), cw, rh, facecolor=cm(.5 + max(-.5, min(.5, z / 7.2))), lw=0)); c.text(x0 + (j + .5) * cw, y + rh / 2 - .3, ("+" if z > 0 else "−" if z < 0 else "") + f"{abs(z):.1f}", ha="center", va="center", weight="bold" if i % 4 == j else "normal")
    for j, n in enumerate(N): c.text(x0 + (j + .5) * cw, 32.5, n, ha="center", va="top")
    c.text(x0 + 2 * cw, 22.5, "Evaluated on", ha="center", va="top"); title(fig, ((x0 + 2 * cw) / W_,), "c", "Transfer"); legend(fig, models("dot"), NAMES, .31, 1.03, cs=1.4); fig.savefig(f"{OUT}/fig_conditions.pdf"); plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); evidence(); print({f"{b}/{s}": v for (b, s), v in number().items()}); density()
    HEAT = ([f"MER25, $\\lambda={2}$", "MER26, $\\lambda=1.5$", "OV, $\\lambda=1.5$", "EmoS, $\\lambda=0.8$", "MER25, $\\tau=0.1$", "MER26, $\\tau=0.25$", "OV, $\\tau=0.35$", "EmoS, $\\tau=0.45$"],
            [[2.4, .7, .4, -2.5], [1.7, .9, 1.0, -1.4], [1.7, .9, 1.0, -1.4], [-.9, -.5, -.6, .5], [.9, -.1, -2.2, -5.0], [.2, 1.7, -1.4, -2.6], [-.6, 1.4, -1.3, -2.4], [-1.3, 1.4, -1.5, -2.3]])   # main model, as in the current figure
    conditions(HEAT)
