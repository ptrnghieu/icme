"""Code for Figures 1, 2, 7 and 8 of the paper: same layout as the figures already in the paper, numbers read from data/ (Figure 6: fig_wheel_v2.tex).
All positions are in points on the page of the figure. Figure 2 shows one OV-MERD+ clip: its content comes from a file kept outside the repository (MER terms);
without that file a dummy example is drawn.
Usage: python fig_redraw.py OUTDIR [CASE.json]        CASE.json is written by fig2_case.py"""
import json, os, re, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch, PathPatch, Polygon, Rectangle, Wedge
from matplotlib.path import Path
from matplotlib.textpath import TextPath
H = os.path.dirname(os.path.abspath(__file__)); J = lambda f: json.load(open(f"{H}/data/{f}.json"))  # noqa: E731
S = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"); NV, GR, OR, RD, DK = "#2F4B6E", "#5B9A8B", "#D9A54F", "#A8505A", "#333333"
BC, BM, BD, BZ = (NV, RD, GR, OR), "os^D", ("-", "-", (0, (3.4, 1.4)), "-"), (4.6, 4.1, 5.0, 3.9)
plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8, "pdf.fonttype": 42, "lines.dash_capstyle": "butt"})


class Page:
    """A page measured in points, with a canvas for text and shapes and helpers for axes boxes."""
    def __init__(s, w, h): s.w, s.h = w, h; s.f = plt.figure(figsize=(w / 72, h / 72)); s.c = s.layer(0); s.t = s.layer(20)
    def layer(s, z): a = s.f.add_axes([0, 0, 1, 1], zorder=z); a.set(xlim=(0, s.w), ylim=(0, s.h)); a.axis("off"); return a
    def text(s, x, y, t, size=8, ha="left", a=None, **k): (a or s.t).text(x, y, t, fontsize=size, ha=ha, va="baseline", **k)
    def title(s, x, y, n, t, size): s.text(x, y, f"$\\bf{{({n})}}$ {t}", size, "center")

    def axes(s, x, y, w, h, xl, yl, xt=(), yt=(), box=False, lw=.7, z=5):
        a = s.f.add_axes([x / s.w, y / s.h, w / s.w, h / s.h], zorder=z); a.set(xlim=xl, ylim=yl, xticks=xt, yticks=yt); a.set_xticklabels([]); a.set_yticklabels([]); a.tick_params(length=2.3, width=.6, color=DK)
        for n, p in a.spines.items(): p.set_visible(box or n in ("left", "bottom")); p.set_linewidth(lw); p.set_edgecolor(DK)
        return a

    def save(s, path): s.f.savefig(path); plt.close(s.f)


def width(t, size, **k): return TextPath((0, 0), t, size=size, prop=FontProperties(family="STIXGeneral", **k)).get_extents().width  # noqa: E302


