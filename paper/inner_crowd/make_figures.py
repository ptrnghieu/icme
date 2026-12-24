"""All six figures of the paper as PowerPoint files, one slide per file, in one style (2026-12-24). Aggregate numbers only, except for the clip shown in Figure 2.

Palette = the colours of Figure 2: saturated blue and orange, the pastel hues of the emotion groups with a darker outline, neutral greys. Meaning in the data figures:
  blue BALANCE and what it builds on (groups, combinations) | orange CLIP-F | charcoal MBR | grey words, a single answer, voting | pink human references
  recall is blue and precision orange in Figures 1a and 2c
  circle BALANCE, square CLIP-F, diamond MBR, triangles voting; filled Qwen2.5-Omni-7B, open MiniCPM-o-2.6; 1.5 pt lines for the first, 1 pt for the second
Text is Arial at 8 pt (panel titles), 7.5 pt (axis labels, words) and 7 pt (ticks, annotations) in print; the slides are twice as large.
This script replaces figures_v3-v5.py and the TikZ sources for the six figures of the paper (the older scripts only draw figures that are no longer used).
SOFFICE_WRAPPER can name a wrapper script for LibreOffice. Usage: python make_figures.py OUTDIR CONTENT.tex [FRAMES_DIR]   (CONTENT: fig1_data_placeholder.tex for the repository; the real fig1_data.tex and the frames only for the
submitted paper, never committed). Writes OUTDIR/*.pptx and *.pdf."""
import json, re, sys
import numpy as np
from pptx.enum.shapes import MSO_SHAPE
from pptdraw import Ax, Fig, mix, to_pdf, width

COL, TEXT = 219.08 / 72.27, 455.24 / 72.27
INK, SUB, BLUE, ORANGE, GREY, LIGHT = "#1a1a1a", "#4a4a4a", "#257de0", "#f47230", "#9a9a9a", "#d4d4d4"
G = dict(scared="#cc79a7", sad="#56b4e9", mad="#e69f00", happy="#e8d21d", disgusted="#009e73", surprised="#8c8c8c", bad="#777777", calm="#4db6ac", strong="#8e7cc3", gray="#bbbbbb")
PINK = G["scared"]; edge = lambda c: mix(c, 0.85, "#000000"); tint = lambda c, t=0.28: mix(c, t)  # noqa: E731
THEME = dict(dk1=INK, lt1="#ffffff", dk2=SUB, lt2="#ededed", accent1=BLUE, accent2=ORANGE, accent3=PINK, accent4=G["mad"], accent5=G["sad"], accent6=G["disgusted"], hlink=BLUE, folHlink=G["strong"])
DASH, DOT, SD = "dash", "sysDot", "sysDash"
DEC = dict(BALANCE=(BLUE, None, "o"), CLIPF=(ORANGE, SD, "s"), MBR=(SUB, None, "D"), TOPK=(GREY, None, "t"), VOTE=(GREY, SD, "v"))
from three_runs import rate_curve  # noqa: E402
SETS, SH, BB = ("MER2025-FG", "MER2026-FG", "OV-MERD+"), ("MER25", "MER26", "OV"), (("7B", "Qwen2.5-Omni-7B", True), ("MC", "MiniCPM-o-2.6", False))
D = lambda f: json.load(open(f"data/{f}.json"))  # noqa: E731
A8, A9, FX, TD, CAL, CE, TH, RS = (D(f) for f in ("analyses_v48", "analyses_v49", "fixed_size_v82", "thinned_decoders_v81", "calibrated_rate_v77", "calibration_effect_v87", "thinned_mer_v78", "reference_size_v58"))
mean = lambda f: np.mean([f(s) for s in SETS], 0)  # noqa: E731
lw = lambda full: 1.5 if full else 1.0  # noqa: E731


def series(ax, x, y, dec, full, k=1.0, name=None, color=None, dash=0, kind=None):
    c, d, m = DEC.get(dec, (color, None, "o")); c, d, m = color or c, d if dash == 0 else dash, kind or m; n = name or dec; ax.curve(x, y, c, lw(full), d, name=n + " line"); ax.mark(x, y, m, c, full, k, name=n + " marker")


