# Ba bản review ARR (mô phỏng, PDF 19 trang, 2026-12-25)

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
Reasons: Soundness: The proofs are correct (S1) and the label-free ranking is backed by paired intervals on the same samples (S2). The score stays below 4 because the abstract's causal explanation is only partly supported by Figure 4 (W1), and because several parity and worst-case statements are stronger than their evidence (W3, W4). Excitement: Separating the metric's trade-off from the quality of the sampled evidence is a useful idea, and the interventions are informative (S4). The decoder is a direct use of known linearization results, and at equal size it performs like a tuned per-clip decoder (W2), so I find the paper interesting more than surprising. Overall Assessment: The decoder claim holds, the method is cheap to adopt, and the paper is open about most of its limits (S2, S3). W1 and W2 affect how the gain is explained, not whether it exists, which puts the paper at the borderline for the main conference. Reproducibility: Prompts, sampling settings, candidate limits, search and baselines are specified, and code is to be released. The benchmarks cannot be redistributed, and small gaps remain in the preliminary tuning and the calibrated comparison (W6, W10).
Limitations and Societal Impact: The limitations section covers the metric, the Chinese film and television domain and the two model families, and the ethics section states that labels describe perceived emotion and that the decoders are not meant for decisions about individuals. This is adequate and candid. It could add that a rate of one was below the best rate on all three benchmarks, and that predictions with several emotions often list alternatives, so a user could misread them as mixed feelings.
What would raise or lower the Overall Assessment: It would rise to 4 if the mechanism claim were restated and split into a density part and a remaining miscalibration part (W1), and if the abstract and introduction said that the lead over CLIP-F comes mainly from larger predictions (W2). Correcting the parity statements (W3) and explaining the 0.25 figure (W6) would support a higher Soundness score. It would fall to 3 or lower if the calibrated comparison proved to be wrong beyond a reporting difference (W6), or if intervals by source removed the lead over CLIP-F on several benchmarks (W8).

## Review

The paper asks how many emotions to predict when only sampled answers of a frozen model are available. It treats this as optimizing a corpus-level F-score and uses a fixed exchange rate of one between expected precision and recall. The main empirical claim is well supported: the label-free decoder beats all label-free baselines on three benchmarks with two model families, on identical samples, with paired intervals. I checked the propositions and lemmas step by step and tested the first part of Proposition 1 and the share in Proposition 3 on small random instances; I found no error in the stated results. My reservations concern the explanation of the gain and the strength of several secondary statements. The most important one is that the abstract names a cause that the paper's own density experiment supports only in part.

### S1: The formal results are correct and the five-wheel case is treated explicitly
**Evidence Anchor**: equation: Lemma 1 and the proof of Proposition 1, Appendix A.2, page 12

The tangent-plane identity holds. The sufficiency part is proved for the actual five-wheel objective with the weights 1/S_w, and the converse gives an honest 1/n slack instead of claiming exact necessity. The gap between BALANCE and the true optimum of J is computed, not only bounded (Table 3). The paper also credits the earlier linearization results it builds on.

### S2: The decoder comparison is controlled and paired
**Evidence Anchor**: table: Table 1 and Table 6, pages 5 and 17

All sampling decoders share the same 16 answers, and the closest competitor (CLIP-F) uses the same candidate words. Differences to MBR and CLIP-F have paired bootstrap intervals that exclude zero in all six cases, with a Holm correction for CLIP-F. The appendix also removes two possible confounds, greedy search and wheel weighting (Appendix A.3).

### S3: Label use is separated and unfavourable results are printed
**Evidence Anchor**: text: Appendix D.4 "Calibration requires labels and serves only the analysis."

Tuned decoders are placed in their own block, oracles are named as such, and the calibration is cross-fitted. The paper prints results that limit its own case, such as the equal-size comparison with CLIP-F (Table 13), better rates than one on every benchmark (Table 14), and the near-tie with transferred hyperparameters (Appendix C.1).

### S4: The mechanism is probed by several interventions
**Evidence Anchor**: figure: Figure 4, page 7

Shuffled sizes, uniform sizes, calibrated support, thinned human references and references built from answers are different manipulations of the same question. Few decoding papers go this far, and this is what makes the check in W1 possible.

### W1: The abstract's causal explanation is only partly supported by the paper's own density experiment
**Severity**: Major
**Evidence Anchor**: figure: Figure 4(c) and Figure 4(f), page 7
**Confidence**: 4 — read from the plotted points and compared with Table 14