# ------------------------------------------------------------------ Figure 1
def teaser(out):
    P = Page(219, 180); A9, FR = J("analyses_v49"), J("frontier")["Qwen2.5-Omni-7B"]; cm = LinearSegmentedColormap.from_list("b", ["white", NV])
    for x, tx, i in ((3.2, 29.9, 0), (60.15, 86.9, 1), (117.2, 141.9, 2), (170.1, 196.2, 3)): P.c.plot(x, 176.3, BM[i], ms=BZ[i], color=BC[i], mew=.9); P.text(tx, 173.5, S[i], ha="center")
    # (a) EW-F of the k most frequent words relative to the best k
    a = P.axes(31, 110, 74, 45, (.5, 8.5), (4, 0), box=True, lw=.5)
    for i, s in enumerate(S):
        v = np.array([x[1] for x in FR[s]["TOPK"][:8]]); v -= v.max()
        for k in range(8): a.add_patch(Rectangle((k + .5, i), 1, 1, fc=cm(np.clip(1 + v[k] / 8, 0, 1)), ec="none", lw=0, antialiased=False))
        a.plot(v.argmax() + 1, i + .5, "o", ms=4.4, color="white", mew=1, zorder=5); P.text(29, 147.4 - 11.25 * i, ("MER25", "MER26", "OV", "EmoS")[i], ha="right")
        if i: a.axhline(i, color="white", lw=.9, zorder=3)
    for k in (2, 4, 6, 8): P.text(31 + 9.25 * (k - .5), 102, str(k), ha="center")
    P.title(68, 92, "a", "Words kept ($k$)", 8); P.text(26, 160, "EW-F"); P.text(59.6, 160, "$-8$", ha="right"); P.text(94.4, 160, "0"); P.c.imshow(np.linspace(0, 1, 84)[None], extent=(62, 92, 159, 165), cmap=cm, aspect="auto", zorder=1); P.c.set(xlim=(0, 219), ylim=(0, 180)); P.c.add_patch(Rectangle((62, 159), 30, 6, fc="none", ec=DK, lw=.5, zorder=2))
    # (b) groups in one answer and in the reference
    b = P.axes(141, 110, 77, 57, (.8, 2.35), (.8, 2.35), (1, 1.5, 2), (1, 1.5, 2), box=True, lw=.5); b.plot([.8, 2.35], [.8, 2.35], color=DK, lw=.6, ls=(0, (4, 2.5)), zorder=1)
    for m, f in (("MC", 0), ("7B", 1)):
        for i, s in enumerate(S): D = A9[f"7B/{s}"]["D"]; b.plot(D["ref"], A9[f"{m}/{s}"]["D"]["answer"], BM[i], ms=BZ[i], mfc=BC[i] if f else "white", mec=BC[i], mew=.9, zorder=3 + f)
    for v, x, y in ((1, 150.9, 114.4), (1.5, 175.8, 132.7), (2, 200.6, 151.1)): P.text(x, 99.7, f"{v:.1f}", ha="center"); P.text(136.7, y, f"{v:.1f}", ha="right")
    for y, c, n, ty in ((161.5, "black", "Qwen2.5", 159.5), (153.8, "white", "MiniCPM", 151.8)): P.t.plot(146, y, "o", ms=3.7, mfc=c, mec="black", mew=.9); P.text(149.9, ty, n)
    P.title(179.5, 89.7, "b", "Groups per reference", 8); P.text(122.7, 138.5, "Groups per answer", ha="center", rotation=90, rotation_mode="anchor")
    # (c) reference groups covered by one and by 16 answers
    c = P.axes(28, 25, 77, 57, (-.5, 3.5), (0, 132), (), (0, 50, 100), box=True, lw=.5)
    for i, s in enumerate(S): u, v = (100 * A9[f"7B/{s}"]["I"]["coverage"][n][1] for n in ("1", "16")); c.bar(i, v, .7, fc="white", ec=BC[i], lw=1, zorder=2); c.bar(i, u, .7, fc=BC[i], ec=BC[i], lw=1, zorder=3)
    for v, y in ((0, 22), (50, 43.6), (100, 65.2)): P.text(23.7, y, str(v), ha="right")
    for x, fc, tx, n in ((35.9, DK, 43.9, "1"), (53.5, "white", 61.5, "16 answers")): P.t.add_patch(Rectangle((x, 71.1), 5.6, 5.6, fc=fc, ec=DK, lw=.8)); P.text(tx, 71.1, n)
    P.text(7.7, 53.5, "Coverage (%)", ha="center", rotation=90, rotation_mode="anchor"); P.title(66.5, 5, "c", "One or more answers", 8)
    # (d) share of groups found in the reference, by the share of answers naming them
    d = P.axes(141, 25, 77, 57, (0, 1.03), (0, 1.03), (0, .5, 1), (0, .5, 1), box=True, lw=.5); d.plot([0, 1.03], [0, 1.03], color=DK, lw=.6, ls=(0, (4, 2.5)), zorder=1)
    for i, s in enumerate(S): r = np.array(A9[f"7B/{s}"]["I"]["reliability"]); d.plot(r[:, 2], r[:, 3], color=BC[i], marker=BM[i], ms=(3.9, 3.5, 4.24, 3.3)[i], mew=1, lw=1, ls=BD[i], zorder=3 + i * .1)
    for v, x, y in (("0", 141, 22), ("0.5", 178.4, 49.7), ("1", 215.8, 77.3)): P.text(x, 14.7, v, ha="center"); P.text(136.7, y, v, ha="right")
    P.title(179.5, 4.7, "d", "Share of answers", 8); P.text(122.7, 53.5, "Share correct", ha="center", rotation=90, rotation_mode="anchor"); P.save(f"{out}/fig_teaser.pdf")