def model_legend(F, y):
    F.panel("legend"); w = [width(n, 7) for _, n, _ in BB]; x = F.W / 2 - (sum(w) + 0.1 * 2 + 0.3) / 2
    for (_, n, full), v in zip(BB, w):
        F.shape(MSO_SHAPE.OVAL, x, y, (4.9 - (0 if full else 1)) / 72, (4.9 - (0 if full else 1)) / 72, INK if full else "#ffffff", None if full else INK, 1.0, name="legend marker"); F.text(x + 0.07, y, n, 7, name="legend: " + n); x += v + 0.1 + 0.3


# ------------------------------------------------------------------ Figure 1
def motivation():
    F = Fig("fig_motivation", COL, 2.62, THEME); w, h = 1.13, 0.80; X = np.arange(3)
    a = Ax(F, (0.29, 1.62, w, h), (0.8, 8.6), (38, 97), [2, 4, 6, 8], [40, 60, 80], xlabel="Words per prediction", title=("(a)", "Prediction size"), group="(a) Prediction size")
    k = A9["7B/OV-MERD+"]["D"]["k"]; p = np.array(sorted((v["words"], v["p"], v["r"], v["ew"]) for v in k.values() if v["words"] >= 0.8)).T; x = np.append(p[0][p[0] < 8.6], 8.6); f = lambda i: np.interp(x, p[0], p[i])  # noqa: E731
    a.curve(x, f(1), ORANGE, 1.5, SD, "precision"); a.curve(x, f(2), BLUE, 1.5, DOT, "recall"); a.curve(x, f(3), INK, 2.0, name="EW-F")
    a.note(8.5, 88.5, "recall", "r"); a.note(8.5, 73.3, "EW-F", "r", b=1); a.note(8.5, 49.5, "precision", "r")

    def bars(box, u, v, cu, cv, lu, lv, top, ticks, t, g):
        ax = Ax(F, box, (-0.55, 2.55), (0, top), X, ticks, xl=SH, title=t, grid="y", group=g)
        for i in range(3): ax.bar(i - 0.19, u[i], 0.34, tint(cu, 0.5), edge(cu), lu + " " + SH[i]); ax.bar(i + 0.19, v[i], 0.34, tint(cv, 0.62), edge(cv), lv + " " + SH[i])
        ax.note(-0.47, top * 0.9, lu, va="base"); ax.note(2.52, top * 0.9, lv, "r", va="base", b=1)
    cov = lambda i: [100 * A9[f"7B/{s}"]["I"]["coverage"]["16"][i] for s in SETS]; size = lambda q: [A9[f"7B/{s}"]["D"][q] for s in SETS]  # noqa: E731
    bars((1.86, 1.62, w, h), cov(0), cov(1), GREY, BLUE, "words", "groups", 122, [0, 50, 100], ("(b)", "Coverage (%)"), "(b) Coverage")
    c = Ax(F, (0.29, 0.19, w, h), (-0.55, 2.55), (74, 100), X, [80, 90], xl=SH, title=("(c)", "Attainable EW-F"), grid="y", group="(c) Attainable EW-F")
    for i, s in enumerate(SETS): o = A9[f"7B/{s}"]["O"]; c.seg(i, o["sel"], i, o["con"], LIGHT, 2.2, name="difference"); c.mark([i], [o["sel"]], "o", GREY, k=1.25, name="best single answer"); c.mark([i], [o["con"]], "o", BLUE, k=1.25, name="best combination")
    c.note(-0.47, 98.0, "best combination", b=1); c.note(2.52, 76.3, "best single answer", "r")
    bars((1.86, 0.19, w, h), size("answer"), size("ref"), GREY, PINK, "one answer", "reference", 2.95, [0, 1, 2], ("(d)", "Groups per wheel"), "(d) Groups per wheel"); return F


# ------------------------------------------------------------------ Figure 3
def ablation():
    T, cur = {}, None
    for l in open("tab_ablation.tex"):
        if "Qwen2.5-Omni-7B" in l: cur = T.setdefault("7B", {})
        elif "MiniCPM-o-2.6" in l: cur = T.setdefault("MC", {})
        elif l.startswith("\\quad"):
            n, *v = l.split("&"); f = lambda z: float(re.sub(r"[^0-9.+-]", "", z.replace("$-$", "-")).replace("+", "")); n = n.replace("\\quad", "").strip()  # noqa: E731
            cur[next(k for k in ("one sampled", "per-clip", "both", "words instead", "groups treated", "greedy") if n.startswith(k))] = [f(z) for z in v]
    return T