The abstract says that maximizing each clip's F-score yields too few emotions mainly because sampled answers name fewer than human references do. The conclusion likewise says that this gap "explains" why tuned trade-offs favor recall. The test offered is calibration (§5.3). Calibration, however, replaces the whole support curve: it raises low support, lowers high support, and changes the expected reference size at the same time. It therefore tests "support is miscalibrated", not "answers name fewer emotions".

The thinning experiment does isolate density, and it points to a partial effect. One answer names about 1.3–1.4 groups per wheel (Table 14). When human references are thinned to about 1.3 groups, so that answers no longer name fewer, Figure 4(c) still shows an advantage over CLIP-F of about 1.0 and 0.9 points, compared with about 1.6 on the full references. More than half of the advantage thus remains without the density gap. Figure 4(f) agrees: at about 1.3 groups the best rate is roughly 1.4 and 1.2 for thinned human references, but only about 0.85 and 0.8 for references built from answers. At equal density the human references still ask for more recall, so something else in the mismatch between answers and references matters, for example overconfidence or finite-sample noise in the support. The text does not discuss either comparison.

This weakens the third contribution, not the decoder or its scores. The authors could restate the cause as understated or miscalibrated support, of which reference density is one part, and quantify the parts. A useful control would correct only the total expected size and compare it with the full calibration.

### W2: The empirical gain comes from predicting more, and a shared rate as such has little measured advantage
**Severity**: Minor
**Evidence Anchor**: table: Table 13, rows "CLIP-F (β), equal words" and "CLIP-F (β), equal groups", page 19
**Confidence**: 4 — F-measure optimization is my area

The introduction motivates the method by the way EW-F aggregates clips, and faults earlier decoders for ignoring it. At an equal number of groups, though, the difference to CLIP-F ranges from −0.66 to +0.63, with one interval excluding zero in each direction. With transferred hyperparameters the lead is 0.12 [−0.09, 0.32] on the main backbone, and after calibration 0.25 [−0.01, 0.50]. The aggregation argument is right in theory, but most of the 1.7-point gain is a useful recall bias. §5.3 says that larger predictions account for the improvement; the abstract, the introduction and §4.2 should say it as well. Reporting CLIP-F's groups per wheel in Table 14 would also help readers judge "too few".

### W3: Several "on par" statements rest on averages or on wide intervals
**Severity**: Minor
**Evidence Anchor**: table: Table 6, row MultiMER, columns MER25 and MER26 of Qwen2.5-Omni-7B, page 17
**Confidence**: 5 — direct reading of the reported intervals

§4.2 calls label-free BALANCE on par with the tuned voting schemes, using three-benchmark averages without an interval. Table 6 shows that it is significantly below MultiMER on two of three benchmarks for the main backbone (−0.81 [−1.54, −0.06] and −1.82 [−2.58, −1.05]). Appendix B.5 calls a difference of −0.20 [−2.70, 2.21] on par, although this interval allows a deficit of more than two points. The abstract's parity with the strongest fine-tuned systems compares 70.07 with a published 70.68, which cannot be tested from the PDF. A non-significant or small average difference is not evidence of equality. The authors could state the differences and intervals, or name an equivalence margin.

### W4: The worst-case argument for a rate of one is conditional on each rate's own predictions
**Severity**: Minor
**Evidence Anchor**: text: §3.4 "λ = 1 is also the fixed rate with the best worst-case guarantee"
**Confidence**: 4 — checked against the proof and Lemma 2

Proposition 3 assumes that the ratio of average precision to recall lies in [1/c, c] for the predictions made at the rate in question. By Lemma 2 this ratio changes with the rate, so on one and the same benchmark the condition can hold for one rate and fail for another. The result ranks guarantees under equal ranges of an outcome; it is not a minimax statement over a fixed class of benchmarks. When the paper does fix such a class through reference density, the best fixed rate lies between 0.9 and 1.25 (Table 15). The body sentence mentions neither the range condition nor the restriction to one wheel. One added clause would repair this.

### W5: The step from Proposition 2 to "its main source must be the evidence" does not hold in every case
**Severity**: Minor
**Evidence Anchor**: table: Table 14, row "Best rate minus λ = 1", with Table 3, row "Bound, human references", pages 13 and 19
**Confidence**: 4 — recomputed from printed values

For MiniCPM-o-2.6 on MER2026-FG the gain of the best rate is 0.06 and the bound for equal weights is 0.10, so the bound permits the whole gain to come from the weights. The inference holds in the other five cases. The bound also needs the average precision and recall against human references, so it is a check made afterwards with labels and not a guarantee available at decoding time. "Provably limited cost" in the conclusion should carry that qualification.

