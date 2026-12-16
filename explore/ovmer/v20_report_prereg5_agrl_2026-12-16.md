# Prereg 5: AffectGPT-RL short-answer prompt on OV-MERD+ (descriptive, scored once 2026-12-16)

Same prompt as AffectGPT-RL; 16 sampled answers + greedy per clip; official extractor; 532 clips. Scorer: `v20b_prereg5_fast.py`
(same metric, same draws as `v20_score.py --parts agrl`: N=4/8 = mean over 20 random subsets, rng seed 7; paired bootstrap 2,000, seed 7).
The first run of `v20_score.py --parts agrl` was stopped by the time limit before any output (no number was read).

| backbone | CONSTRUCT N=16 [95% CI] | N=8 | N=4 | Greedy | MBR | words/answer | words CONSTRUCT | vs official CONSTRUCT [paired 95% CI] |
|---|---|---|---|---|---|---|---|---|
| Omni-7B | 66.58 [64.00, 69.05] | 66.03 | 65.01 | 62.46 | 66.11 | 2.23 | 2.07 | -1.94 [-3.64, -0.20] (official 68.52; official Greedy 61.89, MBR 68.21) |
| MiniCPM-o | 65.44 [62.81, 67.71] | 64.59 | 62.98 | 57.37 | 64.21 | 2.19 | 2.32 | +3.31 [+1.34, +5.28] (official 62.13; official Greedy 53.61, MBR 60.35) |

Reference: AffectGPT-RL published 68.05; reproduced from the public checkpoint 67.96 (single answer), 67.86 (mean of 16 sampled single answers).
Latency, same prompt (notebook 35): Omni-7B CONSTRUCT N=8/16 7.45/8.44 s/clip; MiniCPM-o 3.03/3.45; AffectGPT-RL 2.29.
