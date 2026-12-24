"""Edits from the final read-through (2026-12-24): (number, where, file, old, new, reason). Usage: python final_items_2026-12-24.py [--apply DIR]"""
import sys
ITEMS = [
 (1, "§4.1 Baselines", "sec_experiments.tex", "LLM-based decoders (USC, \\citealp{chen2023usc}, which selects the most consistent answer, and LLM fusion, which merges all answers)",
  "LLM-based decoders (universal self-consistency, \\citealp[USC;][]{chen2023usc}, which selects the most consistent answer, and LLM fusion, which merges all answers)", "USC is never spelled out"),
 (2, "§4.1 Baselines, last sentence", "sec_experiments.tex", "In this setting, \\balance{} uses a tuned $\\lambda$.", "In this setting, \\balance{} tunes $\\lambda$.", "avoids a last line with a single symbol"),
 (3, "§4.2, end of the first paragraph", "sec_experiments.tex", "\\balance{} also outperforms a label-free threshold from concurrent work \\citep{kotte2026frequencies} by 1.9--11.2 points (Appendix~\\ref{app:threshold}).",
  "\\balance{} also outperforms the concurrent label-free threshold of \\citet{kotte2026frequencies} by 1.9--11.2 points (Appendix~\\ref{app:threshold}).", "shorter; closes the gap on page 6"),
 (4, "§4.2 Label-informed setting", "sec_experiments.tex", "it is on par with the tuned voting schemes of prior OV-MER systems, averaging 70.43 compared with 70.21 for Agent-MER and 70.87 for MultiMER on Qwen2.5-Omni-7B, and 66.57 compared with 64.65 and 65.83 on MiniCPM-o-2.6.",
  "it is on par with the tuned voting schemes of prior systems, averaging 70.43 against 70.21 for Agent-MER and 70.87 for MultiMER on Qwen2.5-Omni-7B, and 66.57 against 64.65 and 65.83 on MiniCPM-o-2.6.", "shorter; closes the gap on page 6"),
 (5, "§4.2 Comparison with existing methods", "sec_experiments.tex", "It requires no training but samples 16 answers per clip, whereas most existing methods generate a single one (Appendix~\\ref{app:cost} discusses the cost).",
  "It requires no training but samples 16 answers per clip, whereas most methods generate a single one (see Appendix~\\ref{app:cost} for the cost).", "shorter; closes the gap on page 6"),
 (6, "Figure 2, caption", "sec_method.tex", "\\caption{\\balance{} on one OV-MERD+ clip, with answers of the smaller backbone.", "\\caption{\\balance{} on one OV-MERD+ clip, with answers of Qwen2.5-Omni-3B.", "the smaller backbone is introduced only in §4.1"),
 (7, "Appendix A.3 Example clip", "sec_appendix.tex", "Figure~\\ref{fig:method} uses the answers of the smaller backbone and shows the MBR answer and three others.", "Figure~\\ref{fig:method} uses the answers of Qwen2.5-Omni-3B and shows the MBR answer and three others.", "as in the caption"),
 (9, "Appendix D.2", "sec_appendix.tex", "The oracles of Figure~\\ref{fig:teaser}c compare candidates", "Figure~\\ref{fig:teaser}a varies the number of answers that must name a word for it to be predicted. The oracles of Figure~\\ref{fig:teaser}c compare candidates", "how the size varies in Figure 1a is not stated anywhere"),
 (10, "Appendix D.2, first sentence", "sec_appendix.tex", "Table~\\ref{tab:grid} gives the values of Figure~\\ref{fig:evidence}d.", "Table~\\ref{tab:grid} gives the values behind Figure~\\ref{fig:evidence}d for each benchmark.", "the figure now shows means and ranges"),
 (11, "Table 11, caption", "make_appendix_v8.py", "Consistency: entropy of the group votes.", "Consistency, and disagreement in Figure~\\\\ref{fig:number}a: entropy of the group votes.", "the measure of disagreement in Figure 4a is not stated"),
 (8, "Appendix A.2, Eq. 6", "app_v1_proof.tex", "\\begin{equation}\ng_\\lambda(\\kappa)=\\frac{\\kappa\\,(1+\\sqrt\\lambda)^2}{(1+\\kappa)(\\lambda+\\kappa)}\n\\label{eq:share}\n\\end{equation}",
  "\\[\ng_\\lambda(\\kappa)=\\frac{\\kappa\\,(1+\\sqrt\\lambda)^2}{(1+\\kappa)(\\lambda+\\kappa)}\n\\]", "the number is never cited"),
 (12, "References", "refs.bib", "Don't Rank, Combine! Combining", "Don't Rank, Combine! {C}ombining", "capital after the exclamation mark"),
] + [(13, "References", "refs.bib", f"  note      = {{arXiv:{i}}}", None, "arXiv number next to a published version") for i in ("2410.01495", "2404.17113", "2407.01082", "2203.11171", "1206.4625", "2401.06688")]


def apply(d):
    import re
    for n, w, f, a, b, _ in ITEMS:
        p = f"{d}/{f}"; s = open(p).read()
        if b is None:   # drop one bibliography field with its line
            k = [l for l in s.split("\n") if l.strip().rstrip(",") == a.strip()]; assert len(k) == 1, (n, a, k); L = s.split("\n"); i = L.index(k[0])
            if not L[i].rstrip().endswith(",") and L[i + 1].strip() == "}": L[i - 1] = L[i - 1].rstrip().rstrip(",")
            del L[i]; s = "\n".join(L)
        else: assert s.count(a) == 1, (n, s.count(a), a[:90]); s = s.replace(a, b)
        open(p, "w").write(s)


if __name__ == "__main__":
    if "--apply" in sys.argv: apply(sys.argv[-1]); print("applied", len(ITEMS))
    else: [print(f"{n:2d} {w}: {r}") for n, w, _, _, _, r in ITEMS]
