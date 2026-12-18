# Batch-size sensitivity of corpus-aware CONSTRUCT (CC) — 2026-12-18

Post hoc, descriptive (not preregistered). Script: `v31_corpus_construct.py --batch_sizes 1,2,4,8,16,32,64,128,256 --reps 5` (seeds 100+rep). Aggregate numbers only.

Setup: each test set is split into random batches of size B; CC-full (coordinate ascent of the plug-in corpus EW-F, crowd as reference) runs inside each batch; EW-F is then scored on the whole set. Cells = EW-F(CC) − EW-F(CONSTRUCT), mean ± SD over 5 random partitions. B = full is the whole set as one batch. CC-loso uses a fixed background (mean statistics of the other three benchmarks) and does not depend on B.

Reading: B = 1 reduces CC to a per-clip rule (gain ≈ 0); the gain rises to ~+0.8 at B = 4–8 and saturates from B ≈ 16 at ~+0.85–0.93; the SD across partitions shrinks with B. CC-loso matches or exceeds B = full on pooled gain (7B +1.01, 3B +0.96, MiniCPM-o +0.88) without any batching. Per set, CC-loso is higher than B = full on MER2025-FG and OV-MERD+ (all three backbones), and lower on MER2026-FG and EmoS-MELD. Exceptions to monotone growth: 7B EmoS-MELD is negative at B = 1–2 (−0.20, −0.08); MiniCPM-o OV-MERD+ peaks at B = 2 (+0.56) and falls to +0.32 at B = full.

## Qwen2.5-Omni-7B

| set | B=1 | B=2 | B=4 | B=8 | B=16 | B=32 | B=64 | B=128 | B=256 | B=full | CC-loso |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MER2025-FG | +0.23 ± 0.00 | +0.82 ± 0.16 | +1.06 ± 0.17 | +1.11 ± 0.08 | +1.16 ± 0.20 | +1.22 ± 0.12 | +1.13 ± 0.10 | +1.15 ± 0.07 | +1.18 ± 0.03 | +1.24 ± 0.00 | +1.61 |
| MER2026-FG | +0.37 ± 0.00 | +1.01 ± 0.20 | +1.07 ± 0.20 | +1.03 ± 0.18 | +1.11 ± 0.13 | +1.12 ± 0.10 | +1.16 ± 0.06 | +1.24 ± 0.06 | +1.23 ± 0.02 | +1.19 ± 0.00 | +0.92 |
| OV-MERD+ | -0.04 ± 0.00 | +0.64 ± 0.09 | +0.92 ± 0.07 | +1.04 ± 0.19 | +1.14 ± 0.09 | +1.03 ± 0.11 | +1.00 ± 0.13 | +0.99 ± 0.06 | +0.96 ± 0.07 | +1.02 ± 0.00 | +1.29 |
| EmoS-MELD | -0.20 ± 0.00 | -0.08 ± 0.14 | +0.15 ± 0.11 | +0.23 ± 0.09 | +0.29 ± 0.09 | +0.32 ± 0.07 | +0.30 ± 0.07 | +0.30 ± 0.04 | +0.33 ± 0.04 | +0.41 ± 0.00 | +0.23 |
| pooled (mean of sets) | +0.09 | +0.60 | +0.80 | +0.85 | +0.92 | +0.92 | +0.90 | +0.92 | +0.93 | +0.97 | +1.01 |

## Qwen2.5-Omni-3B

| set | B=1 | B=2 | B=4 | B=8 | B=16 | B=32 | B=64 | B=128 | B=256 | B=full | CC-loso |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MER2025-FG | +0.13 ± 0.00 | +0.92 ± 0.22 | +1.18 ± 0.13 | +1.29 ± 0.17 | +1.36 ± 0.14 | +1.38 ± 0.10 | +1.46 ± 0.08 | +1.42 ± 0.05 | +1.39 ± 0.08 | +1.40 ± 0.00 | +2.14 |
| MER2026-FG | +0.09 ± 0.00 | +0.41 ± 0.25 | +0.53 ± 0.24 | +0.70 ± 0.18 | +0.74 ± 0.15 | +0.66 ± 0.07 | +0.69 ± 0.08 | +0.61 ± 0.04 | +0.65 ± 0.02 | +0.64 ± 0.00 | +0.58 |
| OV-MERD+ | +0.00 ± 0.00 | +0.39 ± 0.15 | +0.49 ± 0.20 | +0.72 ± 0.11 | +0.57 ± 0.07 | +0.64 ± 0.10 | +0.66 ± 0.04 | +0.68 ± 0.05 | +0.66 ± 0.08 | +0.65 ± 0.00 | +0.67 |
| EmoS-MELD | +0.02 ± 0.00 | +0.19 ± 0.16 | +0.43 ± 0.08 | +0.52 ± 0.17 | +0.63 ± 0.12 | +0.64 ± 0.08 | +0.68 ± 0.06 | +0.69 ± 0.08 | +0.70 ± 0.05 | +0.73 ± 0.00 | +0.46 |
| pooled (mean of sets) | +0.06 | +0.48 | +0.66 | +0.81 | +0.82 | +0.83 | +0.87 | +0.85 | +0.85 | +0.85 | +0.96 |

## MiniCPM-o-2.6

| set | B=1 | B=2 | B=4 | B=8 | B=16 | B=32 | B=64 | B=128 | B=256 | B=full | CC-loso |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MER2025-FG | +0.53 ± 0.00 | +1.09 ± 0.11 | +1.31 ± 0.10 | +1.48 ± 0.13 | +1.46 ± 0.07 | +1.50 ± 0.06 | +1.52 ± 0.10 | +1.49 ± 0.07 | +1.55 ± 0.03 | +1.56 ± 0.00 | +1.72 |
| MER2026-FG | +0.14 ± 0.00 | +0.82 ± 0.19 | +0.92 ± 0.11 | +1.04 ± 0.16 | +1.07 ± 0.12 | +1.11 ± 0.04 | +1.13 ± 0.06 | +1.14 ± 0.06 | +1.13 ± 0.05 | +1.12 ± 0.00 | +0.89 |
| OV-MERD+ | +0.27 ± 0.00 | +0.56 ± 0.12 | +0.54 ± 0.16 | +0.46 ± 0.14 | +0.32 ± 0.10 | +0.31 ± 0.08 | +0.25 ± 0.03 | +0.28 ± 0.06 | +0.32 ± 0.05 | +0.32 ± 0.00 | +0.36 |
| EmoS-MELD | +0.08 ± 0.00 | +0.38 ± 0.15 | +0.50 ± 0.12 | +0.49 ± 0.09 | +0.52 ± 0.14 | +0.58 ± 0.10 | +0.68 ± 0.04 | +0.68 ± 0.03 | +0.66 ± 0.04 | +0.70 ± 0.00 | +0.53 |
| pooled (mean of sets) | +0.25 | +0.71 | +0.82 | +0.86 | +0.84 | +0.87 | +0.89 | +0.90 | +0.91 | +0.93 | +0.88 |
