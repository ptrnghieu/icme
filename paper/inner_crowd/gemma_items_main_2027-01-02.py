"""Edits that add Gemma 4 E4B to the current paper (main.tex of 31/12/2026, sent by the user on 02/01/2027). Not applied to the user's file until approved.
Usage: python gemma_items_main_2027-01-02.py IN.tex OUT.tex REFS.bib     (numbers: data/gemma_runs_v98.json, data/gemma_checks_v99.json, data/gemma_ablation_v100.json, data/gemma_analysis_v101.json; aggregate only)"""
import json, os, re, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f"{H}/data/gemma_runs_v98.json")); K = json.load(open(f"{H}/data/gemma_checks_v99.json")); A = json.load(open(f"{H}/data/gemma_ablation_v100.json")); Z = json.load(open(f"{H}/data/gemma_analysis_v101.json")); S = ("MER2025-FG", "MER2026-FG", "OV-MERD+"); E = "EmoS-MELD"; ALL = (*S, E)
KEY = {"Greedy decoding": "GREEDY", "Top-$k$ voting": "TOPK", "Majority voting": "VOTE", "Group Top-$k$": "GROUP-TOPK", "Group majority": "GROUP-MAJ", "USC": "USC", "USC$^\\dagger$": "USCT", "LLM fusion": "FUSE", "MBR": "MBR", "\\textsc{Clip-F}": "CLIP-F", "\\textbf{\\balance{}} (ours)": "BALANCE",
       "Agent-MER ($k$)": "KOFN*", "MultiMER ($\\tau$)": "THR*", "\\textsc{Clip-F} ($\\beta$)": "CFB", "\\textbf{\\balance{}} ($\\lambda$, ours)": "BALANCE-lambda*"}
neg = lambda x: ("$-$" if x < 0 else "") + f"{abs(x):.2f}"  # noqa: E731


def sub(t, a, b): assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
def span(t, lab, env): i = t.index(f"\\label{{{lab}}}"); a = t.rindex(f"\\begin{{{env}}}", 0, i); e = t.index(f"\\end{{{env}}}", i) + len(f"\\end{{{env}}}"); return a, e  # noqa: E302


def gem(m):
    R = [[D[s]["runs"][r]["ewf"][m] for s in S] for r in range(3)]; av = [np.mean(r) for r in R]
    return dict(m=[*np.mean(R, 0), np.mean(av), D[E]["runs"][0]["ewf"][m]], sd=[*np.std(R, 0, ddof=1), np.std(av, ddof=1)], w=np.mean([D[s]["runs"][r]["words"][m] for s in S for r in range(3)]))


G = {k: gem(v) for k, v in KEY.items()}; BL = [list(KEY)[:11], list(KEY)[11:]]


def mark(n, c):
    v = sorted({round(G[x]["m"][c], 2) for x in [b for b in BL if n in b][0]}, reverse=True); x = round(G[n]["m"][c], 2); s = f"{x:.2f}"
    return f"\\textbf{{{s}}}" if x == v[0] else f"\\underline{{{s}}}" if x == v[1] else s


def main_table(t):
    """Table 1: three model blocks; SD and words move to tab:sd."""
    rows = []
    for l in t.split("\n"):
        m = re.match(r"(\\rowcolor\{black!10\}\[4\.5pt\]\[4\.5pt\] )?\s*(Frequency|LLM|Utility)?\s*& (.*)\\\\\s*$", l)
        if m and m[3].count("&") == 12: rows.append((bool(m[1]), m[2] or "", [x.strip() for x in m[3].split(" & ")]))
    assert len(rows) == 15; no = lambda x: re.sub(r"\\sd\{[^}]*\}", "", x); B = "@{\\hspace{9pt}}"; n = 17  # noqa: E731
    o = [f"\\begin{{tabular}}{{@{{\\hspace{{4.5pt}}}}llccccc{B}ccccc{B}ccccc@{{\\hspace{{4.5pt}}}}}}", "\\toprule", " & & \\multicolumn{5}{c}{Qwen2.5-Omni-7B} & \\multicolumn{5}{c}{MiniCPM-o-2.6} & \\multicolumn{5}{c}{Gemma~4 E4B}\\\\",
         "\\cmidrule(lr{9pt}){3-7}\\cmidrule(lr{9pt}){8-12}\\cmidrule(l){13-17}", "Family & Decoder & " + " & ".join("MER25 & MER26 & OV & Avg. & EmoS" + x for x in ("", "$^\\ddagger$", "$^\\ddagger$")) + "\\\\", "\\midrule"]
    for k, (ours, f, c) in enumerate(rows):
        if k in (0, 11): o += (["\\midrule"] if k else []) + [f"\\multicolumn{{{n}}}{{@{{\\hspace{{4.5pt}}}}l}}{{\\textit{{{'Label-informed (one hyperparameter tuned on the evaluated benchmark)' if k else 'Label-free'}}}}}\\\\"]
        o.append(("\\rowcolor{black!10}[4.5pt][4.5pt] " if ours else "") + " & ".join([f, c[0], *map(no, c[1:6]), *map(no, c[7:12]), *[mark(c[0], q) for q in range(5)]]) + "\\\\")
    a = t.index("\\begin{tabular}"); e = t.index("\\end{tabular}") + 13; words = {r[2][0]: (r[2][6], r[2][12]) for r in rows}
    return t[:a] + "\n".join(o + ["\\bottomrule", "\\end{tabular}"]) + t[e:], words


