<!-- five-wheel statistics (2026-12-17): every count of groups, unit of discrimination/calibration, coverage, crowd entropy, density and thinning uses the five wheels (mean over wheels or pooled clip x wheel); aggregate only -->
# Addendum 7, items 01/02/04/05 (7B; v23_baselines.py; aggregate only)

Agent-MER published k = 4 of N = 10 -> k = 7 of 16; MultiMER published tau = 0.29; selected on MER2025-FG: k = 2, tau = 0.1.

## MER2025-FG (1000 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 64.67 | 2.36 |  |
| MBR | 63.03 | 2.69 | +1.64 [+0.98, +2.27] |
| GROUP-TOPK | 51.67 | 1.91 | +13.00 [+11.80, +14.29] |
| GROUP-MAJ | 60.48 | 3.98 | +4.19 [+3.14, +5.31] |
| MARGINAL-EF | 64.70 | 2.36 | -0.03 [-0.42, +0.39] |
| WORD-CONSTRUCT | 62.67 | 3.32 | +2.00 [+1.28, +2.73] |
| AGENT-MER-PUB | 48.89 | 1.40 | +15.78 [+14.42, +17.15] |
| MULTIMER-PUB | 66.73 | 3.84 | -2.06 [-2.88, -1.17] |
| AGENT-MER-DEV | 67.94 | 7.33 | -3.27 [-4.28, -2.19] |
| MULTIMER-DEV | 67.84 | 5.34 | -3.17 [-4.22, -2.03] |
| single answer (mean of 16 positions) | 53.33 (SD 0.92) | | |

## MER2026-FG (997 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 72.13 | 2.08 |  |
| MBR | 70.98 | 2.55 | +1.15 [+0.59, +1.71] |
| GROUP-TOPK | 62.48 | 1.75 | +9.65 [+8.35, +10.99] |
| GROUP-MAJ | 66.34 | 3.41 | +5.79 [+4.54, +6.99] |
| MARGINAL-EF | 72.35 | 2.03 | -0.22 [-0.68, +0.25] |
| WORD-CONSTRUCT | 72.06 | 3.02 | +0.08 [-0.84, +0.98] |
| AGENT-MER-PUB | 60.33 | 1.56 | +11.80 [+10.22, +13.40] |
| MULTIMER-PUB | 75.12 | 3.66 | -2.99 [-4.20, -1.79] |
| AGENT-MER-DEV | 73.22 | 6.79 | -1.09 [-2.38, +0.13] |
| MULTIMER-DEV | 73.42 | 5.06 | -1.29 [-2.61, +0.07] |
| single answer (mean of 16 positions) | 60.58 (SD 0.87) | | |

## OV-MERD+ (532 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 68.52 | 2.25 |  |
| MBR | 68.21 | 2.54 | +0.30 [-0.36, +1.08] |
| GROUP-TOPK | 60.98 | 1.90 | +7.53 [+5.94, +9.14] |
| GROUP-MAJ | 64.98 | 4.25 | +3.53 [+2.24, +4.84] |
| MARGINAL-EF | 68.58 | 2.21 | -0.07 [-0.51, +0.39] |
| WORD-CONSTRUCT | 68.01 | 2.99 | +0.50 [-0.45, +1.52] |
| AGENT-MER-PUB | 59.01 | 1.51 | +9.50 [+7.56, +11.62] |
| MULTIMER-PUB | 68.49 | 3.72 | +0.03 [-1.21, +1.28] |
| AGENT-MER-DEV | 68.01 | 6.76 | +0.50 [-0.91, +1.98] |
| MULTIMER-DEV | 67.75 | 5.07 | +0.76 [-0.76, +2.33] |
| single answer (mean of 16 positions) | 59.60 (SD 1.18) | | |

