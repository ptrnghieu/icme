"""Edits that add Gemma 4 E4B as a third model family. Not applied to the paper until approved.
Usage: python gemma_items_2027-01-02.py repo DIR      (DIR: a copy of this folder, or . to apply)
       python gemma_items_2027-01-02.py van FILE.tex REFS.bib   (a copy of the supervisor's version)"""
import json, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f"{H}/data/gemma_runs_v98.json")); S = ("MER2025-FG", "MER2026-FG", "OV-MERD+"); E = "EmoS-MELD"
FREE = [("Greedy decoding", "GREEDY"), None, ("Top-$k$ voting", "TOPK"), ("Majority voting", "VOTE"), ("Group Top-$k$", "GROUP-TOPK"), ("Group majority", "GROUP-MAJ"), None, ("USC", "USC"), ("USC$^\\dagger$", "USCT"), ("LLM fusion", "FUSE"), None,
        ("MBR", "MBR"), ("\\textsc{Clip-F}", "CLIP-F"), ("\\balance{} (ours)", "BALANCE")]
TUNED = [("Agent-MER ($k$)", "KOFN*"), ("MultiMER ($\\tau$)", "THR*"), ("\\textsc{Clip-F} ($\\beta$)", "CFB"), ("\\balance{} ($\\lambda$, ours)", "BALANCE-lambda*")]
neg = lambda x: ("$-$" if x < 0 else "") + f"{abs(x):.2f}"  # noqa: E731


def runs(m):
    """Runs in which a decoder was completed on all three benchmarks (USC with Gemma itself can have two)."""
    return [i for i in range(3) if all(m in D[s]["runs"][i]["ewf"] for s in S)]


def table(emos):
    """Same rows as Table 1; best and second-best mean of each block in bold and underlined."""
    def cells(m):
        R = runs(m); E_ = {s: [D[s]["runs"][i]["ewf"][m] for i in R] for s in S}; a = [np.mean([E_[s][j] for s in S]) for j in range(len(R))]
        v = [(np.mean(x), np.std(x, ddof=1)) for x in (*E_.values(), a)]
        return v + ([(D[E]["runs"][0]["ewf"][m], None)] if emos else []), np.mean([[D[s]["runs"][i]["words"][m] for i in R] for s in S])
    def block(rows):
        V = {m: cells(m) for r in rows if r for m in [r[1]]}; k = len(next(iter(V.values()))[0]); o = [sorted((round(v[0][c][0], 2) for v in V.values()), reverse=True) for c in range(k)]; L = []
        for r in rows:
            if r is None: L.append(f"\\cmidrule(l){{1-{k + 2}}}"); continue
            v, w = V[r[1]]; c = []
            for q, (x, sd) in enumerate(v):
                t = f"{x:.2f}"; t = f"\\textbf{{{t}}}" if round(x, 2) == o[q][0] else f"\\underline{{{t}}}" if round(x, 2) == o[q][1] else t; c.append(t + (f"\\sd{{{sd:.2f}}}" if sd is not None else ""))
            L.append(" & ".join([r[0]] + c + [f"{w:.1f}"]) + " \\\\")
        return L
    k = 6 if emos else 5; hd = " & ".join(["Decoder", "MER25", "MER26", "OV", "Avg."] + (["EmoS"] if emos else []) + ["Words"]) + " \\\\"
    x = [t for t, c in (("USC: two runs", len(runs("USC")) == 2), ("EmoS: one run", emos)) if c]
    cap = "EW-F of all decoders with Gemma~4 E4B (mean \\sd{SD} over three runs" + "".join("; " + t for t in x) + "), as in Table~\\ref{tab:main}."
    return "\n".join(["\\begin{table*}[!htb]", "\\centering\\small", "\\setlength{\\tabcolsep}{6pt}", "\\begin{tabular}{l " + "c" * k + "}", "\\toprule", hd, "\\midrule", f"\\multicolumn{{{k + 1}}}{{l}}{{\\emph{{Label-free}}}} \\\\",
                      *block(FREE), "\\midrule", f"\\multicolumn{{{k + 1}}}{{l}}{{\\emph{{Label-informed}}}} \\\\", *block(TUNED), "\\bottomrule", "\\end{tabular}", f"\\caption{{{cap}}}", "\\label{tab:gemma}", "\\end{table*}"]) + "\n"