def sd_table(t, words):
    """tab:sd: full width, one block per model, with the words per prediction that leave Table 1."""
    L = []; seen = []
    for l in t.split("\n"):
        m = re.match(r"(\\ours )?(.+?) & (.*) \\\\$", l)
        if m and m[3].count("&") == 7:
            q = [x for x in KEY if x.replace(" (ours)", "").replace(", ours", "") == m[2]]; assert len(q) == 1, m[2]; q = q[0]; seen.append(q); c = [x.strip() for x in m[3].split("&")]
            L.append((m[1] or "") + " & ".join([m[2], *c[:4], words[q][0], *c[4:], words[q][1], *[f"{x:.2f}" for x in G[q]["sd"]], f"{G[q]['w']:.1f}"]) + " \\\\")
        elif l.startswith("\\multicolumn{9}"): L.append(l.replace("{9}", "{16}", 1))
        elif l.startswith("& \\multicolumn{4}{c}{Qwen"): L.append("& " + " & ".join(f"\\multicolumn{{5}}{{c}}{{{x}}}" for x in ("Qwen2.5-Omni-7B", "MiniCPM-o-2.6", "Gemma~4 E4B")) + " \\\\")
        elif l.startswith("\\cmidrule(lr){2-5}"): L.append("\\cmidrule(lr){2-6}\\cmidrule(lr){7-11}\\cmidrule(lr){12-16}")
        elif l.startswith("& MER25 & MER26 & OV & Avg."): L.append("& " + " & ".join(["MER25 & MER26 & OV & Avg. & Words"] * 3) + " \\\\")
        else: L.append(l)
    assert len(seen) == 15; t = "\n".join(L)
    for a, b in (("\\begin{table}[!htb]", "\\begin{table*}[!htb]"), ("\\end{table}", "\\end{table*}"), ("{l cccc cccc}", "{l ccccc ccccc ccccc}"), ("\\caption{Standard deviations of the EW-F in Table~\\ref{tab:main} over three runs. ", "\\caption{Standard deviations of the EW-F in Table~\\ref{tab:main} over three runs, and words per prediction (mean over the open-vocabulary benchmarks). ")): t = sub(t, a, b)
    return t


def ci_table(t):
    st = lambda v: f"\\shortstack{{{'+' if v[0] >= 0 else '$-$'}{abs(v[0]):.2f}\\\\[-1pt]{{\\scriptsize[{neg(v[1])}, {neg(v[2])}]}}}}"  # noqa: E731
    for n, m in (("Greedy decoding", "GREEDY"), ("MBR", "MBR"), ("\\textsc{Clip-F}", "CLIP-F"), ("Agent-MER", "KOFN*"), ("MultiMER", "THR*")):
        i = t.index("\n" + n + " & "); j = t.index(" \\\\[4pt]", i); t = t[:j] + "".join(" & " + st(D[s]["ci"]["BALANCE-" + m]) for s in S) + t[j:]
    for a, b in (("{l ccc ccc}", "{l ccc ccc ccc}"), ("\\multicolumn{3}{c}{MiniCPM-o-2.6} \\\\", "\\multicolumn{3}{c}{MiniCPM-o-2.6} & \\multicolumn{3}{c}{Gemma~4 E4B} \\\\"), ("\\cmidrule(lr){5-7}", "\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}"),
                 ("& MER25 & MER26 & OV & MER25 & MER26 & OV \\\\", "& MER25 & MER26 & OV & MER25 & MER26 & OV & MER25 & MER26 & OV \\\\")): t = sub(t, a, b)
    return t.replace("\\multicolumn{7}{l}", "\\multicolumn{10}{l}").replace("\\setlength{\\tabcolsep}{4pt}", "\\setlength{\\tabcolsep}{3pt}", 1)


def source_table(t):
    """Table 2 with the third model: objectives over all runs, components in the first run."""
    av = lambda f: [np.mean([f(s) for s in S]), f(E)]; top = {m: av(lambda s: K[s]["level1"][m] if m == "JMAX" else D[s]["mean"][m]) for m in ("CLIP-F", "JMAX", "BALANCE")}  # noqa: E731
    b = [max(round(v[i], 2) for v in top.values()) for i in (0, 1)]; val = lambda m: [f"\\textbf{{{v:.2f}}}" if round(v, 2) == x else f"{v:.2f}" for v, x in zip(top[m], b)]  # noqa: E731
    ch = lambda m: [("$-$" if v < 0 else "+") + f"{abs(v):.2f}" for v in av(lambda s: A[s]["change"][m])]  # noqa: E731
    for end, v in (("& 65.14 & 48.54", val("CLIP-F")), ("& 66.13 & \\textbf{49.22}", val("JMAX")), ("& \\textbf{66.82} & 48.85", val("BALANCE")), ("& $-$3.72 & $-$1.22", ch("mbr")), ("& $-$3.09 & $-$1.39", ch("one_answer")), ("& $-$2.62 & $-$3.23", ch("words")), ("& $-$0.04 & +0.18", ch("independent"))):
        t = sub(t, end + "\\\\", end + " & " + " & ".join(v) + "\\\\")
    for a, b in (("{lcccc}", "{lcccccc}"), ("& \\multicolumn{2}{c}{MiniCPM-o-2.6}\\\\", "& \\multicolumn{2}{c}{MiniCPM-o-2.6}\n & \\multicolumn{2}{c}{Gemma~4 E4B}\\\\"), ("\\cmidrule(lr){2-3}\\cmidrule(l){4-5}", "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\\cmidrule(l){6-7}"), ("& Avg. & EmoS & Avg. & EmoS\\\\", "& Avg. & EmoS & Avg. & EmoS & Avg. & EmoS\\\\"),
                 ("(three runs, one for MiniCPM-o-2.6 on EmoS; lower blocks:", "(three runs, one on EmoS for the last two models; lower blocks:"),
                 # shorter labels keep the type size of the wider table
                 ("1. F-score of each clip (\\textsc{Clip-F})", "1. Per-clip F (\\textsc{Clip-F})"), ("2. Shared rate from the answers ($J^\\star$)", "2. Shared rate ($J^\\star$)"), ("3. Shared rate $\\lambda=1$ (\\textbf{\\balance{}})", "3. $\\lambda=1$ (\\textbf{\\balance{}})"), ("F-score of each clip (MBR)", "Per-clip F (MBR)"),
                 ("Words instead of groups", "Words, not groups"), ("Groups treated as independent", "Independent groups"), ("\\tabcolsep}{4pt}", "\\tabcolsep}{3pt}"), ("Decision objective, any set of sampled words (EW-F)", "Objective, any set of sampled words (EW-F)"),
                 ("Decision space, output restricted to one answer (change from \\balance{})", "Space, one sampled answer as output (change from \\balance{})")): t = sub(t, a, b)
    return t.replace("\\multicolumn{5}{l}", "\\multicolumn{7}{l}")


