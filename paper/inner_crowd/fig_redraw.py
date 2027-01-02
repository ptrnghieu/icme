"""Figures 1, 2, 6, 7 and 8 of the paper, drawn from the aggregate numbers in data/ (same page size, font and colors as the figures they replace).
Figure 2 shows one OV-MERD+ clip: its content is read from a file that stays outside the repository (MER terms). Without that file a dummy example is drawn.
Usage: python fig_redraw.py OUTDIR [CASE.json]        CASE.json is written by fig2_case.py"""
import json, os, re, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Patch, PathPatch, Polygon, Rectangle, Wedge
from matplotlib.path import Path
from matplotlib.textpath import TextPath
H = os.path.dirname(os.path.abspath(__file__)); J = lambda f: json.load(open(f"{H}/data/{f}.json"))  # noqa: E731
S = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"); SHORT = ("MER25", "MER26", "OV", "EmoS"); NAMES = ("Qwen2.5-Omni-7B", "MiniCPM-o-2.6", "Gemma 4 E4B")
NV, GR, OR, RD, DK, MID = "#2F4B6E", "#5B9A8B", "#D9A54F", "#A8505A", "#333333", "#8A8A8A"; BC = (NV, RD, GR, OR); BM = "os^D"; BS = ("-", "-", (0, (4, 1.6)), "-")
plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .7, "axes.edgecolor": DK, "xtick.major.width": .7, "ytick.major.width": .7,
                     "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.major.pad": 2, "ytick.major.pad": 2, "axes.labelpad": 2, "pdf.fonttype": 42, "legend.frameon": False})


def tint(c, a=.42): r = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return tuple(a * x + 1 - a for x in r)
def page(w, h): f = plt.figure(figsize=(w / 72, h / 72)); return f, lambda x, y, a, b: f.add_axes([x / w, y / h, a / w, b / h])  # noqa: E302
def canvas(f, w, h): a = f.add_axes([0, 0, 1, 1], zorder=-1); a.set(xlim=(0, w), ylim=(0, h)); a.axis("off"); return a  # noqa: E302
def title(f, w, h, x, n, t, y=1.5, ha="center"): f.text(x / w, y / h, f"$\\bf{{({n})}}$ {t}", ha=ha, va="bottom", fontsize=8.5)  # noqa: E302
def width(s, fs, **k): return TextPath((0, 0), s, size=fs, prop=FontProperties(family="STIXGeneral", **k)).get_extents().width if s.strip() else 0  # noqa: E302


