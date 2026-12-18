# Count vs identity: what the oracle gap is made of (7B; v32_which_labels.py; post hoc, descriptive; aggregate only) — 2026-12-18

Per clip: oracle construction = best subset (<= 6 emotions, emotion = 5-wheel signature) of the crowd pool against the human reference. Support of an emotion = number of the 16 answers that contain it.
- Count oracle: oracle's number of emotions, chosen by support (top-k).
- Identity oracle: CONSTRUCT's number of emotions, chosen with the reference (best subset of that size).

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| CONSTRUCT EW-F | 64.67 | 72.13 | 68.52 | 59.99 |
| Count oracle (right number, by support) | 64.19 | 68.91 | 65.99 | 53.73 |
| Identity oracle (CONSTRUCT's number, right emotions) | 82.96 | 87.63 | 86.61 | 87.42 |
| Oracle construction | 88.74 | 93.27 | 90.66 | 91.56 |
| Share of CONSTRUCT→oracle gap closed by identity | 76% | 73% | 82% | 87% |
| Emotions per clip: oracle / CONSTRUCT | 2.73 / 2.36 | 2.13 / 2.08 | 2.01 / 2.25 | 1.25 / 2.54 |
| Clips where CONSTRUCT = oracle (same emotions) | 8% | 16% | 17% | 9% |
| Oracle emotions: mean support (/16) | 5.3 | 6.9 | 6.6 | 6.8 |
| Oracle emotions with support <= 2 | 41% | 31% | 33% | 31% |
| Oracle emotions with support >= 8 | 28% | 40% | 39% | 41% |
| Oracle emotions outside top-k by support | 48% | 40% | 44% | 60% |
| CONSTRUCT extra emotions per clip (mean support; share >= 8) | 1.17 (6.1; 30%) | 0.93 (6.5; 36%) | 1.21 (6.8; 38%) | 1.85 (7.0; 41%) |
| CONSTRUCT missed oracle emotions per clip (mean support; share <= 2) | 1.54 (2.2; 70%) | 0.99 (2.5; 63%) | 0.97 (2.4; 67%) | 0.56 (2.5; 67%) |

## Frozen vs SFT vs RL crowds on OV-MERD+ (532 clips; a13/trained_sig.py, same functions)

AUROC = support (share of the 16 answers naming a group) as a score for "group is in the reference", unique groups per clip x wheel, five wheels pooled.

| crowd | AUROC | positive rate | CONSTRUCT | identity oracle | oracle construction | extra per clip (share support >= 8) | missed per clip (share support <= 2) |
|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni-7B, frozen | 0.783 | 0.42 | 68.52 | 86.61 | 90.66 | 1.21 (38%) | 0.97 (67%) |
| AffectGPT, SFT (public MER-Caption+ face epoch 35) | 0.754 | 0.42 | 66.03 | 86.62 | 89.54 | 1.51 (49%) | 0.96 (59%) |
| AffectGPT-RL, SFT+RL (released epoch 60) | 0.655 | 0.58 | 68.35 | 74.88 | 80.11 | 0.96 (92%) | 0.25 (37%) |

AffectGPT and AffectGPT-RL use the ovlabel prompt (short label answers), face input and their own architecture; AffectGPT reproduction is below the published number (single answer 60.63 vs 62.52), so this is not a controlled SFT-on-the-same-backbone test.
