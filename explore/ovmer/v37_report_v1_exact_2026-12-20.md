# V1-exact and exhaustive search (v37_v1_exact.py; exploratory, 2026-12-20)

Exploratory CPU probe (no prereg, not a paper result). Omni-7B, notebook 40 runs 2-3; references only for scoring; paired bootstrap 95% CI (1,000, seed 7) vs CONSTRUCT.
- V1: mean over wheels with M_iw > 0 of (P_iw + R_iw)/M_iw (per-clip normalisation, as v36). V1-exact: sum over wheels of (P_iw + R_iw), the first-order term of corpus EW-F at P = R with equal wheel weights (ideas/F1_V1_theory_2026-12-20.md).
- local: add/remove one word from CONSTRUCT's set; exhaustive: every subset of at most 6 distinct five-wheel signatures of CONSTRUCT's pool (top-12 words).

| run / set | CONSTRUCT (words) | V1 local | V1-exact local | V1 exhaustive | V1-exact exhaustive |
|---|---|---|---|---|---|
| O7r2/MER2025-FG | 64.34 (2.39) | +2.55 [+1.89, +3.19] (2.95) | +2.49 [+1.82, +3.14] (2.94) | +2.85 [+2.14, +3.54] (2.85) | +2.83 [+2.12, +3.55] (2.85) |
| O7r2/OV-MERD+ | 69.44 (2.23) | +1.23 [+0.58, +1.95] (2.68) | +1.18 [+0.53, +1.90] (2.67) | +1.28 [+0.58, +2.01] (2.60) | +1.19 [+0.50, +1.94] (2.60) |
| O7r2/MER2026-FG | 72.81 (2.09) | +1.27 [+0.64, +1.87] (2.40) | +1.21 [+0.62, +1.81] (2.39) | +1.24 [+0.58, +1.92] (2.32) | +1.26 [+0.61, +1.94] (2.31) |
| O7r2/EmoS-MELD | 60.26 (2.54) | +0.25 [-0.22, +0.72] (3.06) | +0.34 [-0.12, +0.78] (3.04) | +0.36 [-0.15, +0.82] (2.94) | +0.46 [-0.04, +0.93] (2.94) |
| O7r3/MER2025-FG | 65.32 (2.36) | +2.35 [+1.66, +3.05] (2.94) | +2.21 [+1.55, +2.85] (2.93) | +2.54 [+1.78, +3.23] (2.88) | +2.52 [+1.77, +3.24] (2.88) |
| O7r3/OV-MERD+ | 68.87 (2.24) | +0.59 [+0.03, +1.23] (2.64) | +0.57 [+0.02, +1.19] (2.64) | +0.71 [+0.05, +1.46] (2.57) | +0.76 [+0.11, +1.48] (2.55) |
| O7r3/MER2026-FG | 72.64 (2.08) | +1.31 [+0.64, +2.01] (2.46) | +1.38 [+0.68, +2.08] (2.46) | +1.43 [+0.68, +2.14] (2.38) | +1.50 [+0.75, +2.21] (2.38) |
| O7r3/EmoS-MELD | 60.13 (2.53) | +0.26 [-0.17, +0.71] (3.06) | +0.35 [-0.08, +0.78] (3.05) | +0.30 [-0.17, +0.82] (2.97) | +0.40 [-0.06, +0.89] (2.96) |