# ------------------------------------------------------------------ Figure 1: why the number of emotions is hard to set
def teaser(out):
    W, HH = 219, 180; f, bx = page(W, HH); A9, FR, G = J("analyses_v49"), J("frontier")["Qwen2.5-Omni-7B"], J("gemma_analysis_v101"); res = {}
    f.legend(handles=[Line2D([], [], color=BC[i], marker=BM[i], ms=4.6, lw=1.3, ls=BS[i]) for i in range(4)], labels=SHORT, ncol=4, loc="upper center", bbox_to_anchor=(.53, 1.025), fontsize=8.5, handlelength=1.9, handletextpad=.4, columnspacing=1.5)
    a = bx(28, 108, 74, 54); k = np.arange(1, 9)
    for i, s in enumerate(S):
        v = np.array([x[1] for x in FR[s]["TOPK"][:8]]); v = v - v.max(); b = int(v.argmax()); a.plot(k, v, color=BC[i], ls=BS[i], lw=1.2, zorder=2); a.plot(k, v, BM[i], ms=2.2, color=BC[i], zorder=2); a.plot(k[b], 0, BM[i], ms=6, mfc=BC[i], mec="white", mew=.6, zorder=4, clip_on=False); res[s] = [round(float(x), 2) for x in v]
    a.set(xlim=(.7, 8.3), ylim=(-12.5, .9), xticks=(2, 4, 6, 8), yticks=(-10, -5, 0)); a.set_yticklabels(["$-$10", "$-$5", "0"]); a.set_ylabel("$\\Delta$ EW-F", labelpad=-1); title(f, W, HH, 65, "a", "Words kept ($k$)", 87)
    c = bx(141, 108, 76, 54)
    for i, s in enumerate(S):
        ref = A9[f"7B/{s}"]["D"]["ref"]; x = (A9[f"7B/{s}"]["D"]["answer"], A9[f"MC/{s}"]["D"]["answer"], G["groups_per_answer"][s]); res[s + "/b"] = [round(float(v), 3) for v in (ref, *x)]; c.plot([np.mean(x), ref], [-i, -i], color=BC[i], lw=1, zorder=1); c.plot([ref, ref], [-i - .3, -i + .3], color=BC[i], lw=3, solid_capstyle="butt", zorder=3)
        for m in range(3): c.plot(x[m], -i + .26 * (1 - m), "o", ms=3.9, mfc=(BC[i], "white", tint(BC[i]))[m], mec=BC[i], mew=.9, zorder=4)
    c.text(1.33, .48, "one answer", fontsize=7.5, ha="center", va="bottom"); c.text(2.43, .48, "reference", fontsize=7.5, ha="right", va="bottom"); c.set(xlim=(.8, 2.45), ylim=(-3.55, 1.05), xticks=(1, 1.5, 2), yticks=(0, -1, -2, -3)); c.set_yticklabels(SHORT); c.tick_params(axis="y", length=0); title(f, W, HH, 176, "b", "Groups per wheel", 87)
    b = bx(28, 23, 74, 52)
    for i, s in enumerate(S):
        u, v = (100 * A9[f"7B/{s}"]["I"]["coverage"][n][1] for n in ("1", "16")); b.bar(i, v, .72, facecolor=tint(BC[i], .35), edgecolor=BC[i], lw=.9); b.bar(i, u, .72, facecolor=BC[i], edgecolor=BC[i], lw=.9); res[s + "/c"] = [round(u, 1), round(v, 1)]
        b.text(i, u / 2, f"{u:.0f}", ha="center", va="center", fontsize=7.5, color="white" if i < 2 else "black"); b.text(i, (u + v) / 2, f"{v:.0f}", ha="center", va="center", fontsize=7.5); b.plot(i, -14, BM[i], ms=4.4, color=BC[i], clip_on=False)
    b.set(xlim=(-.55, 3.55), ylim=(0, 116), yticks=(0, 50, 100), xticks=()); b.set_ylabel("Covered (%)", labelpad=0)
    b.legend(handles=[Patch(facecolor=DK, edgecolor=DK, lw=.9), Patch(facecolor=tint(DK, .25), edgecolor=DK, lw=.9)], labels=["1 answer", "16 answers"], ncol=2, loc="upper left", bbox_to_anchor=(.03, 1.17), fontsize=7.5, handlelength=.8, handleheight=.8, handletextpad=.35, columnspacing=.8, borderpad=0); title(f, W, HH, 65, "c", "One or more answers")
    d = bx(141, 23, 76, 54); d.plot([0, 1], [0, 1], color=DK, lw=.8, ls=(0, (3, 2)), zorder=1)
    for i, s in enumerate(S):
        r = np.array(A9[f"7B/{s}"]["I"]["reliability"]); d.plot(r[:, 2], r[:, 3], color=BC[i], marker=BM[i], ms=2.9, lw=1.1, ls=BS[i], zorder=3, clip_on=False); res[s + "/d"] = r[:, 3].round(3).tolist()
    d.set(xlim=(0, 1), ylim=(0, 1), xticks=(0, .5, 1), yticks=(0, .5, 1)); d.set_xticklabels(["0", ".5", "1"]); d.set_yticklabels(["0", ".5", "1"]); d.set_ylabel("Share correct", labelpad=2); title(f, W, HH, 176, "d", "Share of answers")
    f.savefig(f"{out}/fig_teaser.pdf"); plt.close(f); return res


