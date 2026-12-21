# Omni-7B, three sampling runs: Tables 1 and 3 with mean +- SD and joint-bootstrap CIs (v43_seed_tables.py; 2026-12-21; aggregate only)

Clips present in all three runs; label-informed values selected per run on that run; CI: 2,000 clip resamples applied jointly to the three runs, difference averaged over runs. USC rows (Table 1) from v34_report_seeds_all_2026-12-19.md (same clip sets).

## MER2025-FG (1000 clips)
| decoder | mean +- SD | runs | words |
|---|---|---|---|
| GREEDY | 54.64 +- 0.05 | 54.62 / 54.70 / 54.61 | 2.42 |
| CLIP-F | 64.78 +- 0.50 | 64.67 / 64.34 / 65.32 | 2.37 |
| BALANCE | 67.31 +- 0.48 | 66.91 / 67.17 / 67.84 | 2.86 |
| TOPK | 57.97 +- 0.25 | 58.14 / 57.68 / 58.10 | 2.28 |
| VOTE | 47.26 +- 0.18 | 47.28 / 47.07 / 47.43 | 1.24 |
| MBR | 62.71 +- 0.31 | 63.03 / 62.40 / 62.71 | 2.69 |
| BALANCE-lambda* | 69.41 +- 0.38 | 69.29 / 69.09 / 69.83 | 3.79 |
| KOFN* | 67.94 +- 0.17 | 67.94 / 67.76 / 68.11 | 7.36 |
| THR* | 68.12 +- 0.24 | 67.84 / 68.28 / 68.24 | 5.35 |
- selected per run: {'lam': 2.0, 'k': 2, 'tau': 0.1}; {'lam': 2.0, 'k': 2, 'tau': 0.1}; {'lam': 3.0, 'k': 2, 'tau': 0.1}
- BALANCE-GREEDY: +12.67 [+11.27, +14.04]
- BALANCE-TOPK: +9.33 [+8.44, +10.24]
- BALANCE-VOTE: +20.05 [+18.79, +21.33]
- BALANCE-MBR: +4.59 [+3.94, +5.28]
- BALANCE-CLIP-F: +2.53 [+2.06, +3.04]
- BALANCE-KOFN*: -0.63 [-1.30, +0.06]
- BALANCE-THR*: -0.81 [-1.54, -0.06]
- BALANCE-lambda*-KOFN*: +1.47 [+1.05, +1.93]
- BALANCE-lambda*-THR*: +1.29 [+0.80, +1.81]

## MER2026-FG (997 clips)
| decoder | mean +- SD | runs | words |
|---|---|---|---|
| GREEDY | 62.45 +- 0.01 | 62.46 / 62.44 / 62.45 | 2.35 |
| CLIP-F | 72.53 +- 0.35 | 72.13 / 72.81 / 72.64 | 2.08 |
| BALANCE | 73.90 +- 0.35 | 73.50 / 74.07 / 74.14 | 2.35 |
| TOPK | 67.54 +- 0.59 | 68.19 / 67.03 / 67.41 | 2.19 |
| VOTE | 58.08 +- 0.76 | 58.95 / 57.59 / 57.70 | 1.36 |
| MBR | 70.90 +- 0.14 | 70.98 / 70.74 / 70.98 | 2.55 |
| BALANCE-lambda* | 74.56 +- 0.21 | 74.40 / 74.49 / 74.79 | 2.87 |
| KOFN* | 73.93 +- 0.46 | 73.42 / 74.09 / 74.29 | 5.89 |
| THR* | 75.72 +- 0.44 | 75.21 / 75.95 / 75.98 | 3.85 |
- selected per run: {'lam': 1.5, 'k': 3, 'tau': 0.25}; {'lam': 2.0, 'k': 2, 'tau': 0.3}; {'lam': 1.5, 'k': 2, 'tau': 0.2}
- BALANCE-GREEDY: +11.45 [+9.87, +13.09]
- BALANCE-TOPK: +6.36 [+5.45, +7.32]
- BALANCE-VOTE: +15.82 [+14.50, +17.20]
- BALANCE-MBR: +3.00 [+2.35, +3.67]
- BALANCE-CLIP-F: +1.38 [+0.92, +1.86]
- BALANCE-KOFN*: -0.03 [-0.71, +0.67]
- BALANCE-THR*: -1.82 [-2.58, -1.05]
- BALANCE-lambda*-KOFN*: +0.63 [+0.10, +1.19]
- BALANCE-lambda*-THR*: -1.16 [-1.83, -0.53]

