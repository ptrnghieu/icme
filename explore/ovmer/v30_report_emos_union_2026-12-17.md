<!-- v30_emos_union.py, post hoc and descriptive, 2026-12-17; density as groups per reference averaged over the five wheels; aggregate only -->
# EmoS-MELD with union-of-annotators references (share >= 1/3) vs majority (>= 1/2, used in the paper)

Same 1,931 clips, same answers and decoders; only the rule that turns the three EmoS annotations into a reference changes.

## 7B, EmoS-MELD, reference = majority (>= 2 of 3, used in the paper)
- 1931 clips; 1.31 words, 0.98 groups per reference (mean over five wheels); one group on 74% of clip x wheel
- EW-F: CONSTRUCT 59.99, MBR 59.07, Greedy 54.38; CONSTRUCT - MBR +0.91 [+0.48, +1.36]
- best beta 1.0 -> 59.99 (+0.00 vs beta 1); best tau 0.45 -> 57.74; best k 4 -> 57.40
- settings selected on MER2025-FG (beta 2.25 / tau 0.10 / k 2), minus CONSTRUCT: -3.49 / -4.94 / -4.80
- beta curve: 0.5: 59.03, 0.75: 59.97, 1.0: 59.99, 1.25: 59.40, 1.5: 58.89, 1.75: 58.22, 2.0: 57.35, 2.25: 56.50, 2.5: 55.88, 2.75: 55.02, 3.0: 54.32

## 7B, EmoS-MELD, reference = union (>= 1 of 3)
- 1931 clips; 2.59 words, 1.57 groups per reference (mean over five wheels); one group on 45% of clip x wheel
- EW-F: CONSTRUCT 63.46, MBR 62.14, Greedy 57.26; CONSTRUCT - MBR +1.32 [+0.92, +1.73]
- best beta 1.5 -> 63.98 (+0.51 vs beta 1); best tau 0.2 -> 62.93; best k 3 -> 62.16
- settings selected on MER2025-FG (beta 2.25 / tau 0.10 / k 2), minus CONSTRUCT: -0.34 / -1.54 / -1.58
- beta curve: 0.5: 60.65, 0.75: 62.58, 1.0: 63.47, 1.25: 63.70, 1.5: 63.98, 1.75: 63.85, 2.0: 63.50, 2.25: 63.12, 2.5: 62.80, 2.75: 62.21, 3.0: 61.72

## 3B, EmoS-MELD, reference = majority (>= 2 of 3, used in the paper)
- 1931 clips; 1.31 words, 0.98 groups per reference (mean over five wheels); one group on 74% of clip x wheel
- EW-F: CONSTRUCT 59.50, MBR 58.51, Greedy 54.34; CONSTRUCT - MBR +0.98 [+0.52, +1.45]
- best beta 0.75 -> 59.54 (+0.05 vs beta 1); best tau 0.35 -> 57.53; best k 3 -> 56.77
- settings selected on MER2025-FG (beta 2.25 / tau 0.10 / k 2), minus CONSTRUCT: -3.60 / -5.38 / -5.20
- beta curve: 0.5: 58.92, 0.75: 59.54, 1.0: 59.51, 1.25: 59.31, 1.5: 58.46, 1.75: 57.98, 2.0: 56.77, 2.25: 55.89, 2.5: 55.14, 2.75: 54.28, 3.0: 53.38

## 3B, EmoS-MELD, reference = union (>= 1 of 3)
- 1931 clips; 2.59 words, 1.57 groups per reference (mean over five wheels); one group on 45% of clip x wheel
- EW-F: CONSTRUCT 63.07, MBR 61.70, Greedy 56.49; CONSTRUCT - MBR +1.36 [+0.97, +1.79]
- best beta 1.25 -> 63.64 (+0.57 vs beta 1); best tau 0.25 -> 62.64; best k 3 -> 61.59
- settings selected on MER2025-FG (beta 2.25 / tau 0.10 / k 2), minus CONSTRUCT: -0.67 / -2.23 / -1.99
- beta curve: 0.5: 60.54, 0.75: 62.21, 1.0: 63.07, 1.25: 63.64, 1.5: 63.49, 1.75: 63.38, 2.0: 62.76, 2.25: 62.40, 2.5: 62.03, 2.75: 61.44, 3.0: 60.73
