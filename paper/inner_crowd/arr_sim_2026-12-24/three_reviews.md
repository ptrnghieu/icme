# Ba bản review ARR (mô phỏng, PDF 19 trang, 2026-12-24)

# Reviewer 1 (lý thuyết quyết định, thống kê)

## Scores

Reviewer Confidence: 4
Soundness: 3.5
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: the propositions are correct, the label-free comparison is well isolated and carries paired intervals, and two untouched benchmarks confirm the result, so the main claims are supported. It stops at 3.5 because the causal statement in the abstract goes beyond what the calibration test can show and does not fit well with Figure 4(c) and 4(f) (W1), and because a few contrasts need fuller reporting (W2, W3, W4, W6). Excitement: separating the metric from the evidence is a clear idea, and the analysis of support is instructive. The theory adapts known linearization results, and at matched size the shared rate shows no measurable benefit on the main backbone (W2). Overall Assessment: this is a careful, honest and useful paper with a simple decoder that others can apply directly. The overreach in W1, the modest gain over the best constant size (W3) and the smaller lead on the untouched benchmarks (W7) keep it at borderline conference. Reproducibility: prompts, grids, seeds policy, model versions and search details are given, and code is announced. The missing scores in W4, the single run for the second family (W6) and data that must be requested from the organisers leave some variation.
Limitations and Societal Impact: The limitations section names the metric, the language and source of the clips, the two model families and the dependence on reference density. The ethics section says that labels describe perceived emotion, that the decoders are not meant for decisions about individuals, and that uncertain predictions can go to human review. This is adequate. It would be stronger if it added that the second model family has one sampling run and that the explanation for the preferred rates is only partly identified (W1).
What would raise or lower the Overall Assessment: It would rise to 4 if the causal claim were narrowed or backed by a count-matched analysis (W1), and if §4.2 reported the transferred comparison and the best constant size with intervals (W2, W3). It would fall to 3 if the missing scores in W4 showed that BALANCE loses to CLIP-F or MBR on the trained model or with the short-answer prompt and this were left undiscussed. It would also fall if further MiniCPM-o-2.6 runs removed the advantage over CLIP-F on OV-MERD+ (W6). W5, W7, W8 and W9 are wording or reporting fixes and do not move the score alone.

## Review

The paper treats the number of emotions in an open-vocabulary prediction as a decision under a corpus-level F-score. It derives a stationarity condition with one precision/recall exchange rate for all clips, fixes that rate at one, and evaluates the resulting decoder on 16 sampled answers per clip. The benchmarks are three human-verified test sets, with two model families plus a smaller backbone. The design answers the question asked. Decoders share the same samples and scorer, the closest competitor shares the candidate words, and the main contrasts carry paired intervals.

I checked the mathematics step by step. Lemma 1, both directions of Proposition 1, Lemma 2, Proposition 2 and the share formula of Proposition 3 are correct. I also tested Proposition 1, its remainder term and the Proposition 3 share on 400 small random problems by enumeration and found no violation. The 1/n term holds for average precision and recall bounded away from zero. The converse is written for one wheel only. With five wheels the condition involves one rate per wheel, not one number, but the paper handles this numerically: the upper bound on J* agrees with the best value found to within 0.002 points. The worked examples (the 0.6 rate, the one-third and one-eighth thresholds, the 2,509 sets, the 0.4-point bound) are right.

My reservations concern how some analysis results are worded, one causal statement in the abstract, and a few missing or under-reported contrasts. The headline comparison with label-free decoders stands. I set aside any consideration of length, as instructed.

### S1: The theory is correct, and its approximations are measured
The tangent-plane argument is short and valid. The gap between the per-clip rule and the joint optimum is computed instead of assumed: 0.06–0.33 points, with an upper bound from the same lemma. The different wheel weighting in Eq. 5 and in J is stated and accounted for.
**Evidence Anchor**: table: Table 3 (p. 13), rows "Bound, answers as references" and "J* − J", with the "Five wheels" paragraph of Appendix A.2

### S2: The key comparison is well isolated
CLIP-F uses the same sampled words as BALANCE and differs in the objective. Remaining differences in search and wheel weighting are checked separately: BALANCE stays 1.0–3.1 points ahead when both search exhaustively and 0.7–2.4 points ahead with matched wheel weights. The component table varies one factor at a time.
**Evidence Anchor**: table: Table 12 (p. 18), with the "MBR and CLIP-F" paragraph of Appendix A.3 (p. 14)

### S3: Paired uncertainty on the main contrasts, and consistent arithmetic
The label-free comparisons have paired 95% intervals per benchmark and model, and none includes zero. I recomputed the averages in Table 1 and the differences quoted in §4.2. All agree up to rounding. From the printed intervals, the six contrasts with CLIP-F also survive a Holm correction.
**Evidence Anchor**: table: Table 6 (p. 17), rows Greedy decoding, MBR and CLIP-F

### S4: Unfavourable conditions are reported
The paper shows where its choice is not the best one. The rate of 1.25 beats the proposed rate in all six cases. The advantage over CLIP-F falls to 0.4 points on average, and is negative once, when references name one emotion.
**Evidence Anchor**: table: Table 14 (p. 19), blocks "Support as sampled" and "Human references reduced to one emotion"

### W1: The causal explanation in the abstract is stronger than the evidence, and Figure 4 points to a second cause
**Severity**: Major
**Evidence Anchor**: text: Abstract, p. 1 "mainly because sampled answers name fewer than human references do"
**Confidence**: 4 — expert in plug-in and calibration analysis; checked with printed figures and a small simulation

