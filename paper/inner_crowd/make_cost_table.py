"""Three-block cost table (tab_cost.tex) and the EW-F-versus-latency data, from aggregate JSON only:
data/v18_cost.json (notebook 34 latencies, explore/ovmer/v18_cost_summary.py), data/v16_7B.json (EW-F on OV-MERD+, Tables A/B),
optional data/v16_MC.json (MiniCPM-o-2.6 EW-F; cells stay '--' until it exists). AffectGPT-RL: notebook 31 (v13_report_2026-12-10.md).
Blocks: label-free decoders | one hyperparameter selected on the evaluated set | published system.
Usage: python make_cost_table.py
"""
import json, os

COST = json.load(open("data/v18_cost.json"))
EWF = {"O7": json.load(open("data/v16_7B.json"))["OV-MERD+"]["ew"]}
if os.path.exists("data/v16_MC.json"):
    EWF["MC"] = json.load(open("data/v16_MC.json"))["OV-MERD+"]["ew"]
AGRL_LAT, AGRL_EWF = 2.29, 68.05
SEL_CPU = {"KOFN": 0.3, "THR": 0.4, "CONSTRUCT-beta": 14.3}  # one-off grid search on the 532 OV-MERD+ clips, CPU seconds (this paper's container)

ROWS_A = [("Greedy", "Greedy", "GREEDY"), ("MBR", "MBR", "MBR"), ("USC-text", "USC-text", "USC-text"), ("USC-self", "USC-self", "USC-self"),
          ("Top-$k$ / Majority", "Top-k / Majority", None), ("\\textsc{Construct}, $N{=}8$", "CONSTRUCT N=8", None),
          ("\\textsc{Construct}, $N{=}16$", "CONSTRUCT N=16", "CONSTRUCT")]
ROWS_B = [("$k$-of-$N$", "k-of-N", "KOFN*"), ("Threshold", "Threshold", "THR*"), ("\\textsc{Construct}-$\\beta$", "CONSTRUCT", "CONSTRUCT-beta*")]


def cell_lat(b, key):
    v = COST.get(b, {}).get("latency", {}).get(key)
    return f"{v:.1f}" if v is not None else "--"


def cell_ewf(b, key, row=None):
    if key is None or b not in EWF:
        return "--"
    if row == "Top-k / Majority":
        return f"{EWF[b]['TOPK']:.2f} / {EWF[b]['VOTE']:.2f}"
    v = EWF[b].get(key)
    return f"{v:.2f}" if v is not None else "--"


def main():
    L = ["\\begin{table}[t]", "\\centering\\small", "\\setlength{\\tabcolsep}{3pt}", "\\begin{adjustbox}{max width=\\linewidth}",
         "\\begin{tabular}{l rr rr}", "\\toprule",
         "& \\multicolumn{2}{c}{Qwen2.5-Omni-7B} & \\multicolumn{2}{c}{MiniCPM-o-2.6} \\\\", "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
         "Decoder & Latency & EW-F & Latency & EW-F \\\\", "\\midrule",
         "\\multicolumn{5}{l}{\\emph{Label-free (Table~\\ref{tab:main})}} \\\\"]
    for tex, key, ek in ROWS_A:
        ek2 = "TOPK" if key == "Top-k / Majority" else (None if key == "CONSTRUCT N=8" else ek)
        L.append(f"{tex} & {cell_lat('O7', key)} & {cell_ewf('O7', ek2, key) if ek2 else ('68.19' if key == 'CONSTRUCT N=8' else '--')} & "
                 f"{cell_lat('MC', key)} & {cell_ewf('MC', ek2, key) if ek2 else '--'} \\\\")
    L += ["\\midrule", "\\multicolumn{5}{l}{\\emph{One hyperparameter selected with labels (Table~\\ref{tab:tuned})}} \\\\"]
    for tex, key, ek in ROWS_B:
        L.append(f"{tex}$^\\S$ & {cell_lat('O7', key)} & {cell_ewf('O7', ek)} & {cell_lat('MC', key)} & {cell_ewf('MC', ek)} \\\\")
    L += ["\\midrule", "\\multicolumn{5}{l}{\\emph{Trained system (Table~\\ref{tab:published})}} \\\\",
          f"AffectGPT-RL$^\\dagger$ & \\multicolumn{{4}}{{c}}{{{AGRL_LAT:.1f} s,\\ {AGRL_EWF:.2f} EW-F (SFT + GRPO)}} \\\\",
          "\\bottomrule", "\\end{tabular}", "\\end{adjustbox}",
          "\\caption{Inference cost on OV-MERD+: latency per clip in seconds on two T4 GPUs (48 clips, one clip per request, caches reset "
          "before each call; Appendix~\\ref{app:cost}) and EW-F. Latency adds media reading, generation, label extraction, and the decision "
          "rule; all engines use both GPUs, so GPU-seconds are about twice the latency. MBR adds the greedy answer to the same call; USC adds "
          "one selection call and extracts only the chosen description. EW-F of \\textsc{Construct} at $N=8$: mean over 20 subsets of the 16 answers. $^\\S$Inference as \\textsc{Construct}, plus the labels of the whole evaluated set and a one-off grid search "
          f"({SEL_CPU['KOFN']}, {SEL_CPU['THR']}, and {SEL_CPU['CONSTRUCT-beta']}\\,s on a CPU). $^\\dagger$Released checkpoint and code on the "
          "same GPUs; excludes the OpenFace face extraction that its release pre-computes; trained with SFT on 31k clips and GRPO.}",
          "\\label{tab:cost}", "\\end{table}"]
    open("tab_cost.tex", "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