# ------------------------------------------------------------------ Figure 2: one clip from answers to a set
FAM = {**dict.fromkeys(("mad", "angry", "anger"), OR), **dict.fromkeys(("sad",), NV), **dict.fromkeys(("scared", "fearful", "fear"), RD), **dict.fromkeys(("peaceful", "joy", "happy", "joyful"), GR), **dict.fromkeys(("disgusted", "disgust", "surprised", "bad", "genius", "powerful"), MID)}
RING = dict(wheel1=("mad", "happy", "surprised", "scared", "sad", "disgusted"), wheel2=("angry", "happy", "surprised", "bad", "fearful", "sad", "disgusted"), wheel3=("mad", "peaceful", "joyful", "scared", "sad", "powerful"), wheel4=("anger", "joy", "genius", "fear", "sad", "disgust"), wheel5=("mad", "peaceful", "joyful", "scared", "sad", "powerful"))
DUMMY = dict(sub="Subtitle of the clip.", answers=[[["word", "mad"], ["word", "mad"], ["word", "sad"]], [["word", "sad"], ["word", "scared"]], [["word", "scared"], ["word", ""], ["word", "scared"]]], more=13,
             wheels={w: [[g, (3 * i + 2 * j) % 9, int((3 * i + 2 * j) % 9 > 5)] for j, g in enumerate(v)] for i, (w, v) in enumerate(RING.items())}, subsets=[[.5, .4], [.5, .7], [.46, .8]], balance=dict(p=.42, r=.9, words=[["word", "scared"], ["word", "sad"], ["word", "mad"], ["word", ""]]), mbr=dict(p=.45, r=.6, words=[["word", "sad"], ["word", "scared"]]))


def chip(a, x, y, w, g, fs=8, h=11.2, own=None):
    """One word; fill = its group on wheel 1, dashed = no group there. Returns the right edge."""
    c = FAM.get(g) if g else None; L = width(w, fs) + 6.5
    a.add_patch(FancyBboxPatch((x + 1.5, y + 1.5), L - 3, h - 3, boxstyle="round,pad=1.5,rounding_size=2", fc=c or "white", ec=c and "none" or (own or DK), lw=.9 if not c else 0, ls=(0, (2, 1.4)) if not c else "-", zorder=6))
    a.text(x + L / 2, y + h / 2 - .3, w, ha="center", va="center", fontsize=fs, color="white" if c in (NV, RD, MID) else "black", zorder=7); return x + L


def rows(words, wmax, fs=8, gap=2.5):
    R, x = [[]], 0
    for w, g in words:
        L = width(w, fs) + 6.5
        if R[-1] and x + L > wmax: R.append([]); x = 0
        R[-1].append((w, g)); x += L + gap
    return R


def put(a, x, y, words, wmax, fs=8, lh=13, own=None):
    for i, r in enumerate(rows(words, wmax, fs)):
        u = x
        for w, g in r: u = chip(a, u, y - 11.2 - i * lh, w, g, fs, own=own) + 2.5


def wheel(a, x, y, R, spec, ring, names=False, fs=7.5):
    n = len(ring); spec = {g: (v, k) for g, v, k in spec}; at = {}
    for j, g in enumerate(ring):
        t = 90 - 360 * j / n; v, k = spec[g]; a.add_patch(Wedge((x, y), R, t - 180 / n, t + 180 / n, fc=FAM[g] if k else "white", ec=DK, lw=.7, zorder=3)); q = .64 if names else .62; u = np.radians(t); col = "white" if k and FAM[g] != OR else "black"; at[g] = t
        if names: e = -2.5 * (g in ("disgusted", "happy")); a.text(x + q * R * np.cos(u) * (1.05 if g == "disgusted" else 1), y + q * R * np.sin(u) + 4.2 + e, g, ha="center", va="center", fontsize=7.5, color=col, zorder=4); a.text(x + q * R * np.cos(u), y + q * R * np.sin(u) - 4.6 + e, str(v), ha="center", va="center", fontsize=9, weight="bold", color=col, zorder=4)
        elif k: a.text(x + q * R * np.cos(u), y + q * R * np.sin(u) - .3, str(v), ha="center", va="center", fontsize=fs, weight="bold", color=col, zorder=4)
    return at


