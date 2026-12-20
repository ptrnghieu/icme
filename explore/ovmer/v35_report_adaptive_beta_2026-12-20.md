# Adaptive-beta CONSTRUCT: exploratory CPU probe (v35_adaptive_beta.py; 2026-12-20)

Exploratory (no prereg, not a paper result). Omni-7B, notebook 40 runs 2 and 3 (seeds 2000, 3000), references from the notebook items files. Gains are EW-F minus CONSTRUCT (beta 1) on the same run.
- A1: beta from the declared reference density (mean groups per reference), linear fit on the other three sets; A2: same plus the MER2025-FG thinning points (7B run 1).
- B (beta_D = 1): beta_i = exp(alpha * z_i), z_i = crowd entropy z-scored within the set (label-free), alpha in {-1..1} chosen on the other three sets.
- C: CC (corpus objective, beta 1) minus CONSTRUCT-beta at the same mean set size (linear interpolation on the beta grid); extra words of CC per crowd-entropy quintile.

## Run O7r2 (seed 2000)

| set | density | beta* | beta* gain (label-informed) | A1 beta / gain | A2 beta / gain | B alpha / gain | CC gain | CC - same-size CONSTRUCT-beta | CC extra words, entropy quintiles 1-5 |
|---|---|---|---|---|---|---|---|---|---|
| MER2025-FG | 2.19 | 2.25 | +4.56 | 2.125 / +4.33 | 2.125 / +4.33 | 0.5 / +1.90 | +1.47 | -0.52 (beta 1.24) | -0.05, -0.10, +0.03, +0.37, +1.14 |
| OV-MERD+ | 1.66 | 1.5 | +1.58 | 1.75 / +1.39 | 1.875 / +1.37 | 0.5 / +1.60 | +1.10 | -0.07 (beta 1.22) | -0.02, -0.08, +0.05, +0.23, +1.05 |
| MER2026-FG | 1.74 | 1.875 | +1.86 | 1.75 / +1.60 | 1.875 / +1.86 | 1.0 / +0.35 | +1.05 | +0.26 (beta 1.22) | -0.03, -0.05, +0.05, +0.18, +0.92 |
| EmoS-MELD | 0.98 | 1.0 | +0.00 | 0.75 / -0.34 | 1.5 / -1.29 | 1.0 / +0.67 | +0.50 | +1.00 (beta 1.22) | -0.07, -0.06, +0.05, +0.37, +1.05 |

Mean gain over the four sets: beta* +2.00; A1 +1.75; A2 +1.57; B +1.13; CC +1.03

## Run O7r3 (seed 3000)

| set | density | beta* | beta* gain (label-informed) | A1 beta / gain | A2 beta / gain | B alpha / gain | CC gain | CC - same-size CONSTRUCT-beta | CC extra words, entropy quintiles 1-5 |
|---|---|---|---|---|---|---|---|---|---|
| MER2025-FG | 2.19 | 2.5 | +4.34 | 2.75 / +4.06 | 2.75 / +4.06 | 1.0 / +1.66 | +1.13 | -0.54 (beta 1.26) | -0.08, -0.01, +0.05, +0.40, +1.07 |
| OV-MERD+ | 1.66 | 1.875 | +1.16 | 1.75 / +1.03 | 1.875 / +1.16 | 0.5 / +0.65 | +0.44 | +0.16 (beta 1.25) | -0.01, -0.09, -0.07, +0.35, +1.04 |
| MER2026-FG | 1.74 | 2.0 | +2.04 | 1.875 / +1.96 | 2.0 / +2.04 | 1.0 / +0.59 | +1.03 | +0.17 (beta 1.24) | -0.06, -0.07, +0.13, +0.33, +0.86 |
| EmoS-MELD | 0.98 | 0.75 | +0.03 | 1.125 / -0.10 | 1.5 / -1.24 | 1.0 / +0.54 | +0.44 | +0.73 (beta 1.20) | -0.08, -0.05, +0.05, +0.33, +1.06 |

Mean gain over the four sets: beta* +1.90; A1 +1.74; A2 +1.51; B +0.86; CC +0.76


## Decision (user, 2026-12-20)
A1 and A2 use the declared reference density of the evaluated set, i.e. annotation information of the target set: **not valid** for a label-free decoder (user decision). Only B (clip-level beta from crowd entropy, z-scored within the pool, alpha set without target labels) and CC remain as label-free adaptive variants.
