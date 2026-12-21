# BALANCE: numbers for every table of the F1 paper (v40_balance_paper.py, v41_balance_ncurve.py, v42_lobo_balance.py; 2026-12-21; aggregate only)

Exploratory scoring of the paper method BALANCE (= V1, lambda = 1; user decision 2026-12-21) on the seed-1 runs used in the tables. Exhaustive search over subsets of at most 6 distinct five-wheel signatures of CONSTRUCT's top-12 pool; near-ties to the smallest set (differs from v39 by at most 0.03 EW-F). Paired bootstrap 2,000 (seed 7). Clip-F = CONSTRUCT of the earlier draft.

| run | n | Greedy | MBR | Clip-F | BALANCE | B - MBR [CI] | B - Clip-F [CI] | words B / MBR / Clip-F | lambda* -> EW-F | k* | tau* | novel % | hybrid - MBR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7B/MER2025-FG/seed1 | 1000 | 54.62 | 63.03 | 64.67 | 66.91 | +3.88 [+3.03, +4.73] | +2.25 [+1.63, +2.87] | 2.85 / 2.69 / 2.36 | 2.0 -> 69.29 | 2 -> 67.94 | 0.1 -> 67.84 | 41.8 | +3.82 |
| 7B/OV-MERD+/seed1 | 532 | 61.89 | 68.21 | 68.52 | 69.97 | +1.75 [+0.68, +2.88] | +1.45 [+0.60, +2.35] | 2.56 / 2.54 / 2.25 | 1.5 -> 70.99 | 3 -> 68.20 | 0.35 -> 68.70 | 31.6 | +1.69 |
| 7B/EmoS-MELD/seed1 | 1931 | 54.38 | 59.07 | 59.99 | 60.08 | +1.01 [+0.38, +1.63] | +0.09 [-0.39, +0.60] | 2.95 / 2.73 / 2.54 | 0.8 -> 60.53 | 4 -> 57.40 | 0.45 -> 57.74 | 40.3 | +1.03 |
| 7B/MER2026-FG/seed1 | 997 | 62.46 | 70.98 | 72.13 | 73.50 | +2.52 [+1.72, +3.38] | +1.37 [+0.74, +2.09] | 2.37 / 2.55 / 2.08 | 1.5 -> 74.40 | 3 -> 73.42 | 0.25 -> 75.21 | 30.6 | +2.50 |
| MC/MER2026-FG/seed1 | 997 | 57.64 | 67.46 | 69.81 | 71.13 | +3.67 [+2.84, +4.50] | +1.32 [+0.69, +1.93] | 2.97 / 3.04 / 2.62 | 1.25 -> 71.41 | 2 -> 67.26 | 0.25 -> 70.80 | 42.9 | +3.73 |
| MC/MER2025-FG/seed1 | 1000 | 50.72 | 60.75 | 62.68 | 65.52 | +4.77 [+3.91, +5.61] | +2.84 [+2.09, +3.57] | 3.31 / 3.15 / 2.79 | 2.0 -> 67.17 | 2 -> 64.60 | 0.1 -> 64.89 | 56.1 | +4.82 |
| MC/OV-MERD+/seed1 | 532 | 53.61 | 60.35 | 62.13 | 63.07 | +2.72 [+1.77, +3.76] | +0.94 [+0.15, +1.76] | 3.05 / 3.05 / 2.64 | 1.5 -> 64.35 | 2 -> 62.08 | 0.15 -> 61.80 | 48.3 | +2.88 |
| MC/EmoS-MELD/seed1 | 1932 | 40.80 | 47.63 | 48.54 | 48.85 | +1.22 [+0.50, +1.88] | +0.31 [-0.21, +0.85] | 3.75 / 3.35 / 3.09 | 0.8 -> 49.27 | 3 -> 45.45 | 0.3 -> 45.58 | 68.2 | +1.07 |
| 3B/MER2025-FG/seed1 | 1000 | 52.00 | 63.36 | 65.25 | 68.37 | +5.00 [+4.16, +5.91] | +3.11 [+2.41, +3.84] | 3.17 / 2.71 / 2.49 | 2.0 -> 69.28 | 2 -> 68.02 | 0.15 -> 68.56 | 52.0 | +4.89 |
| 3B/OV-MERD+/seed1 | 532 | 62.16 | 66.57 | 67.65 | 69.09 | +2.51 [+1.37, +3.64] | +1.43 [+0.58, +2.32] | 2.71 / 2.63 / 2.30 | 1.5 -> 69.47 | 2 -> 66.43 | 0.35 -> 67.39 | 37.4 | +2.42 |
| 3B/EmoS-MELD/seed1 | 1931 | 54.34 | 58.52 | 59.50 | 59.49 | +0.98 [+0.33, +1.63] | -0.00 [-0.49, +0.46] | 3.13 / 2.79 / 2.60 | 0.7 -> 60.26 | 3 -> 56.77 | 0.35 -> 57.53 | 45.0 | +0.91 |
| 3B/MER2026-FG/seed1 | 997 | 60.93 | 70.54 | 72.37 | 73.48 | +2.93 [+2.00, +3.85] | +1.11 [+0.48, +1.76] | 2.58 / 2.58 / 2.26 | 1.5 -> 74.02 | 3 -> 73.01 | 0.3 -> 74.80 | 37.5 | +2.90 |
| 7Bat/OV-MERD+/seed1 | 532 | 54.72 | 61.51 | 62.59 | 64.64 | +3.13 [+2.09, +4.22] | +2.04 [+1.25, +2.92] | 2.62 / 2.60 / 2.26 | 1.75 -> 65.75 | 2 -> 62.74 | 0.2 -> 64.43 | 35.7 | +2.67 |
| 7Bvt/OV-MERD+/seed1 | 532 | 61.21 | 67.15 | 67.86 | 68.77 | +1.62 [+0.59, +2.76] | +0.91 [+0.03, +1.87] | 2.59 / 2.60 / 2.27 | 2.0 -> 69.59 | 2 -> 67.16 | 0.25 -> 67.79 | 34.0 | +1.73 |
| MCat/OV-MERD+/seed1 | 532 | 49.43 | 60.42 | 61.30 | 63.45 | +3.03 [+1.91, +4.19] | +2.15 [+1.22, +3.13] | 2.87 / 3.02 / 2.51 | 1.0 -> 63.45 | 2 -> 60.73 | 0.15 -> 61.02 | 41.0 | +2.90 |
| MCvt/OV-MERD+/seed1 | 532 | 51.47 | 57.95 | 59.75 | 61.61 | +3.66 [+2.60, +4.78] | +1.86 [+1.13, +2.75] | 3.03 / 3.12 / 2.70 | 1.5 -> 62.80 | 2 -> 59.18 | 0.2 -> 59.54 | 45.1 | +3.50 |