def evidence():
    H, b0, h0 = 1.82, 0.49, 1.11; F = Fig("fig_evidence", TEXT, H, THEME)
    a = Ax(F, (0.41, b0, 1.12, h0), (0.5, 0.9), (-0.5, 2.85), [0.5, 0.6, 0.7, 0.8, 0.9], [2, 1, 0], [".5", ".6", ".7", ".8", ".9"], SH, "AUROC", title=("(a)", "Separating candidates"), grid="x", group="(a) Separating candidates")
    for i, s in enumerate(SETS):
        for k, n, full in BB:
            q = A8[f"{k}/{s}/seed1"]["agree"]; g, w = q["auroc_group"], q["auroc_word"]; y = 2 - i + (0.15 if full else -0.15); a.seg(w, y, g, y, LIGHT, 1.5, name="difference"); a.mark([w], [y], "o", GREY, full, name=f"words {SH[i]} {n}"); a.mark([g], [y], "o", BLUE, full, name=f"groups {SH[i]} {n}")
    a.note(0.60, 2.45, "words", "c", "base"); a.note(0.79, 2.45, "groups", "c", "base", b=1)
    b = Ax(F, (1.88, b0, 1.12, h0), (0, 1.03), (0, 1.03), [0, 0.5, 1], [0, 0.5, 1], ["0", ".5", "1"], ["0", ".5", "1"], "Group support", title=("(b)", "Share in reference"), group="(b) Share in reference"); R = {k: np.array([A9[f"{k}/{s}"]["I"]["reliability"] for s in SETS]) for k, _, _ in BB}
    r = R["7B"]; b.band(r[:, :, 2].mean(0), r[:, :, 3].min(0), r[:, :, 3].max(0), tint(BLUE, 0.2), "range over the benchmarks"); b.seg(0, 0, 1, 1, SUB, 0.7, DOT, "perfect calibration")
    for k, n, full in BB: series(b, R[k][:, :, 2].mean(0), R[k][:, :, 3].mean(0), "BALANCE", full, 0.9, "share " + n)
    b.note(0.04, 0.80, "understated"); b.note(1.0, 0.14, "overstated", "r")
    nov = lambda k, q: mean(lambda s: [100 * v for v in A8[f"{k}/{s}/seed1"]["novel"][q]]); Q = [1, 2, 3, 4, 5]  # noqa: E731
    c1 = Ax(F, (3.36, b0 + 0.62, 1.0, 0.49), (0.6, 5.4), (-8, 112), Q, [0, 50, 100], xl=False, title=("(c)", "Effect of diversity"), group="(c) New sets"); [series(c1, Q, nov(k, "by_q"), "BALANCE", full, 0.95, "new sets " + n) for k, n, full in BB]; c1.note(0.72, 93, "new sets (%)")
    c2 = Ax(F, (3.36, b0, 1.0, 0.50), (0.6, 5.4), (-1.0, 7.4), Q, [0, 3, 6], xlabel="Diversity quintile", group="(c) Gain over MBR"); [series(c2, Q, nov(k, "gain_by_q"), "MBR", full, 0.9, "gain " + n) for k, n, full in BB]; c2.note(0.72, 6.3, "gain over MBR")
    rows = (("one answer", "one sampled", "BALANCE"), ("per-clip F", "per-clip", "CLIPF"), ("both (MBR)", "both", "MBR"), ("exact words", "words instead", "BALANCE"), ("no co-occurrence", "groups treated", "BALANCE")); T = ablation()
    d = Ax(F, (5.36, b0, 0.90, h0), (-5.3, 1.0), (-0.6, 4.6), [-4, -2, 0], [4, 3, 2, 1, 0], ["−4", "−2", "0"], [q[0] for q in rows], "Change in EW-F", title=("(d)", "Components"), grid="x", group="(d) Components"); d.seg(0, -0.6, 0, 4.6, SUB, 0.7, DOT, "BALANCE = 0")
    for i, (lab, key, dec) in enumerate(rows):
        col, _, m = DEC[dec]
        for k, n, full in BB: v = T[k][key]; y = 4 - i + (0.19 if full else -0.19); d.seg(min(v), y, max(v), y, mix(col, 0.55), 1.0, name="range over the benchmarks"); d.mark([np.mean(v)], [y], m, col, full, name=f"{lab} {n}")
    model_legend(F, 0.075); return F