## EmoS-MELD (1931 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 59.99 | 2.54 |  |
| MBR | 59.07 | 2.73 | +0.91 [+0.48, +1.36] |
| GROUP-TOPK | 54.92 | 2.09 | +5.06 [+4.09, +6.04] |
| GROUP-MAJ | 55.03 | 5.14 | +4.96 [+4.21, +5.76] |
| MARGINAL-EF | 59.87 | 2.54 | +0.12 [-0.14, +0.36] |
| WORD-CONSTRUCT | 58.96 | 3.29 | +1.02 [+0.47, +1.59] |
| AGENT-MER-PUB | 53.27 | 1.47 | +6.72 [+5.65, +7.81] |
| MULTIMER-PUB | 57.68 | 4.02 | +2.30 [+1.57, +3.02] |
| AGENT-MER-DEV | 55.18 | 7.40 | +4.80 [+3.99, +5.69] |
| MULTIMER-DEV | 55.05 | 5.43 | +4.94 [+4.04, +5.83] |
| single answer (mean of 16 positions) | 51.69 (SD 0.55) | | |

## Pooled over the four sets (unweighted mean of per-set differences; Q1 decision rows 01, 02, 04)

| row | CONSTRUCT minus row [95% CI] | Q1 (lower bound > 0) |
|---|---|---|
| MBR | +1.00 [+0.71, +1.31] | descriptive |
| GROUP-TOPK | +8.81 [+8.18, +9.50] | HOLDS |
| GROUP-MAJ | +4.62 [+4.06, +5.18] | HOLDS |
| MARGINAL-EF | -0.05 [-0.25, +0.16] | NOT MET |
| WORD-CONSTRUCT | +0.90 [+0.51, +1.32] | HOLDS |
| AGENT-MER-PUB | +10.95 [+10.19, +11.72] | descriptive |
| MULTIMER-PUB | -0.68 [-1.19, -0.15] | descriptive |
| AGENT-MER-DEV | +0.24 [-0.31, +0.81] | descriptive |
| MULTIMER-DEV | +0.31 [-0.29, +0.93] | descriptive |

# Addendum 7, items 01/02/04/05 (3B; v23_baselines.py; aggregate only)

Agent-MER published k = 4 of N = 10 -> k = 7 of 16; MultiMER published tau = 0.29; selected on MER2025-FG: k = 2, tau = 0.15.

## MER2025-FG (1000 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 65.25 | 2.49 |  |
| MBR | 63.36 | 2.71 | +1.89 [+1.25, +2.54] |
| GROUP-TOPK | 51.00 | 1.95 | +14.25 [+13.04, +15.47] |
| GROUP-MAJ | 58.70 | 4.17 | +6.55 [+5.35, +7.86] |
| MARGINAL-EF | 65.51 | 2.50 | -0.26 [-0.69, +0.17] |
| WORD-CONSTRUCT | 62.09 | 3.34 | +3.16 [+2.36, +4.08] |
| AGENT-MER-PUB | 48.32 | 1.35 | +16.93 [+15.49, +18.36] |
| MULTIMER-PUB | 67.12 | 4.13 | -1.86 [-2.79, -0.99] |
| AGENT-MER-DEV | 68.02 | 7.39 | -2.77 [-3.83, -1.79] |
| MULTIMER-DEV | 68.56 | 5.17 | -3.31 [-4.33, -2.32] |
| single answer (mean of 16 positions) | 52.11 (SD 0.87) | | |

## MER2026-FG (997 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 72.37 | 2.26 |  |
| MBR | 70.54 | 2.58 | +1.82 [+1.10, +2.55] |
| GROUP-TOPK | 61.54 | 1.81 | +10.83 [+9.50, +12.18] |
| GROUP-MAJ | 66.34 | 3.72 | +6.03 [+4.77, +7.30] |
| MARGINAL-EF | 72.42 | 2.17 | -0.05 [-0.40, +0.28] |
| WORD-CONSTRUCT | 71.49 | 3.12 | +0.88 [-0.08, +1.80] |
| AGENT-MER-PUB | 59.71 | 1.52 | +12.65 [+11.09, +14.19] |
| MULTIMER-PUB | 74.81 | 3.89 | -2.44 [-3.53, -1.39] |
| AGENT-MER-DEV | 72.00 | 6.85 | +0.37 [-0.84, +1.57] |
| MULTIMER-DEV | 73.22 | 4.93 | -0.85 [-2.08, +0.41] |
| single answer (mean of 16 positions) | 59.16 (SD 0.68) | | |