### W6: The calibrated difference to CLIP-F does not follow from the printed gains
**Severity**: Minor
**Evidence Anchor**: text: §5.3 "reduces the difference between them to 0.25"
**Confidence**: 4 — simple arithmetic, but an undocumented difference in setup is possible

For the main backbone, the Table 6 differences (2.53, 1.38, 1.13) plus the BALANCE gains (2.09, 0.45, 0.69) minus the CLIP-F gains (4.46, 1.57, 1.30) give a mean of about 0.31, not 0.25. Rounding cannot explain 0.06. For MiniCPM-o-2.6 the same sum gives about 0.53 against the reported 0.50. The two sets of numbers may differ in the runs or the search used. The authors should say which, since the reported interval only just includes zero.

### W7: The benefit of clip-specific sizes is reported in the more favourable unit
**Severity**: Minor
**Evidence Anchor**: text: §5.3 "lowers EW-F by 1.1–2.4 points at an equal average size"
**Confidence**: 5 — Table 13 gives both versions

The body reports the uniform-size comparison at equal words. The metric counts groups, and at equal groups the loss is 0.22–1.91 points, with an interval that includes zero on MER2025-FG for the main backbone (Table 13). For CLIP-F, in the same paragraph, the text uses equal groups. The conclusion that size should vary with the clip survives, but both ranges belong in the body.

### W8: Possible dependence between clips is not considered in the bootstrap
**Severity**: Minor
**Evidence Anchor**: absence: Appendix C.1 — expected a statement on clips that share a film or series; checked §4.1, Appendix B.1, Appendix C.1, captions of Tables 6 and 13, Limitations
**Confidence**: 3 — the source structure of the benchmarks is not visible in the PDF

Clips come mainly from films and television series, so several may share a source, speaker or scene. Resampling single clips then makes intervals too narrow. The main gains are large enough that I do not expect them to change, but borderline results could, for example 0.34 [0.02, 0.71] and 2.2 [0.06, 4.40] in Appendix C.5. A bootstrap by source, or a sentence saying that source identifiers are unavailable, would be enough.

### W9: "The answers do not reveal this density" is stronger than the regression shows
**Severity**: Minor
**Evidence Anchor**: text: §5.3 "The answers do not reveal this density"
**Confidence**: 4 — standard property of out-of-domain R²

The evidence is one linear regression on three features, transferred across benchmarks whose average reference sizes differ. A negative R² can then come from the shift in the mean alone. It does not show that answers carry no information about which clips have denser references. A rank correlation, or a within-benchmark cross-validated fit, would separate the two.

### W10: The preliminary tuning on one evaluation benchmark is described too briefly
**Severity**: Minor
**Evidence Anchor**: text: Appendix B.2 "were fixed in preliminary experiments on MER2025-FG with Qwen2.5-Omni-3B"
**Confidence**: 4 — reporting gap, limited consequence

The sampling setting and N, K, M were fixed on MER2025-FG, which is also an evaluation benchmark. The paper does not say which decoder's score guided the choice, or whether the rate of one was fixed beforehand. The other sampling settings and the changes to K and M move the score by up to about one point, which is not negligible next to the 1.1–2.6 point lead over CLIP-F. The two untouched benchmarks confirm the ranking, so this is a matter of disclosure.

Statistical reporting, judged against broad.method-evidence-alignment: PARTLY_MEETS. Effect sizes and intervals are given for the decisive comparisons, but parity claims lack them and most of the analysis uses one sampling run, which the paper states openly.

Questions for the authors: (1) What are CLIP-F's average groups per wheel on each benchmark? (2) How large is the advantage over CLIP-F when only the total expected size of the support is corrected? (3) Which runs and which search underlie the calibrated differences in §5.3?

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
Reasons: Soundness: the claim of the highest EW-F among label-free decoders is well supported by shared samples, three runs, paired intervals and checks across backbones, prompts and wheel levels (S2). It is not higher because the gain over CLIP-F, which is the evidence closest to the central principle, largely disappears at matched group count and under transferred tuning on the main backbone (W1). Excitement: the question is neglected in OV-MER, and the findings on groups, understated support and reference density are useful (S4). The method itself is a small change of objective whose separate effect is modest (W1), and its scope is one metric on related benchmarks. Overall Assessment: I see a careful, honest paper that is clearly fit for Findings and borderline for the conference. The attribution problem in W1 decides against a higher score, while W2 to W6 are fixable in the text and weigh little. Reproducibility: prompts, sampling settings, constants, extractor settings and baseline rules are all given, and code release is announced. Access to the benchmarks depends on the terms of the MER challenges, and agreement of the re-implemented scorer with the official one is shown only indirectly.
Limitations and Societal Impact: The paper states its language, media and model boundaries, says that labels describe perceived and not felt emotion, and rules out decisions about individuals. This is adequate and deserves credit. It should add to the Limitations that the references are machine-seeded and partly unmapped (W2). It should also repeat there its own finding that most predicted pairs of emotions are alternatives and not mixtures, since a user could misread the output as a claim of mixed feelings.
What would raise or lower the Overall Assessment: Raise to 4: §4.2 and the contribution list separate the effect of the shared rate from the effect of predicting more groups, with the matched-size and transfer results in the main text (W1), and the cost ratio stands next to the parity claim (W3). Lower to 3 or below: the re-implemented scorer turns out to differ from the official one on identical predictions (question 2), or the 1.7-point gain continues to be presented as evidence for the shared-rate principle without the controls of Table 13 (W1).