# ------------------------------------------------------------------ Figure 2
FAM = {**dict.fromkeys(("mad", "angry", "anger"), OR), "sad": NV, **dict.fromkeys(("scared", "fearful", "fear"), RD), **dict.fromkeys(("peaceful", "joy", "happy", "joyful"), GR), **dict.fromkeys(("disgusted", "disgust", "surprised", "bad", "genius", "powerful"), "#8A8A8A")}
RING = dict(wheel1=("mad", "happy", "surprised", "scared", "sad", "disgusted"), wheel2=("angry", "happy", "surprised", "bad", "fearful", "sad", "disgusted"), wheel3=("mad", "peaceful", "joyful", "scared", "powerful", "sad"), wheel4=("anger", "joy", "genius", "fear", "sad", "disgust"), wheel5=("mad", "peaceful", "joyful", "scared", "powerful", "sad"))
DUMMY = dict(sub="Subtitle of the clip.", answers=[[["word", "mad"], ["word", "mad"], ["word", "sad"]], [["word", "sad"], ["word", "scared"]], [["word", "scared"], ["word", "scared"], ["word", ""], ["word", "scared"]]], more=13,
             wheels={w: [[g, (3 * i + 2 * j) % 9, int((3 * i + 2 * j) % 9 > 5)] for j, g in enumerate(v)] for i, (w, v) in enumerate(RING.items())}, subsets=[[.5, .4], [.5, .7], [.46, .8]], balance=dict(p=.42, r=.9, words=[["word", "scared"], ["word", "sad"], ["word", "mad"], ["word", ""]]), mbr=dict(p=.45, r=.6, words=[["word", "sad"], ["word", "scared"]]))


def chips(P, x, y, words, wmax, own=None, lh=12):
    """Rows of word chips; y = centre of the first row. Fill = group on wheel 1, dashed = no group there. Returns the right edge of every row."""
    u, ends = x, []
    for w, g in words:
        L = width(w, 8) + 5.9
        if u > x and u + L > x + wmax: ends.append(u - 2); u = x; y -= lh
        c = FAM.get(g); P.t.add_patch(FancyBboxPatch((u + 2, y - 3.4), L - 4, 6.8, boxstyle="round,pad=2,rounding_size=2", fc=c or "white", ec=(own if own and not c else DK), lw=1 if own and not c else .5, ls="-" if c else ((0, (2, 1.4)) if own else (0, (2, 1.4))), zorder=6))
        P.text(u + L / 2, y - 2.3, w, ha="center", color="white" if c in (NV, RD) else "black", zorder=7); u += L + 2
    return ends + [u - 2]


def ring(P, x, y, R, spec, names, lw):
    n = len(names); d = {g: (v, k) for g, v, k in spec}
    for j, g in enumerate(names):
        t = 90 - 360 * j / n; v, k = d[g]; u = np.radians(t); P.c.add_patch(Wedge((x, y), R, t - 180 / n, t + 180 / n, fc=FAM[g] if k else "white", ec=DK, lw=lw, zorder=3)); col = "white" if k and FAM[g] != OR else "black"
        if R > 20: a, b = x + .635 * R * np.cos(u), y + .635 * R * np.sin(u); P.text(a - .3 * (g == "disgusted"), b + 1.9, g, 6.1, "center", color=col); P.text(a, b - 6.4, str(v), 8, "center", color=col, weight="bold")
        elif k: P.text(x + .62 * R * np.cos(u), y + .62 * R * np.sin(u) - 2.2, str(v), 7.6, "center", color=col, weight="bold")