## OV-MERD+ (532 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 67.65 | 2.30 |  |
| MBR | 66.57 | 2.63 | +1.08 [+0.31, +1.87] |
| GROUP-TOPK | 58.79 | 1.92 | +8.86 [+7.18, +10.62] |
| GROUP-MAJ | 62.62 | 4.42 | +5.03 [+3.68, +6.43] |
| MARGINAL-EF | 67.77 | 2.29 | -0.12 [-0.65, +0.32] |
| WORD-CONSTRUCT | 66.08 | 3.09 | +1.57 [+0.51, +2.58] |
| AGENT-MER-PUB | 58.69 | 1.48 | +8.96 [+7.11, +10.84] |
| MULTIMER-PUB | 67.20 | 3.87 | +0.46 [-0.75, +1.68] |
| AGENT-MER-DEV | 66.43 | 6.74 | +1.22 [-0.22, +2.65] |
| MULTIMER-DEV | 67.02 | 4.85 | +0.63 [-0.84, +2.12] |
| single answer (mean of 16 positions) | 57.91 (SD 1.11) | | |

## EmoS-MELD (1931 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 59.50 | 2.60 |  |
| MBR | 58.52 | 2.79 | +0.98 [+0.52, +1.45] |
| GROUP-TOPK | 54.87 | 2.09 | +4.63 [+3.67, +5.60] |
| GROUP-MAJ | 53.92 | 5.12 | +5.58 [+4.76, +6.43] |
| MARGINAL-EF | 59.62 | 2.61 | -0.12 [-0.40, +0.16] |
| WORD-CONSTRUCT | 58.35 | 3.24 | +1.14 [+0.61, +1.69] |
| AGENT-MER-PUB | 53.41 | 1.54 | +6.08 [+5.07, +7.12] |
| MULTIMER-PUB | 57.34 | 4.06 | +2.15 [+1.46, +2.84] |
| AGENT-MER-DEV | 54.30 | 7.23 | +5.20 [+4.27, +6.09] |
| MULTIMER-DEV | 55.60 | 5.05 | +3.90 [+3.07, +4.69] |
| single answer (mean of 16 positions) | 51.17 (SD 0.64) | | |

## Pooled over the four sets (unweighted mean of per-set differences; Q1 decision rows 01, 02, 04)

| row | CONSTRUCT minus row [95% CI] | Q1 (lower bound > 0) |
|---|---|---|
| MBR | +1.44 [+1.10, +1.77] | descriptive |
| GROUP-TOPK | +9.64 [+8.98, +10.33] | HOLDS |
| GROUP-MAJ | +5.80 [+5.20, +6.41] | HOLDS |
| MARGINAL-EF | -0.14 [-0.33, +0.05] | NOT MET |
| WORD-CONSTRUCT | +1.69 [+1.27, +2.10] | HOLDS |
| AGENT-MER-PUB | +11.16 [+10.42, +11.89] | descriptive |
| MULTIMER-PUB | -0.42 [-0.91, +0.07] | descriptive |
| AGENT-MER-DEV | +1.01 [+0.44, +1.58] | descriptive |
| MULTIMER-DEV | +0.09 [-0.46, +0.70] | descriptive |

# Addendum 7, items 01/02/04/05 (MC; v23_baselines.py; aggregate only)

Agent-MER published k = 4 of N = 10 -> k = 7 of 16; MultiMER published tau = 0.29; selected on MER2025-FG: k = 2, tau = 0.1.

## MER2025-FG (1000 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 62.68 | 2.79 |  |
| MBR | 60.75 | 3.15 | +1.93 [+1.31, +2.57] |
| GROUP-TOPK | 46.57 | 2.14 | +16.11 [+14.68, +17.48] |
| GROUP-MAJ | 56.01 | 4.41 | +6.67 [+5.46, +7.90] |
| MARGINAL-EF | 63.21 | 2.77 | -0.53 [-1.03, -0.05] |
| WORD-CONSTRUCT | 58.43 | 3.92 | +4.25 [+3.26, +5.26] |
| AGENT-MER-PUB | 39.11 | 1.28 | +23.57 [+21.84, +25.23] |
| MULTIMER-PUB | 63.46 | 4.02 | -0.78 [-1.69, +0.14] |
| AGENT-MER-DEV | 64.60 | 9.29 | -1.92 [-2.86, -1.00] |
| MULTIMER-DEV | 64.89 | 5.68 | -2.21 [-3.22, -1.21] |
| single answer (mean of 16 positions) | 49.04 (SD 0.96) | | |