def method(out, case):
    W, HH = 456, 158; f, bx = page(W, HH); a = canvas(f, W, HH); d = json.load(open(case)) if case else DUMMY; ar = dict(arrowstyle="-|>,head_length=2.6,head_width=1.5", color=DK, lw=.9, shrinkA=0, shrinkB=0, mutation_scale=1.6)
    # (a) clip, model, answers
    for i in (2, 1, 0): a.add_patch(Rectangle((3 + 3.5 * i, 122 + 3.5 * i), 34, 24, fc="white", ec=DK, lw=.9, zorder=3 - i))
    a.add_patch(Polygon([(16, 128.5), (16, 139.5), (26, 134)], fc=NV, ec="none", zorder=5))
    for i, v in enumerate((2, 4, 7, 4, 9, 5, 11, 7, 12, 6, 9, 4, 8, 5, 3, 2)): a.plot([5 + 2.45 * i] * 2, [111 - v / 2, 111 + v / 2], color=NV, lw=1.2, solid_capstyle="round")
    L, ln = d["sub"].split(), [""]
    for w in L: ln = ln + [w] if width(ln[-1] + " " + w, 8.5, style="italic") > 42 and ln[-1] else ln[:-1] + [(ln[-1] + " " + w).strip()]
    a.text(23, 101, "\u201c" + "\n".join(ln) + "\u201d", ha="center", va="top", fontsize=8.5, style="italic", linespacing=1.05); yb = 101 - 10 * len(ln)
    a.add_patch(FancyBboxPatch((3.5, 26.5), 39, 23, boxstyle="round,pad=2,rounding_size=3", fc=tint(NV, .12), ec=NV, lw=1.1)); a.text(23, 38, "frozen\nMLLM", ha="center", va="center", fontsize=8.5, linespacing=1); a.add_patch(FancyArrowPatch((23, yb - 2), (23, 53), **ar))
    X, wm, y, ys = 63, 72, 153, []
    for ans in d["answers"]:
        r = len(rows(ans, wm)); h = 13 * r + 3.6; a.add_patch(FancyBboxPatch((X - 1, y - h + 1), wm + 1.5, h - 2, boxstyle="round,pad=1,rounding_size=2.5", fc="#F1F0EC", ec="none", zorder=1)); put(a, X + 1, y - 2.7, ans, wm); ys.append((y - h / 2, y, h)); y -= h + 5.5
    a.text(X + 1, y - 6, f"\u2026 {d['more']} more answers", ha="left", va="center", fontsize=8.5); x0 = 53.5; a.plot([44.8, x0], [38, 38], color=DK, lw=.9); a.plot([x0, x0], [min(38, y - 6), ys[0][0]], color=DK, lw=.9); a.text(23, 17.5, "16 samples", fontsize=8, ha="center", va="center")
    for v in [q[0] for q in ys] + [y - 6]: a.add_patch(FancyArrowPatch((x0, v), (X - 3, v), **ar))
    title(f, W, HH, 66, "a", "Sampled answers")
    # (b) wheels
    cx, cy, R = 193, 78, 41.5; ring = {k: list(v) for k, v in RING.items()}; at = wheel(a, cx, cy, R, d["wheels"]["wheel1"], ring["wheel1"], True); used = {}
    for (ym, yt, h), ans in zip(ys, d["answers"]):
        gs = [g for g in ("mad", "happy", "surprised", "disgusted", "sad", "scared") if any(g == q for _, q in ans)]
        for j, g in enumerate(gs):
            y0 = ym + (len(gs) - 1) * 3 - 6 * j; t = {"mad": 112, "sad": 196, "scared": 248, "disgusted": 160}.get(g, at[g]) ; u = np.radians(t); x1, y1 = cx + R * np.cos(u), cy + R * np.sin(u); xs = X + wm + 1.5
            way = [(xs, y0), (xs + 12, y0), (xs + 8.5, 80), (xs + 8.5, 62), (xs + 8.5, 38), (x1 - 20, y1 - 5), (x1, y1)] if g == "scared" else [(xs, y0), (xs + 20, y0), (x1 - 15 + 8 * (g == "mad"), y1 + 9 * (g == "mad")), (x1, y1)]
            a.add_patch(PathPatch(Path(way, [1] + [4] * (len(way) - 1)), fc="none", ec=FAM[g], lw=1.3, zorder=2, capstyle="round")); a.plot(xs, y0, "o", ms=2.6, color=FAM[g], zorder=3); used[g] = (x1, y1)
    for g, (x1, y1) in used.items(): a.plot(x1, y1, "o", ms=3.4, mfc="white", mec=FAM[g], mew=1, zorder=5)
    a.text(cx, cy - R - 8.5, "wheel 1", ha="center", va="center", fontsize=8.5)
    for (w, x, y) in (("wheel2", 256, 101), ("wheel3", 292.5, 101), ("wheel4", 256, 44), ("wheel5", 292.5, 44)):
        wheel(a, x, y, 16, d["wheels"][w], ring[w], fs=8); a.text(x, y - 21.5, w.replace("wheel", "wheel "), ha="center", va="center", fontsize=8.5); kept = {FAM[g]: g for g, _, k in d["wheels"][w] if k}
        if GR in kept: a.text(x + 2.5, y + 21, kept[GR], ha="center", va="center", fontsize=8, color=DK)
    a.text(232, 152, "numbers: answers naming the group, out of 16", ha="center", va="center", fontsize=8.5); a.text(232, 139.5, "$q_i(g)=\\frac{\\mathrm{number}}{16}$,   $c_i(g)=\\frac{1}{16}\\,\\Sigma_{\\,L:\\,g\\in G(L)}\\,1/|G(L)|$", ha="center", va="center", fontsize=8.5); title(f, W, HH, 232, "b", "Support of emotion groups")
    # (c) decision
    c = bx(338, 33, 116, 121); B, M = d["balance"], d["mbr"]; lim = (.35, 1.0), (.30, .74); c.set(xlim=lim[0], ylim=lim[1], xticks=(.4, .6, .8, 1), yticks=(.3, .5, .7)); c.set_xticklabels([".4", ".6", ".8", "1"]); c.set_yticklabels([".3", ".5", ".7"])
    line = lambda s, **k: c.plot([s - lim[1][0], s - lim[1][1]], lim[1], **k); s0 = B["p"] + B["r"]; s1 = M["p"] + M["r"]  # noqa: E731
    for s in np.arange(.7, 1.7, .1): line(s, color="#D5D5D5", lw=.6, zorder=0)
    c.fill([s0 - lim[1][0], s0 - lim[1][1], 1.2, 1.2], [lim[1][0], lim[1][1], lim[1][1], lim[1][0]], color=tint(NV, .10), lw=0, zorder=0); line(s0, color=NV, lw=1.4, zorder=2); line(s1, color=DK, lw=.9, ls=(0, (3, 2)), zorder=2)
    for p, r in d["subsets"]: c.plot(r, p, "D", ms=4.8, mfc="white", mec=DK, mew=1, zorder=4); c.annotate(f"{p + r + 1e-9:.2f}", (r, p), xytext=(0, 5) if r > .5 else (5, 0), textcoords="offset points", ha="center" if r > .5 else "left", va="bottom" if r > .5 else "center", fontsize=8, zorder=6, bbox=dict(fc="white", ec="none", pad=.4, alpha=.85))
    c.plot(M["r"], M["p"], "s", ms=5, color=DK, zorder=5); c.plot(B["r"], B["p"], "*", ms=12, color=NV, mec="white", mew=.6, zorder=5)
    c.set_xlabel("Expected recall $r$", labelpad=1); c.set_ylabel("Expected precision $p$", labelpad=1); t = canvas(f, W, HH); t.set_zorder(5); Q = lambda r, p: (338 + 116 * (r - lim[0][0]) / (lim[0][1] - lim[0][0]), 33 + 121 * (p - lim[1][0]) / (lim[1][1] - lim[1][0]))  # noqa: E731
    def card(x, y, w, h, name, words, pt, col, to, v):
        t.add_patch(FancyBboxPatch((x + 2, y + 2), w - 4, h - 4, boxstyle="round,pad=2,rounding_size=3", fc="white", ec=col, lw=.9, zorder=3)); t.text(x + 4.5, y + h - 7.5, name, fontsize=8.5, weight="bold", va="center", zorder=7); t.text(x + w - 4.5, y + h - 7.5, f"$p+r$ = {v:.2f}", fontsize=8.5, ha="right", va="center", zorder=7); put(t, x + 4, y + h - 13, words, w - 6, own=GR); t.plot([to[0], pt[0]], [to[1], pt[1]], color=col, lw=.9, zorder=2)
    nb = len(rows(B["words"], 76)); hb = 15.5 + 13 * nb; nm = len(rows(M["words"], 76)); hm = 15.5 + 13 * nm; q, m = Q(B["r"], B["p"]), Q(M["r"], M["p"]); card(357, 156 - hb, 97, hb, "BALANCE", B["words"], (q[0], q[1] + 6), NV, (q[0], 156 - hb), s0); card(340, 35, 76, hm, "MBR", M["words"], (m[0], m[1] - 3.5), DK, (m[0], 35 + hm), s1)
    title(f, W, HH, 392, "c", "Set with the largest $p+r$"); f.savefig(f"{out}/BALANCE_fig2.pdf"); plt.close(f)