def grid_rows():
    r = lambda n, m: f"\\quad {n} & " + " & ".join(("$-$" if A[s]["change"][m] < 0 else "+") + f"{abs(A[s]['change'][m]):.2f}" for s in S) + " \\\\"  # noqa: E731
    return "\n".join(["\\midrule", "\\multicolumn{4}{l}{\\emph{Gemma~4 E4B}} \\\\", "\\ours \\textbf{\\balance{}} & " + " & ".join(f"\\textbf{{{A[s]['ewf']['balance']:.2f}}}" for s in S) + " \\\\", "\\cmidrule(l){1-4}", r("per-clip F-score as objective (\\textsc{Clip-F})", "clip_f"), r("one sampled answer as output", "one_answer"),
                      r("both (MBR)", "mbr"), "\\cmidrule(l){1-4}", r("words instead of groups", "words"), r("groups treated as independent", "independent"), r("greedy instead of exhaustive search", "greedy_search")]) + "\n"


sg = lambda x, n=2: ("$-$" if round(x, n) < 0 else "+") + f"{abs(x):.{n}f}"  # noqa: E731
star = lambda v: sg(v[0]) + ("$^*$" if v[1] > 0 or v[2] < 0 else "")  # noqa: E731
stack = lambda v: f"\\shortstack{{{sg(v[0])}\\\\[-1pt]{{\\scriptsize[{neg(v[1])}, {neg(v[2])}]}}}}"  # noqa: E731
cim = lambda v: f"\\ci{{{sg(v[0])}}}{{{neg(v[1])}}}{{{neg(v[2])}}}"  # noqa: E731
SIZE = (("One size, equal words", lambda s: Z["fixed_size"][s]["matched"]["minus"]), ("One size, equal groups", lambda s: Z["review_controls"][s]["equal_groups"]), ("Sizes shuffled across clips", lambda s: Z["fixed_size"][s]["permuted"]["minus"]),
        ("Equal words", lambda s: Z["equal_size"][s]["equal"]["CLIPF"]["words"]["diff"]), ("Equal groups", lambda s: Z["equal_size"][s]["equal"]["CLIPF"]["groups"]["diff"]))


def profile_table(t):
    """Table 3: third block with Gemma (precision, recall, groups, EW-F of the utility-based decoders, mean of three runs)."""
    a = t.index("\\midrule\nMER25"); head, body, tail = t[:a], t[a:t.index("\\bottomrule")], t[t.index("\\bottomrule"):]; rows = iter([(s, m) for s in S for m in ("MBR", "CLIP-F", "JMAX", "BALANCE")]); o = []
    for l in body.split("\n"):
        if l.endswith("\\\\") and l.count("&") == 4:
            s, m = next(rows); p, r, g, _ = K[s]["profile"][m]; e = f"{K[s]['level1'][m]:.1f}"; l = l[:-2] + f"\n& {p:.1f} & {r:.1f} & {g:.2f} & " + (f"\\textbf{{{e}}}" if m == "BALANCE" else e) + "\\\\"
        o.append(l)
    assert next(rows, None) is None; body = "\n".join(o)
    for n in ("MER25", "MER26", "OV"): body = sub(body, f"\\midrule\n{n}\n& MBR", "\\midrule\n& MBR")
    for n in ("MER25", "MER26", "OV"): k = body.index("\n& $J^\\star$"); body = body[:k] + f"\n\\smash{{\\raisebox{{{'5pt' if n == 'OV' else '-1pt'}}}{{\\rotatebox{{90}}{{\\footnotesize {n}}}}}}}\n& $J^\\STAR$" + body[k + len("\n& $J^\\star$"):]
    body = body.replace("\\STAR", "\\star")
    for x, y in (("{llcccccccc}", "{@{}llcccc@{\\hspace{6pt}}cccc@{\\hspace{6pt}}cccc@{}}"), (" & \\multicolumn{4}{c}{MiniCPM-o-2.6}\\\\", " & \\multicolumn{4}{c}{MiniCPM-o-2.6}\n & \\multicolumn{4}{c}{Gemma~4 E4B}\\\\"), ("\\cmidrule(l){7-10}", "\\cmidrule(lr){7-10}\\cmidrule(l){11-14}"), (" & P & R & G & EW-F\n & P & R & G & EW-F\\\\", " & P & R & G & F\n & P & R & G & F\n & P & R & G & F\\\\"), ("\\tabcolsep}{3pt}", "\\tabcolsep}{1.6pt}")): head = sub(head, x, y)
    return head + body + tail


def size_table(t):
    """Table 4, one row per model and benchmark (nine cases)."""
    R = {k: [x.strip() for x in re.search(re.escape(k) + r" & (.*?)\\\\", t[t.index("Same objective") if k.startswith(("One", "Sizes")) else t.index("adjusted to the same"):])[1].split("&")] for k, _ in SIZE}; o = []
    for m, n in enumerate((("Qwen2.5-", "Omni-7B", ""), ("MiniCPM-", "o-2.6", ""), ("Gemma~4", "E4B", ""))):
        if m: o.append("\\midrule")
        for i, s in enumerate(S): o.append(n[i] + f" & {('MER25', 'MER26', 'OV')[i]} & " + " & ".join(R[k][3 * m + i] if m < 2 else star(f(s)) for k, f in SIZE) + "\\\\")
    a, e = t.index("\\begin{tabular}"), t.index("\\end{tabular}") + 13
    return t[:a] + "\n".join(["\\begin{tabular}{@{}llccccc@{}}", "\\toprule", " & & \\multicolumn{3}{c}{Sizes not adapted} & \\multicolumn{2}{c}{\\textsc{Clip-F}, $\\beta$ adjusted}\\\\", "\\cmidrule(lr){3-5}\\cmidrule(l){6-7}", "\\textbf{\\balance{}} minus & & Words & Groups & Shuffled & Words & Groups\\\\", "\\midrule", *o, "\\bottomrule", "\\end{tabular}"]) + t[e:]


CS = json.load(open(f"{H}/data/count_or_spread_v95.json")); CS = {m: (CS if m != "G4" else Z["count_or_spread"])[f"{m}/mean"] for m in ("7B", "MC", "G4")}; CAL = {"7B": (.25, -.01, .50), "MC": (.50, .22, .75), "G4": (.55, .30, .79)}   # calibrated: v79b, as in the text