# ------------------------------------------------------------------ Figure 4
def number():
    H, wd, hh = 3.53, 1.60, 1.14; X, Y = (0.30, 2.52, 4.68), (2.18, 0.51); F = Fig("fig_number", TEXT, H, THEME); Q = [1, 2, 3, 4, 5]
    a = Ax(F, (X[0], Y[0], wd, hh), (0.7, 5.3), (1, 5), Q, Q, xlabel="Disagreement quintile", title=("(a)", "Words per prediction"), group="(a) Words per prediction")
    for k, n, full in BB:
        for key, dec in (("words_clipf", "CLIPF"), ("words_balance", "BALANCE")): series(a, Q, mean(lambda s: A8[f"{k}/{s}/seed1"]["disagree"][key]), dec, full, name=f"{dec} {n}")
    a.note(4.05, 4.35, "BALANCE", "r"); a.note(5.2, 2.33, "CLIP-F", "r")
    b = Ax(F, (X[1], Y[0], wd, hh), (1.7, 6.1), (-5, 1.3), [2, 3, 4, 5, 6], [-4, -2, 0], xlabel="Words per prediction", title=("(b)", "EW-F relative to BALANCE"), group="(b) One size for all clips"); b.seg(1.7, 0, 6.1, 0, SUB, 0.7, DOT, "BALANCE = 0")
    for k, n, full in BB:
        g = lambda z: float(mean(lambda s: z(FX[f"{k}/{s}/seed1"])))  # noqa: E731,B023
        top = g(lambda r: r["balance"]["ewf"]); q = [str(i) for i in range(2, 7)]; series(b, [g(lambda r, i=i: r["fixed"][i]["words"]) for i in q], [g(lambda r, i=i: r["fixed"][i]["ewf"]) - top for i in q], "", full, 0.95, "same size " + n, GREY, None)
        b.mark([g(lambda r: r["balance"]["words"])], [0], "o", BLUE, full, 1.3, "BALANCE " + n); b.mark([g(lambda r: r["permuted"]["words"])], [g(lambda r: r["permuted"]["ewf"]) - top], "X", BLUE, full, 1.0, "sizes shuffled " + n)
    b.note(2.85, 0.75, "BALANCE", "c"); b.note(2.86, -3.55, "sizes shuffled"); b.note(6.0, -2.35, "same size for every clip", "r")
    ks = ("1", "2", "3", "4", "6", "all"); c = Ax(F, (X[2], Y[0], wd, hh), (0.65, 2.0), (-0.4, 4.3), [1, 1.5], [0, 1, 2, 3, 4], ["1.0", "1.5"], xlabel="Groups per reference", title=("(c)", "Advantage of BALANCE"), group="(c) Advantage of BALANCE"); c.seg(0.65, 0, 2.0, 0, SUB, 0.7, DOT, "zero")
    for k, n, full in BB:
        x = mean(lambda s: [TD[f"{k}/{s}/seed1"]["rows"][q]["groups"] for q in ks])
        for dec, key in (("MBR", "MBR"), ("CLIPF", "CLIP-F")): series(c, x, mean(lambda s: [TD[f"{k}/{s}/seed1"]["rows"][q]["minus"][key][0] for q in ks]), dec, full, 0.95, f"over {key} {n}")
    c.note(1.12, 2.85, "over MBR", "r"); c.note(1.95, 0.60, "over CLIP-F", "r")
    d = Ax(F, (X[0], Y[1], wd, hh), (0.24, 4.2), (-6, 2.8), [0.25, 0.5, 1, 2, 4], [-6, -4, -2, 0, 2], ["¼", "½", "1", "2", "4"], xlabel=["Rate ", ("λ", dict(i=1))], title=("(d)", "EW-F relative to ", ("λ", dict(i=1)), " = 1"), log=True, group="(d) Rate"); d.seg(1, -6, 1, 2.8, SUB, 0.7, DOT, "rate 1")
    for k, n, full in BB:
        for key, ls in (("joint", None), ("cal", SD)):
            x = np.array(rate_curve(CAL, k, SETS[0], key)[0]); y = mean(lambda s: rate_curve(CAL, k, s, key)[1] - rate_curve(CAL, k, s, key)[1][list(x).index(1.0)]); i = int(y.argmax()); t = "as sampled " if key == "joint" else "calibrated "; d.curve(x, y, BLUE, lw(full), ls, t + n); d.mark([x[i]], [y[i]], "o", BLUE, full, 1.15, "best rate, " + t + n)
    d.note(4.1, 2.15, "as sampled", "r"); d.note(1.12, -4.6, "calibrated")
    y0 = [3.35 - 1.95 * i - 0.8 * j for i in (0, 1) for j in (0, 1)]; e = Ax(F, (X[1], Y[1], wd, hh), (64, 73.4), (0.1, 3.9), [64, 66, 68, 70, 72], y0, None, ["BALANCE", "CLIP-F"] * 2, "EW-F", title=("(e)", "Effect of calibrated support"), grid="x", group="(e) Effect of calibrated support")
    for i, (k, n, full) in enumerate(BB):
        for j, (key, dec) in enumerate((("bal", "BALANCE"), ("clipf", "CLIPF"))):
            col, _, m = DEC[dec]; y = y0[2 * i + j]; r, z = CE[k][f"raw_{key}"]["mean"], CE[k][f"cal_{key}"]["mean"]; e.seg(r, y, z, y, col, lw(full), name=f"{dec} calibration {n}", arrow=True); e.mark([r], [y], m, col, full, name=f"{dec} as sampled {n}"); e.note(z + 0.25, y, f"+{z - r:.1f}")
    f = Ax(F, (X[2], Y[1], wd, hh), (0.5, 2.65), (0.4, 2.95), [1, 1.5, 2, 2.5], [0.5, 1, 1.5, 2, 2.5], ["1.0", "1.5", "2.0", "2.5"], ["0.5", "1.0", "1.5", "2.0", "2.5"], "Groups per reference", title=("(f)", "Best rate ", ("λ", dict(i=1))), group="(f) Best rate"); f.seg(0.5, 1, 2.65, 1, SUB, 0.7, DOT, "rate 1")
    for k, n, full in BB:
        q = [RS[f"{k}/{s}"] for s in SETS]; series(f, np.mean([z["size"] for z in q], 0), np.exp(np.mean(np.log([z["best"] for z in q]), 0)), "", full, 1, "built from answers " + n, GREY, SD)
        t = lambda key: mean(lambda s: [TH[f"{k}/{s}"]["rows"][z][key] for z in ks])  # noqa: E731,B023
        series(f, t("groups"), np.exp(mean(lambda s: [np.log(TH[f"{k}/{s}"]["rows"][z]["best"]) for z in ks])), "", full, 1, "human references " + n, PINK, None)
    f.note(0.6, 2.05, "human references,\nthinned"); f.note(2.6, 0.62, "built from answers", "r"); model_legend(F, 0.075); return F