# ------------------------------------------------------------------ Figure 6: the metric
def scoring(out):
    W, HH = 224, 137; f, _ = page(W, HH); a = canvas(f, W, HH); x0, y0, R = 57, 57, 55
    for g, t, u, v in (("happy", 120, "joyful", "proud"), ("surprised", 60, "amazed", "confused"), ("scared", 0, "anxious", "worried"), ("sad", -60, "lonely", "hurt"), ("disgusted", -120, "appalled", "nauseated"), ("mad", 180, "annoyed", "furious")):
        on = g in ("scared", "sad", "mad"); a.add_patch(Wedge((x0, y0), R, t - 30, t + 30, fc=tint(FAM[g], .5) if on else "white", ec=DK, lw=.7)); q = np.radians(t); x, y = x0 + (.635 if t in (0, 180) else .625) * R * np.cos(q), y0 + .655 * R * np.sin(q)
        for k, w in enumerate((g, u, v)): a.text(x, y + 8.6 * (1 - k), w, ha="center", va="center", fontsize=8, weight="bold" if k == 0 else "normal")
    X = 122; title(f, W, HH, 2, "a", "Groups on wheel 1", 125, "left"); title(f, W, HH, X, "b", "Scoring a prediction", 125, "left"); tx = lambda y, s: a.text(X, y, s, va="center", fontsize=8.5)  # noqa: E731
    tx(113, "$\\hat Y$"); put(a, X + 9, 119, [["anxious", "scared"], ["worried", "scared"], ["annoyed", "mad"]], 92, 8.5); tx(85, "$Y$"); put(a, X + 9, 91, [["nervous", "scared"], ["lonely", "sad"]], 92, 8.5)
    for y in (74.5, 34): a.plot([X, W - 1], [y, y], color=DK, lw=.6)
    for y, s in ((66, "$G(\\hat Y)$ = {scared, mad}"), (54, "$G(Y)$ = {scared, sad}"), (42, "$P=1/2$,  $R=1/2$"), (26.5, "$F_w$ from mean $P$ and $R$"), (16.5, "over the clips; EW-F ="), (6.5, "mean of $F_w$ over 5 wheels")): tx(y, s)
    f.savefig(f"{out}/fig_wheel.pdf"); plt.close(f)