def rates_table(t):
    """Table 5: (a) one row per model, (b) third model."""
    u = Z["universal_rate"]; f = Z["rate_first_run"]; best = [f["grid"][int(np.argmax(f["ewf"][s]))] for s in ALL]; a = t.index("Support of the groups"); b = t.index("\\midrule\n\\multicolumn{5}{@{}l}{\\textit{(b)")
    r = [f"{n} & " + " & ".join(star(CS[m][k]["diff"]) for k in ("raw", "count", "spread")) + " & " + star(CAL[m]) + "\\\\" for m, n in (("7B", "Qwen2.5-Omni-7B"), ("MC", "MiniCPM-o-2.6"), ("G4", "Gemma~4 E4B"))]
    t = t[:a] + "\n".join(["Support of the groups: & sampled & density & relative & calibrated\\\\", "\\midrule", *r]) + "\n" + t[b:]; e = t.rindex("\\bottomrule")
    return t[:e] + "\n".join(["\\textit{Gemma~4 E4B:} best rate & " + " & ".join(f"{x:.3g}" if x != int(x) else f"{x:.1f}" for x in best) + "\\\\", "\\hspace{1em}Rate from the other three & " + " & ".join(f"{x:.3g}" if x != int(x) else f"{x:.1f}" for x in u["transfer_rate"]) + "\\\\", "\\hspace{1em}Change in EW-F & " + " & ".join(sg(x) for x in u["transfer_gain"]) + "\\\\"]) + "\n" + t[e:]


def block(t, rows, n, rule="\\midrule"):
    k = t.rindex("\\bottomrule"); return t[:k] + "\n".join([rule, f"\\multicolumn{{{n}}}{{l}}{{\\emph{{Gemma~4 E4B}}}} \\\\", *rows]) + "\n" + t[k:]


def agreement_rows():
    h, e, a, c = Z["hedging"], Z["equal_size"], Z["analyses"], Z["checklist"]; v = lambda l, f, d=1: f"{l} & " + " & ".join(f"{f(s):.{d}f}" for s in S) + " \\\\"  # noqa: E731
    return [v("Words shared by two answers (\\%)", lambda s: 100 * Z["agreement"][s]["sim_words"]), v("\\quad answers to different clips", lambda s: h[s]["jaccard"]["words_other"]), v("Groups shared by two answers (\\%)", lambda s: 100 * Z["agreement"][s]["sim_groups"]), v("\\quad answers to different clips", lambda s: h[s]["jaccard"]["groups_other"]),
            v("AUROC, word support", lambda s: a[s]["agree"]["auroc_word"], 3), v("AUROC, group support", lambda s: a[s]["agree"]["auroc_group"], 3), v("Reference groups covered (\\%)", lambda s: e[s]["coverage"]["own"]["groups"]), v("\\quad by the answers to a different clip", lambda s: e[s]["coverage"]["other"]["groups"]),
            v("Reference words covered (\\%)", lambda s: e[s]["coverage"]["own"]["words"]), v("\\quad by the answers to a different clip", lambda s: e[s]["coverage"]["other"]["words"]), v("Calibration error, group support", lambda s: c[s]["I"]["ece"], 3), v("Precision, most consistent fifth", lambda s: Z["quintile"][s][0]["precision"]), v("Precision, least consistent fifth", lambda s: Z["quintile"][s][1]["precision"])]


def equalsize_table(t):
    for (l, f), q in zip(SIZE, ("One size for all clips, equal words", "One size for all clips, equal groups", "Sizes of \\textbf{\\balance{}}, shuffled", "\\textsc{Clip-F} ($\\beta$), equal words", "\\textsc{Clip-F} ($\\beta$), equal groups")):
        i = t.index("\n" + q + " & "); j = t.index(" \\\\[4pt]", i); t = t[:j] + "".join(" & " + stack(f(s)) for s in S) + t[j:]
    for a, b in (("{l ccc ccc}", "{l ccc ccc ccc}"), ("\\multicolumn{3}{c}{MiniCPM-o-2.6} \\\\", "\\multicolumn{3}{c}{MiniCPM-o-2.6} & \\multicolumn{3}{c}{Gemma~4 E4B} \\\\"), ("\\cmidrule(lr){5-7}", "\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}"), ("& MER25 & MER26 & OV & MER25 & MER26 & OV \\\\", "& MER25 & MER26 & OV & MER25 & MER26 & OV & MER25 & MER26 & OV \\\\")): t = sub(t, a, b)
    return t


def pairs_rows():
    b = lambda s: Z["hedging"][s]["BALANCE"]; v = lambda l, k, d=1: f"{l} & " + " & ".join(f"{b(s)[k]:.{d}f}" for s in ALL) + " \\\\"  # noqa: E731
    return [v("Pairs per clip and wheel", "pairs_per_clip", 2), v("Named together (\\%)", "named_together_twice"), v("Both groups in the reference (\\%)", "ref_both"), v("\\quad pairs named together", "ref_both_if_together_twice"), v("\\quad other pairs", "ref_both_if_not"), v("Exactly one group in the reference (\\%)", "ref_one")]


def votes_rows():
    q = [Z["votes"][k] for k in ("one", "two", "three")]; return ["Best rate $\\lambda$ & " + " & ".join(f"{x['best']:g}" for x in q) + " \\\\", "$\\lambda=0.8$ minus $\\lambda=1$ & " + " & ".join(stack(x["change"]["0.8"]) for x in q) + " \\\\", "$\\lambda=1.5$ minus $\\lambda=1$ & " + " & ".join(stack(x["change"]["1.5"]) for x in q) + " \\\\", "\\textbf{\\balance{}} minus \\textsc{Clip-F} & " + " & ".join(stack(x["minus_clipf"]) for x in q) + " \\\\"]