def method(out, case, frames=None):
    P = Page(456, 158); d = json.load(open(case)) if case else DUMMY; c = P.c; arrow = lambda x0, y0, x1, y1: (c.plot([x0, x1], [y0, y1], color=DK, lw=.9, solid_capstyle="butt", zorder=4), c.add_patch(Polygon([(x1 - 2.4, y1 + 1.2), (x1, y1), (x1 - 2.4, y1 - 1.2)] if y0 == y1 else [(x1 + 1.2, y1 + 2.4), (x1, y1), (x1 - 1.2, y1 + 2.4)], fc=DK, ec=DK, lw=.9, zorder=4)))  # noqa: E731
    # (a) clip, model, answers
    for i in range(3): c.add_patch(Rectangle((1 + 5 * i, 125 - 6 * i), 36, 27, fc="white", ec=DK, lw=.8, zorder=2 + i))
    if frames:  # real frames of the clip (never committed): 4:3 crop around the speaker, above the burnt-in subtitle
        for i, k in enumerate((4, 3, 2)):
            im = plt.imread(f"{frames}/f{k}.jpg"); h = im.shape[0]; u = h / 360; im = im[int(6 * u):int(300 * u), int(96 * u):int(488 * u)]
            c.imshow(im, extent=(1 + 5 * i, 37 + 5 * i, 125 - 6 * i, 152 - 6 * i), aspect="auto", interpolation="none", zorder=2.5 + i)
            c.add_patch(Rectangle((1 + 5 * i, 125 - 6 * i), 36, 27, fc="none", ec=DK, lw=.8, zorder=2.6 + i))
        c.set(xlim=(0, P.w), ylim=(0, P.h))
    else: c.add_patch(Polygon([(25, 120.5), (25, 132.5), (35.5, 126.5)], fc=NV, ec="none", zorder=5))  # noqa: E701
    for i, v in enumerate((2, 5, 9, 4, 10, 7, 3, 8, 11, 6, 3, 9, 5, 2)): c.plot([9.5 + 2.2 * i] * 2, [102 - v / 2, 102 + v / 2], color=NV, lw=1, solid_capstyle="projecting")
    L, ln = d["sub"].split(), [""]
    for w in L: ln = ln + [w] if ln[-1] and width(ln[-1] + " " + w, 8, style="italic") > 36 else ln[:-1] + [(ln[-1] + " " + w).strip()]
    for i, w in enumerate(ln): P.text(24, (88.9, 82.1, 73.8, 65.5)[i], "\u201c" * (i == 0) + w + "\u201d" * (i == len(ln) - 1), ha="center", style="italic")
    arrow(24, 69, 24, 62); c.add_patch(FancyBboxPatch((6, 38), 36, 20, boxstyle="round,pad=2,rounding_size=2", fc="white", ec=NV, lw=1)); P.text(24, 49.5, "frozen", ha="center"); P.text(24, 41.2, "MLLM", ha="center"); c.plot([44, 52, 52], [48, 48, 143], color=DK, lw=.9, solid_joinstyle="miter", zorder=3); ends = []
    for y, ans in zip((143, 109, 88), d["answers"]): arrow(52, y, 56, y); e = chips(P, 59, y, ans, 68, lh=13); ends.append((y, max(e)))
    arrow(52, 48, 56, 48); P.text(60, 46, f"\u2026 {d['more']} more answers")
    # (b) five wheels
    at = dict(mad=(196.7, 128.8), sad=(177.9, 86.4), scared=(196.7, 66.2)); ring(P, 210, 97.5, 34, d["wheels"]["wheel1"], RING["wheel1"], .7); P.text(253.9, 70.1, "wheel 1", 7.6, "center"); arrow(248, 96, 260, 96)
    for (y, e), ans in zip(ends, d["answers"]):
        gs = [g for g in at if any(g == q for _, q in ans)]; two = len(ans) > 2; y0 = y - 6.5 * two
        for j, g in enumerate(gs):
            s0 = (e + 4, y0 + 1.7 * (len(gs) - 1) - 3.4 * j); x1, y1 = at[g]; m = (s0[0] + x1) / 2 + (x1 - s0[0]) * .044; c.add_patch(PathPatch(Path([s0, (m, s0[1]), (m, y1), (x1, y1)], [1, 4, 4, 4]), fc="none", ec=FAM[g], lw=1.15, zorder=4)); c.plot(*s0, "o", ms=2, color=FAM[g], mew=1, zorder=5)
    for g, q in at.items(): c.plot(*q, "o", ms=3.4, mfc=FAM[g], mec="white", mew=.6, zorder=6)
    for i, x in enumerate((153.6, 186.6, 219.6, 252.6)):
        w = f"wheel{i + 2}"; ring(P, x, 37.8, 15.6, d["wheels"][w], RING[w], .5); P.text(x, 15.3, f"wheel {i + 2}", 7.6, "center"); k = [g for g, _, k in d["wheels"][w] if k and FAM[g] == GR]
        if k: P.text(x, 55.9, k[0], 7.6, "center", color="#3D7A6B")
    P.text(150, 150, "support $q_i(g)$: answer count / 16", 7.6); P.text(150, 139.8, "credit $c_i(g)=\\frac{1}{16}\\,\\Sigma_{L:\\,g\\in G(L)}\\,1/|G(L)|$", 7.6)
    # (c) expected precision and recall of the candidate sets
    a = P.axes(292, 37, 162, 97, (.35, 1), (.29, .70), (.4, .6, .8, 1), (.3, .5, .7), z=1); B, M = d["balance"], d["mbr"]; s0, s1 = B["p"] + B["r"], M["p"] + M["r"]; line = lambda s, **k: a.plot([s - .29, s - .70], [.29, .70], **k); Q = lambda p, r: (292 + 162 * (r - .35) / .65, 37 + 97 * (p - .29) / .41)  # noqa: E731
    for s in np.arange(.7, 1.65, .1): line(s, color="#D6DBE2", lw=.4, zorder=1)
    line(s0, color=NV, lw=1.15, zorder=2); line(s1, color=DK, lw=.75, ls=(0, (3.4, 1.4)), zorder=2); (sx, sy), (mx, my) = Q(B["p"], B["r"]), Q(M["p"], M["r"]); pale, warm = "#DFE8F1", "#E8E5E0"
    for v in (.4, .6, .8, 1): P.text(Q(0, v)[0], 26.7, f"{v:.1f}"[1:] if v < 1 else "1", ha="center")
    for v in (.3, .5, .7): P.text(287.7, Q(v, 0)[1] - 3, f"{v:.1f}"[1:], ha="right")
    P.text(372.8, 17.4, "Expected recall $r$", 8.6, "center"); P.text(278.4, 85.5, "Expected precision $p$", 8.6, "center", rotation=90, rotation_mode="anchor"); P.t.add_patch(Polygon([(409, 122), (sx, sy + 1.5), (449, 122)], fc=pale, ec="none", zorder=2)); P.t.add_patch(Polygon([(318, 63), (mx, my + 2.3), (366, 63)], fc=warm, ec="none", zorder=2))
    P.t.text(357, 111.6, "$p+r$ = const. ($\\lambda=1$)", fontsize=7.15, ha="center", va="center", rotation=-45, zorder=1.5, bbox=dict(fc="white", ec="none", pad=.5)); lab = dict(zorder=4, bbox=dict(fc="white", ec="none", pad=.3))
    for (p, r), (dx, dy) in zip(d["subsets"], ((6, -1.9), (-7.5, -12.9), (-9.5, -12.9))): x, y = Q(p, r); P.t.plot(x, y, "D", ms=6, mfc="white", mec=DK, mew=1, zorder=5); P.text(x + dx, y + dy, f"{round(p, 2) + round(r, 2):.2f}", 7.4, **lab)
    P.t.plot(mx, my, "s", ms=5.6, mfc=DK, mec="white", mew=.7, zorder=5); P.text(mx + 4.7, my + 3.5, f"{s1:.2f}", 8, weight="bold", **lab); P.t.plot(sx, sy, "*", ms=15.5, mfc=NV, mec="white", mew=.9, zorder=5); P.text(sx + 6.2, sy + 5.45, f"{s0:.2f}", 8, weight="bold", color=NV, **lab)
    f2 = lambda v: f"{v:.2f}"[1:]; P.text(394.5, 53.2, f"$p$ = {f2(B['p'])}", color=NV); P.text(395, 44.3, f"$r$ = {f2(B['r'])}", color=NV)  # noqa: E731
    P.t.plot(284, 153, "D", ms=5.2, mfc="white", mec=DK, mew=.9); P.text(289, 151, "subsets of 1, 2, and 3", 7.4); P.text(289, 143.6, "words, with $p+r$", 7.4)
    for x, y, w, h, fc in ((371.5, 123, 81.5, 32.4, pale), (295.5, 41, 78, 20.4, warm)): P.t.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=2,rounding_size=2", fc=fc, ec="none", zorder=3))
    P.text(372.5, 149.2, "BALANCE", weight="bold"); P.text(413.2, 149.2, f"{f2(B['p'])}+{f2(B['r'])}={s0:.2f}", 7); chips(P, 371.5, 139.4, B["words"], 76, own=GR); P.text(296.5, 55.3, "MBR", 7.6); P.text(373, 55.3, f"$p+r=${s1:.2f}", 7, "right"); chips(P, 295.5, 45.4, M["words"], 76, own=GR)
    P.title(66, 2.6, "a", "Sampled evidence", 8.8); P.title(207, 2.6, "b", "Semantic evidence", 8.8); P.title(365.9, 3, "c", "Set decision: $\\mathrm{max}_Y\\;\\Sigma_w[p_{i,w}(Y)+r_{i,w}(Y)]$", 8.8); P.save(f"{out}/BALANCE_fig2.pdf")


