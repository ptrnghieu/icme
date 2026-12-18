<!-- v31_corpus_construct.py --betas, post hoc and descriptive, 2026-12-18; CC-full converged in 3-4 sweeps on every set and backbone (cap 10 never reached); aggregate only -->
# Beta grid of corpus-aware CONSTRUCT (7B; v31_corpus_construct.py --betas; post hoc, descriptive; aggregate only)

The corpus objective uses F_beta per wheel instead of the balanced F; EW-F below is always the official metric. A = CONSTRUCT (beta 1, per-clip objective). Best beta per set is selected with the labels of that set (ceiling, as Table B).

## CC-full: EW-F by beta (words per prediction)

| beta | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| A (CONSTRUCT) | 64.67 | 72.13 | 68.52 | 59.99 |
| 0.5 | 60.49 (1.79) | 69.59 (1.59) | 66.23 (1.70) | 59.73 (1.89) |
| 0.75 | 63.68 (2.25) | 71.77 (1.94) | 68.57 (2.07) | 60.17 (2.37) |
| 1 | 65.84 (2.67) | 73.33 (2.33) | 69.57 (2.46) | 60.40 (2.80) |
| 1.25 | 67.14 (3.05) | 74.09 (2.67) | 70.03 (2.81) | 59.93 (3.19) |
| 1.5 | 68.11 (3.38) | 74.35 (2.95) | 70.33 (3.10) | 58.97 (3.52) |
| 1.75 | 68.77 (3.67) | 74.14 (3.20) | 70.47 (3.40) | 58.28 (3.78) |
| 2 | 69.17 (3.89) | 74.03 (3.42) | 70.39 (3.61) | 57.14 (4.03) |
| 2.25 | 69.20 (4.06) | 73.47 (3.61) | 69.91 (3.80) | 56.38 (4.22) |
| 2.5 | 69.15 (4.20) | 73.46 (3.77) | 69.50 (3.91) | 55.71 (4.37) |
| 3 | 68.79 (4.45) | 72.46 (4.05) | 68.53 (4.17) | 54.30 (4.61) |

- best beta per set (label-informed): MER2025-FG 2.25 -> 69.20 (+3.35 vs beta 1, +4.53 vs A); MER2026-FG 1.5 -> 74.35 (+1.01 vs beta 1, +2.22 vs A); OV-MERD+ 1.75 -> 70.47 (+0.89 vs beta 1, +1.95 vs A); EmoS-MELD 1 -> 60.40 (+0.00 vs beta 1, +0.41 vs A)
- beta selected on the other three sets, applied to the held-out one: MER2025-FG 1.25 -> 67.14 (+2.47 vs A); MER2026-FG 1.75 -> 74.14 (+2.01 vs A); OV-MERD+ 1.5 -> 70.33 (+1.82 vs A); EmoS-MELD 2 -> 57.14 (-2.85 vs A)

## CC-loso: EW-F by beta (words per prediction)

| beta | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| A (CONSTRUCT) | 64.67 | 72.13 | 68.52 | 59.99 |
| 0.5 | 59.51 (1.66) | 68.58 (1.45) | 65.05 (1.56) | 59.09 (1.73) |
| 0.75 | 63.53 (2.22) | 71.28 (1.81) | 68.15 (1.99) | 60.27 (2.31) |
| 1 | 66.28 (2.78) | 73.05 (2.28) | 69.80 (2.50) | 60.22 (2.90) |
| 1.25 | 68.00 (3.35) | 74.22 (2.73) | 70.06 (2.95) | 59.26 (3.46) |
| 1.5 | 69.02 (3.83) | 74.05 (3.13) | 70.69 (3.39) | 57.69 (3.91) |
| 1.75 | 69.19 (4.16) | 73.90 (3.50) | 70.04 (3.77) | 56.29 (4.30) |
| 2 | 69.09 (4.43) | 73.30 (3.83) | 69.20 (4.02) | 54.92 (4.55) |
| 2.25 | 68.75 (4.62) | 72.52 (4.07) | 68.25 (4.23) | 53.52 (4.75) |
| 2.5 | 68.40 (4.79) | 71.76 (4.24) | 67.72 (4.40) | 52.23 (4.92) |
| 3 | 67.55 (5.03) | 70.01 (4.62) | 65.46 (4.70) | 50.68 (5.09) |

- best beta per set (label-informed): MER2025-FG 1.75 -> 69.19 (+2.92 vs beta 1, +4.53 vs A); MER2026-FG 1.25 -> 74.22 (+1.18 vs beta 1, +2.09 vs A); OV-MERD+ 1.5 -> 70.69 (+0.89 vs beta 1, +2.17 vs A); EmoS-MELD 0.75 -> 60.27 (+0.06 vs beta 1, +0.29 vs A)
- beta selected on the other three sets, applied to the held-out one: MER2025-FG 1.25 -> 68.00 (+3.33 vs A); MER2026-FG 1.5 -> 74.05 (+1.92 vs A); OV-MERD+ 1.25 -> 70.06 (+1.55 vs A); EmoS-MELD 1.5 -> 57.69 (-2.30 vs A)