The abstract and the conclusion attribute the too-small sets, and the recall-favouring tuned rates, to a count gap: answers name fewer emotions than references. The experiments support something broader, namely that support is miscalibrated. There are two problems.

1. The calibration test in §5.3 does not separate a count gap from other miscalibration. It replaces support by the frequency observed in labelled references, which removes every monotone miscalibration at once. Under Proposition 1, a best rate close to (precision/recall) squared, so near one here, is then expected whatever the source was. I simulated answers with exactly the same size distribution as the references but too concentrated on the likeliest groups. The best rate was about 1.7 before calibration and fell to about 0.8 after it. That is the pattern the paper reads as evidence for the count gap.
2. The paper's own density experiment suggests that count is only part of the story. In Figure 4(f), human references thinned to about 1.3 groups per wheel are slightly smaller than a sampled answer (1.31–1.42 in Table 14). Their best rate still reads about 1.4 and 1.2 for the two models. References of about that size built from answers have a best rate of about 0.8. In Figure 4(c), at the same thinned size, BALANCE still leads CLIP-F by about 1.0 and 0.9 points, more than half of the full 1.7. The text says only that the best rate "likewise falls" and does not mention the offset between the curves.

A likely second cause is over-concentration: answers repeat the dominant reading, so minority groups get too little support even at equal count. Random thinning may exaggerate the offset, because the retained emotion is not the most salient one. I therefore call the claim not established, rather than refuted. The narrower sentence in §5.3, that support is understated, is well supported.

What would fix it: state the cause as understated or miscalibrated support in the abstract, §5.3 and §6, and discuss the offset in Figure 4(c) and 4(f). Better, add a count-matched analysis that rescales support to the reference size without changing its shape, and report what share of the gain that recovers.

### W2: At matched size, the shared rate shows no measurable advantage on the main backbone, and the main text underplays this
**Severity**: Minor
**Evidence Anchor**: table: Table 13 (p. 19), row "CLIP-F (β), equal groups"
**Confidence**: 5 — read directly from printed intervals

The motivation is that the metric calls for one trade-off across clips, whereas per-clip objectives use a varying one. With the group count equalised, BALANCE minus CLIP-F is −0.66 [−1.18, −0.13], −0.14 and −0.06 on Qwen2.5-Omni-7B, and +0.29, +0.63 [0.10, 1.15] and −0.01 on MiniCPM-o-2.6. With hyperparameters transferred from the other two benchmarks, the lead is 0.12 [−0.09, 0.32] for the main backbone and 0.83 [0.47, 1.20] for the second (Appendix C.1). The paper does say that larger predictions account for the gain, which is to its credit. However, "on par" hides one significant loss and one significant win. The transferred result is also absent from §4.2, where the label-informed paragraph claims five of six wins from tuning on the evaluated benchmark. I suggest moving the transferred numbers into §4.2 and saying plainly that the practical gain comes from the size implied by equal weights, not from sharing the rate as such.

### W3: The strongest constant-size policy is plotted but not discussed
**Severity**: Minor
**Evidence Anchor**: figure: Figure 4(b) (p. 7), grey curves "same size for every clip"
**Confidence**: 4 — values read from the plotted curves, so approximate

The text compares BALANCE with a constant size only at equal average size, a loss of 1.1–2.4 points. The same panel shows that four words for every clip, with the BALANCE objective choosing the words, loses only about 0.7 and 1.0 points for the two models. That is above CLIP-F, which is 1.7 points below BALANCE. Three or five words also match or beat CLIP-F. This is the natural null policy for a paper about how many emotions to predict: it separates adapting the size to the clip from simply predicting more. Adaptation still wins, but by less than the text suggests. The best constant should be reported with intervals next to the equal-size contrast. The equal-groups contrast, which is not significant on MER2025-FG with the main backbone (+0.22 [−0.34, 0.78]), deserves the same visibility.

### W4: Scores of the proposed decoder are missing in two places where the comparison needs them
**Severity**: Minor
**Evidence Anchor**: absence: Appendix B.5 and Table 10 (pp. 15–17) — expected EW-F of BALANCE for AffectGPT and for the short-answer prompt; checked §4.2, Tables 1, 2, 5, 7, 9 and 10, Appendices B.5 and C.5
**Confidence**: 5 — direct search of the text and tables

Table 10 reports MBR (65.60) and CLIP-F (66.03) for AffectGPT but marks BALANCE "not evaluated", although all three use the same 16 answers and the search takes about 20 ms per clip. Table 5 reports the latency of BALANCE with the short-answer prompt (8.93 s, against 7.75 s for AffectGPT-RL), while the text gives only the score of CLIP-F under that prompt (66.6, below the 68.0 of one AffectGPT-RL answer). A reader sees comparable latency without learning the score of the proposed decoder at that latency. No headline claim rests on these cells. Still, leaving out the proposed method exactly where it may not win invites doubt that two numbers would remove.

### W5: "On par" with tuned voting holds on average but not per benchmark
**Severity**: Minor
**Evidence Anchor**: table: Table 6 (p. 17), row MultiMER, columns MER25 and MER26 of Qwen2.5-Omni-7B
**Confidence**: 5 — read directly from printed intervals

§4.2 supports parity with averages only. On the main backbone BALANCE is significantly below tuned MultiMER on two of three benchmarks, −0.81 [−1.54, −0.06] and −1.82 [−2.58, −1.05], and significantly above it on OV-MERD+. Losing to a rule tuned on the test labels is no defect. The text should state the per-benchmark pattern and point to Table 6.