# ------------------------------------------------------------------ Figure 6
def curves():
    N, cur = {}, None
    for l in open("app_ncurve.tex").read().split("\\caption")[0].splitlines():
        m = re.match(r"\s*(MER2025-FG|MER2026-FG|OV-MERD\+)?\s*&\s*(.+?)\s*&(.+)\\\\", l)
        if m:
            cur = m.group(1) or cur; v = [float(x) for x in re.findall(r"\d+\.\d+", m.group(3))]
            if len(v) == 5: N.setdefault(cur, {})[m.group(2)] = v
    F = Fig("fig_ncurve", COL, 1.72, THEME); a = Ax(F, (0.40, 0.33, 2.02, 1.31), (-0.15, 4.08), (53, 72), range(5), [55, 60, 65, 70], [1, 2, 4, 8, 16], xlabel=["Sampled answers ", ("N", dict(i=1))], group="EW-F by number of answers")
    for key, dec, lab, dy in (("Majority", "VOTE", "Majority", 0), ("Top-$k$", "TOPK", ["Top-", ("k", dict(i=1))], 0), ("MBR", "MBR", "MBR", -0.45), ("\\textsc{Clip-F}", "CLIPF", "CLIP-F", 0.05), ("\\balance{}", "BALANCE", "BALANCE", 0.3)): y = np.mean([N[s][key] for s in SETS], 0); series(a, range(5), y, dec, True, 1.0); a.note(4.18, y[-1] + dy, lab, b=int(dec == "BALANCE"))
    t = F.text(0.085, 0.985, "EW-F", 7.5, "c", name="y label"); t.rotation = -90; return F


