"""Write tab_cost.tex: latency per clip of CONSTRUCT (Qwen2.5-Omni-7B, N = 8 and 16) and AffectGPT-RL under the same prompt
(AffectGPT-RL's ovlabel question and answer form; prereg 5, ideas/F1_prereg5_2026-12-12.md). Aggregate timing only.
CONSTRUCT: notebook 35 (data/v19_cost.json; 48 OV-MERD+ clips, two T4, one clip per request, caches reset before each timed request).
AffectGPT-RL: notebook 31 (explore/ovmer/v13_report_2026-12-10.md; same clips, two T4): load 0.13, encoders 0.20 + prefill 0.15,
decode 1.19, extraction 0.63 s; total 2.29 s. Usage: python make_cost_table.py
"""
import json

g = json.load(open("data/v19_cost.json"))["O7a"]["parts"]; G, E = g["gen"], g["ext"]
rows = [("AffectGPT-RL", "1", 0.13, 0.20 + 0.15, 1.19, 0.63, 0.0, 2.29)]
for n in (8, 16):
    dec = G[str(n)] - G["prefill"]
    tot = G["media"] + G[str(n)] + E[f"ext_{n}"] + E["dec_CONSTRUCT"]
    rows.append(("\\textsc{Construct}", str(n), G["media"], G["prefill"], dec, E[f"ext_{n}"], E["dec_CONSTRUCT"], tot))
L = ["\\begin{table}[t]", "\\centering\\small", "\\setlength{\\tabcolsep}{3pt}", "\\begin{adjustbox}{max width=\\linewidth}",
     "\\begin{tabular}{l c ccccc}", "\\toprule",
     "System & $N$ & Media & Prefill & Decode & Extract & Total \\\\", "\\midrule"]
for i, (name, k, m, p, d, x, c, t) in enumerate(rows):
    L.append(f"{name} & {k} & {m:.2f} & {p:.2f} & {d:.2f} & {x:.2f} & {t:.2f} \\\\")
    if i == 0:
        L.append("\\midrule")
L += ["\\bottomrule", "\\end{tabular}", "\\end{adjustbox}",
      "\\caption{Latency in seconds per clip on OV-MERD+ (48 clips, two T4 GPUs, one clip per request), with the prompt of AffectGPT-RL for both "
      "systems so that answers have similar length (median 12 and 28 tokens). $N$: answers per clip. Prefill includes the modality encoders; the decision of "
      "\\textsc{Construct} adds 4\\,ms on a CPU. AffectGPT-RL reads pre-computed face crops, whose extraction is not timed.}",
      "\\label{tab:cost}", "\\end{table}"]
open("tab_cost.tex", "w").write("\n".join(L) + "\n"); print("\n".join(L))
