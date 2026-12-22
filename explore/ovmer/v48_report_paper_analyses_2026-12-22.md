<!-- v48_paper_analyses.py; 2026-12-22; first sampling run; all five wheels; descriptive; aggregate only -->
# Analyses for the Analysis section of the F1 paper (five wheels)

Replaces the wheel-1 numbers used in earlier drafts (AUROC 0.835-0.912, ECE 0.055-0.094, 89% of wheel-1 groups on OV-MERD+). EW-F of BALANCE, Clip-F and MBR reproduces v40/v44.

## Qwen2.5-Omni-7B

| set | EW-F BALANCE / Clip-F / MBR | AUROC group / word | ECE | coverage words / groups | Spearman (entropy, F) | F by disagreement quintile | words BALANCE by quintile | words Clip-F by quintile |
|---|---|---|---|---|---|---|---|---|
| MER2025-FG | 66.91 / 64.67 / 63.03 | 0.761 / 0.578 | 0.127 | 34.0 / 86.4 | -0.165 | 66.1 / 61.3 / 60.2 / 59.1 / 56.9 | 1.59 / 2.05 / 2.56 / 3.38 / 4.65 | 1.58 / 1.97 / 2.35 / 2.65 / 3.27 |
| MER2026-FG | 73.50 / 72.13 / 70.98 | 0.831 / 0.616 | 0.072 | 20.1 / 90.8 | -0.288 | 75.9 / 70.1 / 65.1 / 66.3 / 58.2 | 1.31 / 1.72 / 2.08 / 2.64 / 4.11 | 1.40 / 1.74 / 2.02 / 2.36 / 2.87 |
| OV-MERD+ | 69.97 / 68.52 / 68.21 | 0.774 / 0.589 | 0.090 | 43.6 / 89.0 | -0.462 | 79.2 / 71.3 / 68.4 / 52.5 / 50.6 | 1.53 / 1.80 / 2.14 / 2.86 / 4.45 | 1.51 / 1.91 / 2.11 / 2.57 / 3.15 |
| EmoS-MELD | 60.08 / 59.99 / 59.07 | 0.772 / 0.584 | 0.190 | 30.1 / 90.5 | -0.415 | 70.3 / 56.0 / 51.1 / 41.4 / 37.0 | 1.77 / 2.08 / 2.49 / 3.47 / 4.95 | 1.78 / 2.09 / 2.34 / 2.85 / 3.62 |

| set | new sets % | by diversity quintile % | per-clip gain over MBR by quintile (points) | hybrid - MBR | BALANCE - MBR | > 12 candidate words % | six-word sets % |
|---|---|---|---|---|---|---|---|
| MER2025-FG | 41.8 | 0.5 / 9.0 / 35.0 / 68.5 / 96.0 | +0.08 / +0.47 / +0.86 / +3.35 / +4.74 | +3.82 | +3.88 | 75.7 | 8.4 |
| MER2026-FG | 30.6 | 0.0 / 4.0 / 11.1 / 47.7 / 90.0 | -0.38 / -0.69 / +0.33 / +1.29 / +1.83 | +2.50 | +2.52 | 58.6 | 4.2 |
| OV-MERD+ | 31.6 | 0.0 / 3.8 / 21.7 / 47.2 / 85.0 | +0.00 / -0.67 / +1.30 / -0.12 / +1.77 | +1.69 | +1.75 | 58.5 | 5.8 |
| EmoS-MELD | 40.3 | 1.3 / 8.5 / 30.1 / 68.1 / 93.5 | +0.20 / -0.30 / -0.63 / -0.93 / +0.02 | +1.03 | +1.01 | 72.7 | 10.4 |

Sensitivity (EW-F change against K = 12, M = 6)

| set | K=4, M=6 | K=8, M=6 | K=16, M=6 | K=12, M=2 | K=12, M=3 | K=12, M=4 | K=12, M=8 |
|---|---|---|---|---|---|---|---|
| MER2025-FG | -3.67 | -0.64 | +0.05 | -4.80 | -1.72 | -0.55 | +0.09 |
| MER2026-FG | -0.95 | -0.08 | -0.10 | -2.35 | -0.51 | -0.08 | -0.02 |
| OV-MERD+ | -1.51 | -0.20 | +0.14 | -3.07 | -1.18 | -0.12 | +0.05 |
| EmoS-MELD | -0.70 | -0.08 | +0.18 | -0.87 | -0.22 | -0.06 | +0.01 |

