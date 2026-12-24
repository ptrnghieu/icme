"""Fill the MiniCPM-o-2.6 cells of Table 1 (mean and SD over the sampling runs), of the interval table app_ci.tex and of app_threshold.tex from
data/minicpm_runs_v92.json and data/theta_self_mc3.json. Headings and captions of tab_main.tex are edited by hand. Aggregates only.
Usage: python fill_minicpm_runs.py"""
import json, os, re
import numpy as np
S = ("MER2025-FG", "MER2026-FG", "OV-MERD+"); D = json.load(open("data/minicpm_runs_v92.json"))
KEY = {"Greedy decoding": "GREEDY", "Top-$k$ voting": "TOPK", "Majority voting": "VOTE", "Group Top-$k$": "GROUP-TOPK", "Group majority": "GROUP-MAJ", "USC": "USC", "USC$^\\dagger$": "USCT", "LLM fusion$^\\ddagger$": "FUSE", "MBR": "MBR",
       "\\textsc{Clip-F}": "CLIP-F", "\\balance{} (ours)": "BALANCE", "Agent-MER ($k$)": "KOFN*", "MultiMER ($\\tau$)": "THR*", "\\textsc{Clip-F} ($\\beta$)": "CFB", "\\balance{} ($\\lambda$, ours)": "BALANCE-lambda*"}


def stats(m):
    r = [i for i in range(3) if all(m in D[s]["runs"][i]["ewf"] for s in S)]; E = np.array([[D[s]["runs"][i]["ewf"][m] for s in S] for i in r]); W = np.array([[D[s]["runs"][i]["words"][m] for s in S] for i in r])
    a = E.mean(1); return [*E.mean(0), a.mean()], [*E.std(0, ddof=1), a.std(ddof=1)], W.mean(), len(r)


L = open("tab_main.tex").read().split("\n"); ix = {}
for i, l in enumerate(L):
    c = [x.strip() for x in l.replace("\\\\", "").split("&")]
    if len(c) == 12 and c[1] in KEY: ix[c[1]] = (i, c)
assert len(ix) == 15, list(ix); V = {n: stats(KEY[n]) for n in ix}; free = [n for n in ix if KEY[n] not in ("KOFN*", "THR*", "CFB", "BALANCE-lambda*")]
for blk in (free, [n for n in ix if n not in free]):
    top = [sorted({round(V[n][0][j], 2) for n in blk}, reverse=True)[:2] for j in range(4)]
    for n in blk:
        m, sd, w, k = V[n]; cell = []
        for j in range(4):
            v = f"{m[j]:.2f}"; v = f"\\textbf{{{v}}}" if float(v) == top[j][0] else f"\\underline{{{v}}}" if float(v) == top[j][1] else v; cell.append(v + f"\\sd{{{sd[j]:.2f}}}")
        i, c = ix[n]; first = "" if not c[0] else c[0] + " "; L[i] = f"{first}& " + " & ".join(c[1:7] + cell + [f"{w:.1f}"]) + " \\\\"; print("%-32s %s avg %.2f±%.2f words %.2f runs %d" % (n, [f"{a:.2f}±{b:.2f}" for a, b in zip(m[:3], sd)], m[3], sd[3], w, k))
open("tab_main.tex", "w").write("\n".join(L))

sg = lambda v: ("+" if round(v, 2) >= 0 else "$-$") + f"{abs(v):.2f}"; ci = lambda v: "\\ci{%s}{%s}{%s}" % (sg(v[0]), *[("$-$" if round(x, 2) < 0 else "") + f"{abs(x):.2f}" for x in v[1:]])  # noqa: E731
t = open("app_ci.tex").read(); a = t.index("\\emph{MiniCPM-o-2.6"); b = t.index("\\midrule", a); q = t[a:b].replace("(one run)", "(three runs)")
for lab, k in (("\\balance{} $-$ MBR", "BALANCE-MBR"), ("\\balance{} $-$ \\textsc{Clip-F}", "BALANCE-CLIP-F"), ("\\balance{} $-$ Greedy", "BALANCE-GREEDY"), ("\\balance{}$^\\star$ $-$ Agent-MER$^\\star$", "BALANCE-lambda*-KOFN*"),
               ("\\balance{}$^\\star$ $-$ MultiMER$^\\star$", "BALANCE-lambda*-THR*"), ("\\balance{}$^\\star$ $-$ \\textsc{Clip-F}$^\\star$", "BALANCE-lambda*-CFB"), ("\\balance{} $-$ Agent-MER$^\\star$", "BALANCE-KOFN*"),
               ("\\balance{} $-$ MultiMER$^\\star$", "BALANCE-THR*"), ("\\balance{} $-$ \\textsc{Clip-F}$^\\star$", "BALANCE-CFB")):
    q, n = re.subn(re.escape(lab) + r" & .*", lambda _: lab + " & " + " & ".join(ci(D[s]["ci"][k]) for s in S) + " \\\\", q); assert n == 1, (lab, n)
open("app_ci.tex", "w").write(t[:a] + q + t[b:])

if os.path.exists("data/theta_self_mc3.json"):
    T = json.load(open("data/theta_self_mc3.json")); t = open("app_threshold.tex").read(); a = t.index("\\emph{MiniCPM-o-2.6"); b = t.index("\\midrule", a); q = t[a:b]
    q = re.sub(r"\\emph\{MiniCPM-o-2\.6[^}]*\}", lambda _: "\\emph{MiniCPM-o-2.6 (mean of three runs)}", q)
    for lab, k, f in (("Threshold on words", "WORD", "%.2f"), ("Threshold on groups", "GROUP", "%.2f"), ("\\balance{}", "BALANCE", "\\textbf{%.2f}")):
        q, n = re.subn(r"(?m)^" + re.escape(lab) + r" & .*", lambda _: lab + " & " + " & ".join(f % T[s]["ewf"][k] for s in S) + " \\\\", q); assert n == 1, lab
    open("app_threshold.tex", "w").write(t[:a] + q + t[b:]); print("threshold", {s: [round(x, 2) for x in T[s]["ci"]["WORD"] + T[s]["ci"]["GROUP"]] for s in S})