## Review

The paper treats the number of emotions predicted per clip in OV-MER as a decision problem. It samples 16 answers from a frozen MLLM and returns the word set that maximises expected precision plus expected recall over emotion-wheel groups. It evaluates this decoder on three benchmarks and two model families, and then asks why recall-leaning settings win when labels are available.

From the domain side the paper is accurate in most respects. The metric is described as I know the official one, the main lines of OV-MER work are covered, and no novelty claim is contradicted by work I can name. My main reservation concerns what the gain over the closest decoder shows. A second, smaller one concerns how the references are characterised in the discussion of why answers name fewer emotions. That second point is the reason for the `warn` on D2; it leaves the measured results intact. My Phase 1 plan contains no condition about length.

Reference date: `unknown` (the PDF states no date), so literature coverage is judged as of 2026-12-25.

### S1: The benchmark metric is stated correctly and its aggregation is taken seriously
EW-F averages precision and recall over clips on each wheel, combines them, and then averages five wheels. This matches the official definition as I know it, including the exclusion of clips whose reference has no mapped group. Many OV-MER papers treat the score as if it were a per-clip F-score, so making the aggregation explicit is useful to the field. The paper also notes correctly that the mean of precision and recall has served as a ranking score before.
**Evidence Anchor**: equation: Eq. (1), §3.1, p. 3, and Appendix A.1, p. 12

### S2: Decoders are compared on identical evidence, with fair variants of the voting rules
All label-free decoders except greedy decoding use the same 16 answers. Voting is run on words and on groups, and Appendix B.3 reports that restricting word voting to mapped words does not close the gap. BALANCE stays first with a smaller backbone, with wheel level 2, with a second prompt, and on two trained checkpoints.
**Evidence Anchor**: table: Table 1, p. 5, with Tables 7, 8 and 10, p. 17

### S3: The comparison with published systems is documented honestly
Appendix B.2 names the source of the copied numbers, says that two systems receive face crops, explains why only OV-MERD+ is used, and says that the table compares complete systems. Running the public AffectGPT-RL checkpoint gives 67.86 for one answer against the reported 68.05, which is also indirect support for the re-implemented scorer.
**Evidence Anchor**: text: Appendix B.2, p. 15, "The methods differ in backbone, visual input, and training data"

### S4: The analysis yields findings that OV-MER practitioners can use
Three results are worth having whatever decoder is used: sampled answers agree on groups much more than on words, single answers name fewer groups than the references, and the best trade-off depends on how dense the references are. The last point is a sound recommendation for benchmark builders.
**Evidence Anchor**: table: Tables 11 and 14, pp. 18-19

### W1: The gain over the closest decoder comes from predicting more groups, not from the shared-rate principle
The argument of the paper is that EW-F calls for one precision-recall rate on all clips and that per-clip F-score maximisation is therefore the wrong objective. CLIP-F is the baseline that isolates this point, and §4.2 reports a 1.7-point advantage with both models. The paper's own controls show that little of that advantage belongs to the principle:
- At an equal number of groups, BALANCE minus CLIP-F lies between -0.66 and +0.63. Only one of six cases is significantly positive and one is significantly negative (Table 13).
- With one parameter tuned for each decoder, the averages are 71.66 against 71.33 and 67.47 against 66.72 (Table 1).
- With the parameter selected on the other two benchmarks, the lead is 0.12 [-0.09, 0.32] on the main backbone, although it is 1.29 [1.02, 1.54] on MiniCPM-o-2.6 (Appendix C.1).
- On per-clip F-score, BALANCE is at most 0.2 points below CLIP-F (Appendix C.2), so the two decoders are close at clip level.