# Beta grid of corpus-aware CONSTRUCT (3B; v31_corpus_construct.py --betas; post hoc, descriptive; aggregate only)

The corpus objective uses F_beta per wheel instead of the balanced F; EW-F below is always the official metric. A = CONSTRUCT (beta 1, per-clip objective). Best beta per set is selected with the labels of that set (ceiling, as Table B).

## CC-full: EW-F by beta (words per prediction)

| beta | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| A (CONSTRUCT) | 65.25 | 72.37 | 67.65 | 59.50 |
| 0.5 | 60.50 (1.86) | 69.76 (1.64) | 65.66 (1.75) | 59.27 (1.92) |
| 0.75 | 64.35 (2.37) | 71.75 (2.06) | 67.29 (2.18) | 60.29 (2.45) |
| 1 | 66.62 (2.82) | 73.04 (2.45) | 68.40 (2.57) | 60.25 (2.89) |
| 1.25 | 68.07 (3.23) | 73.62 (2.81) | 69.02 (2.95) | 59.44 (3.29) |
| 1.5 | 68.81 (3.58) | 73.78 (3.14) | 69.18 (3.27) | 58.81 (3.63) |
| 1.75 | 68.88 (3.87) | 73.58 (3.43) | 69.12 (3.55) | 57.97 (3.91) |
| 2 | 69.02 (4.10) | 73.40 (3.68) | 68.52 (3.77) | 57.04 (4.14) |
| 2.25 | 69.04 (4.29) | 72.79 (3.89) | 67.90 (3.96) | 56.14 (4.32) |
| 2.5 | 69.23 (4.43) | 72.09 (4.06) | 67.80 (4.11) | 55.30 (4.48) |
| 3 | 68.50 (4.72) | 71.22 (4.32) | 66.93 (4.36) | 53.75 (4.73) |

- best beta per set (label-informed): MER2025-FG 2.5 -> 69.23 (+2.62 vs beta 1, +3.98 vs A); MER2026-FG 1.5 -> 73.78 (+0.74 vs beta 1, +1.41 vs A); OV-MERD+ 1.5 -> 69.18 (+0.77 vs beta 1, +1.53 vs A); EmoS-MELD 0.75 -> 60.29 (+0.04 vs beta 1, +0.79 vs A)
- beta selected on the other three sets, applied to the held-out one: MER2025-FG 1.25 -> 68.07 (+2.82 vs A); MER2026-FG 1.5 -> 73.78 (+1.41 vs A); OV-MERD+ 1.5 -> 69.18 (+1.53 vs A); EmoS-MELD 1.5 -> 58.81 (-0.69 vs A)

## CC-loso: EW-F by beta (words per prediction)

| beta | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| A (CONSTRUCT) | 65.25 | 72.37 | 67.65 | 59.50 |
| 0.5 | 59.18 (1.68) | 68.46 (1.48) | 64.96 (1.61) | 58.25 (1.72) |
| 0.75 | 64.24 (2.33) | 71.23 (1.93) | 67.21 (2.10) | 60.34 (2.38) |
| 1 | 67.39 (2.99) | 72.95 (2.41) | 68.33 (2.57) | 59.96 (2.97) |
| 1.25 | 68.64 (3.64) | 73.64 (2.88) | 69.24 (3.08) | 59.16 (3.54) |
| 1.5 | 69.00 (4.12) | 73.73 (3.37) | 68.98 (3.56) | 57.65 (4.02) |
| 1.75 | 69.26 (4.47) | 73.02 (3.81) | 68.17 (3.95) | 55.89 (4.38) |
| 2 | 68.67 (4.76) | 72.12 (4.13) | 67.74 (4.21) | 54.34 (4.64) |
| 2.25 | 67.96 (4.98) | 71.28 (4.39) | 66.83 (4.42) | 52.93 (4.85) |
| 2.5 | 67.73 (5.12) | 70.19 (4.60) | 65.97 (4.59) | 51.91 (4.99) |
| 3 | 66.94 (5.29) | 68.59 (4.91) | 64.10 (4.86) | 49.67 (5.22) |

- best beta per set (label-informed): MER2025-FG 1.75 -> 69.26 (+1.87 vs beta 1, +4.01 vs A); MER2026-FG 1.5 -> 73.73 (+0.79 vs beta 1, +1.37 vs A); OV-MERD+ 1.25 -> 69.24 (+0.92 vs beta 1, +1.59 vs A); EmoS-MELD 0.75 -> 60.34 (+0.38 vs beta 1, +0.84 vs A)
- beta selected on the other three sets, applied to the held-out one: MER2025-FG 1.25 -> 68.64 (+3.39 vs A); MER2026-FG 1.25 -> 73.64 (+1.27 vs A); OV-MERD+ 1.25 -> 69.24 (+1.59 vs A); EmoS-MELD 1.5 -> 57.65 (-1.85 vs A)