### W6: The significance statement for the second model family rests on one sampling run
**Severity**: Minor
**Evidence Anchor**: text: §4.2, p. 5 "All of these improvements are statistically significant on every benchmark"
**Confidence**: 4 — standard resampling argument applied to printed values

The bootstrap resamples clips and treats the drawn answers as fixed. For MiniCPM-o-2.6 there is one run, so decoding variability is not in the interval. The main backbone shows that this matters. On OV-MERD+ the lead over CLIP-F is 1.45 in the first run (Table 12) and 1.13 over three runs (Table 6), so the other two runs average about 0.97. The MiniCPM-o-2.6 lead on the same benchmark is 0.94 [0.15, 1.76]. The appendix discloses the single run; the main text does not qualify the claim. Two more runs, or a qualifier, would settle it. If clips come from the same film or series, a check that resamples by source would also help.

### W7: The headline averages include the benchmark on which the constants were chosen
**Severity**: Minor
**Evidence Anchor**: text: §4.1, pp. 4–5 "All hyperparameters are fixed on MER2025-FG with a smaller backbone"
**Confidence**: 4 — design reading plus recomputation from Table 6

N, K, M and the sampling setting were chosen with labels of MER2025-FG, which also shows the largest gains. The paper discloses this, and the other two benchmarks give clean confirmation, so the conclusion is safe. The size of the effect is less so. Averaged over the two untouched benchmarks, the lead over CLIP-F is about 1.3 and 1.1 points instead of 1.7, and over MBR about 2.5 and 3.2 instead of 3.2 and 3.7. One sentence with these averages in §4.2 would give the reader the unbiased figure.

### W8: The main text drops the condition on which the worst-case guarantee depends
**Severity**: Minor
**Evidence Anchor**: text: §3.4, p. 4 "rate with the best worst-case guarantee"
**Confidence**: 4 — proof checked step by step

Proposition 3 assumes that the precision/recall ratio lies in a range that is symmetric around one, from 1/c to c, and this symmetry is what singles out equal weights. An asymmetric range would give another rate, and the paper's own ranges in Table 15 give 0.9 to 1.25. The ratio is also that of the predictions made at the rate under study, so different rates are compared over different sets of problems. The proposition itself is correct. §3.4 mentions neither point and says that only the averages are unknown, which reads as a stronger justification than the one proved. Naming the symmetric range in the sentence is enough.

### W9: The claim that answers do not reveal reference density needs a within-benchmark check
**Severity**: Minor
**Evidence Anchor**: text: §5.3, p. 8 "a regression on their properties explains none of the variance in reference size on an unseen benchmark"
**Confidence**: 4 — standard property of out-of-sample R²

A linear model with three features is fitted on two benchmarks and tested on the third, whose annotation protocol and mean density differ (1.66 to 2.19 groups per wheel). A negative R² can arise from this shift in the mean alone, even if answers carry information about which clips have larger references. The result shows that a linear predictor does not transfer. It does not show that the information is absent. A within-benchmark cross-validated R², or a rank correlation, would separate the two.

**Reproducibility.** Prompts, sampling settings, hyperparameter grids, model revisions, candidate limits, tie-breaking and the metric definition are given, and code release is stated. The scorer is a re-implementation of the official code, and one sentence on agreement with the official scorer would help. Reference data come from the challenge organisers.

**Questions for the authors.** (1) What are the EW-F values missing in W4? (2) What share of the calibration gain remains if only the total mass of support is rescaled? (3) What are the per-wheel optimal rates, and how much do they differ? (4) How many groups per wheel does CLIP-F predict, before and after calibration? Table 14 gives this for BALANCE only.

---

# Reviewer 2 (OV-MER, giải mã nhiều mẫu)

## Scores

Reviewer Confidence: 4
Soundness: 3.5
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons:
- Soundness: The main claim, highest EW-F among label-free decoders on three benchmarks and two model families, is well supported by shared samples, paired intervals and many controls (S3). It stays below 4 because the explanation of the gain over CLIP-F is weaker than the framing suggests (W1), and because BALANCE results are missing for AffectGPT and for the short-answer prompt (W2).
- Excitement: The question is practical, and the analysis of reference density and understated support is the part I would remember (S4). The principle is known from other corpus-level metrics, as the authors say. At matched prediction size the method is on par with the per-clip alternative (W1).
- Overall Assessment: This is a careful, honest and useful paper with large gains over greedy decoding and MBR, so it is clearly at Findings level. W1 limits the conceptual payoff and W2 leaves the comparison with trained systems incomplete, which puts it at the conference borderline. W3 to W7 did not lower the score much.
- Reproducibility: Prompts, sampling settings, decoder limits, baseline rules and scoring are given, and code release is announced. The benchmarks need an agreement with their distributors, and the scorer is a re-implementation. A single AffectGPT-RL answer matches its published score, which supports that scorer.
Limitations and Societal Impact: The limitations are stated honestly: one metric, mainly Chinese film and television clips, two open model families, and no knowledge of reference density. They should add that the references are partly machine-seeded (W5) and that the output is restricted to the official word list (W7). The ethics section rightly separates perceived from felt emotion and excludes decisions about individuals. It could add that a predicted set does not tell the user whether its emotions co-occur or are alternatives, although the paper's own analysis shows that most pairs are alternatives.
What would raise or lower the Overall Assessment:
- Raise to 4: BALANCE is reported for AffectGPT and for the short-answer prompt, and the results agree with the current claims (W2); and §4.2 and the conclusion state that the gain over CLIP-F comes mainly from larger predictions (W1).
- Lower to 3: BALANCE turns out not to exceed CLIP-F on AffectGPT, or to stay clearly below AffectGPT-RL with the short-answer prompt, and the text does not narrow its claims (W2, W3).
- Little effect either way: a deduplicated group-voting baseline (W4) and the added literature (W6), unless a simple group vote matched BALANCE without labels.