The practical message is that equal weighting is a better label-free default than expected F1 because sampled answers understate the references. That is useful, but it is a different contribution from the one that the introduction puts first. The paper does say in §5.3 that the decoders are on par at equal group count, and the abstract names understated support as the main reason. However, §4.2 presents the 1.7 points without this qualification, the 0.12-point transfer result appears only in Appendix C.1, and neither the contribution list nor the conclusion separates the two effects. A reader working on OV-MER would leave with the wrong idea of what to adopt. I suggest moving the matched-size and transfer results into §4.2 and rewording the contribution accordingly.
**Severity**: Major
**Evidence Anchor**: table: Table 13, p. 19, rows "CLIP-F (β), equal words" and "CLIP-F (β), equal groups"
**Confidence**: 4 - recomputed from the printed tables; familiar with decoding and scoring for this task

### W2: The explanation of the reference gap does not match how the references were built
§5.3 explains the gap between answers and references by saying that a reference pools several people's judgements while an answer resembles one observer. No source is given, and Appendix B.1 describes something different. MER2025-FG annotators selected or added words starting from merged outputs of earlier challenge systems, and MER2026-FG follows the same protocol. In OV-MERD, which OV-MERD+ extends, an LLM extracted the words from descriptions that annotators had checked. Reference density therefore partly reflects the annotation pipeline: how many candidates were shown, the two-annotator rule, and the LLM extraction. In addition, 11-24% of reference words fall outside the mapping and are not scored (Table 4). The measured gap stands, but its reading as single observer versus pooled observers is a conjecture. The Limitations section should say that the references are machine-seeded and that part of the high group coverage may come from this.
**Severity**: Minor
**Evidence Anchor**: text: §5.3, p. 8, "a reference pools the judgments of several"
**Confidence**: 4 - the construction protocol is taken from Appendix B.1 and agrees with my knowledge of these datasets

### W3: The cost behind the parity claim is not visible in the main text
The abstract and conclusion say that a frozen 7B model is on par with the strongest fine-tuned systems. The abstract and §4.2 mention the 16 answers, but the size of the cost is only in Appendix B.5. The 70.07 result needs 43.09 s of GPU time per clip against 4.07 s for AffectGPT-RL, about 10.6 times as much. With the short-answer prompt, which has similar latency, BALANCE scores 67.7, level with one AffectGPT-RL answer. The strongest system, MER-R1, is known only from a published single number. One sentence in §4.2 with the cost ratio and the short-prompt score would give the claim its proper weight.
**Severity**: Minor
**Evidence Anchor**: table: Table 5, p. 16
**Confidence**: 4 - ratios recomputed from the table

### W4: The benefit of adapting set size to the clip is reported in the more favourable unit
§5.3 supports its claim that the number of emotions should vary with the clip by matching the average number of words, which gives 1.1-2.4 points. EW-F counts groups, and Table 13 also matches groups. There the benefit is 0.22 to 1.91 points, and one case is not significant (+0.22 [-0.34, 0.78]). The same section uses the group-matched comparison for CLIP-F, so both units should be reported here too. The claim survives in most cases, but it is weaker than the text suggests.
**Severity**: Minor
**Evidence Anchor**: text: §5.3, p. 7, "Assigning the same number of words to every clip lowers EW-F by 1.1–2.4 points"
**Confidence**: 5 - direct reading of Table 13

### W5: Average parity with the tuned voting schemes hides significant losses
§4.2 says that label-free BALANCE is on par with the tuned voting schemes, using averages over benchmarks. On the main backbone, MultiMER is significantly better on MER2025-FG (-0.81 [-1.54, -0.06]) and on MER2026-FG (-1.82 [-2.58, -1.05]), and BALANCE wins on OV-MERD+. These baselines use labels, so the losses do not count against the method, but the text should mention them. It should also say that Agent-MER and MultiMER are represented here only by their voting rules on samples from one model, not by the full systems.
**Severity**: Minor
**Evidence Anchor**: table: Table 6, p. 17, block "Voting schemes tuned on the evaluated benchmark"
**Confidence**: 4 - intervals read from the table

### W6: The selection of systems in the comparison with existing methods is not explained
§2 describes a line of inference-time systems that combine several models or runs. These are the closest relatives of a 16-sample decoder in spirit and in cost. Table 2 contains none of them, and the paper does not say whether they lack OV-MERD+ results or were left out for another reason. I cannot tell from the PDF whether such numbers exist. The same holds for the concurrent work that trains EW-F-oriented label selection on a frozen model. One sentence on the inclusion rule would be enough.
**Severity**: Minor
**Evidence Anchor**: absence: Table 2 and its discussion — expected an inclusion rule covering the multi-model and multi-run systems of §2; checked §2, §4.2, Table 2, Appendix B.2, Appendix B.3
**Confidence**: 3 - whether these systems report OV-MERD+ is not verifiable from the PDF