# ------------------------------------------------------------------ Figures 2 and 5: drawings
CM = 1 / 2.54


def chips(F, x, y, wmax, items, size=7.5, h=0.158, gap=0.028, vgap=0.03):
    """Words as rounded boxes in the colour of their group, wrapped to the width; x, y: top left corner. Returns the bottom."""
    cx, cy = x, y
    for g, t in items:
        w = width(t, size) + 4.6 / 72
        if cx > x and cx + w > x + wmax + 1e-6: cx, cy = x, cy - h - vgap
        F.box(cx, cy, w, h, "#ffffff" if g is None else tint(G[g]), SUB if g is None else edge(G[g]), 0.5, SD if g is None else None, t=t, size=size, name="word: " + t); cx += w + gap
    return cy - h


def content(path):
    """Macros of the clip shown in Figure 2 -> Python values."""
    t = "\n".join(l for l in open(path).read().splitlines() if not l.lstrip().startswith("%")); M = {}
    for m in re.finditer(r"\\def\\FO(\w+)\{", t):
        i, n = m.end(), 1
        while n: n += {"{": 1, "}": -1}.get(t[i], 0); i += 1
        M[m.group(1)] = t[m.end():i - 1]
    words = lambda s: [(a or None, b) for a, b in re.findall(r"\\chip(?:n|\{(\w+)\})\{([^}]*)\}", s)]; return M, words  # noqa: E731


def wheel(F, x, y, r, spec, labels):
    g = [q.split("/") for q in spec.split(",")]; st = 360 / len(g)
    for i, (fam, lab, n, u) in enumerate(g):
        a1 = 90 + st / 2 - st * i; F.sector(x, y, r, a1 - st, a1, mix(G[fam], 0.10 + 0.90 * int(n) / 9), "#ffffff", 0.6, name=f"sector: {lab}")
        am = np.radians(a1 - st / 2); c, s = np.cos(am), np.sin(am)
        if labels: F.text(x + 0.64 * r * c, y + 0.64 * r * s, n, 7.5, "c", name=f"count: {lab}", b=1); ha = "l" if c > 0.3 else "r" if c < -0.3 else "c"; k = 1.16 if ha != "c" else 1.24; F.text(x + k * r * c, y + k * r * s, lab, 7, ha, color=SUB, name=f"group: {lab}")
    for i, (fam, lab, n, u) in enumerate(g):
        a1 = 90 + st / 2 - st * i
        if u == "1": F.sector(x, y, 1.045 * r, a1 - st, a1, None, INK, 1.1, arc=True, name=f"predicted: {lab}")