## BALANCE by crowd size N (same subsets as v12_budget.py; mean over 20 subsets for N < 16)

- 7B MER2025-FG: N=1: 53.29 (SD 0.58), N=2: 60.31 (SD 0.43), N=4: 64.39 (SD 0.32), N=8: 66.33 (SD 0.27), N=16: 66.91 (SD 0.00)
- 7B OV-MERD+: N=1: 59.75 (SD 0.80), N=2: 64.90 (SD 0.65), N=4: 67.94 (SD 0.54), N=8: 69.48 (SD 0.32), N=16: 69.97 (SD 0.00)
- 7B EmoS-MELD: N=1: 51.65 (SD 0.40), N=2: 55.72 (SD 0.56), N=4: 58.01 (SD 0.31), N=8: 59.50 (SD 0.23), N=16: 60.08 (SD 0.00)
- 7B MER2026-FG: N=1: 60.61 (SD 0.63), N=2: 66.75 (SD 0.43), N=4: 71.31 (SD 0.37), N=8: 72.57 (SD 0.27), N=16: 73.50 (SD 0.00)
- 3B MER2025-FG: N=1: 51.82 (SD 0.65), N=2: 60.00 (SD 0.58), N=4: 64.89 (SD 0.34), N=8: 67.16 (SD 0.27), N=16: 68.37 (SD 0.00)
- 3B OV-MERD+: N=1: 57.83 (SD 0.75), N=2: 63.59 (SD 0.41), N=4: 67.07 (SD 0.69), N=8: 68.34 (SD 0.43), N=16: 69.09 (SD 0.00)
- 3B EmoS-MELD: N=1: 51.10 (SD 0.59), N=2: 54.86 (SD 0.44), N=4: 57.33 (SD 0.32), N=8: 58.97 (SD 0.24), N=16: 59.49 (SD 0.00)
- 3B MER2026-FG: N=1: 59.20 (SD 0.65), N=2: 66.42 (SD 0.60), N=4: 70.67 (SD 0.35), N=8: 72.49 (SD 0.28), N=16: 73.48 (SD 0.00)

