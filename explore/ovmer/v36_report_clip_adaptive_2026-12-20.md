# Clip-level CONSTRUCT without labels or tuned constants: V1, V2, V3 (v36_clip_adaptive.py; exploratory, 2026-12-20)

Exploratory CPU probe (no prereg, not a paper result). Omni-7B, notebook 40 runs 2 and 3; every clip decided on its own 16 answers; references used only for scoring. Paired bootstrap 95% CI (1,000, seed 7) vs CONSTRUCT.
- V1: maximise mean_w (E[P_w] + E[R_w]) / M_w per clip (corpus EW-F linearised at P = R), add/remove local search from CONSTRUCT's set, same pool (top-12 words, at most 6).
- V2: marginal expected F with Jeffreys-smoothed group probabilities (k + 1/2)/(n + 1), every group of the wheel included.
- V3: per-clip fixed point beta_i = E[P_i]/E[R_i] of the clip's own CONSTRUCT-beta solution.

| run / set | CONSTRUCT | V1 - C [CI] (words, changed) | V2 - C [CI] (words, changed) | V3 - C [CI] (words; beta_i q10/50/90) |
|---|---|---|---|---|
| O7r2/MER2025-FG | 64.34 (2.39) | +2.56 [+1.90, +3.21] (2.95, 41%) | +1.13 [+0.60, +1.65] (2.50, 30%) | -1.45 [-2.25, -0.74] (2.19; 0.71, 0.97, 1.18) |
| O7r2/OV-MERD+ | 69.44 (2.23) | +1.23 [+0.58, +1.94] (2.68, 32%) | +0.69 [+0.18, +1.23] (2.35, 23%) | -0.91 [-1.84, +0.01] (2.09; 0.72, 0.98, 1.18) |
| O7r2/MER2026-FG | 72.81 (2.09) | +1.28 [+0.65, +1.87] (2.40, 29%) | +0.52 [+0.12, +0.96] (2.10, 23%) | -2.00 [-2.80, -1.17] (1.98; 0.78, 1.01, 1.18) |
| O7r2/EmoS-MELD | 60.26 (2.54) | +0.24 [-0.23, +0.70] (3.06, 36%) | -0.33 [-0.66, +0.03] (2.68, 26%) | -1.21 [-1.79, -0.59] (2.31; 0.76, 0.97, 1.17) |
| O7r3/MER2025-FG | 65.32 (2.36) | +2.35 [+1.66, +3.05] (2.94, 40%) | +0.77 [+0.31, +1.23] (2.46, 28%) | -2.16 [-2.90, -1.48] (2.20; 0.72, 0.97, 1.19) |
| O7r3/OV-MERD+ | 68.87 (2.24) | +0.58 [+0.03, +1.22] (2.64, 32%) | +0.33 [-0.12, +0.80] (2.31, 21%) | -0.93 [-1.70, -0.19] (2.11; 0.76, 0.97, 1.15) |
| O7r3/MER2026-FG | 72.64 (2.08) | +1.31 [+0.64, +2.01] (2.46, 31%) | +0.95 [+0.47, +1.48] (2.15, 24%) | -1.30 [-2.01, -0.59] (1.97; 0.79, 1.01, 1.19) |
| O7r3/EmoS-MELD | 60.13 (2.53) | +0.26 [-0.17, +0.71] (3.06, 38%) | -0.29 [-0.59, +0.05] (2.67, 23%) | -0.53 [-1.06, +0.04] (2.33; 0.75, 0.97, 1.17) |

Same-size comparison (matched.py): EW-F of the variant minus CONSTRUCT-beta at the same mean set size (beta interpolated on the 0.25-4 grid).

| run / set | V1 vs CONSTRUCT-beta at same size | V2 vs CONSTRUCT-beta at same size |
|---|---|---|
| O7r2/MER2025-FG | -0.93 (beta 1.52) | +0.34 (beta 1.09) |
| O7r2/OV-MERD+ | -0.23 (1.44) | +0.07 (1.09) |
| O7r2/MER2026-FG | +0.09 (1.34) | +0.47 (1.01) |
| O7r2/EmoS-MELD | +1.34 (1.43) | -0.04 (1.11) |
| O7r3/MER2025-FG | -0.34 (1.54) | +0.07 (1.08) |
| O7r3/OV-MERD+ | -0.06 (1.42) | +0.26 (1.07) |
| O7r3/MER2026-FG | -0.31 (1.41) | +0.62 (1.07) |
| O7r3/EmoS-MELD | +1.12 (1.42) | -0.23 (1.11) |