def method(path, frames=None):
    M, words = content(path); H = 5.0 * CM; F = Fig("fig_method", TEXT, H, THEME); c = lambda v: v * CM; T = lambda x, y, t, size=7.5, **k: F.text(c(x), c(y), t, size, **k)  # noqa: E731
    head = lambda x, l, t: T(x, 4.72, [(l, dict(b=1)), " " + t], 8, va="base", name="title " + l); p, r = (lambda v: [(v, dict(i=1)), ("i", dict(i=1, sub=1))])("p"), [("r", dict(i=1)), ("i", dict(i=1, sub=1))]  # noqa: E731
    F.panel("separators"); [F.line(c(x), c(0.05), c(x), c(4.95), LIGHT, 0.6, name="separator") for x in (4.22, 8.60, 12.86)]
    # (a) sampling and extraction
    F.panel("(a) Sampling and extraction"); head(0.02, "(a)", "Sampling and extraction")
    for i, y in ((1, 4.42), (2, 3.79)):
        if frames: F.picture(f"{frames}/f{i}.jpg", c(0.02), c(y), c(1.05), c(0.59), f"video frame {i}")
        else: F.shape(MSO_SHAPE.RECTANGLE, c(0.545), c(y - 0.295), c(1.05), c(0.59), LIGHT, None, name=f"video frame {i}")
    u = np.linspace(0, 1.05, 90); F.poly([(c(0.02 + v), c(3.0 + 0.09 * np.sin(np.radians(v * 1900)) * np.sin(np.radians(v * 171)))) for v in u], SUB, 0.6, name="audio")
    q, line = [], ""   # subtitle, wrapped to the width of the frames
    for w in ("“" + M["sub"] + "”").split():
        if line and width(line + " " + w, 7, i=1) > c(1.24): q.append(line); line = w
        else: line = (line + " " + w).strip()
    T(0.02, 2.80, "\n".join(q + [line]), 7, va="t", i=1, name="subtitle"); F.box(c(0.02), c(0.98), c(1.05), c(0.66), "#ffffff", INK, 0.7, r=2, t="frozen\nMLLM", name="frozen MLLM"); F.line(c(0.545), c(1.42), c(0.545), c(1.0), SUB, 0.8, arrow=True, name="arrow")
    y, mid = 4.45, []; W, pad = 2.54, 0.09
    for b in ("i", "ii", "iii", "iv"):
        it = words(M["bubble" + b]); rows, cx = 1, 0.0   # height of the box from the number of rows
        for _, t in it:
            w = width(t, 7.5) + 4.6 / 72
            if cx and cx + w > c(W - 2 * pad) + 1e-6: rows += 1; cx = 0.0
            cx += w + 0.028
        h = (rows * 0.158 + (rows - 1) * 0.03) / CM + 2 * pad; F.box(c(1.58), c(y), c(W), c(h), "#ffffff", mix(SUB, 0.6), 0.5, r=3, name="answer " + b); chips(F, c(1.58 + pad), c(y - pad), c(W - 2 * pad), it); mid.append(y - h / 2); y -= h + 0.11
    T(1.6, y + 0.0, "… 12 more answers", 7, va="t", color=SUB); F.poly([(c(1.07), c(0.65)), (c(1.33), c(0.65)), (c(1.33), c(mid[0]))], SUB, 0.6, name="branch"); [F.line(c(1.33), c(m), c(1.58), c(m), SUB, 0.6, name="branch") for m in mid]; T(0.02, 0.17, "sampled ×16", 7, color=SUB)
    # (b) five wheels
    F.panel("(b) Groups on five wheels"); head(4.36, "(b)", "Groups on five wheels"); T(4.36, 4.32, "wheel 1", 7, color=SUB); wheel(F, c(6.41), c(3.02), c(0.88), M["wheela"], True)
    for x, k, n in ((4.86, "b", 2), (5.90, "c", 3), (6.94, "d", 4), (7.98, "e", 5)): wheel(F, c(x), c(0.92), c(0.42), M["wheel" + k], False); T(x, 0.24, str(n), 7, ha="c", color=SUB, name=f"wheel {n}")
    # (c) expected gain
    F.panel("(c) Expected gain per word"); head(8.74, "(c)", "Expected gain per word"); F.line(c(10.94), c(1.40), c(10.94), c(4.02), SUB, 0.6, name="zero"); bar = lambda x, y, w, col, n: F.shape(MSO_SHAPE.RECTANGLE, c(x + w / 2), c(y), c(abs(w)), c(0.13), col, None, name=n)  # noqa: E731
    for x, col, v in ((8.76, BLUE, r), (9.64, ORANGE, p)): bar(x, 4.31, 0.22, col, "legend"); T(x + 0.28, 4.31, ["Δ"] + v)
    T(12.68, 4.31, ["Δ"] + p + [" + Δ"] + r, ha="r")
    for y, k in ((3.72, "a"), (3.08, "b"), (2.44, "c"), (1.80, "d")):
        (g, t), = words(M["step" + k]); w = width(t, 7.5) + 4.6 / 72; F.box(c(10.52) - w, c(y) + 0.079, w, 0.158, "#ffffff" if g is None else tint(G[g]), SUB if g is None else edge(G[g]), 0.5, SD if g is None else None, t=t, name="word: " + t)
        if k != "a": F.text(c(10.52) - w - 0.03, c(y), "+", 7.5, "r")
        bar(10.94, y + 0.085, 1.65 * float(M["dr" + k]), BLUE, "change in recall"); bar(10.94, y - 0.085, 1.65 * float(M["dp" + k]), ORANGE, "change in precision"); T(12.68, y, M["gain" + k].replace("$", ""), ha="r")
    F.line(c(8.76), c(1.24), c(12.68), c(1.24), SUB, 0.6, SD, name="threshold"); T(8.76, 0.92, ["+ ", (re.sub(r"\\textit\{(.*)\}", r"\1", M["stepe"]), dict(i=1))]); T(12.68, 0.92, M["gaine"].replace("$", "").replace("\\leq", "≤").replace("  ", " "), ha="r"); T(8.76, 0.50, "stop", b=1)
    # (d) output
    F.panel("(d) Prediction"); head(13.0, "(d)", "Prediction"); W = c(3.0); T(13.0, 4.31, [("MBR", dict(b=1)), ": one answer"]); y = chips(F, c(13.0), c(4.10), W, words(M["mbr"])); F.text(c(13.0), y - 0.095, p + [" + "] + r + [f" = {M['umbr']}"], 7, color=SUB)
    T(13.0, 2.92, [("BALANCE", dict(b=1)), ": a new set"]); y = chips(F, c(13.0), c(2.71), W, words(M["bal"])); F.text(c(13.0), y - 0.095, p + [" + "] + r + [f" = {M['ubal']}"], 7, color=SUB); T(13.0, 1.11, "Human reference"); chips(F, c(13.0), c(0.90), W, words(M["ref"])); return F