## Thinning of MER2025-FG references (20 seeds): selected lambda and gain of best lambda over lambda = 1

- 7B/MER2025-FG/seed1/group_1: 2.67 words, lambda* 1.12, gain +0.32
- 7B/MER2025-FG/seed1/group_2: 3.80 words, lambda* 1.48, gain +0.51
- 7B/MER2025-FG/seed1/group_3: 4.80 words, lambda* 1.81, gain +1.13
- 7B/MER2025-FG/seed1/group_4: 5.54 words, lambda* 2.02, gain +1.82
- 7B/MER2025-FG/seed1/group_5: 5.95 words, lambda* 2.00, gain +2.17
- 7B/MER2025-FG/seed1/group_6: 6.14 words, lambda* 2.00, gain +2.32
- 7B/MER2025-FG/seed1/word_1: 1.00 words, lambda* 0.93, gain +0.29
- 7B/MER2025-FG/seed1/word_2: 2.00 words, lambda* 1.16, gain +0.21
- 7B/MER2025-FG/seed1/word_3: 2.99 words, lambda* 1.66, gain +0.59
- 7B/MER2025-FG/seed1/word_4: 3.94 words, lambda* 1.76, gain +1.04
- 7B/MER2025-FG/seed1/word_5: 4.78 words, lambda* 1.96, gain +1.60
- 7B/MER2025-FG/seed1/word_6: 5.41 words, lambda* 2.00, gain +1.94
- 3B/MER2025-FG/seed1/group_1: 2.67 words, lambda* 0.82, gain +0.24
- 3B/MER2025-FG/seed1/group_2: 3.80 words, lambda* 1.00, gain +0.07
- 3B/MER2025-FG/seed1/group_3: 4.80 words, lambda* 1.21, gain +0.16
- 3B/MER2025-FG/seed1/group_4: 5.54 words, lambda* 1.70, gain +0.44
- 3B/MER2025-FG/seed1/group_5: 5.95 words, lambda* 2.00, gain +0.70
- 3B/MER2025-FG/seed1/group_6: 6.14 words, lambda* 2.00, gain +0.88
- 3B/MER2025-FG/seed1/word_1: 1.00 words, lambda* 0.81, gain +0.39
- 3B/MER2025-FG/seed1/word_2: 2.00 words, lambda* 0.90, gain +0.17
- 3B/MER2025-FG/seed1/word_3: 2.99 words, lambda* 1.00, gain +0.06
- 3B/MER2025-FG/seed1/word_4: 3.94 words, lambda* 1.22, gain +0.16
- 3B/MER2025-FG/seed1/word_5: 4.78 words, lambda* 1.34, gain +0.31
- 3B/MER2025-FG/seed1/word_6: 5.41 words, lambda* 1.68, gain +0.47
