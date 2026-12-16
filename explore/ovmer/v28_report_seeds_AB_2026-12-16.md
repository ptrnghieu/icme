<!-- v28_seeds.py (commit 57b8ae0) on notebook 40 outputs A and B (QA PASS, 1000/1000 and 532/532 clips, both seeds); scored once; aggregate only. Run 1 = seed 1000 (original run), runs 2-3 = seeds 2000, 3000. Sets C and D pending. -->
# Addendum 7, item 06(a): independent sampling runs, Omni-7B (v28_seeds.py; aggregate only)

## MER2025-FG (1000 clips; 3 runs)

Label-free checks vs run 1: greedy answer identical 99.4%, 99.5%; 16 answers identical 0.0%, 0.0%

| decoder | run 1 | run 2 | run 3 | mean +- SD | words (mean) |
|---|---|---|---|---|---|
| GREEDY | 54.62 | 54.70 | 54.61 | 54.64 +- 0.05 | 2.42 |
| TOPK | 58.14 | 57.68 | 58.10 | 57.97 +- 0.25 | 2.28 |
| VOTE | 47.28 | 47.07 | 47.43 | 47.26 +- 0.18 | 1.24 |
| MBR | 63.03 | 62.40 | 62.71 | 62.71 +- 0.31 | 2.69 |
| CONSTRUCT | 64.67 | 64.34 | 65.32 | 64.78 +- 0.50 | 2.37 |
- CONSTRUCT - MBR per run: +1.64 [+0.98, +2.27]; +1.94 [+1.31, +2.57]; +2.62 [+1.99, +3.30]
- CONSTRUCT - GREEDY per run: +10.05 [+8.61, +11.49]; +9.64 [+8.16, +11.13]; +10.71 [+9.24, +12.12]

## OV-MERD+ (532 clips; 3 runs)

Label-free checks vs run 1: greedy answer identical 97.7%, 98.3%; 16 answers identical 0.0%, 0.0%

| decoder | run 1 | run 2 | run 3 | mean +- SD | words (mean) |
|---|---|---|---|---|---|
| GREEDY | 61.89 | 61.56 | 61.81 | 61.75 +- 0.17 | 2.29 |
| TOPK | 64.62 | 64.81 | 65.83 | 65.09 +- 0.65 | 2.21 |
| VOTE | 57.20 | 57.54 | 58.32 | 57.68 +- 0.58 | 1.30 |
| MBR | 68.21 | 67.96 | 68.13 | 68.10 +- 0.13 | 2.53 |
| CONSTRUCT | 68.52 | 69.44 | 68.87 | 68.94 +- 0.47 | 2.24 |
- CONSTRUCT - MBR per run: +0.30 [-0.36, +1.08]; +1.48 [+0.52, +2.49]; +0.74 [+0.07, +1.38]
- CONSTRUCT - GREEDY per run: +6.63 [+4.65, +8.78]; +7.88 [+5.93, +10.05]; +7.06 [+5.03, +9.21]