## MiniCPM-o-2.6

| set | EW-F BALANCE / Clip-F / MBR | AUROC group / word | ECE | coverage words / groups | Spearman (entropy, F) | F by disagreement quintile | words BALANCE by quintile | words Clip-F by quintile |
|---|---|---|---|---|---|---|---|---|
| MER2025-FG | 65.52 / 62.68 / 60.75 | 0.756 / 0.572 | 0.128 | 30.5 / 85.7 | -0.125 | 62.9 / 60.0 / 60.1 / 60.2 / 56.0 | 2.21 / 2.63 / 3.13 / 3.73 / 4.82 | 2.15 / 2.42 / 2.75 / 3.05 / 3.56 |
| MER2026-FG | 71.13 / 69.81 / 67.46 | 0.826 / 0.603 | 0.070 | 32.6 / 89.1 | -0.321 | 75.6 / 68.1 / 63.6 / 60.8 / 57.2 | 1.88 / 2.31 / 2.88 / 3.34 / 4.42 | 1.89 / 2.32 / 2.64 / 2.87 / 3.38 |
| OV-MERD+ | 63.07 / 62.13 / 60.35 | 0.745 / 0.574 | 0.098 | 35.9 / 86.3 | -0.350 | 69.6 / 63.7 / 52.9 / 55.7 / 46.7 | 1.96 / 2.43 / 2.88 / 3.36 / 4.59 | 1.96 / 2.41 / 2.59 / 2.92 / 3.30 |
| EmoS-MELD | 48.85 / 48.54 / 47.63 | 0.720 / 0.540 | 0.182 | 31.4 / 86.2 | -0.330 | 56.2 / 47.6 / 40.4 / 37.9 / 32.1 | 2.51 / 3.03 / 3.53 / 4.28 / 5.42 | 2.44 / 2.79 / 2.97 / 3.25 / 4.01 |

| set | new sets % | by diversity quintile % | per-clip gain over MBR by quintile (points) | hybrid - MBR | BALANCE - MBR | > 12 candidate words % | six-word sets % |
|---|---|---|---|---|---|---|---|
| MER2025-FG | 56.1 | 7.5 / 30.5 / 61.5 / 85.0 / 96.0 | +0.02 / +0.78 / +2.19 / +5.17 / +7.13 | +4.82 | +4.77 | 88.8 | 8.5 |
| MER2026-FG | 42.9 | 1.0 / 11.1 / 40.2 / 66.8 / 95.5 | -0.05 / -0.18 / +1.01 / +4.27 / +4.85 | +3.73 | +3.67 | 80.1 | 5.1 |
| OV-MERD+ | 48.3 | 0.9 / 25.5 / 50.9 / 69.8 / 94.4 | -0.70 / +0.47 / +0.66 / +2.66 / +3.81 | +2.88 | +2.72 | 83.5 | 7.1 |
| EmoS-MELD | 68.2 | 26.1 / 46.9 / 76.4 / 92.2 / 99.2 | -0.36 / +0.28 / -0.68 / -0.39 / +1.44 | +1.07 | +1.22 | 97.4 | 17.2 |

Sensitivity (EW-F change against K = 12, M = 6)

| set | K=4, M=6 | K=8, M=6 | K=16, M=6 | K=12, M=2 | K=12, M=3 | K=12, M=4 | K=12, M=8 |
|---|---|---|---|---|---|---|---|
| MER2025-FG | -5.69 | -1.04 | +0.41 | -6.41 | -2.45 | -0.94 | +0.06 |
| MER2026-FG | -4.08 | -0.27 | +0.01 | -2.85 | -1.37 | -0.46 | +0.05 |
| OV-MERD+ | -2.96 | -0.08 | +0.20 | -4.09 | -1.16 | -0.40 | +0.14 |
| EmoS-MELD | -2.24 | -0.27 | +0.07 | -2.11 | -0.37 | -0.11 | +0.01 |

## Bound of Proposition 1 (OV-MERD+, sampled answers as references)

Measured at BALANCE's predictions: share of evaluable answers c = 0.93-0.96 (7B), 0.87-0.93 (MiniCPM-o); p + r - 2/S = 1.63-1.67 (7B), 1.57-1.65 (MiniCPM-o). Bound 16/(kappa S^2): 0.004 EW-F points on every backbone; 0.005 with the rounded constants c = 0.9, kappa = 1.5. The earlier text gave 0.015 for the same constants, which was an arithmetic error.
