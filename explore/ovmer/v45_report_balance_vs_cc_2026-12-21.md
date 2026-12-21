<!-- v45_balance_vs_cc.py, descriptive, 2026-12-21; aggregate only -->
# BALANCE vs corpus-level CONSTRUCT (CC-full), Qwen2.5-Omni-7B, three sampling runs (v45_balance_vs_cc.py; aggregate only)

Clips present in all three runs; mean +- SD over runs; 95% CIs from a joint clip bootstrap (2,000, seed 7). CC-full = v31_corpus_construct.cc_full (run 1 reproduces v31). 'agree' = share of clips where BALANCE and CC-full have the same five-wheel group signature. lambda_CC = mean over wheels of (p/r)^2 at the CC-full fixed point, crowd as reference (run 1, v45_lambda_cc.py).

## MER2025-FG (1000 clips; sweeps [4, 3, 4]; agree 0.746; lambda_CC run 1 0.78)

| decoder | mean +- SD | runs | words |
|---|---|---|---|
| CLIP-F | 64.78 +- 0.50 | 64.67 / 64.34 / 65.32 | 2.37 |
| BALANCE | 67.31 +- 0.48 | 66.91 / 67.17 / 67.84 | 2.86 |
| CC-FULL | 66.05 +- 0.36 | 65.84 / 65.85 / 66.47 | 2.66 |
| MBR | 62.71 +- 0.31 | 63.03 / 62.40 / 62.71 | 2.69 |

- BALANCE-CC-FULL: +1.25 [+0.96, +1.56]
- BALANCE-CLIP-F: +2.53 [+2.06, +3.04]
- CC-FULL-CLIP-F: +1.28 [+0.87, +1.66]
- BALANCE-MBR: +4.59 [+3.94, +5.28]
- CC-FULL-MBR: +3.34 [+2.75, +3.91]

## MER2026-FG (997 clips; sweeps [4, 3, 3]; agree 0.873; lambda_CC run 1 0.87)

| decoder | mean +- SD | runs | words |
|---|---|---|---|
| CLIP-F | 72.53 +- 0.35 | 72.13 / 72.81 / 72.64 | 2.08 |
| BALANCE | 73.90 +- 0.35 | 73.50 / 74.07 / 74.14 | 2.35 |
| CC-FULL | 73.63 +- 0.27 | 73.33 / 73.86 / 73.68 | 2.32 |
| MBR | 70.90 +- 0.14 | 70.98 / 70.74 / 70.98 | 2.55 |

- BALANCE-CC-FULL: +0.28 [+0.05, +0.51]
- BALANCE-CLIP-F: +1.38 [+0.92, +1.86]
- CC-FULL-CLIP-F: +1.10 [+0.72, +1.49]
- BALANCE-MBR: +3.00 [+2.35, +3.67]
- CC-FULL-MBR: +2.73 [+2.13, +3.33]

## OV-MERD+ (532 clips; sweeps [3, 4, 3]; agree 0.835; lambda_CC run 1 0.83)

| decoder | mean +- SD | runs | words |
|---|---|---|---|
| CLIP-F | 68.94 +- 0.47 | 68.52 / 69.44 / 68.87 | 2.24 |
| BALANCE | 70.07 +- 0.50 | 69.97 / 70.63 / 69.63 | 2.57 |
| CC-FULL | 69.78 +- 0.64 | 69.57 / 70.49 / 69.27 | 2.47 |
| MBR | 68.10 +- 0.13 | 68.21 / 67.96 / 68.13 | 2.53 |

- BALANCE-CC-FULL: +0.30 [-0.04, +0.65]
- BALANCE-CLIP-F: +1.13 [+0.62, +1.69]
- CC-FULL-CLIP-F: +0.84 [+0.45, +1.25]
- BALANCE-MBR: +1.97 [+1.24, +2.75]
- CC-FULL-MBR: +1.68 [+0.99, +2.35]

## EmoS-MELD (1931 clips; sweeps [4, 4, 3]; agree 0.744; lambda_CC run 1 0.80)

| decoder | mean +- SD | runs | words |
|---|---|---|---|
| CLIP-F | 60.13 +- 0.14 | 59.99 / 60.26 / 60.14 | 2.54 |
| BALANCE | 60.45 +- 0.33 | 60.08 / 60.72 / 60.54 | 2.95 |
| CC-FULL | 60.59 +- 0.18 | 60.40 / 60.76 / 60.61 | 2.80 |
| MBR | 59.41 +- 0.29 | 59.07 / 59.56 / 59.59 | 2.74 |

- BALANCE-CC-FULL: -0.14 [-0.41, +0.11]
- BALANCE-CLIP-F: +0.32 [-0.01, +0.65]
- CC-FULL-CLIP-F: +0.46 [+0.19, +0.73]
- BALANCE-MBR: +1.04 [+0.63, +1.46]
- CC-FULL-MBR: +1.18 [+0.83, +1.52]
