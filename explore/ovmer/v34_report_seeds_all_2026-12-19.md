<!-- v34_seeds_all.py (commit bfafea0) on runs 1-3; descriptive; aggregate only. Scored 2026-12-19 in a container that was then replaced; this file was written from the printed scorer output.
MER2025-FG, OV-MERD+: USC complete for all runs (notebook 40 USC step, parse 100%, too long 0). MER2026-FG: USC runs 2-3 failed to start (vLLM 'Device string must not be empty': the session had no GPU), pending.
EmoS-MELD: not scored (run 1 has 1,931 clips, runs 2-3 have 1,932; scorer fixed afterwards to use the clips common to all runs). -->
# Item 06(a) extended: all decoders over independent sampling runs, Omni-7B (v34_seeds_all.py; aggregate only)

Run 1 = seed 1000 (original), runs 2-3 = seeds 2000, 3000. Table B rows choose their parameter with the labels of the same run and set.
Label-free USC checks (runs 2-3): MER2025-FG USC-text picks Response 0 in 87% of clips, USC-self Response 1 in 70%; OV-MERD+ 85-89% and 63%.

## MER2025-FG (1000 clips; 3 runs)

| decoder | run 1 | run 2 | run 3 | mean +- SD | CONSTRUCT - row, mean +- SD | words |
|---|---|---|---|---|---|---|
| *Table A* | | | | | | |
| GREEDY | 54.62 | 54.70 | 54.61 | 54.64 +- 0.05 | +10.14 +- 0.54 | 2.42 |
| TOPK | 58.14 | 57.68 | 58.10 | 57.97 +- 0.25 | +6.80 +- 0.37 | 2.28 |
| VOTE | 47.28 | 47.07 | 47.43 | 47.26 +- 0.18 | +17.52 +- 0.33 | 1.24 |
| MBR | 63.03 | 62.40 | 62.71 | 62.71 +- 0.31 | +2.06 +- 0.50 | 2.69 |
| USC-text | 54.57 | 53.34 | 54.27 | 54.06 +- 0.64 | +10.72 +- 0.53 | 2.56 |
| USC-self | 53.38 | 53.09 | 54.62 | 53.70 +- 0.81 | +11.08 +- 0.33 | 2.53 |
| CONSTRUCT | 64.67 | 64.34 | 65.32 | 64.78 +- 0.50 |  | 2.37 |
| *Checklist baselines* | | | | | | |
| GROUP-TOPK | 51.67 | 52.35 | 52.09 | 52.04 +- 0.34 | +12.74 +- 0.66 | 1.91 |
| GROUP-MAJ | 60.48 | 59.92 | 60.54 | 60.31 +- 0.34 | +4.46 +- 0.30 | 4.02 |
| MARGINAL-EF | 64.70 | 64.66 | 65.48 | 64.94 +- 0.46 | -0.17 +- 0.15 | 2.37 |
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
| USC-text | 59.59 | 62.68 | 61.13 | 61.13 +- 1.55 | +7.81 +- 1.09 | 2.49 |
| USC-self | 59.74 | 61.40 | 60.33 | 60.49 +- 0.84 | +8.45 +- 0.37 | 2.40 |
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

## MER2026-FG (997 clips; 3 runs; USC runs 2-3 pending)

| decoder | run 1 | run 2 | run 3 | mean +- SD | CONSTRUCT - row, mean +- SD | words |
|---|---|---|---|---|---|---|
| *Table A* | | | | | | |
| GREEDY | 62.46 | 62.44 | 62.45 | 62.45 +- 0.01 | +10.08 +- 0.36 | 2.35 |
| TOPK | 68.19 | 67.03 | 67.41 | 67.54 +- 0.59 | +4.98 +- 0.94 | 2.19 |
| VOTE | 58.95 | 57.59 | 57.70 | 58.08 +- 0.76 | +14.45 +- 1.11 | 1.36 |
| MBR | 70.98 | 70.74 | 70.98 | 70.90 +- 0.14 | +1.63 +- 0.46 | 2.55 |
| USC-text | 61.12 | pending | pending | 61.12 (1 run) | +11.01 | 2.46 |
| USC-self | 62.24 | pending | pending | 62.24 (1 run) | +9.89 | 2.51 |
| CONSTRUCT | 72.13 | 72.81 | 72.64 | 72.53 +- 0.35 |  | 2.08 |
| *Checklist baselines* | | | | | | |
| GROUP-TOPK | 62.48 | 61.50 | 61.81 | 61.93 +- 0.50 | +10.60 +- 0.85 | 1.74 |
| GROUP-MAJ | 66.34 | 65.54 | 66.56 | 66.15 +- 0.54 | +6.38 +- 0.79 | 3.41 |
| MARGINAL-EF | 72.35 | 73.10 | 73.21 | 72.88 +- 0.47 | -0.36 +- 0.18 | 2.03 |
| WORD-CONSTRUCT | 72.06 | 72.08 | 72.48 | 72.20 +- 0.23 | +0.32 +- 0.35 | 3.03 |
| AGENT-MER-PUB | 60.33 | 59.28 | 59.48 | 59.70 +- 0.56 | +12.83 +- 0.91 | 1.57 |
| MULTIMER-PUB | 75.12 | 75.90 | 75.88 | 75.63 +- 0.44 | -3.11 +- 0.12 | 3.65 |
| *Table B (selected on the run itself)* | | | | | | |
| KOFN* [3, 2, 2] | 73.42 | 74.09 | 74.29 | 73.93 +- 0.46 | +0.52 +- 0.27 (vs CONSTRUCT-beta*) | 5.89 |
| THR* [0.25, 0.3, 0.2] | 75.21 | 75.95 | 75.98 | 75.72 +- 0.44 | -1.27 +- 0.28 (vs CONSTRUCT-beta*) | 3.85 |
| CONSTRUCT-beta* [2.0, 1.75, 2.0] | 74.24 | 74.41 | 74.70 | 74.45 +- 0.23 | -1.92 +- 0.28 | 2.85 |
