<!-- v20_score.py --parts mc,cells (2026-12-12); aggregate only. Prereg: ideas/F1_prereg4_2026-12-12.md (amendment A2). -->
# Prereg 4 (MiniCPM-o-2.6) and prereg 5 (AffectGPT-matched prompt): scores (v20_score.py)

## MiniCPM-o-2.6, MER2025-FG (1000 clips; 6.23 words/reference; 2.95 words/answer)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 50.72 | 2.89 | +11.96 [+10.43, +13.56] |
| MBR | 60.75 | 3.15 | +1.93 [+1.31, +2.57] |
| USC-text | 51.15 | 2.96 | +11.53 [+9.83, +13.05] |
| USC-self | 50.34 | 2.98 | +12.34 [+10.80, +13.81] |
| TOPK | 52.97 | 2.89 | +9.71 [+8.47, +10.90] |
| VOTE | 37.55 | 1.13 | +25.13 [+23.37, +26.84] |
| CONSTRUCT | 62.68 | 2.79 |  |

Table B: k* 2 -> 64.60; tau* 0.1 -> 64.89; beta* 2.25 -> 66.33
- CONSTRUCT-beta* minus KOFN* = +1.73 [+1.11, +2.40]
- CONSTRUCT-beta* minus THR* = +1.44 [+0.75, +2.17]

## MiniCPM-o-2.6, MER2026-FG (997 clips; 5.07 words/reference; 2.84 words/answer)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 57.64 | 2.83 | +12.17 [+10.37, +13.92] |
| MBR | 67.46 | 3.04 | +2.35 [+1.65, +3.08] |
| USC-text | 56.51 | 2.86 | +13.30 [+11.59, +15.09] |
| USC-self | 54.57 | 2.86 | +15.24 [+13.55, +16.98] |
| TOPK | 59.95 | 2.71 | +9.86 [+8.54, +11.31] |
| VOTE | 46.65 | 1.22 | +23.16 [+21.17, +25.09] |
| CONSTRUCT | 69.81 | 2.62 |  |

Table B: k* 2 -> 67.26; tau* 0.25 -> 70.80; beta* 1.75 -> 70.68
- CONSTRUCT-beta* minus KOFN* = +3.42 [+2.74, +4.16]
- CONSTRUCT-beta* minus THR* = -0.12 [-1.04, +0.85]

## MiniCPM-o-2.6, OV-MERD+ (532 clips; 3.84 words/reference; 2.88 words/answer)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 53.61 | 2.77 | +8.52 [+6.31, +10.67] |
| MBR | 60.35 | 3.05 | +1.78 [+1.13, +2.45] |
| USC-text | 49.87 | 2.89 | +12.27 [+10.02, +14.50] |
| USC-self | 50.14 | 2.81 | +11.99 [+9.74, +14.29] |
| TOPK | 55.08 | 2.75 | +7.06 [+5.64, +8.61] |
| VOTE | 41.68 | 1.14 | +20.45 [+18.03, +22.76] |
| CONSTRUCT | 62.13 | 2.64 |  |

Table B: k* 2 -> 62.08; tau* 0.15 -> 61.80; beta* 1.5 -> 63.15
- CONSTRUCT-beta* minus KOFN* = +1.07 [-0.04, +2.11]
- CONSTRUCT-beta* minus THR* = +1.35 [+0.10, +2.57]

## MiniCPM-o-2.6, EmoS-MELD (1932 clips; 1.31 words/reference; 3.11 words/answer)

| row | EW-F | words | CONSTRUCT minus row [95% CI] |
|---|---|---|---|
| GREEDY | 40.80 | 2.96 | +7.74 [+6.51, +9.07] |
| MBR | 47.63 | 3.35 | +0.91 [+0.37, +1.42] |
| USC-text | 42.53 | 3.17 | +6.01 [+4.90, +7.14] |
| TOPK | 43.31 | 3.18 | +5.22 [+4.46, +6.00] |
| VOTE | 30.63 | 1.09 | +17.91 [+16.68, +19.16] |
| CONSTRUCT | 48.54 | 3.09 |  |
| USC-self | pending (file does not cover all clips) | | |

Table B: k* 3 -> 45.45; tau* 0.3 -> 45.58; beta* 1.0 -> 48.54
- CONSTRUCT-beta* minus KOFN* = +3.09 [+2.42, +3.78]
- CONSTRUCT-beta* minus THR* = +2.96 [+2.28, +3.65]

## Decisions (prereg 4 section 4)

- D14 (CONSTRUCT - Greedy > 0 on each set): MER2025-FG +11.96 [+10.43, +13.56]; MER2026-FG +12.17 [+10.37, +13.92]; OV-MERD+ +8.52 [+6.31, +10.67]; EmoS-MELD +7.74 [+6.51, +9.07] -> HOLDS
- D15: CONSTRUCT - MBR, pooled over 4 sets = +1.74 [+1.41, +2.07] -> HOLDS
- D16 (text): CONSTRUCT - USC-text, pooled over 4 sets = +10.77 [+9.84, +11.66] -> HOLDS
- D16 (self): pending (3/4 sets complete)


## A+T / V+T cells on OV-MERD+ (descriptive, prereg 4 R-b, R-c)

| condition | CONSTRUCT [95% CI] | Greedy | MBR |
|---|---|---|---|
| Omni-7B A+T | 62.59 [59.94, 65.20] | 54.72 | 61.51 |
| Omni-7B V+T | 67.86 [65.27, 70.24] | 61.21 | 67.15 |
| MiniCPM-o A+T | 61.30 [58.56, 63.81] | 49.43 | 60.42 |
| MiniCPM-o V+T | 59.75 [57.07, 62.10] | 51.47 | 57.95 |

## D16 (USC-self), scored 2026-12-13 after the complete USC-self run on EmoS-MELD (amendment A2)
| set | CONSTRUCT | USC-self | difference [95% CI] |
|---|---|---|---|
| MER2025-FG | 62.68 | 50.34 | +12.34 [+10.80, +13.81] |
| MER2026-FG | 69.81 | 54.57 | +15.24 [+13.55, +16.98] |
| OV-MERD+ | 62.13 | 50.14 | +11.99 [+9.74, +14.29] |
| EmoS-MELD | 48.54 | 39.18 | +9.35 [+8.10, +10.52] |

- D16 (self): CONSTRUCT - USC-self, pooled over 4 sets = +12.23 [+11.32, +13.10] -> HOLDS. USC-self picks Response 1 on 1,870 of 1,932 EmoS-MELD clips.