# ------------------------------------------------------------------ Figure 7: number of answers, latency
DEC = (("\\balance{}", "BALANCE", NV, "o", "-"), ("\\textsc{Clip-F}", "CLIP-F", GR, "s", (0, (4, 1.6))), ("MBR", "MBR", OR, "D", "-"), ("Top-$k$", "Top-$k$ voting", RD, "^", "-"), ("Majority", "Majority voting", RD, "v", (0, (4, 1.6))))


def ncurve(out):
    W, HH = 219, 136; f, bx = page(W, HH); N, cur = {}, None
    for l in open(f"{H}/app_ncurve.tex").read().split("\\caption")[0].splitlines():
        m = re.match(r"\s*(MER2025-FG|MER2026-FG|OV-MERD\+)?\s*&\s*(.+?)\s*&(.+)\\\\", l)
        if m:
            cur = m.group(1) or cur; v = [float(x) for x in re.findall(r"\d+\.\d+", m.group(3))]
            if len(v) == 5: N.setdefault(cur, {})[m.group(2)] = v
    a = bx(17, 36, 86, 72); h = []
    for k, n, c, m, ls in DEC: h += a.plot(range(5), np.mean([N[s][k] for s in S[:3]], 0), color=c, marker=m, ms=3.8, lw=1.7 if n == "BALANCE" else 1.1, ls=ls, label=n, zorder=5 if n == "BALANCE" else 3, clip_on=False)
    a.set(xlim=(-.2, 4.2), ylim=(53, 72), xticks=range(5), yticks=(55, 60, 65, 70), xlabel="Sampled answers $N$"); a.set_xticklabels((1, 2, 4, 8, 16)); title(f, W, HH, 60, "a", "EW-F by $N$")
    f.legend(handles=h[:3], ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.035), fontsize=8.5, handlelength=1.9, handletextpad=.4, columnspacing=1.4); f.legend(handles=h[3:], ncol=2, loc="upper center", bbox_to_anchor=(.5, .965), fontsize=8.5, handlelength=1.9, handletextpad=.4, columnspacing=1.4)
    L = J("v18_cost")["O7"]["latency"]; run = J("seeds")["OV-MERD+"]["runs"][0]; fuse = J("last_runs_v94")["fusion"]["7B"]["OV-MERD+"][0]["ewf"]; bal = N["OV-MERD+"]["\\balance{}"][2:]; b = bx(128, 36, 88, 72); x = [L[f"CONSTRUCT N={n}"] for n in (4, 8, 16)]
    b.plot(x, bal, color=NV, marker="o", ms=3.8, lw=1.7, zorder=5)
    for u, v, s, o, ha in zip(x, bal, ("$N$=4", "8", "16"), ((-4, -1), (-3, 3), (3, 3)), ("right", "right", "left")): b.annotate(s, (u, v), xytext=o, textcoords="offset points", ha=ha, va="center", fontsize=8)
    for u, v, c, m in ((L["CONSTRUCT"], run["CLIP-F"], GR, "s"), (L["MBR"], run["MBR"], OR, "D"), (L["Top-k / Majority"], run["TOPK"], RD, "^"), (L["Top-k / Majority"], run["VOTE"], RD, "v")): b.plot(u, v, m, ms=4.2, color=c, zorder=4)
    pts = (("greedy", L["Greedy"], run["GREEDY"], (4, 0), "left"), ("LLM fusion", 22.53, fuse, (3.5, -6.5), "left"), ("USC$^\\dagger$", L["USC-text"], run["USCT"], (0, 7), "center"), ("USC", L["USC-self"], run["USC"], (0, 7), "center"))
    for s, u, v, o, ha in pts: b.plot(u, v, "o", ms=3.8, mfc="white", mec=DK, mew=.9, zorder=4); b.annotate(s, (u, v), xytext=o, textcoords="offset points", ha=ha, va="center", fontsize=8)
    b.set(xlim=(12, 31.5), ylim=(53, 72), xticks=(15, 20, 25, 30), yticks=(55, 60, 65, 70), xlabel="Seconds per clip"); title(f, W, HH, 172, "b", "EW-F by latency"); f.savefig(f"{out}/fig_ncurve.pdf"); plt.close(f)


