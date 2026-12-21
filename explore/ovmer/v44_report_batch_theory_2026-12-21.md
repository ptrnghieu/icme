# Batch-level BALANCE, the 2x2 decomposition and the operating point (v44_batch_theory.py; 2026-12-21; first sampling run; aggregate only)

Batch decoder: weights a_w, b_w from the plug-in operating point of the batch (crowd answers as references), fixed-point iteration from BALANCE; 10 random partitions per batch size B (B = 1 once). EW-F on the whole set. lambda_pred = mean_w (P_w / R_w)^2 of BALANCE's predictions against the human references (true operating point); lambda_plugin = same ratio against the crowd (label-free); lambda* = best grid value (v40).

## Qwen2.5-Omni-7B

| set | MBR | select w/ BALANCE objective | Clip-F | BALANCE | batch B=1 | B=8 | B=64 | B=all | range over B | range B>=64 | lambda_pred | lambda_plugin | lambda* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MER2025-FG | 63.03 | 63.35 | 64.67 | 66.91 | 66.65 | 66.56 | 65.98 | 65.92 | 0.97 | 0.07 | 1.29 | 0.69 | 2.0 |
| OV-MERD+ | 68.21 | 68.38 | 68.52 | 69.97 | 69.88 | 69.92 | 69.77 | 69.55 | 0.38 | 0.24 | 0.91 | 0.76 | 1.5 |
| EmoS-MELD | 59.07 | 59.24 | 59.99 | 60.08 | 59.81 | 60.19 | 60.44 | 60.53 | 0.72 | 0.08 | 0.43 | 0.71 | 0.8 |
| MER2026-FG | 70.98 | 71.47 | 72.13 | 73.50 | 73.86 | 73.42 | 73.23 | 73.27 | 0.65 | 0.05 | 1.16 | 0.83 | 1.5 |

## MiniCPM-o-2.6

| set | MBR | select w/ BALANCE objective | Clip-F | BALANCE | batch B=1 | B=8 | B=64 | B=all | range over B | range B>=64 | lambda_pred | lambda_plugin | lambda* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MER2026-FG | 67.46 | 67.82 | 69.81 | 71.13 | 71.12 | 70.99 | 70.84 | 70.75 | 0.38 | 0.09 | 0.98 | 0.75 | 1.25 |
| MER2025-FG | 60.75 | 61.94 | 62.68 | 65.52 | 65.16 | 65.01 | 64.45 | 64.25 | 1.24 | 0.23 | 1.20 | 0.65 | 2.0 |
| OV-MERD+ | 60.35 | 60.68 | 62.13 | 63.07 | 63.37 | 62.82 | 62.51 | 62.35 | 1.02 | 0.16 | 0.82 | 0.71 | 1.5 |
| EmoS-MELD | 47.63 | 47.46 | 48.54 | 48.85 | 48.45 | 49.05 | 49.25 | 49.23 | 0.86 | 0.09 | 0.29 | 0.53 | 0.8 |

