<!-- v34_seeds_all.py (commit c4ac4be) on runs 1-3 of MER2025-FG and OV-MERD+; descriptive; aggregate only. USC for runs 2-3 pending (notebook 40 USC step); MER2026-FG and EmoS-MELD pending. -->
# Item 06(a) extended: all decoders over independent sampling runs, Omni-7B (v34_seeds_all.py; aggregate only)

Run 1 = seed 1000 (original), runs 2-3 = seeds 2000, 3000. Table B rows choose their parameter with the labels of the same run and set.

## MER2025-FG (1000 clips; 3 runs)

| decoder | run 1 | run 2 | run 3 | mean +- SD | CONSTRUCT - row, mean +- SD | words |
|---|---|---|---|---|---|---|
| *Table A* | | | | | | |
| GREEDY | 54.62 | 54.70 | 54.61 | 54.64 +- 0.05 | +10.14 +- 0.54 | 2.42 |
| TOPK | 58.14 | 57.68 | 58.10 | 57.97 +- 0.25 | +6.80 +- 0.37 | 2.28 |
| VOTE | 47.28 | 47.07 | 47.43 | 47.26 +- 0.18 | +17.52 +- 0.33 | 1.24 |
| MBR | 63.03 | 62.40 | 62.71 | 62.71 +- 0.31 | +2.06 +- 0.50 | 2.69 |
| USC-text | 54.57 | pending | pending | 54.57 +- 0.00 (1 runs) | +10.10 +- 0.00 | 2.55 |
| USC-self | 53.38 | pending | pending | 53.38 +- 0.00 (1 runs) | +11.29 +- 0.00 | 2.50 |
| CONSTRUCT | 64.67 | 64.34 | 65.32 | 64.78 +- 0.50 |  | 2.37 |
| *Checklist baselines* | | | | | | |
| GROUP-TOPK | 51.67 | 52.35 | 52.09 | 52.04 +- 0.34 | +12.74 +- 0.66 | 1.91 |
| GROUP-MAJ | 60.48 | 59.92 | 60.54 | 60.31 +- 0.34 | +4.46 +- 0.30 | 4.02 |
| MARGINAL-EF | 64.70 | 64.66 | 65.48 | 64.94 +- 0.46 | -0.17 +- 0.15 | 2.36 |
| WORD-CONSTRUCT | 62.67 | 62.77 | 62.73 | 62.72 +- 0.05 | +2.06 +- 0.51 | 3.31 |
| AGENT-MER-PUB | 48.89 | 48.19 | 48.90 | 48.66 +- 0.41 | +16.12 +- 0.32 | 1.40 |
| MULTIMER-PUB | 66.73 | 67.03 | 66.82 | 66.86 +- 0.15 | -2.08 +- 0.59 | 3.85 |
| *Table B (selected on the run itself)* | | | | | | |
| KOFN* [2, 2, 2] | 67.94 | 67.76 | 68.11 | 67.94 +- 0.17 | +1.30 +- 0.23 (vs CONSTRUCT-beta*) | 7.36 |
| THR* [0.1, 0.1, 0.1] | 67.84 | 68.28 | 68.24 | 68.12 +- 0.24 | +1.12 +- 0.41 (vs CONSTRUCT-beta*) | 5.35 |
| CONSTRUCT-beta* [2.25, 2.25, 2.5] | 69.11 | 68.94 | 69.68 | 69.24 +- 0.39 | -4.47 +- 0.13 | 3.65 |

## OV-MERD+ (532 clips; 3 runs)

| decoder | run 1 | run 2 | run 3 | mean +- SD | CONSTRUCT - row, mean +- SD | words |
|---|---|---|---|---|---|---|
| *Table A* | | | | | | |
| GREEDY | 61.89 | 61.56 | 61.81 | 61.75 +- 0.17 | +7.19 +- 0.64 | 2.29 |
| TOPK | 64.62 | 64.81 | 65.83 | 65.09 +- 0.65 | +3.85 +- 0.79 | 2.21 |
| VOTE | 57.20 | 57.54 | 58.32 | 57.68 +- 0.58 | +11.26 +- 0.68 | 1.30 |
| MBR | 68.21 | 67.96 | 68.13 | 68.10 +- 0.13 | +0.84 +- 0.60 | 2.53 |
| USC-text | 59.59 | pending | pending | 59.59 +- 0.00 (1 runs) | +8.93 +- 0.00 | 2.52 |
| USC-self | 59.74 | pending | pending | 59.74 +- 0.00 (1 runs) | +8.77 +- 0.00 | 2.43 |
| CONSTRUCT | 68.52 | 69.44 | 68.87 | 68.94 +- 0.47 |  | 2.24 |
| *Checklist baselines* | | | | | | |
| GROUP-TOPK | 60.98 | 60.42 | 60.78 | 60.73 +- 0.29 | +8.22 +- 0.75 | 1.89 |
| GROUP-MAJ | 64.98 | 65.83 | 64.74 | 65.18 +- 0.57 | +3.76 +- 0.32 | 4.28 |
| MARGINAL-EF | 68.58 | 70.02 | 69.03 | 69.21 +- 0.73 | -0.27 +- 0.27 | 2.23 |
| WORD-CONSTRUCT | 68.01 | 68.44 | 68.51 | 68.32 +- 0.27 | +0.62 +- 0.34 | 3.05 |
| AGENT-MER-PUB | 59.01 | 59.71 | 60.29 | 59.67 +- 0.64 | +9.27 +- 0.61 | 1.51 |
| MULTIMER-PUB | 68.49 | 69.13 | 68.42 | 68.68 +- 0.39 | +0.26 +- 0.22 | 3.75 |
| *Table B (selected on the run itself)* | | | | | | |
| KOFN* [3, 3, 2] | 68.20 | 69.32 | 68.72 | 68.74 +- 0.56 | +1.62 +- 0.45 (vs CONSTRUCT-beta*) | 5.11 |
| THR* [0.35, 0.35, 0.3] | 68.70 | 69.26 | 68.39 | 68.78 +- 0.44 | +1.59 +- 0.12 (vs CONSTRUCT-beta*) | 3.59 |
| CONSTRUCT-beta* [1.75, 1.5, 2.0] | 70.26 | 70.97 | 69.87 | 70.37 +- 0.56 | -1.43 +- 0.38 | 2.93 |