# ------------------------------------------------------------------ Figure 8: precision and recall by prediction size
def coverage(out):
    W, HH = 114, 109; f, bx = page(W, HH); a = bx(18, 24, 94, 82); p = np.array(sorted((v["words"], v["p"], v["r"], v["ew"]) for v in J("analyses_v49")["7B/OV-MERD+"]["D"]["k"].values())).T; p = p[:, p[0] >= .8]; x = np.append(p[0][p[0] < 8.6], 8.6); g = lambda i: np.interp(x, p[0], p[i])  # noqa: E731
    a.plot(x, g(1), color=GR, lw=1.4, ls=(0, (4, 1.6))); a.plot(x, g(2), color=NV, lw=1.4, ls=(0, (1.2, 1.2))); a.plot(x, g(3), color="black", lw=1.7)
    a.text(8.5, 84.5, "recall", ha="right", va="center"); a.text(8.5, 71.3, "EW-F", ha="right", va="center", weight="bold"); a.text(5.3, 57.5, "precision", ha="center", va="center"); a.set(xlim=(.8, 8.7), ylim=(40, 88), xticks=(2, 4, 6, 8), yticks=(40, 60, 80)); a.set_xlabel("Words per prediction", fontsize=8.5); f.savefig(f"{out}/fig_coverage.pdf"); plt.close(f)


if __name__ == "__main__":
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); print(json.dumps(teaser(OUT))); method(OUT, sys.argv[2] if len(sys.argv) > 2 else None); scoring(OUT); ncurve(OUT); coverage(OUT)
