# Tier 7, OV-MERD+
clips 532; with P(yes) 532; labels file labels_S2_X0.jsonl

| row | configuration | EW-F L1 (official corpus metric) | fast metric (check) | mean labels per set |
|---|---|---|---|---|
| M | U2m3 + VF(0.1) [method] | 68.40 | 68.40 | 3.23 |
| A1 | U2m3 | 68.26 | 68.26 | 3.26 |
| A2 | U2m2 + VF(0.1) [m by annotation procedure] | 68.86 | 68.86 | 2.81 |
| A3 | U2m2 | 68.68 | 68.68 | 2.85 |
| A4 | U0 + VF(0.1) | 68.02 | 68.02 | 2.27 |
| A5 | U0 [original CONSTRUCT] | 67.94 | 67.94 | 2.29 |
| GREEDY | GREEDY | 59.84 | 59.84 | 2.18 |

## Paired differences (bootstrap over clips, 2,000 draws) [95% CI]
- M - A1 = +0.14 [-0.15, +0.45]
- M - A2 = -0.46 [-1.23, +0.34]
- M - A3 = -0.28 [-1.05, +0.52]
- M - A4 = +0.38 [-1.05, +1.72]
- M - A5 = +0.46 [-0.95, +1.83]
- M - GREEDY = +8.56 [+6.32, +10.75]
- A2 - A3 = +0.18 [-0.01, +0.39]
- A4 - A5 = +0.08 [-0.05, +0.21]
- A1 - A5 = +0.32 [-1.12, +1.72]
- A1 - GREEDY = +8.42 [+6.22, +10.59]

## Published reference numbers (copied from the papers; not recomputed)
- AffectGPT (SFT, 7B LLM): 62.52
- AffectGPT-R1 (max over epochs scored on test): 68.39
- MER-R1 (last checkpoint): 70.68

## Run facts (label-free)
- Descriptions: notebook 15 (S2 + greedy, Omni-3B fp16, EOS fix), 532/532 clips, 0 failures, 99.9 % of samples ended by themselves.
- Labels: notebook 14 (Qwen2.5-7B-Instruct, vLLM fp16 TP2, official prompt), 532/532, 0.5 % empty samples.
- P(yes): notebook 16, 532/532, 0 failures, 13 clips at reduced resolution (max_pixels 200,704), 14.48 candidates per clip.
- English subtitles, as the official toolkit.

## Descriptive (computed after the pre-registered run; not part of it): corpus precision and recall, level 1
| set (GT labels/clip) | row | EW-F | P | R | labels/set |
|---|---|---|---|---|---|
| OV-MERD+ (3.84) | U0 | 67.94 | 69.12 | 66.86 | 2.29 |
| OV-MERD+ | U2m2 | 68.68 | 64.73 | 73.24 | 2.85 |
| OV-MERD+ | U2m3 | 68.26 | 61.31 | 77.09 | 3.26 |
| OV-MERD+ | U2m3 + VF | 68.40 | 61.67 | 76.88 | 3.23 |
| dev MER2025-FG (6.23) | U0 | 65.05 | 72.61 | 58.91 | 2.53 |
| dev MER2025-FG | U2m2 | 67.89 | 68.75 | 67.06 | 3.20 |
| dev MER2025-FG | U2m3 | 68.90 | 65.73 | 72.40 | 3.73 |
| dev MER2025-FG | U2m3 + VF | 69.10 | 66.23 | 72.25 | 3.69 |

## Reading (PI assessment)
- The tuned components do not transfer to OV-MERD+: U2m3 - U0 = +0.32 [-1.12, +1.72] (dev +3.47 [+2.52, +4.45]);
  VF + 0.14 [-0.15, +0.45] (dev +0.21 [+0.03, +0.39]).
- Mechanism (descriptive table): U2 trades precision for recall. On dev, recall is the bottleneck at U0 (P 72.6 / R 58.9, dense
  GT), so the trade raises F. On OV-MERD+, P and R are already balanced at U0 (69.1 / 66.9), so the trade is about neutral.
  The dev gain of U2 is a label-density effect of MER2025-FG, as anticipated by the two-row rule of plan section 7.
- What stands on OV-MERD+: training-free decoding of a 3B zero-shot model gives 68.40 (method row), +8.56 [+6.32, +10.75] over
  greedy decoding of the same model; equal to AffectGPT-R1 as published (68.39, max over epochs scored on this test set) and
  2.28 below MER-R1 (70.68).
