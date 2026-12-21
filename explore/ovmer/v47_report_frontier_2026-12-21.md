<!-- v47_frontier.py + v47_analyze.py, descriptive, 2026-12-21; run 1 of each backbone; aggregate only -->
# EW-F versus words per prediction for every decoder with a label-count knob

Each curve sweeps its own knob (BALANCE lambda, Clip-F beta, Agent-MER k, MultiMER tau, Top-k k); labels only score the points. 'At BALANCE's words': each curve linearly interpolated at the words per prediction of BALANCE (lambda 1); '-' = outside the curve's range. 'Mean gap': mean of BALANCE minus the curve over their common word range (200-point grid); 'share': fraction of that range where BALANCE is higher. 'Best': the highest point of the curve (selected with the set's labels).

## Qwen2.5-Omni-7B

### MER2025-FG (n = 1000; BALANCE lambda 1: 66.91 at 2.85 words; MBR 63.03 at 2.69; Greedy 54.62 at 2.42)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 66.91 | +0.00 | +0.00 | 0% | 1.66-4.31 | 69.29 (3.70) |
| Clip-F (beta) | 67.23 | -0.31 | -0.04 | 44% | 1.73-4.04 | 69.09 (3.74) |
| Agent-MER k-of-N (k; Majority = 8) | 59.68 | +7.23 | +6.90 | 100% | 1.00-18.28 | 67.94 (7.33) |
| MultiMER (tau; 3-6 words) | - | - | +2.47 | 100% | 3.00-5.82 | 67.84 (5.34) |
| Top-k (k) | 60.90 | +6.01 | +5.75 | 100% | 1.00-7.97 | 67.49 (7.97) |

### MER2026-FG (n = 997; BALANCE lambda 1: 73.50 at 2.37 words; MBR 70.98 at 2.55; Greedy 62.46 at 2.35)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 73.50 | -0.00 | +0.00 | 0% | 1.48-3.85 | 74.40 (2.78) |
| Clip-F (beta) | 73.33 | +0.17 | +0.37 | 100% | 1.60-3.56 | 74.24 (2.94) |
| Agent-MER k-of-N (k; Majority = 8) | 66.59 | +6.91 | +5.64 | 100% | 1.00-15.62 | 73.42 (4.33) |
| MultiMER (tau; 3-6 words) | - | - | -1.36 | 0% | 3.00-5.72 | 75.21 (3.83) |
| Top-k (k) | 68.48 | +5.02 | +3.92 | 99% | 1.00-7.93 | 73.28 (5.00) |

### OV-MERD+ (n = 532; BALANCE lambda 1: 69.97 at 2.56 words; MBR 68.21 at 2.54; Greedy 61.89 at 2.30)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 69.97 | -0.00 | +0.00 | 0% | 1.57-3.92 | 70.99 (2.97) |
| Clip-F (beta) | 69.42 | +0.55 | +0.56 | 96% | 1.67-3.72 | 70.26 (2.95) |
| Agent-MER k-of-N (k; Majority = 8) | 64.23 | +5.74 | +4.84 | 100% | 1.00-16.14 | 68.20 (4.24) |
| MultiMER (tau; 3-6 words) | - | - | +1.61 | 96% | 3.00-5.67 | 68.70 (3.48) |
| Top-k (k) | 65.16 | +4.80 | +4.19 | 100% | 1.00-7.92 | 67.76 (5.99) |

### EmoS-MELD (n = 1931; BALANCE lambda 1: 60.08 at 2.95 words; MBR 59.07 at 2.73; Greedy 54.38 at 2.45)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 60.08 | +0.00 | +0.00 | 0% | 1.75-4.35 | 60.53 (2.70) |
| Clip-F (beta) | 59.22 | +0.86 | +0.57 | 100% | 1.80-4.22 | 59.99 (2.54) |
| Agent-MER k-of-N (k; Majority = 8) | 57.21 | +2.87 | +2.04 | 78% | 1.00-18.33 | 57.40 (3.04) |
| MultiMER (tau; 3-6 words) | - | - | -0.11 | 52% | 3.00-5.85 | 57.74 (3.37) |
| Top-k (k) | 57.32 | +2.76 | +1.81 | 79% | 1.00-7.96 | 57.37 (3.00) |

## MiniCPM-o-2.6

### MER2025-FG (n = 1000; BALANCE lambda 1: 65.52 at 3.31 words; MBR 60.75 at 3.15; Greedy 50.72 at 2.89)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 65.52 | +0.00 | +0.00 | 0% | 1.95-4.77 | 67.17 (4.17) |
| Clip-F (beta) | 64.70 | +0.82 | +0.76 | 100% | 2.01-4.52 | 66.20 (3.89) |
| Agent-MER k-of-N (k; Majority = 8) | 52.78 | +12.74 | +12.06 | 100% | 1.00-22.13 | 64.60 (9.29) |
| MultiMER (tau; 3-6 words) | 61.59 | +3.93 | +3.40 | 100% | 3.00-5.97 | 64.89 (5.68) |
| Top-k (k) | 55.40 | +10.12 | +9.48 | 100% | 1.00-8.00 | 64.87 (8.00) |

### MER2026-FG (n = 997; BALANCE lambda 1: 71.13 at 2.97 words; MBR 67.46 at 3.04; Greedy 57.64 at 2.83)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 71.13 | +0.00 | +0.00 | 0% | 1.86-4.50 | 71.41 (3.24) |
| Clip-F (beta) | 70.47 | +0.66 | +0.62 | 100% | 2.01-4.25 | 70.68 (3.42) |
| Agent-MER k-of-N (k; Majority = 8) | 59.45 | +11.68 | +9.87 | 100% | 1.00-19.26 | 67.26 (8.91) |
| MultiMER (tau; 3-6 words) | - | - | -0.46 | 45% | 3.00-5.93 | 70.80 (4.23) |
| Top-k (k) | 62.40 | +8.73 | +7.39 | 100% | 1.00-7.99 | 68.57 (6.99) |

### OV-MERD+ (n = 532; BALANCE lambda 1: 63.07 at 3.05 words; MBR 60.35 at 3.05; Greedy 53.61 at 2.77)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 63.07 | -0.00 | +0.00 | 0% | 1.86-4.46 | 64.35 (3.59) |
| Clip-F (beta) | 62.97 | +0.10 | +0.61 | 80% | 1.95-4.34 | 63.15 (3.25) |
| Agent-MER k-of-N (k; Majority = 8) | 52.99 | +10.08 | +9.40 | 100% | 1.00-20.86 | 62.08 (8.94) |
| MultiMER (tau; 3-6 words) | 59.82 | +3.25 | +2.70 | 100% | 3.00-5.93 | 61.80 (5.13) |
| Top-k (k) | 56.46 | +6.61 | +6.43 | 100% | 1.00-8.00 | 61.95 (7.00) |

### EmoS-MELD (n = 1932; BALANCE lambda 1: 48.85 at 3.75 words; MBR 47.63 at 3.35; Greedy 40.80 at 2.96)

| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |
|---|---|---|---|---|---|---|
| BALANCE (lambda) | 48.85 | +0.00 | +0.00 | 0% | 2.02-5.06 | 49.27 (3.46) |
| Clip-F (beta) | 48.10 | +0.75 | +0.39 | 77% | 2.14-5.01 | 48.54 (2.90) |
| Agent-MER k-of-N (k; Majority = 8) | 43.32 | +5.53 | +5.20 | 94% | 1.00-26.12 | 45.45 (5.24) |
| MultiMER (tau; 3-6 words) | 45.51 | +3.34 | +2.29 | 86% | 3.00-5.99 | 45.58 (4.46) |
| Top-k (k) | 44.60 | +4.26 | +4.04 | 90% | 1.00-8.00 | 45.66 (5.00) |