def emos_table(t):
    c = D[E]["ci"]; w = json.load(open(f"{H}/data/gemma_analysis_v101.json"))["ablation_ci"][E]; eq = Z["equal_size"][E]
    for l, v in (("Greedy decoding", c["BALANCE-GREEDY"]), ("MBR", c["BALANCE-MBR"]), ("\\textsc{Clip-F}", c["BALANCE-CLIP-F"]), ("\\textsc{Clip-F} ($\\beta$), equal words", eq["equal"]["CLIPF"]["words"]["diff"]), ("\\textsc{Clip-F} ($\\beta$), equal groups", eq["equal"]["CLIPF"]["groups"]["diff"]), ("One sampled answer as output", eq["select"]["balance_minus"]), ("Words instead of groups", w["word"]), ("Groups treated as independent", w["independent"])):
        i = t.index("\n" + l + " & "); j = t.index(" \\\\", i); t = t[:j] + " & " + cim(v) + t[j:]
    for a, b in (("{l cc}", "{l ccc}"), ("& Qwen2.5-Omni-7B & MiniCPM-o-2.6 \\\\", "& Qwen2.5-Omni-7B & MiniCPM-o-2.6 & Gemma~4 E4B \\\\"), ("\\multicolumn{3}{l}", "\\multicolumn{4}{l}"), ("one with MiniCPM-o-2.6).", "one with the other models)."), ("\\centering\\small\n", "\\centering\\small\n\\renewcommand{\\arraystretch}{1.25}\\renewcommand{\\ci}[3]{\\shortstack{#1\\\\[-1pt]{\\scriptsize[#2, #3]}}}\n")): t = sub(t, a, b)
    return t


def unknown_table(t):
    for l, k in (("One to two answers", "one to two answers"), ("One emotion to two answers", "one emotion to two answers"), ("One to three answers", "one to three answers"), ("One emotion to three answers", "one emotion to three answers"), ("One emotion to four answers", "one emotion to four answers")):
        x = Z["unknown_density_all_models"]["all/" + k]; i = t.index("\n" + l + " & "); j = t.index(" \\\\", i); t = t[:i] + f"\n{l} & {x['groups'][0]:.1f}--{x['groups'][1]:.1f} & {x['best']:g} & {x['share_1']:.1f}" + t[j:]
    return t


