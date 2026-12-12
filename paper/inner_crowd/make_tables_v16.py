"""Write the decoder tables of the restructured paper from the aggregate JSON of explore/ovmer/v16_tables.py.
tab_main.tex   Table A, label-free decoders: Qwen2.5-Omni-7B and MiniCPM-o-2.6 (columns left empty until its run is scored).
tab_tuned.tex  Table B, one hyperparameter selected on the evaluated set: k-of-N, Threshold, CONSTRUCT-beta (value in parentheses).
app_3b.tex     the same two tables for Qwen2.5-Omni-3B (appendix).
Bold = best, underline = second best within each column of a table. Aggregate numbers only.
Usage: python make_tables_v16.py --j7 v16_7B.json --j3 v16_3B.json [--jmc v16_MC.json]
"""
import argparse, json

SETS = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD")
HEAD = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD")
A_ROWS = [("Greedy decoding", "GREEDY"), None, ("MBR \\citep{freitag2022mbr}", "MBR"), ("USC \\citep{chen2023usc}", "USC-self"),
          ("USC$^\\dagger$ \\citep{chen2023usc}", "USC-text"), None, ("Top-$k$ voting", "TOPK"),
          ("Majority voting \\citep{wang2023selfconsistency}", "VOTE"), None, ("\\textsc{Construct} (ours)", "CONSTRUCT")]
B_ROWS = [("Agent-MER \\citep{lai2025agentmer}", "KOFN", "KOFN"), ("MultiMER \\citep{bao2026multimer}", "THR", "THR"),
          ("\\textsc{Construct}-$\\beta$ (ours)", "CONSTRUCT-beta", "CONSTRUCT-beta")]


def marks(vals):
    """bold best, underline second best (rounded to 2 decimals; ties share the mark)."""
    r = sorted({round(v, 2) for v in vals if v is not None}, reverse=True) or [None]
    out = []
    for v in vals:
        if v is None:
            out.append("--"); continue
        s = f"{v:.2f}"
        out.append(f"\\textbf{{{s}}}" if round(v, 2) == r[0] else (f"\\underline{{{s}}}" if len(r) > 1 and round(v, 2) == r[1] else s))
    return out


def col_vals(J, rows, key_fn):
    cols = {}
    for name, J_ in J:
        for ds in SETS:
            cols[(name, ds)] = [None if (r is None or J_ is None) else key_fn(J_[ds], r) for r in rows]
    return cols


def table_a(J, label, caption, star=True):
    cols = col_vals(J, A_ROWS, lambda d, r: d["ew"].get(r[1]))
    fmt = {c: marks(cols[c]) for c in cols}
    n = len(J)
    L = ["\\begin{table*}[t]" if star else "\\begin{table}[h]", "\\centering\\small", "\\setlength{\\tabcolsep}{4pt}",
         "\\begin{adjustbox}{max width=\\linewidth}", "\\begin{tabular}{l " + " ".join(["cccc"] * n) + "}", "\\toprule",
         *(["& " + " & ".join(f"\\multicolumn{{4}}{{c}}{{{name}}}" for name, _ in J) + " \\\\",
            "".join(f"\\cmidrule(lr){{{2 + 4 * i}-{5 + 4 * i}}}" for i in range(n))] if n > 1 else []),
         "Decoder & " + " & ".join(" & ".join(HEAD) for _ in J) + " \\\\", "\\midrule"]
    for i, r in enumerate(A_ROWS):
        if r is None:
            L.append("\\midrule"); continue
        cells = []
        for name, _ in J:
            for ds in SETS:
                v = cols[(name, ds)][i]
                cells.append(fmt[(name, ds)][i] if v is not None else "--")
        L.append(r[0] + " & " + " & ".join(cells) + " \\\\")
    L += ["\\bottomrule", "\\end{tabular}", "\\end{adjustbox}", f"\\caption{{{caption}}}", f"\\label{{{label}}}",
          "\\end{table*}" if star else "\\end{table}"]
    return "\n".join(L) + "\n"