## MER2026-FG (997 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 69.81 | 2.62 |  |
| MBR | 67.46 | 3.04 | +2.35 [+1.65, +3.08] |
| GROUP-TOPK | 55.13 | 2.09 | +14.68 [+13.16, +16.26] |
| GROUP-MAJ | 61.96 | 3.99 | +7.85 [+6.58, +9.16] |
| MARGINAL-EF | 70.17 | 2.56 | -0.36 [-0.81, +0.08] |
| WORD-CONSTRUCT | 64.41 | 3.77 | +5.40 [+4.34, +6.49] |
| AGENT-MER-PUB | 48.86 | 1.43 | +20.95 [+19.11, +22.88] |
| MULTIMER-PUB | 70.83 | 3.96 | -1.02 [-2.14, +0.08] |
| AGENT-MER-DEV | 67.26 | 8.91 | +2.55 [+1.49, +3.59] |
| MULTIMER-DEV | 68.87 | 5.63 | +0.94 [-0.27, +2.23] |
| single answer (mean of 16 positions) | 54.73 (SD 0.74) | | |

## OV-MERD+ (532 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 62.13 | 2.64 |  |
| MBR | 60.35 | 3.05 | +1.78 [+1.13, +2.45] |
| GROUP-TOPK | 48.63 | 2.14 | +13.51 [+11.75, +15.31] |
| GROUP-MAJ | 56.70 | 4.86 | +5.43 [+3.97, +6.89] |
| MARGINAL-EF | 62.21 | 2.59 | -0.07 [-0.57, +0.36] |
| WORD-CONSTRUCT | 58.72 | 3.88 | +3.41 [+2.15, +4.66] |
| AGENT-MER-PUB | 43.36 | 1.34 | +18.77 [+16.49, +21.03] |
| MULTIMER-PUB | 61.32 | 3.92 | +0.82 [-0.58, +2.18] |
| AGENT-MER-DEV | 62.08 | 8.94 | +0.05 [-1.42, +1.32] |
| MULTIMER-DEV | 61.46 | 5.61 | +0.67 [-0.86, +2.09] |
| single answer (mean of 16 positions) | 50.37 (SD 1.12) | | |

## EmoS-MELD (1932 clips)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| CONSTRUCT | 48.54 | 3.09 |  |
| MBR | 47.63 | 3.35 | +0.91 [+0.37, +1.42] |
| GROUP-TOPK | 40.17 | 2.36 | +8.37 [+7.38, +9.32] |
| GROUP-MAJ | 45.82 | 6.41 | +2.72 [+1.88, +3.50] |
| MARGINAL-EF | 48.69 | 3.07 | -0.15 [-0.43, +0.11] |
| WORD-CONSTRUCT | 45.82 | 4.09 | +2.72 [+2.07, +3.39] |
| AGENT-MER-PUB | 32.11 | 1.23 | +16.43 [+15.23, +17.67] |
| MULTIMER-PUB | 45.59 | 4.52 | +2.95 [+2.29, +3.64] |
| AGENT-MER-DEV | 44.75 | 9.70 | +3.79 [+2.96, +4.60] |
| MULTIMER-DEV | 44.57 | 5.87 | +3.97 [+3.19, +4.78] |
| single answer (mean of 16 positions) | 39.15 (SD 0.52) | | |

## Pooled over the four sets (unweighted mean of per-set differences; Q1 decision rows 01, 02, 04)

| row | CONSTRUCT minus row [95% CI] | Q1 (lower bound > 0) |
|---|---|---|
| MBR | +1.74 [+1.41, +2.07] | descriptive |
| GROUP-TOPK | +13.16 [+12.40, +13.88] | HOLDS |
| GROUP-MAJ | +5.67 [+5.02, +6.28] | HOLDS |
| MARGINAL-EF | -0.28 [-0.50, -0.07] | NOT MET |
| WORD-CONSTRUCT | +3.95 [+3.42, +4.45] | HOLDS |
| AGENT-MER-PUB | +19.93 [+19.00, +20.84] | descriptive |
| MULTIMER-PUB | +0.49 [-0.05, +0.99] | descriptive |
| AGENT-MER-DEV | +1.12 [+0.53, +1.68] | descriptive |
| MULTIMER-DEV | +0.84 [+0.24, +1.42] | descriptive |