# Beta grid of corpus-aware CONSTRUCT (MC; v31_corpus_construct.py --betas; post hoc, descriptive; aggregate only)

The corpus objective uses F_beta per wheel instead of the balanced F; EW-F below is always the official metric. A = CONSTRUCT (beta 1, per-clip objective). Best beta per set is selected with the labels of that set (ceiling, as Table B).

## CC-full: EW-F by beta (words per prediction)

| beta | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| A (CONSTRUCT) | 62.68 | 69.81 | 62.13 | 48.54 |
| 0.5 | 59.58 (2.06) | 68.05 (1.97) | 59.29 (1.99) | 47.23 (2.19) |
| 0.75 | 62.42 (2.59) | 69.73 (2.40) | 61.85 (2.46) | 48.65 (2.80) |
| 1 | 64.23 (3.07) | 70.96 (2.84) | 62.45 (2.88) | 49.21 (3.34) |
| 1.25 | 65.29 (3.47) | 71.17 (3.24) | 63.38 (3.27) | 48.90 (3.81) |
| 1.5 | 65.88 (3.82) | 71.31 (3.57) | 63.94 (3.68) | 48.54 (4.18) |
| 1.75 | 66.49 (4.10) | 70.98 (3.83) | 64.00 (3.96) | 47.77 (4.48) |
| 2 | 66.72 (4.32) | 70.38 (4.08) | 63.75 (4.21) | 47.34 (4.74) |
| 2.25 | 66.77 (4.53) | 69.85 (4.29) | 63.78 (4.41) | 46.59 (4.91) |
| 2.5 | 66.56 (4.67) | 68.99 (4.46) | 63.55 (4.55) | 45.96 (5.07) |
| 3 | 66.52 (4.91) | 67.83 (4.74) | 62.55 (4.75) | 44.81 (5.28) |

- best beta per set (label-informed): MER2025-FG 2.25 -> 66.77 (+2.54 vs beta 1, +4.09 vs A); MER2026-FG 1.5 -> 71.31 (+0.35 vs beta 1, +1.50 vs A); OV-MERD+ 1.75 -> 64.00 (+1.55 vs beta 1, +1.87 vs A); EmoS-MELD 1 -> 49.21 (+0.00 vs beta 1, +0.67 vs A)
- beta selected on the other three sets, applied to the held-out one: MER2025-FG 1.5 -> 65.88 (+3.20 vs A); MER2026-FG 1.5 -> 71.31 (+1.50 vs A); OV-MERD+ 1.5 -> 63.94 (+1.81 vs A); EmoS-MELD 1.75 -> 47.77 (-0.77 vs A)

## CC-loso: EW-F by beta (words per prediction)

| beta | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| A (CONSTRUCT) | 62.68 | 69.81 | 62.13 | 48.54 |
| 0.5 | 58.49 (1.87) | 67.10 (1.79) | 57.45 (1.78) | 46.41 (1.97) |
| 0.75 | 61.98 (2.48) | 69.00 (2.22) | 61.44 (2.32) | 48.75 (2.80) |
| 1 | 64.39 (3.12) | 70.70 (2.78) | 62.50 (2.87) | 49.07 (3.62) |
| 1.25 | 65.71 (3.74) | 71.14 (3.31) | 63.63 (3.44) | 48.26 (4.31) |
| 1.5 | 66.48 (4.21) | 71.19 (3.74) | 64.29 (3.98) | 47.00 (4.81) |
| 1.75 | 66.80 (4.59) | 70.10 (4.20) | 63.99 (4.35) | 45.70 (5.14) |
| 2 | 66.51 (4.86) | 69.03 (4.54) | 63.18 (4.64) | 44.82 (5.33) |
| 2.25 | 66.17 (5.03) | 67.83 (4.79) | 62.35 (4.81) | 43.90 (5.43) |
| 2.5 | 65.95 (5.17) | 66.94 (4.96) | 61.76 (4.94) | 43.30 (5.50) |
| 3 | 65.21 (5.33) | 65.50 (5.17) | 60.86 (5.10) | 42.69 (5.60) |

- best beta per set (label-informed): MER2025-FG 1.75 -> 66.80 (+2.40 vs beta 1, +4.12 vs A); MER2026-FG 1.5 -> 71.19 (+0.49 vs beta 1, +1.38 vs A); OV-MERD+ 1.5 -> 64.29 (+1.79 vs beta 1, +2.15 vs A); EmoS-MELD 1 -> 49.07 (+0.00 vs beta 1, +0.53 vs A)
- beta selected on the other three sets, applied to the held-out one: MER2025-FG 1.25 -> 65.71 (+3.03 vs A); MER2026-FG 1.5 -> 71.19 (+1.38 vs A); OV-MERD+ 1.25 -> 63.63 (+1.50 vs A); EmoS-MELD 1.5 -> 47.00 (-1.53 vs A)