### Literature and terminology
Coverage of fine-tuning, reinforcement learning and ensembling for OV-MER is good, and the text states how earlier systems fix the number of labels. The multi-label and corpus-level metric literature is credited properly, so the theoretical part is not oversold. Two optional additions, neither counted as a weakness: Lian et al. (2023), "Explainable Multimodal Emotion Recognition", as the precursor of description-based labelling, and Dembczyński et al. (2012) on label dependence, which bears on the finding that treating groups as independent changes little.

### Questions for the authors
1. Table 1 and the calibration gains in Table 14 imply a remaining BALANCE minus CLIP-F difference of about 0.31 for the main backbone, while §5.3 gives 0.25. Is the calibration gain measured against a different baseline, for example one with independent groups?
2. Was the re-implemented scorer checked against the official code on identical predictions?
3. What does the backbone score with subtitles alone? This would help readers judge how much of the group coverage is multimodal evidence. It is a suggestion only.

~~~yaml suggested-references
- title: "Explainable Multimodal Emotion Recognition"
  authors: ["Lian, Z."]
  year: "2023"
  doi: null
  arxiv_id: "2306.15401"
- title: "On label dependence and loss minimization in multi-label classification"
  authors: ["Dembczyński, K.", "Waegeman, W.", "Cheng, W.", "Hüllermeier, E."]
  year: "2012"
  doi: null
  arxiv_id: null
~~~

---

# Reviewer 3 (tâm lý học cảm xúc, gán nhãn)

## Scores

Reviewer Confidence: 4
Soundness: 4
Excitement: 3.5
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: The main claims are supported by three benchmarks, two model families, paired intervals, component ablations and a calibration test (S1, S2). The weaknesses concern the explanation of the reference gap (W1), the reading of predicted pairs (W2) and one favourably chosen range (W4), and none of them overturns a main claim. Excitement: The separation of metric and evidence and the finding on reference density are of interest beyond this task (S1, S2). The method itself is a deliberate application of a known linearization, and its advantage over the per-clip decoder largely comes from predicting larger sets, as the paper says. Overall Assessment: This is a careful and candid paper that I would be glad to see accepted, close to the main conference bar. I stop at borderline because the scope is one metric in one task and because the meaning of the predicted sets, which the title puts first, is the least developed part (W2, W3). Reproducibility: Prompts, sampling settings, candidate limits, baselines and scoring are described in detail, and the paper says that code is released with it. The clips come under academic terms that forbid redistribution, so a reader must obtain them separately, and I could not inspect the code.
Limitations and Societal Impact: The limitations are honest about the metric, the Chinese film and television source and the two model families, and the ethics section separates perceived from felt emotion and excludes decisions about individuals; I credit this. What is missing is specific: who could be harmed by a wrong or overlong set, how a user would recognise such an error, and the risk that annotators anchor on suggestions (W3). The English label mapping, which drops up to a quarter of the reference words, also deserves a mention (W5). These are additions of a few sentences and do not call for an ethics review.
What would raise or lower the Overall Assessment: It would rise to 4 if the paper reported the both, one or neither split for predicted pairs and stated the result where the title's promise is summarised (W2), and if it replaced the observer analogy with an account that fits the annotation protocols (W1). Clear guidance on presenting the set to a reviewer would add to this (W3). It would fall to 3 if the split showed that a large share of pairs have neither group in the reference while the text kept calling them alternatives (W2), or if another reviewer showed an error in the derivation or in the baseline implementations, which I did not audit.

## Review

I read this paper as a researcher in emotion psychology and human label variation. I checked the small worked examples in §3.3 and §3.4 and they are right, but I leave the proofs and baseline implementations to the other seats.

The paper asks how many emotions a system should name when it has only sampled model answers and no labels. It shows that the corpus-level metric calls for one precision-recall exchange rate on all clips, fixes that rate at one, and then studies what the samples say about the references. An adjacent-field reader can state the problem, the decision and the metric after two pages. No block condition of my plan holds: the constructs are defined, annotation labels are not equated with inner states, and use for decisions about individuals is ruled out. The warn comes from what the paper says about annotators and from how predicted sets may be read. None of the weaknesses below undermines the decoder or its reported advantage. I consider all of them repairable in the text or with analyses of existing outputs.

