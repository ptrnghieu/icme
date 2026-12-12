# Tables A and B, 3B (aggregate only; v16_tables.py)

## MER2025-FG (1000 clips; 6.23 words per reference; 2.54 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 52.00 | 2.31 | +13.26 [+11.69, +14.78] |
| MBR | 63.36 | 2.71 | +1.89 [+1.25, +2.54] |
| USC-text | 53.36 | 2.53 | +11.90 [+10.35, +13.41] |
| USC-self | 53.68 | 2.56 | +11.57 [+9.98, +13.14] |
| TOPK | 57.51 | 2.25 | +7.74 [+6.62, +8.87] |
| VOTE | 46.97 | 1.21 | +18.28 [+16.85, +19.70] |
| CONSTRUCT | 65.25 | 2.49 |  |

Table B (selected on MER2025-FG): KOFN k* = 2 -> 68.02; THR tau* = 0.15 -> 68.56; CONSTRUCT beta* = 2.25 -> 69.19 (beta 1.00 -> 65.26)
- CONSTRUCT-beta* minus KOFN* = +1.17 [+0.59, +1.73]
- CONSTRUCT-beta* minus THR* = +0.62 [-0.05, +1.33]

## MER2026-FG (997 clips; 5.07 words per reference; 2.47 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 60.93 | 2.28 | +11.44 [+9.68, +13.15] |
| MBR | 70.54 | 2.58 | +1.82 [+1.10, +2.55] |
| USC-text | 61.86 | 2.48 | +10.50 [+8.92, +12.08] |
| USC-self | 58.85 | 2.46 | +13.52 [+11.76, +15.22] |
| TOPK | 66.80 | 2.16 | +5.57 [+4.40, +6.70] |
| VOTE | 58.52 | 1.35 | +13.85 [+12.29, +15.41] |
| CONSTRUCT | 72.37 | 2.26 |  |

Table B (selected on MER2026-FG): KOFN k* = 3 -> 73.01; THR tau* = 0.3 -> 74.80; CONSTRUCT beta* = 1.75 -> 73.64 (beta 1.00 -> 72.36)
- CONSTRUCT-beta* minus KOFN* = +0.63 [-0.17, +1.41]
- CONSTRUCT-beta* minus THR* = -1.16 [-1.93, -0.40]

## OV-MERD+ (532 clips; 3.84 words per reference; 2.47 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 62.16 | 2.20 | +5.49 [+3.50, +7.51] |
| MBR | 66.57 | 2.63 | +1.08 [+0.31, +1.87] |
| USC-text | 58.94 | 2.53 | +8.71 [+6.61, +10.86] |
| USC-self | 58.33 | 2.47 | +9.32 [+7.20, +11.53] |
| TOPK | 63.57 | 2.20 | +4.08 [+2.79, +5.29] |
| VOTE | 57.65 | 1.33 | +10.00 [+8.11, +11.89] |
| CONSTRUCT | 67.65 | 2.30 |  |

Table B (selected on OV-MERD+): KOFN k* = 2 -> 66.43; THR tau* = 0.35 -> 67.39; CONSTRUCT beta* = 1.75 -> 68.97 (beta 1.00 -> 67.65)
- CONSTRUCT-beta* minus KOFN* = +2.54 [+1.59, +3.52]
- CONSTRUCT-beta* minus THR* = +1.58 [+0.47, +2.71]

## EmoS-MELD (1931 clips; 1.31 words per reference; 2.62 words per non-empty answer)

| row | EW-F | words per prediction | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 54.34 | 2.36 | +5.15 [+4.03, +6.24] |
| MBR | 58.52 | 2.79 | +0.98 [+0.52, +1.45] |
| USC-text | 52.75 | 2.64 | +6.75 [+5.55, +7.93] |
| USC-self | 52.39 | 2.60 | +7.11 [+5.91, +8.31] |
| TOPK | 56.73 | 2.38 | +2.76 [+2.02, +3.50] |
| VOTE | 52.30 | 1.35 | +7.20 [+6.13, +8.30] |
| CONSTRUCT | 59.50 | 2.60 |  |

Table B (selected on EmoS-MELD): KOFN k* = 3 -> 56.77; THR tau* = 0.35 -> 57.53; CONSTRUCT beta* = 0.75 -> 59.54 (beta 1.00 -> 59.51)
- CONSTRUCT-beta* minus KOFN* = +2.78 [+1.97, +3.58]
- CONSTRUCT-beta* minus THR* = +2.01 [+1.23, +2.75]