## Review

The paper asks how many emotion words an open-vocabulary multimodal emotion recognition (OV-MER) system should output when no labels are available. It notes that the emotion-wheel F-score (EW-F) averages precision and recall over clips before combining them. From this it derives that all clips should trade the two at one shared rate. BALANCE fixes that rate at one and builds a new word set from 16 sampled answers of a frozen model. It is tested on MER2025-FG, MER2026-FG and OV-MERD+ with Qwen2.5-Omni and MiniCPM-o-2.6.

As far as I can judge from my own knowledge of this literature, the task, the metric and the benchmark lineage are described correctly. The corpus-level reading of EW-F matches the published definition as I know it. I also recomputed the averages behind the 1.7, 3.2/3.7 and 10.8/12.6 point gains, the cost ratios (4.1 and 10.6), and the worked examples in §3.3 and §3.4. All agree with the text. My reservations concern what the gain over the closest decoder shows, two missing results for BALANCE on or against trained systems, and some positioning. None of them overturns the main empirical result. My Phase 1 plan contains no length condition, so nothing had to be set aside.

### S1: The metric is read correctly, and the consequence is useful to OV-MER builders
Many OV-MER systems set the number of labels by hand. The paper separates two questions that such rules mix: what the metric rewards, and how far one answer falls short of the reference. Proposition 1 and the bound in Proposition 2 make the first question explicit, and the second is then measured.
**Evidence Anchor**: equation: Eq. 1 and Eq. 3, p. 3; Proposition 2, p. 4

### S2: Earlier and concurrent decision-theoretic work is credited openly
The paper does not claim the linearization as its own. It cites corpus-level BLEU decoding, multi-label metric optimization and expected F-score decoding. It also reports that the mean of precision and recall was already used to rank OV-MER systems, which is close to its own objective. The concurrent label-free threshold is both cited and run as a baseline.
**Evidence Anchor**: text: §2, p. 2 "BALANCE brings this principle to sets of emotions, with expectations over sampled answers and equal weights, since the right ones are unknown without labels."

### S3: Decoders are compared on identical samples, with strong label-informed references
All decoders share the same 16 answers, so Table 1 isolates decoding from the system. The voting schemes of prior OV-MER systems receive an oracle hyperparameter, which favours them. Results hold for a 3B backbone, for the finer level-2 wheel groups and under paired intervals.
**Evidence Anchor**: table: Table 1, p. 5; Tables 6-8, p. 17

### S4: The analysis is informative beyond the method
The finding that samples agree on groups far more than on words explains why word-level voting fails here. The thinning, calibration and reference-density experiments show that the best operating point is a property of the benchmark, which is useful for people who build benchmarks. The authors also state plainly that most predicted pairs within a wheel are alternatives and not mixtures.
**Evidence Anchor**: figure: Figure 4, p. 7; Table 14, p. 19

### W1: The gain over the closest decoder comes from a larger operating point, and the framing does not carry this through
The paper motivates BALANCE by a mismatch: other decoders maximize each clip's F-score, while EW-F needs one rate for all clips. The 1.7-point gain over CLIP-F is presented as the effect of replacing that objective. The paper's own controls point elsewhere.
- At an equal number of groups, BALANCE minus CLIP-F is between -0.66 and +0.63, and only one of six cases is significantly positive (Table 13).
- With one hyperparameter transferred from the other two benchmarks, the lead on the main backbone is 0.12 [-0.09, 0.32]; on MiniCPM-o-2.6 it is 0.83 [0.47, 1.20] (Appendix C.1).
- With calibrated support, the gap falls to 0.25 [-0.01, 0.50] and 0.58 [0.17, 0.95] (§5.3).

So a per-clip F-score with a somewhat larger recall weight recovers most of the benefit, and nearly all of it on the main backbone. A practitioner should conclude that predicting more emotions helps because sampled answers understate dense references. The evidence that a shared rate is itself better is weak. The authors deserve credit for reporting all these numbers, and §5.3 and the last sentence of the abstract give the right explanation. But the introduction, §4.2 and the conclusion still lead with the aggregation argument, and none of them says that the two decoders are on par at matched size. The label-free advantage at default settings is real and stands. What weakens is the claim about why it arises, and with it the practical weight of the first contribution.
**Suggestion**: State the matched-size and transferred-hyperparameter results next to the 1.7-point claim in §4.2 and in the conclusion. Present the shared rate as the principled derivation and the larger operating point as the main empirical cause.
**Severity**: Major | **Evidence Anchor**: text: §5.3, p. 7 "at an equal number of groups, the two decoders perform on par" | **Confidence**: 4 (sampling-based decoding; all numbers are printed)

### W2: BALANCE is missing in the two places that test it on or against trained systems at lower cost
Table 10 applies the decoders to the public AffectGPT and AffectGPT-RL checkpoints. For AffectGPT it gives MBR (65.60) and CLIP-F (66.03), but the BALANCE cell is marked as not evaluated, although it uses the same 16 answers and takes about 20 ms of CPU time per clip.