BIB = """@misc{gemmateam2026gemma4,
  title         = {Gemma 4 Technical Report},
  author        = {{Gemma Team}},
  year          = {2026},
  eprint        = {2607.02770},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CL},
  url           = {https://arxiv.org/abs/2607.02770}
}
"""
TEXT = [  # (place, old, new)
    ("Abstract", "Across three OV-MER benchmarks and two model families,", "Across three OV-MER benchmarks and three model families,"),
    ("4.1", r"We use frozen Qwen2.5-Omni-7B \citep{xu2025qwenomni} and MiniCPM-o-2.6 \citep{yao2024minicpmv}, with $N,K,M$ fixed in preliminary experiments on MER2025-FG using Qwen2.5-Omni-3B.",
     r"We use frozen Qwen2.5-Omni-7B \citep{xu2025qwenomni}, MiniCPM-o-2.6 \citep{yao2024minicpmv}, and Gemma~4 E4B \citep{gemmateam2026gemma4}, with $N,K,M$ fixed in preliminary experiments on MER2025-FG using Qwen2.5-Omni-3B."),
    ("4.1", r"The six OV-MER gains over \textsc{Clip-F} survive Holm correction", r"All nine OV-MER gains over \textsc{Clip-F} survive Holm correction"),
    ("4.2", r"on the three OV-MER benchmarks with both models (Table~\ref{tab:main}). Beyond average gains of 10.8 and 13.1 EW-F points over greedy decoding, it improves over MBR by 3.2--4.0 and \textsc{Clip-F} by 1.7 on average with the same sampled evidence; all six comparisons with each utility baseline are significant",
     r"on the three OV-MER benchmarks with all three models (Table~\ref{tab:main}). Beyond average gains of 10.1--13.1 EW-F points over greedy decoding, it improves over MBR by 2.6--4.0 and \textsc{Clip-F} by 1.5--1.7 on average from the same answers; all nine comparisons with each utility baseline are significant"),
    ("4.2", r"Per-clip F-scores are similar on OV-MER;", r"Per-clip F-scores are similar or higher on OV-MER;"),
    ("4.2", r"\balance{} ranks first in seven of eight cases. Without tuning, it outperforms both tuned voting schemes on average with MiniCPM-o-2.6 and lies between them with Qwen2.5-Omni-7B. It approximately matches tuned \textsc{Clip-F} with MiniCPM but trails by 0.9 points with Qwen.",
     r"\balance{} ranks first in 11 of 12 cases. Without tuning, it outperforms both tuned voting schemes on average with MiniCPM-o-2.6 and lies between them with the other two models. It approximately matches tuned \textsc{Clip-F} with MiniCPM but trails by 0.9 and 0.7 points with Qwen and Gemma."),
    ("Figure 3", r"(three runs; EmoS-MELD with MiniCPM-o-2.6: one). (c) Finer level-2 groups and a smaller backbone (averages of the open-vocabulary benchmarks), and a short-answer prompt and trained models (OV-MERD+).",
     r"(three runs; EmoS-MELD with MiniCPM-o-2.6 and Gemma~4: one). (c) Finer level-2 groups and a smaller backbone (open-vocabulary averages), a short-answer prompt, and trained models (OV-MERD+)."),
    ("Table 1", r"Avg.\ ($\pm$SD) and Words (prediction size) cover the open-vocabulary benchmarks. $^\dagger$Text-only LLM.", r"Avg.: mean of the open-vocabulary benchmarks (standard deviations and prediction sizes: Table~\ref{tab:sd}). $^\dagger$Text-only LLM."),
    ("4.3", "\\textsc{Clip-F} in all eight cases without fixing\n$\\lambda=1$ (Table~\\ref{tab:source}), with average OV-MER\ngains of 1.18 [0.93, 1.43] and 0.98 [0.73, 1.25],\nsignificant in all six OV-MER cases.", "\\textsc{Clip-F} in all twelve cases without fixing\n$\\lambda=1$ (Table~\\ref{tab:source}), with average OV-MER\ngains of 1.18 [0.93, 1.43], 0.98 [0.73, 1.25], and\n1.17 [0.92, 1.42], significant in all nine OV-MER cases."),
    ("4.3", "Equal weighting adds 0.50 and 0.69 points on OV-MER\nbut loses 0.22 and 0.37 on EmoS relative to $J^\\star$.", "Equal weighting adds 0.50, 0.69, and 0.32 points on\nOV-MER but loses 0.22, 0.37, and 0.15 on EmoS relative\nto $J^\\star$."),
    ("4.3", "it over \\balance{} by only 0.06--0.33 points in the\nfirst OV-MER run", "it over \\balance{} by at most 0.33 points in the\nfirst OV-MER run"),
    ("4.3", "2.4--3.1 EW-F points on average on OV-MER.", "1.7--3.1 EW-F points on average on OV-MER."),
    ("A.1.4", r"after a few steps (Table~\ref{tab:optgap}).", r"after a few steps (Table~\ref{tab:optgap}). With Gemma~4 E4B, $J^\star-J$ is 0.02--0.07."),
    ("A.4.3", r"by 0.7--1.4 points in the six OV-MER cases", r"by 0.7--1.8 points in the nine OV-MER cases"),
    ("A.4.3", r"Making \balance{} greedy costs 0.10 and 0.30 points on average", r"Making \balance{} greedy costs 0.10, 0.30, and 0.08 points on average"),
    ("4.3", "reference groups rather than increasing precision.\nWhether the advantage persists at matched prediction\nsizes is examined in \\S\\ref{sec:number}.", "reference groups rather than increasing precision.\n\\S\\ref{sec:number} examines whether the advantage\npersists at matched prediction sizes."),
    ("A.2.1", "\\quad MiniCPM-o-2.6 & 2.95 & 2.84 & 2.88 & 3.11 \\\\\n", "\\quad MiniCPM-o-2.6 & 2.95 & 2.84 & 2.88 & 3.11 \\\\\n\\quad Gemma~4 E4B & " + " & ".join(f"{K[s]['words_per_answer'][0]:.2f}" for s in ALL) + " \\\\\n"),
    ("A.2.2", r"in its own chat template, with at most 16 frames. For A+T", r"in its own chat template, with at most 16 frames. Gemma~4 E4B (\texttt{4ecc2ba}) also receives this input and prompt in its own chat template, with at most 32 frames and 30 seconds of audio, and generates at most 768 tokens per description. For A+T"),
    ("A.2.2", r"Qwen2.5-Omni-7B, MiniCPM-o-2.6, and Qwen2.5-7B-Instruct use Apache~2.0", r"Qwen2.5-Omni-7B, MiniCPM-o-2.6, Gemma~4 E4B, and Qwen2.5-7B-Instruct use Apache~2.0"),
    ("A.3.1", r"The six OV-MER gains over \textsc{Clip-F} remain", r"All nine OV-MER gains over \textsc{Clip-F} remain"),
    ("A.3.1", r"by 0.12 [$-$0.09, 0.32] and 1.29 [1.02, 1.54] points.", r"by 0.12 [$-$0.09, 0.32], 1.29 [1.02, 1.54], and 0.35 [0.15, 0.54] points with Qwen2.5-Omni-7B, MiniCPM-o-2.6, and Gemma~4 E4B."),
    ("A.3.2", r"\subsubsection{Smaller Backbone and Other Measures}", r"\subsubsection{Other Backbones and Measures}"),
    ("A.3.2", r"On Qwen2.5-Omni-3B, \balance{} improves over MBR", r"With Gemma~4 E4B, level-2 gains average 1.3 points over MBR and 0.7 over \textsc{Clip-F} (first run); the intervals include zero on OV-MERD+ for both baselines and on MER2026-FG for \textsc{Clip-F}. Per-clip F-scores on OV-MER exceed those of MBR by 1.0--2.6 and of \textsc{Clip-F} by 0.3--1.5 points."
     + "\n\n" + r"On Qwen2.5-Omni-3B, \balance{} improves over MBR"),
    ("A.3.3", "\\ours \\textbf{\\balance{}} & \\textbf{65.56} & \\textbf{71.10} & \\textbf{63.78} \\\\\n", "\\ours \\textbf{\\balance{}} & \\textbf{65.56} & \\textbf{71.10} & \\textbf{63.78} \\\\\n\\midrule\n\\multicolumn{4}{l}{\\emph{Gemma~4 E4B}} \\\\\n"
     + "".join(f"{l} & " + " & ".join((f"\\textbf{{{K['threshold (Kotte)'][s]['ewf'][m]:.2f}}}" if m == "BALANCE" else f"{K['threshold (Kotte)'][s]['ewf'][m]:.2f}") for s in S) + " \\\\\n" for l, m in (("Threshold on words", "WORD"), ("Threshold on groups", "GROUP"), ("\\ours \\textbf{\\balance{}}", "BALANCE")))),
    ("A.3.6", r"The preferred rate is below one for this sparse benchmark (Table~\ref{tab:rates}).", r"The preferred rate is below one for this sparse benchmark (Table~\ref{tab:rates}). With Gemma~4 E4B (one run), \balance{} leads MBR by 0.75 [0.24, 1.25] and \textsc{Clip-F} by 0.32 [$-$0.09, 0.72] points, and trails $J^\star$ by 0.15 [$-$0.15, 0.46]."),
    ("5.2", "The gains depend on allocating additional emotions to appropriate clips, not just increasing average size.", "The gains depend on adding emotions to the appropriate clips, not just on average size."),
    ("5.2", "Joint support indicates joint annotation but does not establish emotional coexistence.", "Joint support indicates joint annotation but not necessarily coexisting emotions."),
    ("5.3", "Benchmark reporting should include prediction and reference sizes alongside EW-F.", "Benchmarks should report prediction and reference sizes alongside EW-F."),
    ("A.4.5", "The mean EW-F gaps are given separately in Table~\\ref{tab:rates}a.", "The mean EW-F gaps are given separately in Table~\\ref{tab:rates}a; after full calibration they are 0.25 [$-0.01$, 0.50], 0.50 [0.22, 0.75], and 0.55 [0.30, 0.79]."),
    ("A.4.6", "Table~\\ref{tab:unknown} constructs references", "Choosing $\\lambda$ on the other three benchmarks changes the average EW-F by $-0.18$ [$-0.52$, 0.17] with Qwen2.5-Omni-7B, $-0.04$ [$-0.39$, 0.32] with MiniCPM-o-2.6, and +0.10 [$-0.59$, 0.62] with Gemma~4 E4B. Table~\\ref{tab:unknown} constructs references"),
    ("Table 3", "\\caption{Prediction profiles of utility-based decoders\n(mean over three runs). P and R denote precision and recall\n(\\%), and G denotes the average number of predicted groups\nper wheel.}", "\\caption{Prediction profiles of utility-based decoders\n(mean over three runs): precision (P, \\%), recall (R, \\%), predicted groups per wheel (G), and EW-F (F).}"),
    # ---- three models in Table 3, Section 5 and its appendix
    ("4.3", "1.8--2.7 percentage points at a precision cost of", "1.5--2.7 percentage points at a precision cost of"),
    ("4.3", "and recall across all six OV-MER settings.", "and recall across all nine OV-MER settings."),
    ("Figure evidence", "(c) EW-F of reference-informed selection and combination (main backbone).", "(c) EW-F of reference-informed selection and combination."),
    ("5.1", "The 16 answers cover 86--91\\% of reference groups versus 20--44\\% of words; however, unrelated clips already yield 64--69\\% group coverage", "The 16 answers cover 79--91\\% of reference groups versus 20--44\\% of words; however, unrelated clips already yield 57--71\\% group coverage"),
    ("5.1", "(AUROC 0.74--0.83 versus 0.57--0.62;", "(AUROC 0.73--0.83 versus 0.56--0.62;"),
    ("5.1", "Reference-informed combination reaches 88.7--93.3 EW-F, versus 80.5--88.6 for reference-informed selection (Figure~\\ref{fig:evidence}c).", "Reference-informed combination reaches 83.1--93.3 EW-F, 4.7--9.1 points above reference-informed selection (Figure~\\ref{fig:evidence}c)."),
    ("5.1", "matching no sampled answer on 31--42\\% of clips with Qwen and 43--56\\% with MiniCPM; both", "matching no sampled answer on 26--56\\% of clips; both"),
    ("Table 4", "\\caption{EW-F of \\balance{} minus predictions of the same average size. $^*$The 95\\% confidence interval excludes zero", "\\caption{EW-F of \\balance{} minus predictions of equal average size (words or groups): one size, shuffled sizes, or \\textsc{Clip-F}. $^*$Interval excludes zero"),
    ("5.2", "(Table~\\ref{tab:cardinality}; five of six group-matched differences are significant). Even the best common size in hindsight remains below \\balance{}", "(Table~\\ref{tab:cardinality}; eight of nine group-matched differences are significant). On average, even the best common size in hindsight remains below \\balance{}"),
    ("5.2", "while preserving their distribution costs 2.9--3.5 points. On the least consistent fifth of clips, \\balance{} retains 4.1--4.8 words versus 2.9--3.6 for \\textsc{Clip-F}", "while preserving their distribution costs 2.5--3.5 points. On the least consistent fifth of clips, \\balance{} retains 0.5--1.4 more words than \\textsc{Clip-F}"),
    ("Figure number", "(c) EW-F by rate (large marker: best). (d) Best rate by reference density, also for thinned (MER2025-FG), vote-filtered (EmoS-MELD), or answer-based references. (c), (d): main model.", "(c) EW-F by rate (large marker: best). (d) Best rate by reference density, also for thinned (MER2025-FG), vote-filtered (EmoS-MELD), or answer-based references. (c), (d): mean and range over models."),
    ("Figure number", "Prediction size and exchange rate. (a) Words per prediction by disagreement among answers. (b)", "Prediction size and rate. (a) Words per prediction by answer disagreement. (b)"),
    ("5.2", "EW-F points, with one significant result favoring each decoder. At matched word counts, two significant differences favor \\balance{}", "EW-F points, with one significant result favoring \\textsc{Clip-F} and two favoring \\balance{}. At matched word counts, all five significant differences favor \\balance{}"),
    ("5.2", "Of predicted group pairs, 52--63\\% co-occur in at least two answers.", "Of predicted group pairs, 52--77\\% co-occur in at least two answers."),
    ("Table 5", "(b) Best rate and change in EW-F relative to $\\lambda=1$ when the rate is chosen on the other three benchmarks (Qwen2.5-Omni-7B: three runs).", "$^*$Interval excludes zero. (b) Best rate and change in EW-F relative to $\\lambda=1$ when the rate is chosen on the other three benchmarks (Qwen2.5-Omni-7B: three runs)."),
    ("5.3", "Density correction alone reduces its EW-F advantage from about 1.6 points to 0.14 and 0.35; relative correction alone reverses the average ranking (Table~\\ref{tab:rates}a). Full calibration narrows the gaps to 0.25 [$-0.01$, 0.50] and 0.50 [0.22, 0.75]. Both density and relative support contribute to the original gap, which remains significant with MiniCPM-o-2.6 after full calibration.",
     "Density correction alone reduces its EW-F advantage from 1.15--1.64 points to 0.14--0.35; after relative correction alone, it ranges from $-0.47$ to $+0.13$ (Table~\\ref{tab:rates}a). Full calibration narrows the gaps to 0.25--0.55. Both density and relative support contribute to the original gap, which remains significant with MiniCPM and Gemma after full calibration."),
    ("5.3", "Its best $\\lambda$ is 0.8 for both models, compared with 1.25--2.0 on OV-MER (Figure~\\ref{fig:number}c). With fixed clips and answers, thinning MER2025-FG references lowers the preferred rate from 2.0 to 1.12; raising the EmoS annotator threshold from one to two votes shifts it from 1.25 to 0.8 with Qwen (Figure~\\ref{fig:number}d). These interventions support a density effect, although density is not sufficient to determine the rate: at a similar density to EmoS, thinned MER2025-FG still favors about 1.3.",
     "Its best $\\lambda$ is 0.7--0.8, compared with 1.1--3.0 on OV-MER (Table~\\ref{tab:rates}b, Figure~\\ref{fig:number}c). With fixed clips and answers, thinning MER2025-FG references lowers the preferred rate from 2.0--3.0 to 0.8--1.4; raising the EmoS annotator threshold from one to two votes shifts it from 1.1--1.75 to 0.7--0.8 (Figure~\\ref{fig:number}d). These interventions support a density effect, although density is not sufficient to determine the rate: at a similar density to EmoS, thinned MER2025-FG still favors higher rates (0.9--1.9)."),
    ("5.3", "Tuning $\\lambda$ on evaluation labels adds 0.1--2.1 EW-F points; transferring it from three benchmarks to the fourth yields no significant average gain ($-0.2$ [$-0.52$, 0.17] and 0.0 [$-0.39$, 0.32]),", "Tuning $\\lambda$ on evaluation labels adds 0.1--2.7 EW-F points; transferring it from three benchmarks to the fourth yields no significant average gain ($-0.2$ to 0.1; Appendix~\\ref{app:density}),"),
    ("A.3.6", "0.22 and 0.37 points above \\balance{} with the two models (Tables~\\ref{tab:emos}, \\ref{tab:source}).", "0.22 and 0.37 points above \\balance{} with Qwen2.5-Omni-7B and MiniCPM-o-2.6 (Tables~\\ref{tab:emos}, \\ref{tab:source})."),
    ("A.3.6", "At matched word or group counts, \\balance{} leads by 0.8--1.1 points.", "At matched word or group counts, \\balance{} leads by 0.5--1.1 points."),
    ("A.4.1", "still gives AUROC 0.74--0.81 for group support, versus 0.57--0.65 for clip-independent group frequency", "still gives AUROC 0.73--0.81 for group support, versus 0.56--0.65 for clip-independent group frequency"),
    ("A.4.5", "the uncalibrated gaps over \\textsc{Clip-F} are 1.62 and 1.64.", "the uncalibrated gaps over \\textsc{Clip-F} are 1.62, 1.64, and 1.15."),
    ("A.4.5", "density correction leaves it at 1.16--2.01, relative correction shifts it to 0.57--0.78, and full calibration yields 0.67--0.97.", "density correction leaves it at 1.16--2.26, relative correction shifts it to 0.57--0.83, and full calibration yields 0.67--0.99."),
    ("A.4.5", "the gaps range from $-0.03$ to $+0.45$ for density correction and from $-0.97$ to $+0.22$ for relative correction. Full calibration changes \\balance{} by $-0.16$ to $+2.09$ EW-F points", "the gaps range from $-0.03$ to $+0.49$ for density correction and from $-0.97$ to $+0.53$ for relative correction. Full calibration changes \\balance{} by $-0.16$ to $+2.69$ EW-F points"),
    ("A.4.5", "but appear in 16--26\\% of references.", "but appear in 16--28\\% of references."),
    ("A.4.6", "observed sampled-answer ratios $\\kappa$ are 0.70--0.93.", "observed sampled-answer ratios $\\kappa$ are 0.70--0.97."),
    ("A.4.6", "1.39, 1.31, 1.42, and 1.54 in Qwen2.5-Omni-7B answers; and 1.35, 1.33, 1.40, and 1.54 in MiniCPM-o-2.6 answers (Figure~\\ref{fig:teaser}b).", "1.39, 1.31, 1.42, and 1.54 in Qwen2.5-Omni-7B answers; 1.35, 1.33, 1.40, and 1.54 in MiniCPM-o-2.6 answers (Figure~\\ref{fig:teaser}b); and 1.33, 1.27, 1.41, and 1.54 in Gemma~4 E4B answers."),
    ("A.4.6", "preferred rates are 0.81--1.23 (Figure~\\ref{fig:density})", "preferred rates are 0.74--1.51 (Figure~\\ref{fig:density})"),
    ("A.4.6", "$\\lambda=1$ retains at least 96.5\\% of the best EW-F.", "$\\lambda=1$ retains at least 96.3\\% of the best EW-F."),
    ("A.4.6", "the best rate drops from 2.0 to 1.1 when groups per wheel decrease from 2.2 to 0.7.", "the best rate drops from 2.0 to 1.1 with Qwen2.5-Omni-7B, 2.0 to 0.8 with MiniCPM-o-2.6, and 3.0 to 1.4 with Gemma~4 E4B when groups per wheel decrease from 2.2 to 0.7."),
    ("A.4.6", "from 1.25 to 0.8 for Qwen2.5-Omni-7B and from 1.1 to 0.8 for MiniCPM-o-2.6. Requiring all three votes retains only 913 clips (best rates 0.8 and 0.7),", "from 1.25 to 0.8 for Qwen2.5-Omni-7B, from 1.1 to 0.8 for MiniCPM-o-2.6, and from 1.75 to 0.7 for Gemma~4 E4B. Requiring all three votes retains only 913 clips (best rates 0.8, 0.7, and 0.6),"),
]

