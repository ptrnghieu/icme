# Author response

## General response

We thank the reviewers for checking the proofs, the tables and Figure 4 so closely. All new numbers below come from the sampled answers already used in the paper; no model was run again. Omni values in G1 average three sampling runs, as in Table 1; the other analyses use the first run unless stated. Brackets are paired 95% bootstrap intervals over clips. OV is OV-MERD+.

**G1. What the shared rate contributes by itself.** The exact maximizer of J uses no labels and no fixed rate: one rate per wheel, shared by all clips, follows from Proposition 1 (0.76 to 0.87 on average over wheels). We scored it with EW-F against the human references.

| | MER25, Omni | MER26, Omni | OV, Omni | MER25, MiniCPM | MER26, MiniCPM | OV, MiniCPM |
|---|---|---|---|---|---|---|
| CLIP-F (Table 1) | 64.78 | 72.53 | 68.94 | 62.68 | 69.81 | 62.13 |
| Maximizer of J | 66.22 | 73.68 | 69.88 | 64.16 | 70.74 | 62.35 |
| BALANCE (Table 1) | 67.31 | 73.90 | 70.07 | 65.52 | 71.13 | 63.07 |
| Maximizer of J minus CLIP-F | +1.44 [1.03, 1.89] | +1.15 [0.73, 1.57] | +0.94 [0.51, 1.39] | +1.48 [0.81, 2.15] | +0.93 [0.35, 1.55] | +0.21 [−0.52, 0.93] |
| BALANCE minus maximizer of J | +1.09 [0.82, 1.36] | +0.22 [0.04, 0.42] | +0.19 [−0.11, 0.50] | +1.36 [0.95, 1.83] | +0.39 [−0.01, 0.82] | +0.72 [0.08, 1.42] |

The shared rate alone therefore gives 1.2 of the 1.7 points with Omni and 0.9 of the 1.7 points with MiniCPM; equal weights add the rest. With exhaustive search for CLIP-F as well, the first row of differences averages 1.1 and 0.8. On J itself, CLIP-F loses 0.5 to 0.9 points and BALANCE 0.06 to 0.34.

The shared rate works by changing how many emotions each clip receives: the maximizer of J names 1.65 to 1.94 groups per wheel, CLIP-F 1.50 to 1.77. We agree that a CLIP-F whose recall weight is raised until it names as many groups as BALANCE performs on par, as Table 13 shows, and that no label-free argument sets that weight. We will add the table above, move the comparison with transferred hyperparameters (0.12 [−0.09, 0.32] and 0.83 [0.47, 1.20]) from Appendix C.1 to §4.2, and state in the contributions and the conclusion that the gain over CLIP-F comes from larger predictions, which the shared rate produces without labels.

## Response to Reviewer 1

**W1, the cause named in the abstract.** We ran the count-matched analysis that you propose, and its complement. *Count only* multiplies the support by one constant so that the mean number of groups equals the mean reference size of the other folds; the ranking and the relative support stay as sampled. *Spread only* applies the calibration of §5.3 and rescales it to the original mean number. Averages over the three benchmarks, Omni / MiniCPM, first run, exhaustive search for both decoders:

| Support | Best rate | BALANCE minus CLIP-F | Gain of CLIP-F |
|---|---|---|---|
| As sampled | 1.87 / 1.61 | 1.78 / 1.67 | |
| Count only | 1.92 / 1.55 | 0.25 / 0.28 | 1.55 / 1.25 |
| Spread only | 0.66 / 0.69 | −0.58 / 0.01 | 2.65 / 1.74 |
| Both (as in the paper) | 0.87 / 0.90 | 0.06 / 0.58 | 2.85 / 1.95 |

You are right on the point that matters. Correcting the count is enough to make CLIP-F predict about as many groups as the references and to close most of its gap to BALANCE, but so is correcting the spread, so "mainly because sampled answers name fewer" singles out one of two sufficient causes. And the count does not explain the recall-favouring rates: with the count corrected, the best rate stays at 1.9 and 1.6; it falls below one only when the spread is corrected. The sentence in the conclusion that attributes these rates to the smaller number of emotions is therefore wrong, and we will correct it. In the abstract, §5.3 and §6 the cause will be stated as understated support for less prominent emotions, and the table above will be added with a discussion of the offset in Figure 4(c) and 4(f).

**W2, matched size.** Please see G1. We will replace "on par" by the numbers of Table 13, including the significant difference in each direction.

**W3, constant size.** Four words for every clip, chosen with labels, is the best constant on average. BALANCE minus this constant is −0.78 [−1.47, −0.12], +0.85 [0.02, 1.55] and +2.01 [0.96, 3.11] with Omni, and +0.51 [−0.02, 1.05], +1.68 [1.09, 2.24] and +0.76 [0.11, 1.44] with MiniCPM (MER25, MER26, OV). BALANCE reaches this with 2.6 and 3.1 words. We will report these intervals next to the equal-size contrast, in both units.

**W4, missing scores.** BALANCE was not evaluated on the answers of AffectGPT or on those of the short-answer prompt. The answers exist, and we will report both values whatever they are. We draw no conclusion from these two settings in the meantime.

**W5, W7, W8.** We agree. §4.2 will give the pattern per benchmark for MultiMER and the averages on the two benchmarks not used to fix the settings (1.3 and 1.1 points over CLIP-F, 2.5 and 3.2 over MBR). §3.4 will name the symmetric range that Proposition 3 assumes.