The same happens in Appendix B.5. Table 5 times BALANCE with the short-answer prompt of AffectGPT-RL, but the accuracy given for that setting is that of CLIP-F: 66.6, below the 68.0 of one AffectGPT-RL answer. The BALANCE score is not reported, and I found no explanation for either gap.

This matters for two claims.
- Evidence that BALANCE helps trained OV-MER models now rests on one model, where it is 0.34 points above CLIP-F with no interval for that difference.
- The statement that a frozen model is on par with fine-tuned systems is shown only with the long description prompt, at 10.6 times the GPU time of AffectGPT-RL. The reader cannot tell whether it holds at the cheaper setting with 4.1 times the GPU time.

**Suggestion**: Report BALANCE in both settings, whatever the outcome, and give the interval against CLIP-F for all rows of Table 10.
**Severity**: Major | **Evidence Anchor**: table: Table 10, p. 17, AffectGPT row, BALANCE column; Appendix B.5 with Table 5, pp. 15-16 | **Confidence**: 4 (searched all 19 pages for these values)

### W3: "On par with the strongest fine-tuned systems" needs its conditions stated in the main text
The claim rests on one benchmark and on scores copied from other papers. It compares 16 answers with what is mostly a single answer, and the best published row (70.68) is above BALANCE (70.07). The appendix discloses the differences in backbone, visual input and training data, and says that Table 2 compares complete systems. The main text mentions the 16 answers but only points to the appendix for the cost. The authors have already run the AffectGPT-RL checkpoint. MER2026-FG shares no clip name with its training benchmark MER2025-FG, so a second like-for-like comparison looks feasible. This is a wording and scope issue, because the headline numbers are qualified by N and by benchmark.
**Severity**: Minor | **Evidence Anchor**: text: §6, p. 8 "brings a frozen 7B model on par with the strongest fine-tuned systems on OV-MERD+" | **Confidence**: 4 (familiar with these systems; copied scores are not verifiable from the PDF)

### W4: The group-level voting baselines behave oddly and are not discussed
§4.2 says majority voting falls below greedy decoding because different answers express the same emotion in different words. Counting groups should repair this. Yet Group Top-k is far worse than word-level Top-k (58.23 against 63.53, and 50.11 against 56.00) and also falls below greedy decoding with both model families. My reading is that near-synonyms fill the k slots, since only words that share their groups on all five wheels are merged (Appendix B.3). If so, the baseline is weak by construction and seems to contradict §5.1, where group support is the better evidence. In addition, both tuned voting schemes count words, so the label-informed block has no tuned group threshold. The comparisons with MBR and CLIP-F are unaffected.
**Severity**: Minor | **Evidence Anchor**: table: Table 1, p. 5, rows Top-k voting and Group Top-k | **Confidence**: 4 (numbers printed; the cause is my inference)

### W5: The single-observer reading of the density gap does not fit how the references were made
The paper explains denser references by pooled human judgment. Appendix B.1 describes something more mixed. MER2025-FG annotators started from merged outputs of earlier challenge systems. OV-MERD reference words were extracted by an LLM from descriptions that annotators had checked. Reference density may therefore reflect the annotation pipeline as much as several people seeing more emotions. No experiment separates the two, and the sentence is written as fact. Since density decides the best rate, §5.3 and the Limitations should name this alternative, and the main text should say that these are human-verified, partly machine-seeded references.
**Severity**: Minor | **Evidence Anchor**: text: §5.3, p. 8 "An answer resembles the report of a single observer, whereas a reference pools the judgments of several." | **Confidence**: 4 (knowledge of MER annotation, plus Appendix B.1)

### W6: Work on set-valued prediction under uncertainty is not connected
The paper notes that most predicted pairs represent alternatives, not co-occurring emotions. Choosing how many labels to return when the truth is uncertain is the subject of set-valued (nondeterministic) classification. That literature also selects the set size by an expected F-type utility from class probabilities. del Coz et al. (2009) and Mortier et al. (2021) are the closest works I know. §2 covers multi-label F-measure optimization but not this line. A short paragraph would clarify what is new here: a corpus-level metric, sampled answers in place of probabilities, and multi-element references. The paper makes no false novelty claim, so this is a gap in positioning only.
**Severity**: Minor | **Evidence Anchor**: absence: §2 Metric-Aware Decoding, p. 2 — expected a discussion of set-valued or nondeterministic classification; checked §2, §3.3, the Limitations section and the reference list | **Confidence**: 4 (knowledge of set-valued prediction)

### W7: The output vocabulary is limited to the metric's own word list, and the consequence is not discussed
BALANCE can only return words from the official mapping, and it groups evidence with the wheels used for scoring. That is legitimate for a metric-aware decoder, and it is stated. However, 11 to 24% of reference words lie outside that mapping (Table 4), so the decoder can never name them and EW-F never penalizes it. For a task whose point is free vocabulary, the paper should say that the conclusions on emotion count concern wheel groups, not the full open vocabulary. The level-2 results help but use the same mapping family.
**Severity**: Minor | **Evidence Anchor**: table: Table 4, p. 14, row on reference words in the mapping | **Confidence**: 4 (metric and mapping are standard in this area)

### Detailed Comments

**Literature.** Reference date: unknown (coverage date: 2026-12-24). Coverage of OV-MER systems is broad and current. Coverage of decision theory is good apart from W6. The statement that the number of emotions is rarely studied in its own right is hedged and limited to OV-MER, and I have no counterexample.

**Framework.** Bayes decision theory suits the question and is applied in depth. The choice of an equal rate is a neutral default, not an estimate. The authors say so and show that a rate of 1.25 is better on all three benchmarks.