if __name__ == "__main__":
    t = open(sys.argv[1]).read(); a, e = span(t, "tab:main", "table*"); m, words = main_table(t[a:e]); t = t[:a] + m + t[e:]
    for _, x, y in TEXT: t = sub(t, x, y)
    a, e = span(t, "tab:sd", "table"); t = t[:a] + sd_table(t[a:e], words) + t[e:]; a, e = span(t, "tab:ci", "table*"); t = t[:a] + ci_table(t[a:e]) + t[e:]
    for lab, env, fn in (("tab:profile", "table", profile_table), ("tab:cardinality", "table", size_table), ("tab:rates", "table", rates_table), ("tab:equalsize", "table*", equalsize_table), ("tab:emos", "table", emos_table), ("tab:unknown", "table", unknown_table),
                         ("tab:agreement", "table", lambda x: block(x, agreement_rows(), 4)), ("tab:pairs", "table", lambda x: block(x, pairs_rows(), 5)), ("tab:votes", "table", lambda x: block(x, votes_rows(), 4))):
        a, e = span(t, lab, env); t = t[:a] + fn(t[a:e]) + t[e:]
    a, e = span(t, "tab:source", "table"); t = t[:a] + source_table(t[a:e]) + t[e:]; a, e = span(t, "tab:grid", "table"); x = t[a:e]; k = x.rindex("\\bottomrule"); t = t[:a] + x[:k] + grid_rows() + x[k:] + t[e:]
    open(sys.argv[2], "w").write(t)
    b = open(sys.argv[3]).read()
    if "gemmateam2026gemma4" not in b: open(sys.argv[3], "w").write(b.rstrip() + "\n\n" + BIB)