**W6, single run.** The main text will say that the intervals for MiniCPM-o-2.6 cover clips and not sampling, and we will add two runs.

**W9, reference density.** Within each benchmark, five-fold cross-validation of the same regression gives an R² of 0.02 to 0.12; the rank correlation between the groups per answer and the reference size is 0.17 to 0.34. The answers thus carry a weak signal about which clips have larger references, and we will write this instead of "do not reveal".

**Questions 3 and 4.** Groups per wheel of CLIP-F: 1.71, 1.50 and 1.66 with Omni, 1.77, 1.65 and 1.74 with MiniCPM as sampled; 2.58, 1.84 and 2.05, and 2.67, 1.87 and 2.23, after calibration (first run). We will add the first set to Table 14.

## Response to Reviewer 2

**W1, source of the gain.** Please see G1. The shared rate has a measurable effect without labels: the exact maximizer of J exceeds CLIP-F by 0.9 to 1.4 points on the main backbone, with all intervals above zero. We agree that the effect acts through the number of emotions and that a CLIP-F with a suitable recall weight matches it. §4.2, the introduction and the conclusion will say both.

**W2, missing BALANCE scores.** BALANCE was not evaluated on the 16 answers of AffectGPT or on those of the short-answer prompt; only MBR and CLIP-F were. We will report both values, with intervals against CLIP-F, whatever the outcome, and adjust the statements on trained models to it. For AffectGPT-RL, where BALANCE was evaluated, we will add the interval against CLIP-F.

**W3, "on par".** The abstract and the conclusion will use the wording of §4.2 ("approaching") and name the 16 answers per clip, and §4.2 will give the cost ratio.

**W4, Group Top-k.** Your reading is correct. Group Top-k ranks words by the support of their groups and merges only words that share their groups on all five wheels, so near-synonyms fill the slots: it covers 1.0 to 1.1 groups per wheel, against 1.2 to 1.4 for word-level Top-k and 1.7 to 2.2 for BALANCE. Better evidence helps only if the decision accounts for overlap between words, which expected precision and recall do. We will say so in §4.2.

**W5, single observer.** We agree and will present this as a hypothesis next to the annotation pipeline (merged system outputs, the two-annotator rule, LLM extraction), and state in the main text how the references were made.

**W6, set-valued prediction.** We will read and discuss the two works that you name in §2. The differences that you list (a corpus-level metric, sampled answers in place of class probabilities, references with several elements) are the ones that we see.

**W7, vocabulary.** We will state in §4.1 that BALANCE returns words of the official mapping, that 11 to 24% of the reference words lie outside it, and that conclusions on the number of emotions concern wheel groups.

**Question 3.** At matched size the two decoders are on par on the main backbone. The value of the shared rate is that it reaches this size without labels.

## Response to Reviewer 3

**W1, mixtures and alternatives.** We split the pairs of groups that BALANCE predicts by their presence in the reference:

| Reference contains | MER25, Omni | MER26, Omni | OV, Omni | MER25, MiniCPM | MER26, MiniCPM | OV, MiniCPM |
|---|---|---|---|---|---|---|
| Both groups | 28% | 23% | 19% | 28% | 21% | 16% |
| Exactly one | 51% | 53% | 53% | 51% | 55% | 54% |
| Neither | 21% | 24% | 28% | 20% | 24% | 29% |

About half of the pairs contain one supported group and 20 to 29% none, so "alternatives" covers two different cases. We will add the table, write that co-occurrence predicts joint presence in the reference, and state that a genuine mixture would need labels per annotator or an explicit question to annotators.

**W2, single observer.** We agree. The observer explanation will be a hypothesis beside the annotation pipeline, the construction of the references will be described in the main text, and we will say that the gap depends on the annotation protocol.

**W3, unit of counting.** We will define the unit in §3.1 (groups per wheel for the analysis, words for the output). CLIP-F names 1.71, 1.50 and 1.66 groups per wheel with Omni and 1.77, 1.65 and 1.74 with MiniCPM; these values will join Table 14. You are right that on OV-MERD+ BALANCE names more groups than the references and that the number that maximizes EW-F is not the number that annotators name. We will say both.

**W4, failure modes.** We will connect the two results (the longest predictions occur on the least consistent clips, where 41 to 53% of the groups are correct), recommend showing the support with every predicted emotion, and name anchoring of annotators and misattribution to filmed people as risks.

**W5, missing scores.** BALANCE was not evaluated in these two settings. We will report both values whatever they are, and give the cost ratio in §4.2.

**W6, scope.** The Limitations will name the translated subtitles, the English emotion vocabulary and the acted expression.

**Question 3.** Yes. On the clip-level F-score BALANCE loses at most 0.2 points to CLIP-F and is ahead on average; we will move this to the main text.

**Question 4.** The analysis of calibration uses exhaustive search and independent groups for both decoders. Its difference before calibration is 1.62 and 1.67 points, slightly below the averages of Table 1, which explains 0.25 and 0.58 instead of 0.31 and 0.61.

**Question 5.** The terms allow academic research and forbid redistribution of the data. Published work on these benchmarks shows single examples of this kind. We will confirm the example with the organizers before publication or replace it.