# ------------------------------------------------------------------ Figure 7
DEC = (("Majority", "Majority voting", RD, "v", 1, 4.24, (117.4, 121.8), (127.4, 119)), ("Top-$k$", "Top-$k$ voting", RD, "^", 0, 4.24, (48.6, 121.8), (58.6, 119)), ("MBR", "MBR", OR, "D", 0, 3.3, (156.9, 131.8), (166.9, 129)), ("\\textsc{Clip-F}", "CLIP-F", GR, "s", 1, 3.5, (105.8, 131.8), (115.8, 129)), ("\\balance{}", "BALANCE", NV, "o", 0, 3.9, (41.5, 131.8), (51.5, 129)))


def ncurve(out):
    P = Page(219, 136); N, cur = {}, None
    for l in open(f"{H}/app_ncurve.tex").read().split("\\caption")[0].splitlines():
        m = re.match(r"\s*(MER2025-FG|MER2026-FG|OV-MERD\+)?\s*&\s*(.+?)\s*&(.+)\\\\", l)
        if m:
            cur = m.group(1) or cur; v = [float(x) for x in re.findall(r"\d+\.\d+", m.group(3))]
            if len(v) == 5: N.setdefault(cur, {})[m.group(2)] = v
    a = P.axes(14, 36, 88, 74, (-.2, 4.2), (53, 72), range(5), (55, 60, 65, 70)); b = P.axes(126, 36, 91, 74, (12, 31.5), (53, 72), (15, 20, 25, 30), (55, 60, 65, 70)); big = {"o": 4.6, "s": 4.1, "D": 3.9, "^": 5, "v": 5}
    for z, (k, n, c, m, dash, ms, (x, y), (tx, ty)) in enumerate(DEC): a.plot(range(5), np.mean([N[s][k] for s in S[:3]], 0), color=c, marker=m, ms=ms, mew=1, lw=1.1, ls=(0, (3.4, 1.4)) if dash else "-", zorder=3 + .1 * z); P.c.plot([x - 7.2, x + 7.2], [y, y], color=c, lw=1.2, ls=(0, (3.7, 1.6)) if dash else "-", solid_capstyle="butt"); P.c.plot(x, y, m, ms=big[m], color=c, mew=.9); P.text(tx, ty, n)
    L = J("v18_cost")["O7"]["latency"]; run = J("seeds")["OV-MERD+"]["runs"][0]; fuse = J("last_runs_v94")["fusion"]["7B"]["OV-MERD+"][0]["ewf"]; x = [L[f"CONSTRUCT N={n}"] for n in (4, 8, 16)]
    for u, v, c, m in ((L["Top-k / Majority"], run["VOTE"], RD, "v"), (L["Top-k / Majority"], run["TOPK"], RD, "^"), (L["CONSTRUCT"], run["CLIP-F"], GR, "s"), (L["MBR"], run["MBR"], OR, "D")): b.plot(u, v, m, ms=big[m], color=c, mew=.9, zorder=4)
    b.plot(x, N["OV-MERD+"]["\\balance{}"][2:], color=NV, marker="o", ms=4.6, mew=1, lw=1.2, zorder=5)
    for u, v in ((L["Greedy"], run["GREEDY"]), (22.53, fuse), (L["USC-text"], run["USCT"]), (L["USC-self"], run["USC"])): b.plot(u, v, "o", ms=3.7, mfc="white", mec=DK, mew=.9, zorder=6)
    for t, u, v in (("$N$=4", 138.6, 92.3), ("8", 159.9, 103.4), ("16", 175.9, 103.7), ("greedy", 128.1, 62.2), ("LLM fusion", 178.4, 87.2), ("USC$^\\dagger$", 174.9, 65.8), ("USC", 199.9, 53.8)): P.text(u, v, t, 7.4)
    for i, n in enumerate((1, 2, 4, 8, 16)): P.text(18 + 20 * i, 25.7, str(n), ha="center")
    for i, n in enumerate((15, 20, 25, 30)): P.text(140 + 23.33 * i, 25.7, str(n), ha="center"); P.text(9.7, 40.8 + 19.47 * i, str(55 + 5 * i), ha="right"); P.text(121.7, 40.8 + 19.47 * i, str(55 + 5 * i), ha="right")
    P.text(57.9, 15.4, "Sampled answers $N$", 8.6, "center"); P.text(171.5, 15.2, "Seconds per clip", 8.6, "center"); P.title(58, 5, "a", "EW-F by $N$", 8.8); P.title(171.5, 5, "b", "EW-F by latency", 8.8); P.save(f"{out}/fig_ncurve.pdf")