**Baselines.** USC, MBR and CLIP-F follow the spirit of the original methods. Agent-MER and MultiMER are reduced to their voting rules on samples from one model, whereas in the source systems the votes come from a larger pipeline. One sentence in §4.1 should say this.

**Terminology.** Support, group and prediction size are used consistently.

### Questions for Authors
1. What does BALANCE score on AffectGPT in Table 10, and with the short-answer prompt in Appendix B.5? Why were these values left out?
2. Why does Group Top-k score so far below word-level Top-k?
3. Does the shared rate bring any benefit at matched size on the main backbone, or is its value there mainly conceptual?

~~~yaml suggested-references
- title: "Learning Nondeterministic Classifiers"
  authors: ["del Coz, J. J.", "Díez, J.", "Bahamonde, A."]
  year: "2009"
  doi: null
  arxiv_id: null
- title: "Efficient set-valued prediction in multi-class classification"
  authors: ["Mortier, T.", "Wydmuch, M.", "Dembczyński, K.", "Hüllermeier, E.", "Waegeman, W."]
  year: "2021"
  doi: null
  arxiv_id: null
~~~

---

# Reviewer 3 (tâm lý học cảm xúc, gán nhãn)

## Scores

Reviewer Confidence: 3
Soundness: 3.5
Excitement: 3.5
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: the central decoding claims are supported on three benchmarks and two model families with intervals, ablations and a check at a finer wheel level (Table 8), so the main result stands. I stay below 4 because the mixture reading (W1) and the single-observer explanation (W2) are stated more firmly than the evidence allows, and because BALANCE scores are missing in two comparisons (W5). Excitement: the result on reference density (S2) challenges the habit of tuning label counts on a benchmark and speaks to the label-variation community. The scope is one metric and one source of clips, and the advantage over CLIP-F comes from larger predictions, as the authors say themselves, which keeps the score moderate. Overall Assessment: the paper is careful, readable and candid (S1, S4), and all my weaknesses are Minor and can be fixed in a camera-ready version. I place it at the border of the main conference because its broader message about how many emotions to name is less settled than its decoding result (W1, W2, W3). Reproducibility: prompts, sampling settings, constants, baselines and hardware are given, and the authors state that code is released. The clips must be obtained under challenge terms and only aggregate results are released, so a reader has to resample the answers and should expect small variation.
Limitations and Societal Impact: The authors state the main limits (one task and metric, mainly Chinese film and television clips, two model families) and restrict use to research on recorded media, for which they deserve credit. They also separate perceived from felt emotion. Missing are the failure modes of the use they propose, namely anchoring of annotators and the longest predictions on the least reliable clips (W4), and the conditions of translated subtitles and acted expression (W6). These are additions of a few sentences and do not call for an ethics review.
What would raise or lower the Overall Assessment: It would rise to 4 if the claim about mixtures were restated or backed by a breakdown of unconfirmed pairs (W1), the origin of the references and the counting unit were explained in the main text (W2, W3), and the missing BALANCE scores were reported (W5). It would fall to 3 if BALANCE did not keep its lead over CLIP-F with the short-answer prompt or on AffectGPT and the paper left this unsaid (W5), since the claim to the best label-free decoder would then hold only for one style of prompt. It would also fall if the abstract and conclusion were extended to claims about how many emotions people express or perceive (W2). More languages or models are not a condition for any increase.

## Review

I read this paper from emotion psychology and annotation science, not from decoding theory; I did not verify the proofs. The paper asks how many emotion words a system should output when it has only several sampled answers of a frozen multimodal model. Its answer is that, because the metric averages precision and recall over the benchmark, one exchange rate should hold for all clips, and that equal weights are a safe default. For an outsider this is unusually well explained, and the decoding claim is well supported within the stated scope. My reservations concern what the numbers mean once they are read as statements about emotions, observers and annotators. Each of them can be repaired with wording or with a small tabulation, and none threatens the main result.

**Assumption audit.** Explicit and defensible: sampled answers serve as evidence about the reference, and the metric defines the value of a prediction. Implicit and only partly examined: (i) reference size is a property of human perception; (ii) a pair of emotions found in a reference is a mixture; (iii) naming an additional emotion has no cost beyond lost precision. The paper goes some way on (i) with its analysis of reference density, which is why I regard that analysis as its most transferable result.

**D4 rationale.** No block condition applies. The key metric is defined with a worked example, labels are separated from felt emotion, and uses are restricted. I give a warning because of W1 to W4, chiefly the reading of predicted pairs as mixtures or alternatives.

### S1: The decision problem is accessible to readers outside the subfield
The introduction explains the two failure types with one short example, the 11-versus-5 example in §3.3 shows why a per-clip F-score drops a minority emotion, and Figure 5 works through the metric. A psychologist or an HCI researcher can restate the main finding without other sources.
**Evidence Anchor**: figure: Figure 5, p. 12, with the worked example at the end of §3.3, p. 4

### S2: Reference density is treated as a variable
The authors thin the human references, rebuild references from sampled answers, show that the best rate moves with density, and report that density cannot be predicted from the answers. They then recommend that benchmarks report it. This turns annotation practice from a hidden constant into a measured factor, which is useful to the label-variation community well beyond this task.
**Evidence Anchor**: table: Tables 14 and 15, p. 19, read with §5.3 "Reference density", p. 8