### S1: Separates the value of an extra emotion from the evidence for it
The argument that a tuned cutoff settles two questions at once is clear and useful beyond this task. It lets a reader distinguish what the metric rewards from what the model believes, and §5.3 follows the distinction through with calibration.
**Evidence Anchor**: text: §1, p. 2, "Any such rule settles two questions at once."

### S2: Treats reference density as a property of the benchmark
The paper shows that the best rate moves with the number of emotions in the references, that the sampled answers do not reveal this number, and that no fixed rate is best throughout. It then recommends reporting density. This is a valuable message for anyone who builds or compares multi-label annotation resources, and it is a candid boundary on the authors' own default.
**Evidence Anchor**: figure: Figure 4(c) and 4(f), p. 7, read with Tables 14 and 15, p. 19

### S3: Asks whether a multi-emotion prediction is a mixture or an open question
Work on multi-label emotion prediction often leaves this ambiguity unspoken. The paper names it in the introduction, returns to it with numbers, and reports a result that is unflattering to its own title.
**Evidence Anchor**: text: §5.3, p. 8, "co-occurrence in the answers is a useful, though imperfect, indicator of a genuine mixture"

### S4: Honest scope and use statements
The ethics section distinguishes perceived from felt emotion and excludes decisions about individuals. The limitations name the Chinese film and television source. The example figure shows a clip on which a competing decoder is closer to the reference, and inference cost is reported even where it is unfavourable.
**Evidence Anchor**: text: Ethical Considerations, p. 9, "describe how observers perceive a scene and may differ from what a person feels"

### W1: The single-observer analogy does not match how the references were made
**Severity**: Minor
**Evidence Anchor**: text: §5.3, p. 8, "An answer resembles the report of a single observer, whereas a reference pools the judgments of several."
**Confidence**: 4 — research on human label variation and annotation design; I rely on the paper's own account of the protocols

This sentence is the paper's only account of why references are denser than answers, and it has no source. Appendix B.1 describes something different. On MER2025-FG the annotators selected or added words starting from merged outputs of earlier challenge systems, and only words chosen by at least two annotators were kept. MER2026-FG follows the same protocol. For OV-MERD, an LLM extracted the words from descriptions that annotators had checked. So the references are verified, partly machine-seeded lists, not a pool of spontaneous reports. The agreement filter also removes minority readings, which is the opposite of pooling.

This matters for interpretation. Ticking plausible items on a supplied list and naming emotions freely are different tasks, and survey research shows that response format changes how many items people endorse. The gap in Figure 1(d) may therefore reflect elicitation format and the seeding systems as much as the number of observers. The measured gap and the calibration test do not depend on the analogy, so the main result survives. The closing suggestion to estimate the gap from annotation guidelines would even become stronger if the text said that density is largely a product of the protocol.

Suggestion: move one sentence on each protocol into §5.3, present the analogy as a hypothesis, and name list-based verification and machine seeding as alternatives.

### W2: "Alternatives" is inferred from the reference not containing both groups
**Severity**: Minor
**Evidence Anchor**: text: §5.3, p. 8, "Most predicted pairs therefore represent alternatives"
**Confidence**: 4 — direct reading of the reported percentages; mixed-emotion research background

The introduction defines two readings of a multi-emotion prediction: emotions that occur together, or an open question about which one is present. The evidence for the second reading is that the reference contains both groups in 21–39% of the pairs that answers name together and in 9–17% of the others. A pair that is not jointly present may have one correct member or none. Only the first case fits an open question between a present and an absent emotion; the second is simply an error. The paper does not report this split. The high coverage of reference groups by the 16 answers does not settle it, because it concerns recall, not predicted pairs. A genuine mixture may also be missing from the reference because of the two-annotator filter.

The consequence for readers is also understated. Combining the ends of the reported ranges, roughly 15–31% of the predicted pairs are jointly in the reference. The abstract and conclusion do not say that most multi-emotion outputs are not confirmed mixtures, while the title invites that reading.

Suggestion: report the share of pairs with both, one or neither group in the reference, separately for co-named and other pairs, and carry one sentence of the result into the conclusion.

### W3: The proposed hand-over to human reviewers does not convey what the reviewer needs, and failure modes are missing
**Severity**: Minor
**Evidence Anchor**: text: Ethical Considerations, p. 9, "so that uncertain predictions can be passed to human review"
**Confidence**: 4 — work on responsible use of emotion recognition with human oversight