def table_b(J, label, caption, star=True):
    cols = col_vals(J, B_ROWS, lambda d, r: d["ew"].get(r[1] + "*"))
    n = len(J)
    L = ["\\begin{table*}[t]" if star else "\\begin{table}[h]", "\\centering\\small", "\\setlength{\\tabcolsep}{3.5pt}",
         "\\begin{adjustbox}{max width=\\linewidth}", "\\begin{tabular}{l " + " ".join(["cccc"] * n) + "}", "\\toprule",
         *(["& " + " & ".join(f"\\multicolumn{{4}}{{c}}{{{name}}}" for name, _ in J) + " \\\\",
            "".join(f"\\cmidrule(lr){{{2 + 4 * i}-{5 + 4 * i}}}" for i in range(n))] if n > 1 else []),
         "Decoder (selected value) & " + " & ".join(" & ".join(HEAD) for _ in J) + " \\\\", "\\midrule"]
    fmt = {c: (marks(cols[c]) if all(v is not None for v in cols[c]) else ["--"] * len(cols[c])) for c in cols}
    for i, r in enumerate(B_ROWS):
        cells = []
        for name, J_ in J:
            for ds in SETS:
                if J_ is None:
                    cells.append("--"); continue
                p = J_[ds]["best"][r[2]]
                cells.append(f"{fmt[(name, ds)][i]} ({float(p):g})")
        L.append(r[0] + " & " + " & ".join(cells) + " \\\\")
    L += ["\\bottomrule", "\\end{tabular}", "\\end{adjustbox}", f"\\caption{{{caption}}}", f"\\label{{{label}}}",
          "\\end{table*}" if star else "\\end{table}"]
    return "\n".join(L) + "\n"


def table_b_single(J_, label, caption, place="t"):
    """One backbone: datasets as rows, methods as columns (fits one column); value selected in parentheses."""
    heads = ["\\begin{tabular}[c]{@{}c@{}}" + r[0].replace(" \\citep", "\\\\\\citep").replace(" (ours)", "\\\\(ours)") + "\\end{tabular}" for r in B_ROWS]
    L = [f"\\begin{{table}}[{place}]", "\\centering\\small", "\\setlength{\\tabcolsep}{4pt}", "\\begin{adjustbox}{max width=\\linewidth}",
         "\\begin{tabular}{l ccc}", "\\toprule", "Dataset & " + " & ".join(heads) + " \\\\", "\\midrule"]
    for ds in SETS:
        vals = [J_[ds]["ew"].get(r[1] + "*") for r in B_ROWS]; f = marks(vals)
        L.append(ds + " & " + " & ".join(f"{f[i]} ({float(J_[ds]['best'][r[2]]):g})" for i, r in enumerate(B_ROWS)) + " \\\\")
    L += ["\\bottomrule", "\\end{tabular}", "\\end{adjustbox}", f"\\caption{{{caption}}}", f"\\label{{{label}}}", "\\end{table}"]
    return "\n".join(L) + "\n"


def main(a):
    j7, j3 = json.load(open(a.j7)), json.load(open(a.j3))
    jmc = json.load(open(a.jmc)) if a.jmc else None
    capA = ("EW-F of label-free decoders on the same 16 sampled answers of a frozen backbone, grouped into single-answer decoding, "
            "selection, word voting, and \\textsc{Construct}. $^\\dagger$USC with a text-only LLM (the emotion extractor) as the selector "
            "instead of the backbone. Average reference length: 6.2 (MER2025-FG), 5.1 (MER2026-FG), 3.8 (OV-MERD+), and 1.3 (EmoS-MELD) "
            "words per clip. Best in \\textbf{bold}, second best \\underline{underlined}. A smaller backbone: Appendix~\\ref{app:3b}.")
    capB = ("EW-F of label-informed decoders. Each method has one hyperparameter, selected on the evaluated set itself by maximum EW-F "
            "in parentheses: the vote count $k$ of Agent-MER, the relative vote threshold $\\tau$ of MultiMER, and the $\\beta$ of the "
            "$F_\\beta$ utility of \\textsc{Construct}. This is an upper bound for every method. Best in \\textbf{bold}, second best "
            "\\underline{underlined}.")
    open("tab_main.tex", "w").write(table_a([("Qwen2.5-Omni-7B", j7), ("MiniCPM-o-2.6", jmc)], "tab:main", capA))
    open("tab_tuned.tex", "w").write(table_b_single(j7, "tab:tuned", capB))
    open("app_3b.tex", "w").write(table_a([("Qwen2.5-Omni-3B", j3)], "tab:main3b", "Table~\\ref{tab:main} for Qwen2.5-Omni-3B.", star=False)
                                  + "\n" + table_b_single(j3, "tab:tuned3b", "Table~\\ref{tab:tuned} for Qwen2.5-Omni-3B.", place="h"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--j7"); ap.add_argument("--j3"); ap.add_argument("--jmc", default="")
    main(ap.parse_args())