### S3: Labels are separated from feelings and the use is restricted
The ethics section says that labels record what observers perceive and that the decoders are not for decisions about individuals. Many papers on emotion recognition omit both points.
**Evidence Anchor**: text: Ethical Considerations, p. 9, "Emotion labels describe how observers perceive a scene and may differ from what a person feels."

### S4: Unfavourable evidence is shown
The worked example is a clip on which a competing decoder is closer to the reference, the appendix prints the clip-level scores, and the cost relative to a trained system is given in GPU time. This candour makes the results easier to trust.
**Evidence Anchor**: text: Figure 2 caption, p. 3, "on this clip, CLIP-F is closest to the reference"

### W1: The evidence does not separate mixtures from alternatives
**Problem**: The introduction promises a distinction between mixed feelings and mixed evidence, and §5.3 concludes that most predicted pairs are alternatives and that co-occurrence indicates a genuine mixture. The test is whether the reference contains both groups. This cannot carry either conclusion. First, a pair missing from the reference may be one right and one wrong group, or two wrong groups; it need not be two competing readings. From the printed ranges I estimate that roughly 15-31% of all predicted pairs are confirmed, so the remainder mixes alternatives with plain errors. Second, the next paragraph says that a reference pools several observers. If so, two groups in a reference may come from observers who disagree, which is again mixed evidence and not a mixture. No label in these benchmarks says that two emotions were perceived together.
**Evidence Anchor**: text: §5.3 "Mixtures and alternatives", p. 8, "Most predicted pairs therefore represent alternatives, and co-occurrence in the answers is a useful, though imperfect, indicator of a genuine mixture."
**Why it matters**: This is the sentence that an emotion researcher will quote, and it echoes the title. A reader of the output needs to know whether a set means "all of these" or "one of these". The last word added in Figure 2(c), for a gain of 0.02, fits poorly beside the first one and shows the ambiguity. The decoder and its scores do not depend on the statement, so the impact is limited to interpretation.
**Suggestion**: Split the pairs into both, one, or neither group in the reference, for co-named and other pairs, and reword the conclusion to say that co-occurrence predicts joint presence in the reference. State that a genuine mixture would need per-annotator labels or an explicit question to annotators.
**Severity**: Minor
**Confidence**: 5 (core expertise: mixed emotions and label variation)

### W2: The explanation of the size gap does not match how the references were made
**Problem**: The paper explains why answers name fewer emotions than references by comparing one observer with a pool of observers. No citation or test supports this; the calibration experiment shows that support is understated relative to the references, not why. Appendix B.1 describes something else. MER2025-FG annotators started from merged outputs of earlier challenge systems, and a second round kept words chosen by at least two annotators; MER2026-FG follows the same protocol. OV-MERD+ words were extracted by an LLM from descriptions that annotators had checked. Reference size may therefore reflect seeding with system outputs, an acceptance rule or LLM extraction, as well as plural human perception. The gap also differs strongly between benchmarks: from Table 14, 0.80, 0.43 and 0.24 groups per wheel for the main backbone.
**Evidence Anchor**: text: §5.3 "Understated support", p. 8, "An answer resembles the report of a single observer, whereas a reference pools the judgments of several."
**Why it matters**: The abstract ends on the statement that answers name fewer emotions than human references do. An outside reader will take it as a finding about models and people, although it is a finding about models and three annotation pipelines. The measured gap and the decoder results stand either way.
**Suggestion**: Move one sentence on reference construction from Appendix B.1 to §4.1 or §5.3, present the observer explanation as a hypothesis beside the pipeline explanation, and say in the abstract or conclusion that the number depends on the annotation protocol. If per-annotator selections are available from the distributors, comparing one annotator with one answer would test the explanation directly.
**Severity**: Minor
**Confidence**: 5 (core expertise: annotation protocols)

### W3: "How many emotions" is counted in two units that give different answers
**Problem**: The text uses "emotion" for a word and for a wheel group. In words, BALANCE looks far too brief: 2.6 against 5.0 in the references (Table 1). In groups it matches or exceeds them: 2.07, 1.74 and 1.92 against 2.19, 1.74 and 1.66 per wheel for the main backbone (Table 14). On OV-MERD+ it thus already names more groups than the references hold, and the rate that is best with labels (1.56) favours recall further. The paper never states this, and it does not print the groups per wheel of CLIP-F, the decoder said to yield too few emotions. The unit also matters for meaning. On the wheel of Figure 5, proud and joyful count as one emotion, as do annoyed and furious, so blends inside a group and differences of intensity are invisible, and the decoder keeps only one of several interchangeable words.
**Evidence Anchor**: table: Table 14, block "Groups per wheel", p. 19, compared with the "Words" columns of Table 1, p. 5
**Why it matters**: The title question has no single answer until the unit is fixed, and a practitioner could wrongly conclude that the method under-reports by half. Table 8 shows that the ranking of decoders survives at the finer wheel level, so the comparison itself is not in doubt.
**Suggestion**: Define the counting unit once in §3.1, add CLIP-F to the groups block of Table 14, and state in §5.3 that the best number under EW-F is not necessarily the number that annotators name. One sentence should say which distinctions a level-1 score cannot see.
**Severity**: Minor
**Confidence**: 4 (core expertise: emotion taxonomies; the numbers are taken from the tables)