def ci_table(t):
    """Three Gemma columns in the table of paired intervals."""
    st = lambda v: f"\\shortstack{{{'+' if v[0] >= 0 else '$-$'}{abs(v[0]):.2f}\\\\[-1pt]{{\\scriptsize[{neg(v[1])}, {neg(v[2])}]}}}}"  # noqa: E731
    for n, m in (("Greedy decoding", "GREEDY"), ("MBR", "MBR"), ("\\textsc{Clip-F}", "CLIP-F"), ("Agent-MER", "KOFN*"), ("MultiMER", "THR*")):
        i = t.index("\n" + n + " & "); j = t.index(" \\\\[4pt]", i); t = t[:j] + "".join(" & " + st(D[s]["ci"]["BALANCE-" + m]) for s in S) + t[j:]
    for a, b in (("{l ccc ccc}", "{l ccc ccc ccc}"), ("\\multicolumn{3}{c}{MiniCPM-o-2.6} \\\\", "\\multicolumn{3}{c}{MiniCPM-o-2.6} & \\multicolumn{3}{c}{Gemma~4 E4B} \\\\"),
                 ("\\cmidrule(lr){5-7}", "\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}"), ("& MER25 & MER26 & OV & MER25 & MER26 & OV \\\\", "& MER25 & MER26 & OV & MER25 & MER26 & OV & MER25 & MER26 & OV \\\\")): t = sub(t, a, b, "ci")
    return t.replace("\\multicolumn{7}{l}", "\\multicolumn{10}{l}").replace("\\setlength{\\tabcolsep}{4pt}", "\\setlength{\\tabcolsep}{3pt}", 1)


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
MODEL = r"Gemma~4 E4B (\texttt{4ecc2ba}) also receives this input and prompt in its own chat template, with at most 32 frames and 30 seconds of audio, and generates at most 768 tokens per description. "
APP = r"With Gemma~4 E4B (Table~\ref{tab:gemma}), \balance{} again ranks first on all three benchmarks%s, 1.6--3.6 points above MBR and 1.0--2.4 points above \textsc{Clip-F} (Table~\ref{tab:ci}), and the LLM-based decoders again remain below MBR. "
REPO = [("main_v2.tex", "Across three benchmarks and two model families,", "Across three benchmarks and three model families,"),
        ("sec_experiments.tex", r"MiniCPM-o-2.6 \citep{yao2024minicpmv} serves as a second model family. Both take video, audio, and subtitles as input.",
         r"MiniCPM-o-2.6 \citep{yao2024minicpmv} and Gemma~4 E4B \citep{gemmateam2026gemma4} serve as further model families. All take video, audio, and subtitles as input."),
        ("sec_experiments.tex", r"on all three benchmarks with both model families (Table~\ref{tab:main}). Averaged over the benchmarks, it improves on greedy decoding by 10.8 and 13.1 points and on MBR by 3.2 and 4.0 points with Qwen2.5-Omni-7B and MiniCPM-o-2.6, respectively.",
         r"on all three benchmarks with all three model families (Table~\ref{tab:main}; Gemma~4: Table~\ref{tab:gemma}). Averaged over the benchmarks, it improves on greedy decoding by 10.1--13.1 points and on MBR by 2.6--4.0 points, depending on the model."),
        ("sec_experiments.tex", r"is 1.7 points with both models and stems from", r"is 1.5--1.7 points and stems mainly from"),
        ("sec_experiments.tex", r"\balance{} achieves the best result in five of six cases.", r"\balance{} achieves the best result in eight of nine cases."),
        ("sec_conclusion.tex", "on three benchmarks with two model families", "on three benchmarks with three model families"),
        ("sec_appendix.tex", r"and the same prompt in its own chat template. For the A+T", r"and the same prompt in its own chat template. " + MODEL + "For the A+T"),
        ("sec_appendix.tex", r"Qwen2.5-Omni-7B, MiniCPM-o-2.6, and Qwen2.5-7B-Instruct are released under Apache~2.0", r"Qwen2.5-Omni-7B, MiniCPM-o-2.6, Gemma~4 E4B, and Qwen2.5-7B-Instruct are released under Apache~2.0"),
        ("sec_appendix.tex", r"\subsection{Smaller Backbone and Other Measures}", r"\subsection{Other Backbones and Measures}"),
        ("sec_appendix.tex", "\\label{app:3b}\\label{app:measures}\n", "\\label{app:3b}\\label{app:measures}\n" + APP % ""),
        ("sec_appendix.tex", r"The six differences between \balance{} and \textsc{Clip-F} remain", r"All nine differences between \balance{} and \textsc{Clip-F} remain"),
        ("sec_appendix.tex", r"[1.02, 1.54] points with the two model families.", r"[1.02, 1.54] points with Qwen2.5-Omni-7B and MiniCPM-o-2.6."),
        ("sec_appendix.tex", "\\input{apx_3b}\n", "\\input{apx_gemma}\n\n\\input{apx_3b}\n")]