## OV-MERD+ (532 clips)
| decoder | mean +- SD | runs | words |
|---|---|---|---|
| GREEDY | 61.75 +- 0.17 | 61.89 / 61.56 / 61.81 | 2.29 |
| CLIP-F | 68.94 +- 0.47 | 68.52 / 69.44 / 68.87 | 2.24 |
| BALANCE | 70.07 +- 0.50 | 69.97 / 70.63 / 69.63 | 2.57 |
| TOPK | 65.09 +- 0.65 | 64.62 / 64.81 / 65.83 | 2.21 |
| VOTE | 57.68 +- 0.58 | 57.20 / 57.54 / 58.32 | 1.30 |
| MBR | 68.10 +- 0.13 | 68.21 / 67.96 / 68.13 | 2.53 |
| BALANCE-lambda* | 71.00 +- 0.47 | 70.99 / 71.48 / 70.53 | 3.01 |
| KOFN* | 68.74 +- 0.56 | 68.20 / 69.32 / 68.72 | 5.11 |
| THR* | 68.78 +- 0.44 | 68.70 / 69.26 / 68.39 | 3.59 |
- selected per run: {'lam': 1.5, 'k': 3, 'tau': 0.35}; {'lam': 1.25, 'k': 3, 'tau': 0.35}; {'lam': 2.0, 'k': 2, 'tau': 0.3}
- BALANCE-GREEDY: +8.32 [+6.34, +10.35]
- BALANCE-TOPK: +4.99 [+3.98, +6.07]
- BALANCE-VOTE: +12.39 [+10.70, +14.12]
- BALANCE-MBR: +1.97 [+1.24, +2.75]
- BALANCE-CLIP-F: +1.13 [+0.62, +1.69]
- BALANCE-KOFN*: +1.33 [+0.48, +2.23]
- BALANCE-THR*: +1.29 [+0.44, +2.14]
- BALANCE-lambda*-KOFN*: +2.26 [+1.56, +2.97]
- BALANCE-lambda*-THR*: +2.22 [+1.50, +2.96]

## EmoS-MELD (1931 clips)
| decoder | mean +- SD | runs | words |
|---|---|---|---|
| GREEDY | 54.41 +- 0.03 | 54.38 / 54.44 / 54.40 | 2.44 |
| CLIP-F | 60.13 +- 0.14 | 59.99 / 60.26 / 60.14 | 2.54 |
| BALANCE | 60.45 +- 0.33 | 60.08 / 60.72 / 60.54 | 2.95 |
| TOPK | 57.43 +- 0.31 | 57.07 / 57.67 / 57.54 | 2.39 |
| VOTE | 52.24 +- 0.16 | 52.41 / 52.23 / 52.08 | 1.28 |
| MBR | 59.41 +- 0.29 | 59.07 / 59.56 / 59.59 | 2.74 |
| BALANCE-lambda* | 60.71 +- 0.25 | 60.53 / 60.99 / 60.61 | 2.62 |
| KOFN* | 57.50 +- 0.22 | 57.40 / 57.76 / 57.36 | 3.52 |
| THR* | 58.09 +- 0.31 | 57.74 / 58.34 / 58.19 | 3.30 |
- selected per run: {'lam': 0.8, 'k': 4, 'tau': 0.45}; {'lam': 0.7, 'k': 3, 'tau': 0.55}; {'lam': 0.7, 'k': 4, 'tau': 0.45}
- BALANCE-GREEDY: +6.04 [+5.00, +7.12]
- BALANCE-TOPK: +3.02 [+2.43, +3.62]
- BALANCE-VOTE: +8.21 [+7.30, +9.08]
- BALANCE-MBR: +1.04 [+0.63, +1.46]
- BALANCE-CLIP-F: +0.32 [-0.01, +0.65]
- BALANCE-KOFN*: +2.94 [+2.45, +3.46]
- BALANCE-THR*: +2.36 [+1.82, +2.90]
- BALANCE-lambda*-KOFN*: +3.20 [+2.68, +3.72]
- BALANCE-lambda*-THR*: +2.62 [+2.05, +3.16]