### W4: The proposed use lacks its most likely failure modes
**Problem**: The ethics section names assistance to human annotators as a use and passes uncertain predictions to human review. Two foreseeable failures are missing. First, showing annotators a suggested set can anchor them, and since the references of these benchmarks already began with system outputs or LLM extraction, assisted labels could feed model habits back into the next benchmark. Second, the paper's own results show that BALANCE names the most words, 4.1-4.8, on the least consistent fifth of clips, where only 41-53% of its groups are correct. The most detailed emotional profile is thus given where it is least reliable. These two facts are printed in different sections and never connected. The section also does not say who would be harmed if the restriction to research were ignored.
**Evidence Anchor**: absence: Ethical Considerations and Limitations, pp. 8-9 — expected a failure mode for annotation assistance and a named harm to observed people; checked §5.1, §5.3, Conclusion, Limitations, Ethical Considerations, Appendices A.3, B.1 and D.1
**Why it matters**: Longer output looks more informative, so annotators and end users may trust it more in exactly the wrong cases. The authors were open about intended use and about reliability by consistency, which I count in their favour; what is missing is two or three sentences.
**Suggestion**: Join the two results in one sentence, recommend showing support values with every predicted emotion and not only on request, and name anchoring of annotators and misattribution to filmed people as risks.
**Severity**: Minor
**Confidence**: 4 (core expertise: effects of emotion technology on annotators and observed people)

### W5: BALANCE scores are missing where the practical comparison needs them
**Problem**: The main text claims parity with trained systems and refers to the appendix for cost. There, the configuration that reaches 70.07 uses 10.6 times the GPU time of AffectGPT-RL and almost three times its latency (22.09 s against 7.75 s). Similar latency holds only for a different, short-answer prompt. For that prompt the paper prints the cost of BALANCE but the accuracy of CLIP-F (66.6, below 68.0 for one answer of AffectGPT-RL). Table 10 likewise marks BALANCE as not evaluated on AffectGPT while giving MBR and CLIP-F on the same sampled answers. I assume an oversight, but a reader cannot tell, and the search takes about 20 ms per clip.
**Evidence Anchor**: text: Appendix B.5, p. 16, "With the short-answer prompt, CLIP-F on 16 answers of the frozen model scores 66.6 on OV-MERD+"
**Why it matters**: Whoever chooses between training once and sampling 16 answers per clip needs accuracy and cost for the same configuration. The benchmark claims of the paper do not rest on these cells.
**Suggestion**: Report BALANCE in both places whatever the values are, and give the cost ratio in one clause of §4.2.
**Severity**: Minor
**Confidence**: 4 (adjacent field: applying general standards of transparent reporting; numbers recomputed from Table 5)

### W6: The scope statement omits the language and performance conditions
**Problem**: The Limitations section says that the clips come mainly from Chinese films and series and that other languages are open, which I credit. It does not say that both models received the released English translation of the subtitle, that the vocabulary and the wheels are used in English, or that the expressions are performed by actors for an audience. The first fact appears only in Appendix B.2.
**Evidence Anchor**: text: Appendix B.2, p. 14, "the released English translation of the subtitle"
**Why it matters**: What is scored is English emotion wording for Chinese acted speech with translated text. Emotion words do not map one to one between languages, and acted expression tends to be more legible than everyday expression, so both agreement and density may differ elsewhere.
**Suggestion**: Add these three conditions to the sentence on scope in Limitations.
**Severity**: Minor
**Confidence**: 4 (core expertise: cross-cultural emotion research)

### Cross-disciplinary connections
As an outsider to decoding research I offer these as suggestions, not as gaps. Work on crowd annotation treats disagreement as signal and offers vocabulary for W2 (Aroyo and Welty, 2015). Research on co-occurring positive and negative affect shows what evidence a claim of genuine mixture requires (Larsen et al., 2001). The review by Barrett et al. (2019) is a useful citation for the distinction between perceived and felt emotion that the ethics section draws without a source. Mohammad (2022) offers a checklist of stakeholders and harms that would help with W4. A follow-up worth doing is to ask annotators, for each pair of labels, whether both are present or either is possible.

```yaml suggested-references
- title: "Truth Is a Lie: Crowd Truth and the Seven Myths of Human Annotation"
  authors: ["Aroyo, L.", "Welty, C."]
  year: "2015"
  doi: "10.1609/aimag.v36i1.2564"
  arxiv_id: null
- title: "Can people feel happy and sad at the same time?"
  authors: ["Larsen, J. T.", "McGraw, A. P.", "Cacioppo, J. T."]
  year: "2001"
  doi: "10.1037/0022-3514.81.4.684"
  arxiv_id: null
- title: "Emotional Expressions Reconsidered: Challenges to Inferring Emotion From Human Facial Movements"
  authors: ["Barrett, L. F.", "Adolphs, R.", "Marsella, S.", "Martinez, A. M.", "Pollak, S. D."]
  year: "2019"
  doi: "10.1177/1529100619832930"
  arxiv_id: null
- title: "Ethics Sheet for Automatic Emotion Recognition and Sentiment Analysis"
  authors: ["Mohammad, S. M."]
  year: "2022"
  doi: "10.1162/coli_a_00433"
  arxiv_id: null
```

### Questions for the authors
1. Among predicted pairs that the reference does not confirm, how often is neither group in the reference?
2. What does BALANCE score with the short-answer prompt and on AffectGPT?
3. Do the clip-level results in Appendix C.2, where BALANCE loses at most 0.2 points to CLIP-F, mean that a user who cares about single clips can also adopt it? If so, this belongs in the main text.
4. The remaining difference after calibration is given as 0.25 and 0.58 points. Subtracting the gains in Table 14 from the averages in Table 1 gives me about 0.31 and 0.61. Do the two computations use different runs or baselines?
5. Do the terms of the benchmark distributors permit the example shown in Figure 2?

---