# ------------------------------------------------------------------ Figure 8
def coverage(out):
    P = Page(114, 109); a = P.axes(21, 30, 82, 72, (.8, 8.6), (40, 82.45), (2, 4, 6, 8), (40, 60, 80)); p = np.array(sorted((v["words"], v["p"], v["r"], v["ew"]) for v in J("analyses_v49")["7B/OV-MERD+"]["D"]["k"].values())).T; p = p[:, p[0] >= .8]; x = np.append(p[0][p[0] < 8.6], 8.6); g = lambda i: np.interp(x, p[0], p[i])  # noqa: E731
    a.plot(x, g(1), color=GR, lw=1.4, ls=(0, (3, 1.2))); a.plot(x, g(2), color=NV, lw=1.4, ls=(0, (1.2, 1))); a.plot(x, g(3), color="black", lw=1.4)
    for i, n in enumerate((2, 4, 6, 8)): P.text(33.62 + 21.02 * i, 19.7, str(n), ha="center")
    for i, n in enumerate((40, 60, 80)): P.text(16.7, 27 + 33.95 * i, str(n), ha="right")
    P.text(62, 9.2, "Words per prediction", 8.6, "center"); P.text(102, 103.2, "recall", ha="right"); P.text(102, 80.1, "EW-F", ha="right", weight="bold"); P.text(74.7, 47.2, "precision", ha="center"); P.save(f"{out}/fig_coverage.pdf")


if __name__ == "__main__":
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); teaser(OUT); method(OUT, *(sys.argv[2:4] or [None])); ncurve(OUT); coverage(OUT)
