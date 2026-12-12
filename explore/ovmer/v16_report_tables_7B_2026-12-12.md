# Tables A and B, 7B (aggregate only; v16_tables.py)

## MER2025-FG (1000 clips; 6.23 words per reference; 2.55 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 54.62 | 2.42 | +10.05 [+8.61, +11.49] |
| MBR | 63.03 | 2.69 | +1.64 [+0.98, +2.27] |
| USC-text | 54.57 | 2.55 | +10.10 [+8.66, +11.61] |
| USC-self | 53.38 | 2.50 | +11.29 [+9.83, +12.81] |
| TOPK | 58.14 | 2.28 | +6.53 [+5.50, +7.57] |
| VOTE | 47.28 | 1.23 | +17.39 [+15.92, +18.87] |
| CONSTRUCT | 64.67 | 2.36 |  |

Table B (selected on MER2025-FG): KOFN k* = 2 -> 67.94; THR tau* = 0.1 -> 67.84; CONSTRUCT beta* = 2.25 -> 69.11 (beta 1.00 -> 64.68)
- CONSTRUCT-beta* minus KOFN* = +1.17 [+0.61, +1.80]
- CONSTRUCT-beta* minus THR* = +1.27 [+0.59, +2.03]

## MER2026-FG (997 clips; 5.07 words per reference; 2.46 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 62.46 | 2.35 | +9.67 [+7.99, +11.40] |
| MBR | 70.98 | 2.55 | +1.15 [+0.59, +1.71] |
| USC-text | 61.12 | 2.46 | +11.01 [+9.35, +12.70] |
| USC-self | 62.24 | 2.51 | +9.89 [+8.13, +11.51] |
| TOPK | 68.19 | 2.19 | +3.94 [+2.88, +5.04] |
| VOTE | 58.95 | 1.37 | +13.18 [+11.55, +14.81] |
| CONSTRUCT | 72.13 | 2.08 |  |

Table B (selected on MER2026-FG): KOFN k* = 3 -> 73.42; THR tau* = 0.25 -> 75.21; CONSTRUCT beta* = 2.0 -> 74.24 (beta 1.00 -> 72.15)
- CONSTRUCT-beta* minus KOFN* = +0.82 [-0.03, +1.70]
- CONSTRUCT-beta* minus THR* = -0.97 [-1.75, -0.14]

## OV-MERD+ (532 clips; 3.84 words per reference; 2.44 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 61.89 | 2.30 | +6.63 [+4.65, +8.78] |
| MBR | 68.21 | 2.54 | +0.30 [-0.36, +1.08] |
| USC-text | 59.59 | 2.52 | +8.93 [+6.98, +10.91] |
| USC-self | 59.74 | 2.43 | +8.77 [+6.63, +10.95] |
| TOPK | 64.62 | 2.22 | +3.89 [+2.65, +5.26] |
| VOTE | 57.20 | 1.30 | +11.32 [+9.25, +13.50] |
| CONSTRUCT | 68.52 | 2.25 |  |

Table B (selected on OV-MERD+): KOFN k* = 3 -> 68.20; THR tau* = 0.35 -> 68.70; CONSTRUCT beta* = 1.75 -> 70.26 (beta 1.00 -> 68.52)
- CONSTRUCT-beta* minus KOFN* = +2.06 [+1.10, +3.12]
- CONSTRUCT-beta* minus THR* = +1.57 [+0.66, +2.50]

## EmoS-MELD (1931 clips; 1.31 words per reference; 2.60 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 54.38 | 2.45 | +5.60 [+4.47, +6.80] |
| MBR | 59.07 | 2.73 | +0.91 [+0.48, +1.36] |
| USC-text | 54.02 | 2.66 | +5.96 [+4.78, +7.13] |
| USC-self | 53.73 | 2.58 | +6.26 [+5.09, +7.44] |
| TOPK | 57.07 | 2.39 | +2.92 [+2.14, +3.70] |
| VOTE | 52.41 | 1.28 | +7.58 [+6.48, +8.73] |
| CONSTRUCT | 59.99 | 2.54 |  |

Table B (selected on EmoS-MELD): KOFN k* = 4 -> 57.40; THR tau* = 0.45 -> 57.74; CONSTRUCT beta* = 1.0 -> 59.99 (beta 1.00 -> 59.99)
- CONSTRUCT-beta* minus KOFN* = +2.59 [+1.87, +3.32]
- CONSTRUCT-beta* minus THR* = +2.24 [+1.57, +2.94]