VAN = [("Across two model families, \\balance{} outperforms", "Across three model families, \\balance{} outperforms"),
       (r"We use frozen Qwen2.5-Omni-7B \citep{xu2025qwenomni} and MiniCPM-o-2.6 \citep{yao2024minicpmv}.", r"We use frozen Qwen2.5-Omni-7B \citep{xu2025qwenomni}, MiniCPM-o-2.6 \citep{yao2024minicpmv}, and Gemma~4 E4B \citep{gemmateam2026gemma4}."),
       (r"with both model families (Table~\ref{tab:main}). Relative to greedy decoding, the average gains are 10.8 and 13.1 EW-F points. With the same 16 answers, it improves on MBR by 3.2--4.0 and on \textsc{Clip-F} by 1.7 on average with either model, with significant gains in all six OV-MER cases (Figure~\ref{fig:gains}a,b).",
        r"with all three model families (Table~\ref{tab:main}; Gemma~4: Table~\ref{tab:gemma}). Relative to greedy decoding, the average gains are 10.1--13.1 EW-F points. With the same 16 answers, it improves on MBR by 2.6--4.0 and on \textsc{Clip-F} by 1.5--1.7 on average, with significant gains in all nine OV-MER cases (Figure~\ref{fig:gains}a,b; Table~\ref{tab:ci})."),
       (r"\balance{} ranks first in seven of eight cases (Table~\ref{tab:main}).", r"\balance{} ranks first in 11 of 12 cases (Tables~\ref{tab:main} and~\ref{tab:gemma})."),
       ("Across two model families, it improves over per-clip optimization", "Across three model families, it improves over per-clip optimization"),
       (r"in its own chat template, with at most 16 frames. For A+T", r"in its own chat template, with at most 16 frames. " + MODEL + "For A+T"),
       (r"Qwen2.5-Omni-7B, MiniCPM-o-2.6, and Qwen2.5-7B-Instruct use Apache~2.0", r"Qwen2.5-Omni-7B, MiniCPM-o-2.6, Gemma~4 E4B, and Qwen2.5-7B-Instruct use Apache~2.0"),
       (r"The six OV-MER gains over \textsc{Clip-F} remain", r"All nine OV-MER gains over \textsc{Clip-F} remain"),
       (r"[1.02, 1.54] points.", r"[1.02, 1.54] points with Qwen2.5-Omni-7B and MiniCPM-o-2.6."),
       (r"On Qwen2.5-Omni-3B, \balance{} improves over MBR", (APP % "") + r"On EmoS-MELD, it is 0.75 [0.24, 1.25] points above MBR and 0.32 [$-$0.09, 0.72] above \textsc{Clip-F}, as with the other two models. On Qwen2.5-Omni-3B, \balance{} improves over MBR")]


def sub(t, a, b, w, n=1): assert t.count(a) == n, (w, t.count(a), a[:70]); return t.replace(a, b)


if __name__ == "__main__":
    if sys.argv[1] == "repo":
        d = sys.argv[2]; open(f"{d}/apx_gemma.tex", "w").write("% generated by gemma_items_2027-01-02.py (aggregate only)\n" + table(False))
        p = f"{d}/apx_ci.tex"; t = ci_table(open(p).read()); open(p, "w").write(t)
        for f, a, b in REPO: p = f"{d}/{f}"; t = sub(open(p).read(), a, b, f); open(p, "w").write(t)
        r = f"{d}/refs.bib"
    else:
        t = open(sys.argv[2]).read(); r = sys.argv[3]
        for a, b in VAN: t = sub(t, a, b, "van", 2 if a.startswith("The six OV-MER") else 1)
        j = t.index("\\label{tab:ci}"); i = t.rindex("\\begin{table*}", 0, j); t = t[:i] + ci_table(t[i:j]) + t[j:]
        i = t.rindex("\\begin{table}", 0, t.index("\\label{tab:main3b}")); t = t[:i] + table(True) + "\n" + t[i:]; open(sys.argv[2], "w").write(t)
    b = open(r).read()
    if "gemmateam2026gemma4" not in b: open(r, "w").write(b.rstrip() + "\n\n" + BIB)