The decoder returns a flat set. It grows to 4.1–4.8 words on the least consistent fifth of the clips, where its precision is 41–53%. A user who sees the longest list on the least reliable clips could take it for a rich emotional state. The support value that the ethics section offers says how often a group was named. It does not say whether two groups were named together or as rivals, although §5.3 finds that co-occurrence carries this information. The paper also shows that low support is understated relative to the references, so the raw number needs an explanation when shown to a person.

The named use, assisting annotators, has its own risk: annotators may anchor on the suggested set. That is more than hypothetical here, because two of the benchmarks already started from system outputs. A decoder tuned to such references and then used to create new ones could reinforce the same vocabulary. The section does not say who could be harmed by a wrong set or how such errors would appear.

I credit the exclusion of decisions about individuals. Two or three sentences would close the gap: report co-naming next to support, warn that a long list signals disagreement, and mention anchoring and the people portrayed or assessed.

### W4: The benefit of varying the number of emotions is quoted only in the more favourable unit
**Severity**: Minor
**Evidence Anchor**: table: Table 13, p. 19, rows "One size for all clips, equal words" and "One size for all clips, equal groups"
**Confidence**: 4 — figures compared directly between §5.3 and Table 13

The main text says that a uniform size lowers EW-F by 1.1–2.4 points at an equal average size. That is the comparison at equal words. At equal groups, the cost is 0.22–1.91 points, and one of the six intervals includes zero. Groups are the unit in which the metric works and in which the paper locates the evidence, so a reader who wants to know whether the number of emotions should vary needs this row. The conclusion that size should follow disagreement still has support from five of six cases and from the shuffling test. Similarly, "on par" with the per-clip decoder at equal groups covers one case in which BALANCE is significantly behind (−0.66 [−1.18, −0.13]) and one in which it is significantly ahead.

Suggestion: quote both ranges in §5.3.

### W5: Scores and sizes are hard to translate for readers outside the task
**Severity**: Minor
**Evidence Anchor**: table: Table 1, p. 5, column "Words" and its caption, read with Table 4, p. 14, and Table 14, p. 19
**Confidence**: 3 — reader's perspective from an adjacent field; conventions of this benchmark community may differ

Table 1 sets 2.6 predicted words beside 5.0 reference words, which suggests that BALANCE names half as many emotions as people do. Table 14 gives a different picture at the level that is scored: 1.74–2.07 groups against 1.66–2.19 with the same model. Part of the difference is that only 75.9–88.7% of the reference words are in the official mapping, so up to a quarter of what annotators wrote never counts. This is stated in the appendix but not connected to the phrase "how many emotions annotators name". The scored number is a count of English wheel groups, for scenes that are mainly Chinese.

There is also no account of what a gain of about two or eight points means for a clip, and no human agreement level or clip-independent reference point beside the oracles. I do not ask for a user study. A groups column in Table 1 and one sentence that expresses the gain as groups found or falsely named per clip would be enough.

### Assumption audit
The explicit assumption that sampled answers stand in for references is examined well. The implicit one is that the reference count is a fact about the scene. The density analysis undermines this assumption, and I would encourage the authors to say so directly: "how many emotions to predict" means how many this protocol and mapping would credit, not how many are felt or perceived. That reading strengthens the contribution, because it helps to explain why the answers alone do not reveal the right rate.

### Cross-disciplinary connections
As an outsider to decoding research, I see three useful links, all optional. Survey methodology has studied how checklists and item-by-item questions change the number of endorsed options (Smyth et al., 2006), which bears on W1. Work on mixed emotions separates co-activation from alternation or uncertainty (Larsen et al., 2001), which bears on W2. Research on perceiving emotion from faces shows dependence on context and culture (Barrett et al., 2019; Masuda et al., 2008), which would support the limitation about Chinese clips and could be extended to the English labels.

~~~yaml suggested-references
- title: "Comparing Check-All and Forced-Choice Question Formats in Web Surveys"
  authors: ["Smyth, J. D.", "Dillman, D. A.", "Christian, L. M.", "Stern, M. J."]
  year: "2006"
  doi: null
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
- title: "Placing the face in context: Cultural differences in the perception of emotion from facial expression"
  authors: ["Masuda, T.", "Ellsworth, P. C.", "Mesquita, B.", "Leu, J.", "Tanida, S.", "Van de Veerdonk, E."]
  year: "2008"
  doi: "10.1037/0022-3514.94.3.365"
  arxiv_id: null
~~~

### Questions for the authors
1. Among predicted pairs that are not jointly in the reference, how often is one group present and how often neither?
2. For OV-MERD+, how many annotators checked each description, and is "pools the judgments of several" accurate there?
3. Would you recommend showing a user the full set, or the set together with which emotions were named in the same answers?

---

