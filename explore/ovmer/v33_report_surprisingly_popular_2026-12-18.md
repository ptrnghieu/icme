# Surprisingly-popular style decoding (exploratory, CPU; v33_surprisingly_popular.py) — 2026-12-18

Exploratory probe (no prereg; not a paper result). Prior of an emotion = its mean support (share of the 16 answers) over the clips of a corpus, unlabeled. 'own' = same test set (transductive), 'loso' = the other three sets. Scores: support (CONSTRUCT's signal), diff = support - prior, lift = support / (prior + 0.02). Decoders: CONSTRUCT; swap = CONSTRUCT's number of emotions, chosen by the SP score; SP-CONSTRUCT(lambda) = CONSTRUCT with a per-word penalty -lambda*prior in the objective. AUROC (diagnostic, uses labels): within (clip, wheel) with both classes, averaged.

| backbone | set | AUROC support | AUROC diff (loso) | CONSTRUCT | swap diff (loso) | SP-CONSTRUCT loso, lambda 0.2 | best lambda on that set (label-informed) |
|---|---|---|---|---|---|---|---|
| 7B | MER2025-FG | 0.751 | 0.708 | 64.67 | 61.31 | 64.03 | 0.1: 64.48 |
| 7B | MER2026-FG | 0.817 | 0.798 | 72.13 | 71.17 | 72.08 | 0.1: 72.18 |
| 7B | OV-MERD+ | 0.781 | 0.755 | 68.52 | 66.12 | 68.27 | 0.2: 68.27 |
| 7B | EmoS-MELD | 0.755 | 0.764 | 59.99 | 59.78 | 59.96 | 0.75: 60.08 |
| 3B | MER2025-FG | 0.758 | 0.710 | 65.25 | 60.58 | 64.22 | 0.1: 64.67 |
| 3B | MER2026-FG | 0.818 | 0.796 | 72.37 | 70.88 | 72.28 | 0.1: 72.36 |
| 3B | OV-MERD+ | 0.779 | 0.761 | 67.65 | 65.06 | 67.20 | 0.1: 67.33 |
| 3B | EmoS-MELD | 0.759 | 0.767 | 59.50 | 59.21 | 59.65 | 0.2: 59.65 |
| MC | MER2025-FG | 0.745 | 0.705 | 62.68 | 57.19 | 61.82 | 0.1: 62.28 |
| MC | MER2026-FG | 0.798 | 0.756 | 69.81 | 65.02 | 69.69 | 0.1: 69.95 |
| MC | OV-MERD+ | 0.730 | 0.717 | 62.13 | 59.05 | 61.51 | 0.1: 61.76 |
| MC | EmoS-MELD | 0.684 | 0.719 | 48.54 | 47.80 | 48.74 | 0.5: 48.85 |

Why it fails (7B; v33_prior_diag.py; labels used only for the diagnostic): the crowd base rate of a group tracks the human base rate (Pearson over 31 wheel-groups: MER2025-FG 0.90, MER2026-FG 0.86, OV-MERD+ 0.82, EmoS-MELD 0.61). Total crowd mass / reference mass: 0.64, 0.75, 0.85, 1.57. Over/under-saying pattern log(crowd/ref) correlates across sets 0.16-0.70 (EmoS-MELD with others 0.16-0.45). Frequent emotions are frequent because they are common in the references, not because the model over-says them; subtracting the prior removes signal. The only set where the crowd over-says (EmoS-MELD) shows a small AUROC gain (+0.008 to +0.035) and EW-F changes within +0.3.