def scoring():
    """Figure 5: wheel 1 of the metric and a made-up example (words and groups checked with the official mapping file)."""
    H = 4.66 * CM; F = Fig("fig_wheel", COL, H, THEME); c = lambda v: v * CM; T = lambda x, y, t, size=7.5, **k: F.text(c(x), c(y + 0.11), t, size, **{**dict(va="base"), **k})  # noqa: E731
    F.panel("(a) Groups on wheel 1"); T(0.02, 4.27, [("(a)", dict(b=1)), " Groups on wheel 1"], 8, name="title (a)"); R, x0, y0 = 1.95, 1.99, 2.03
    for g, a, d, u, v in (("happy", 120, 1.29, "joyful", "proud"), ("surprised", 60, 1.29, "amazed", "confused"), ("scared", 0, 1.2, "anxious", "worried"), ("sad", -60, 1.29, "lonely", "hurt"), ("disgusted", -120, 1.29, "appalled", "nauseated"), ("mad", 180, 1.2, "annoyed", "furious")):
        F.sector(c(x0), c(y0), c(R), a - 30, a + 30, tint(G[g], 0.32), "#ffffff", 1.2, name=f"sector: {g}"); x, y = x0 + d * np.cos(np.radians(a)), y0 + d * np.sin(np.radians(a)); T(x, y + 0.12, g, 7, ha="c", b=1); T(x, y - 0.18, u, 7, ha="c", color=SUB); T(x, y - 0.46, v, 7, ha="c", color=SUB)
    x = 4.30; F.panel("(b) Scoring a prediction"); T(x, 4.27, [("(b)", dict(b=1)), " Scoring a prediction"], 8, name="title (b)"); I = lambda s: (s, dict(i=1)); W = c(3.06); T(x, 3.70, [I("Ŷ")]); chips(F, c(x + 0.3), c(3.81) + 0.115, W, [("scared", "anxious"), ("scared", "worried"), ("mad", "annoyed")]); T(x, 2.72, [I("Y")]); chips(F, c(x + 0.3), c(2.83) + 0.115, W, [("scared", "nervous"), ("sad", "lonely")])
    F.line(c(x), c(2.53), c(7.68), c(2.53), LIGHT, 0.6, name="rule"); T(x, 2.04, [I("G"), "(", I("Ŷ"), ") = {scared, mad}"]); T(x, 1.66, [I("G"), "(", I("Y"), ") = {scared, sad}"]); T(x, 1.28, [I("P"), " = 1/2,  ", I("R"), " = 1/2"]); F.line(c(x), c(1.13), c(7.68), c(1.13), LIGHT, 0.6, name="rule")
    fw = [I("F"), ("w", dict(i=1, sub=1))]; T(x, 0.66, fw + [" from mean ", I("P"), " and ", I("R")]); T(x, 0.36, "over the clips; EW-F ="); T(x, 0.06, ["mean of "] + fw + [" over 5 wheels"]); return F


if __name__ == "__main__":
    out, data = sys.argv[1], sys.argv[2]; frames = sys.argv[3] if len(sys.argv) > 3 else None
    files = [f.save(out) for f in (motivation(), method(data, frames), evidence(), number(), scoring(), curves())]; to_pdf(files, out); print("\n".join(files))
