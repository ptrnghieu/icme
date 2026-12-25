# Ba bản review ARR (mô phỏng, PDF 20 trang sau khi sửa, 2026-12-25)

# Reviewer 1 (lý thuyết quyết định, thống kê)

## Scores

Reviewer Confidence: 4
Soundness: 4
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: the proofs are correct, the main comparison is paired and controlled (S1, S2), and the claim of the highest label-free EW-F is supported in all six cases; W2, W3 and W4 concern secondary claims that need intervals or more careful wording, not new experiments. Excitement: the question is useful and the analysis of why sampled answers understate the reference is informative (S3), but the decoder is a small step from known linearization results, and the part of the gain that belongs to the shared rate itself is small (W1). Overall Assessment: this is a sound and carefully analysed paper that I would accept to Findings without hesitation and consider borderline for the conference, mainly because of W1 and the modest scope of the insight. Reproducibility: prompts, settings, grids and tie-breaking are given (S4) and code release is stated, but the benchmarks must be obtained from their distributors and sampling adds some variation.
Limitations and Societal Impact: The limitations section covers the metric, the mostly Chinese film and television data, the two model families and the unused reference density, and the paper is open about unfavourable results. The ethics section separates perceived from felt emotion, restricts the intended use to research on recorded media with human oversight, and explains that long lists signal uncertainty. The possible dependence among clips from the same source should be added (W5).
What would raise or lower the Overall Assessment: It would rise to 4 if a constant-β sweep for CLIP-F and an explicit account of the reversal in Table 15 showed a clear benefit of the shared rate beyond prediction size (W1), together with paired intervals for the tuned comparison (W2). It would fall to 3 or below if one constant β, fixed without the evaluated labels, matched or exceeded BALANCE on most benchmarks (W1), or if a bootstrap by source removed the significance of the lead over CLIP-F (W5).

## Review

The paper treats the number of emotions to predict as a decision problem under a corpus-level F-score. It derives a condition with one precision-recall rate shared by all clips, fixes that rate at one, and evaluates the resulting decoder on three benchmarks and two model families. The main empirical claim, that BALANCE has the highest EW-F among the label-free decoders tested, is well supported: the leads over greedy decoding, MBR and CLIP-F have paired intervals above zero in every case. I found no error that threatens it. The weaknesses below concern secondary claims: how the gain is attributed, how the rate of one is justified, and how some comparisons are reported. All can be repaired by rewording or by reanalysing existing predictions.

What I checked. I worked through Lemma 1, Lemma 2 and Propositions 1 to 3 and found them correct as stated. I also tested the guarantee of Proposition 3 on 30,000 small random problems in which every subset of five groups was a candidate; no violation appeared, and the smallest observed shares were close to the stated bound. The worked examples in §3.3 and §3.4, the count of 2,509 candidate sets, the averages in Table 1 and the ranges that §5.2 and §5.3 take from Tables 7, 14 and 15 agree with the printed values up to rounding. Results copied from other papers into Table 2 are not verifiable from the PDF.

### S1: The formal results are correct and their scope is stated
**Evidence Anchor**: equation: Eq. 3, with Lemma 1 and the proof of Proposition 1 on pages 12-13
The exact identity in Lemma 1 gives a short proof and also yields a computable upper bound on the best label-free objective. The step from one wheel to five is handled explicitly, including the different wheel weights in Eq. 5 and in J. The manuscript credits earlier linearization results.

### S2: The main comparison is well controlled
**Evidence Anchor**: table: Table 6, rows Greedy decoding, MBR and CLIP-F
All sampling-based decoders receive the same 16 answers. The differences are paired by clip, averaged over three runs, and Holm-corrected for the six comparisons with CLIP-F. Appendix A.3 also rules out two confounds, since the lead over CLIP-F remains when both decoders search exhaustively and when both weight the wheels alike.

### S3: The analysis tests its own explanation and reports unfavourable results
**Evidence Anchor**: table: Table 13, rows CLIP-F at equal words and at equal groups
The matched-size comparison shows that CLIP-F catches up once it predicts equally many groups, and the text says so. The cross-fitted calibration study then separates an error in the number of emotions from an error in their relative support. Few decoding papers examine their own gain this closely.

### S4: The procedure is described in enough detail to rerun
**Evidence Anchor**: text: Appendix B.2 "Descriptions are sampled at temperature 1.0 and min-p 0.05"
Prompts, extraction settings, candidate limits, tie-breaking, tuning grids and sensitivity to K, M, N and the sampling settings are given. The re-implemented scorer is supported by the reproduction of one trained system's reported score.

### W1: The share of the gain that is due to the shared rate itself is small, and part of the evidence stays in the appendix
**Severity**: Minor
**Evidence Anchor**: table: Table 15, block "Only the relative support corrected", row BALANCE minus CLIP-F
**Confidence**: 4 - expertise in F-measure optimization and ablation design
The theory motivates a rate shared across clips, but the lead of about 1.7 points over CLIP-F comes mostly from a more recall-oriented operating point. At equal numbers of groups the difference is -0.66 to +0.63 (Table 13). With calibrated support it is 0.25 [-0.01, 0.50] and 0.50 [0.22, 0.75]. The paper states both results. It does not discuss that, when only the relative support is corrected, BALANCE falls behind CLIP-F in four of six cases, by up to 0.97 points. Its advantage therefore depends on which error the sampled answers contain, not only on how the metric aggregates clips. A constant weight β for CLIP-F, applied to all benchmarks, is also missing as a control, although Figure 4d gives the corresponding sweep for λ. I suggest adding that sweep, mentioning the reversal in §5.3, and saying plainly which part of the gain belongs to the shared rate and which to the larger predictions.

### W2: The label-informed claim has no intervals, and the transfer result is not in the main text
**Severity**: Minor
**Evidence Anchor**: text: §4.2 "achieves the best result in five of six cases"
**Confidence**: 5 - direct reading of Table 1 and Appendix C.1
In the tuned block of Table 1, BALANCE leads CLIP-F by 0.11 to 0.85 points, with the hyperparameter chosen on the evaluated benchmark and no paired interval. Several of these leads are close to the reported run-to-run deviations. When the hyperparameters come from the other two benchmarks, the lead with the main backbone is 0.12 [-0.09, 0.32], which is reported only in Appendix C.1. Paired intervals for the tuned rows and one sentence in §4.2 on the transfer result would let readers judge this claim.

### W3: The rate attributed to the per-clip objective is a heuristic, not a derived quantity
**Severity**: Minor
**Evidence Anchor**: text: §5.3 "the rate implied by the per-clip objective falls"
**Confidence**: 5 - checked by hand with the paper's own example
The rate (p/r)^2 for a single clip applies the corpus-level condition with n = 1. The converse of Proposition 1 holds only up to a term of order 1/n, which is not small there. The example in §3.3 shows the problem. The per-clip objective keeps only the first emotion, where p = r = 0.69 and the implied rate is 1. The text itself says that any rate above 0.6 would add the second emotion, so the chosen set does not maximize Eq. 3 at its own implied rate. Appendix A.3 calls the rate an approximation, but gives a different reason, and §5.3 says "As derived". The direct evidence in Figure 4a, that CLIP-F predicts fewer words on inconsistent clips, is sound and sufficient. The rate could be presented as a local description, or replaced by the exact exchange rate for adding one group.

### W4: The case for a rate of exactly one is weaker than the abstract suggests
**Severity**: Minor
**Evidence Anchor**: text: Abstract "we bound what this weighting alone can cost"
**Confidence**: 4 - expertise in decision theory for non-decomposable metrics
Proposition 2 bounds the gap between the arithmetic and harmonic means. It does not bound what is lost by choosing λ = 1 instead of another rate on the same answers. That loss is 0.06 to 2.01 points in Table 15, while the bound is at most 0.28. The paper assigns the remainder to the evidence, which is a reasonable decomposition and is explained in §3.4 and §5.3, but the abstract can be read as a bound on the practical cost. The guarantee in Proposition 3 assumes accurate expectations, which §5.3 shows do not hold. In Table 16, the range that contains the human densities of all three benchmarks (1.4-2.2 groups) has 1.25 as its minimax rate, and retaining 95.1% in the widest range can mean a loss of several points. The authors already say that no fixed rate is best throughout. I suggest qualifying the abstract and presenting λ = 1 as a neutral convention that performs well.

### W5: The intervals treat clips as independent
**Severity**: Minor
**Evidence Anchor**: absence: Appendix B.1 and Appendix C.1 — expected a statement on clips that share a film, series or speaker and a bootstrap that respects this grouping; checked §4.1, Limitations, Appendices B.1, C.1 and D, and the captions of Tables 4, 6 and 13
**Confidence**: 3 - standard inference issue; the grouping in these data is not visible in the PDF
The clips come mainly from films and television series, so several may share a source, a scene or a speaker. Resampling single clips then tends to give intervals that are too narrow. The large leads over greedy decoding and MBR are unlikely to change, but intervals close to zero could, such as those for AffectGPT-RL in Appendix C.5. Overlap between benchmarks is excluded by clip name only, which also matters for the cross-benchmark transfer. A bootstrap by source, where the metadata allow it, or a sentence on this limitation would be enough.

### W6: The benefit of varying the size by clip is reported only against size-matched baselines
**Severity**: Minor
**Evidence Anchor**: figure: Figure 4b, curve "same size for every clip"
**Confidence**: 4 - values between the markers are read from the plot
§5.3 reports that a uniform size costs 1.1 to 2.4 points at an equal number of words. The curve in Figure 4b shows that a constant size of about four words, with the same objective and candidates, loses only about 0.7 to 1 point on average, which is less than CLIP-F loses. At equal numbers of groups, one of the six differences also has an interval that includes zero (Table 13). Adaptive size still helps, but a constant size is a strong and simple label-free control. It should be named in the text, because the paper's question is how many emotions to predict.

### Questions for the authors
1. How many groups does CLIP-F predict after the calibration steps in Table 15? This would test directly the statement that understated support is the main reason why it predicts too few emotions.
2. Were N, K, M and the sampling setting chosen by the EW-F of BALANCE or by another criterion? MER2025-FG served for this choice and is also an evaluation benchmark, although the reported sensitivity is limited and the other two benchmarks agree.
3. In Proposition 3 the interval constrains the precision-recall ratio of the decoder's own predictions, which itself changes with λ. Can the comparison of rates be restated for a fixed set of problems?

My Phase 1 plan contains no condition about length, so none had to be set aside.

---

# Reviewer 2 (OV-MER, giải mã nhiều mẫu)

## Scores

Reviewer Confidence: 4
Soundness: 4
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: the label-free claim is supported on three benchmarks, two model families, a further backbone, a second prompt and two trained models with paired intervals (S2), and the source of the gain is tested directly (S3). The weaknesses W1 to W5 concern wording, placement and qualification and leave the main claims standing. Excitement: the insight about how EW-F aggregates clips and the advice on reference density are useful to anyone working on OV-MER (S1, S3). The method adapts known linearization results, and its advantage over the closest decoder is an effect of output size that largely vanishes at equal size (W2), so the interest is solid but bounded. Overall Assessment: the paper is sound and clear enough for Findings and has a reasonable case for the main conference because of its analysis. W2 and the held-out result in W4 keep me from a full conference score. Reproducibility: prompts, sampling settings, extractor, constants, baseline rules and the scoring procedure are specified, and the text says that code is released. The clips must be obtained under the challenge terms, and the preliminary experiments that fixed the constants are described only briefly.
Limitations and Societal Impact: The limitations are honest about the focus on one metric, the mainly Chinese film and television sources and the two model families. The ethics section separates perceived from felt emotion, excludes decisions about individuals and proposes passing uncertain cases to human review. The provenance of the references (W1) and the share of reference words that the metric ignores should be added.
What would raise or lower the Overall Assessment: It would rise to 4 if the main text reported the per-clip result (W2) and the held-out comparison (W4), and if the rate of one proved competitive with parameters transferred from other benchmarks (Question 1). It would fall to 3 if transferred parameters were clearly better for CLIP-F than the label-free rule, since the practical case for the method would then be weaker. It would also fall if the constants had been selected on MER2025-FG labels in a way that favoured BALANCE over the baselines (Question 2). Correcting W1, W3 and W5 would improve accuracy without changing the score.

## Review

The paper asks how many emotion words an OV-MER system should output when no labels are available. It observes that EW-F averages precision and recall over clips before combining them, derives that one precision-recall exchange rate should apply to every clip, and fixes that rate at one. The resulting decoder combines words from 16 sampled answers of a frozen MLLM. It is best among the label-free decoders on three benchmarks with two model families, and the analysis explains where the gain comes from.

From the domain side the work is accurate and unusually candid. The metric is described as I know it, the main OV-MER lines are covered, and the baselines share the same samples. I found no defect that undermines a main claim. My warn on D2 concerns the wording about what the "human references" are (W1). The other points concern how much the results say about emotion recognition, and results that are in the appendix but should be visible in the main text.

### S1: The metric is analysed correctly and the analysis is useful to the field
**Evidence Anchor**: equation: Eq. 1 and Eq. 3, §3.1 and §3.3, p. 3

OV-MER papers report EW-F routinely but seldom discuss that it is an F-score of clip-averaged precision and recall. The paper draws the practical consequence, credits the known linearization results, and gives worked thresholds in §3.4 that I recomputed and found correct (one third for the second emotion, one eighth for the third).

### S2: The decoder comparison is controlled and broad
**Evidence Anchor**: table: Table 1, p. 5, with Tables 6, 8, 9, 10 and 11

All sampling-based decoders use the same 16 answers. The advantage over CLIP-F and MBR holds on three benchmarks, two model families, a smaller backbone, the finer wheel level, a second prompt and two trained emotion models. Word-level and group-level voting are both included in the label-free block.

### S3: The analysis explains the gain instead of only reporting it
**Evidence Anchor**: table: Table 15, p. 20, and Table 13, p. 19

The equal-size comparison, the calibration experiment and the thinned references separate the effect of the metric from the effect of under-naming by the model. The advice to report reference density for a benchmark is concrete and valuable for people who build OV-MER test sets.

### S4: Prior OV-MER work is covered well and positioned fairly
**Evidence Anchor**: text: §2, p. 2, "The number of predicted emotions is rarely studied in its own right"

Supervised fine-tuning, wheel-based reinforcement learning, evidence-based reasoning and multi-model combination are all represented. Concurrent work is named as such, and one concurrent label-free threshold is implemented and compared.

### W1: "Human references" and "emotions annotators name" misdescribe how the reference lists were built
**Severity**: Minor
**Evidence Anchor**: text: §3.4, p. 4, "The best rate thus depends on how many emotions annotators name, which is unknown without labels."
**Confidence**: 4 — familiar with how OV-MER references are constructed; provenance checked against Appendix B.1

Appendix B.1 says that the MER2025-FG annotators selected or added words starting from the merged outputs of earlier challenge systems, that MER2026-FG follows the same protocol, and that the OV-MERD+ words descend from an LLM extraction over checked descriptions. The length of these lists is therefore partly a product of the pipeline and not a count of what annotators name on their own. Yet the abstract closes with a contrast between sampled answers and "human references", and §3.4 speaks of what annotators name. A reader may conclude that people perceive more emotions than the model expresses, whereas the comparison is between one model answer and a verified list that was often pooled from several systems. §5.3 does say that references are compiled more exhaustively, so the meaning is recoverable and no number changes. Call them "human-verified references" throughout, give their origin in one sentence of §4.1, and phrase the abstract's last sentence accordingly.

### W2: The gain over CLIP-F is a gain in output size under corpus averaging, and the main text omits the per-clip result
**Severity**: Minor
**Evidence Anchor**: text: Appendix C.2, p. 16, "at most 0.2 points lower than with CLIP-F"
**Confidence**: 4 — read Table 7, Table 13, §5.3 and Appendix C.2 together

§5.3 states openly that the larger predictions account for the improvement, and that at an equal number of groups the two decoders differ by −0.7 to 0.6 points. Table 7 shows the same: precision falls and recall rises on every benchmark. What the main text leaves out is the F-score of single clips, for which the appendix claims no advantage over CLIP-F, only that BALANCE is at most 0.2 points lower. For an OV-MER reader this matters: the evidence ties the 1.7 points to the aggregation of the metric and the density of the references, and does not show better identification of emotions within a clip. This does not contradict the claims, which are about EW-F, but §4.2 should report the per-clip result beside the 1.7 points.

### W3: The system-level comparison in §4.2 leaves out the paper's own matched result
**Severity**: Minor
**Evidence Anchor**: table: Table 2, p. 5, read with Table 5 and Appendix B.5, p. 16
**Confidence**: 4 — checked §4.2, Appendix B.2, B.5 and C.5 for the qualifications

The main text says that BALANCE surpasses AffectGPT-RL. It also mentions 16 answers against one and refers to the appendix for cost. Appendix B.5 adds that with the short-answer prompt the score is 67.7 against 67.9 for one AffectGPT-RL answer (−0.20 [−2.70, 2.21]), at 4.1 times its GPU time, and that the description prompt behind the 70.07 costs 10.6 times as much. Appendix C.5 gives a lower interval end of 0.06 for the headline comparison. "Close to the strongest fine-tuned systems" remains fair, but "surpassing" depends on the prompt. One sentence with these figures in §4.2 would settle it.

### W4: The label-informed comparison favours BALANCE more than the held-out evidence does
**Severity**: Minor
**Evidence Anchor**: text: Appendix C.1, p. 16, "With hyperparameters selected on the other two benchmarks"
**Confidence**: 4 — compared Table 1, Table 6, Appendix B.3 and Appendix C.1

Best in five of six cases is obtained by tuning on the evaluated benchmark, which the table states. With hyperparameters selected on the other two benchmarks, the lead over CLIP-F is 0.12 [−0.09, 0.32] with the main backbone and 1.29 [1.02, 1.54] with MiniCPM-o-2.6, and this appears only in the appendix. In addition, both tuned voting schemes count words, while the paper itself shows that group support is far more informative (§5.1) and that moving a label-free threshold from words to groups adds up to several points (Table 10). The lead over tuned voting therefore mixes the counting unit with the decision rule. A tuned threshold on group support would separate them; short of that, a sentence of qualification is enough.

### W5: Group coverage is reported without a reference level
**Severity**: Minor
**Evidence Anchor**: figure: Figure 1(b), p. 1, discussed in §5.1, p. 6
**Confidence**: 3 — the size of the pooled candidate set is not printed, so the magnitude cannot be checked from the PDF

A level-1 wheel has few groups (wheel 1 has six), and the pool of 16 answers can name many of them. Coverage of 86–91% of reference groups against 20–44% of reference words is thus partly expected from the coarser unit. The AUROC values and the overlap between answers to different clips in Table 12 do support the conclusion that groups carry the evidence, so the claim stands. The number of groups in the pool, or the coverage by answers to another clip, would make the figure interpretable.

### Detailed Comments

**Literature Review.** Reference date: unknown; coverage date: 2026-12-25. Coverage of OV-MER is good, and the decision-theoretic lineage is credited. I could not verify the numbers taken from other papers in Table 2 from the PDF alone. The gap argument is persuasive: earlier systems do set label counts by limits, penalties or tuned cutoffs.

**Theoretical Framework.** Expected-utility decoding suits the question and is applied, not merely named. The link from the optimal rate to equal weights is a robustness choice under unknown density and is presented as such. Table 15 shows that a rate of 1.25 is better in all six cases, and the paper reports this openly.

**Academic Argument Quality.** Terminology is precise apart from W1. The treatment of mixtures and alternatives is careful: only 21–39% of the predicted pairs that co-occur in answers are both in the reference, so a multi-word output should not be read as a detected mixed emotion, and the paper does not claim that it should.

**Contribution to the Field.** The addition is a label-free, training-free decoding rule and a clear account of how EW-F and reference density determine prediction size. The mathematical core adapts known results; the value lies in the application and the analysis.

**Missing Key References.** None that changes a claim. As a suggestion, the literature on set-valued prediction in multi-class classification studies the same choice of set size under uncertainty and fits the "mixed evidence" reading in §1: del Coz et al. (2009) and Mortier et al. (2021).

**Later Work the Authors May Want to Note.** None.

### Questions for Authors
1. How does BALANCE with a rate of one compare with CLIP-F, and with BALANCE itself, when their parameter is chosen on the other two benchmarks? Public OV-MER labels exist, so this is the practical alternative to a label-free rule.
2. Which quantities guided the preliminary experiments on MER2025-FG, and did they use its reference labels? It is also an evaluation benchmark, and the one with the largest gains over CLIP-F.
3. How many groups per wheel does the pool of 16 answers contain on average?

### Minor Issues
- About a quarter of the reference words of MER2025-FG and MER2026-FG lie outside the official mapping (Table 4) and are never scored. This inherited limit of the metric deserves a sentence in Limitations.
- Table 1 names Agent-MER and MultiMER although only their voting rules are applied to samples of one model; a note in the caption would prevent misreading.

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
Soundness: 4
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: The main claims (a shared rate under EW-F, a bounded cost of equal weights, the best label-free EW-F in all six cases) are backed by proofs, paired intervals and controls for prediction size, and the authors test their own explanation with calibrated support (S3). The remaining issues concern the reading of "genuine mixture" (W1) and "too few" (W2) and do not affect these claims. Excitement: Separating what the metric rewards from what the evidence supports is a clear idea, and the reference-density analysis is useful beyond this task (S2, S3). The appeal is limited by the focus on one metric and by a lead over the closest decoder that appears in the corpus score but not clearly in single clips (W3). Overall Assessment: This is a careful and complete paper with an accessible argument, and none of my findings is Major. I stop at 3.5 because its meaning for people who use the predicted sets is less developed than its meaning for the benchmark (W3, W4). Reproducibility: Prompts, sampling settings, constants, search procedure and baselines are specified in Appendices A.3 and B, and the paper says that code is released. The benchmarks are available only under the terms of the challenges, and I could not inspect the code, so I do not give the highest score.
Limitations and Societal Impact: The discussion is adequate and more specific than usual: it separates perceived from felt emotion, excludes decisions about individuals and proposes a route to human review, for which the authors deserve credit. It should add the concrete failure mode that about half of the suggested groups are absent from the reference on the least consistent clips, where the lists are longest (W4). It should also mention the English translation of the subtitles and the words that the wheels do not cover (W5).
What would raise or lower the Overall Assessment: It would rise to 4 if the main text stated the per-clip result against CLIP-F and what it means for a user (W3), and if the claims about mixtures and "too few" emotions were worded to match the evidence (W1, W2). Reporting the "neither" share and a co-naming signal for reviewers would strengthen this further (W1, W4). It would fall if the released code did not reproduce Table 1, or if a revision presented the size of the predicted set as the number of emotions that people feel or perceive (W2).

## Review

I read this paper from the side of emotion psychology and research on human label variation. I may not know every convention of decoding research.

The paper asks how many emotion words a system should return when it sees only sampled answers from a frozen model. It shows that EW-F calls for one precision-recall exchange rate across all clips, fixes that rate at one, and tests the resulting decoder on three benchmarks. The problem is easy to follow from outside the subfield, and the central empirical claims are supported by the printed evidence. My concerns are about interpretation: what a predicted set means, what "too few" means, and what a person who sees one clip gains. None of them threatens the main result, and all can be addressed with text or with small analyses of existing outputs. The D4 warning rests on W1.

### S1: The decision is explained in terms an outsider can follow
**Evidence Anchor**: text: §3.4, p. 4 "An emotion is kept when the recall it is expected to add exceeds the precision it is expected to cost."

The introduction states the dilemma with everyday examples. The one-third and one-eighth rules in §3.4 then turn the formula into something a psychologist or an interface designer can reason about.

### S2: The two readings of a multi-emotion prediction are named and examined
**Evidence Anchor**: text: §1, p. 2 "mixed feelings, when they occur together, or for mixed evidence, when it remains open which of them is present"

Work on emotion recognition often merges co-present emotions with uncertainty between emotions. This paper separates them at the start and returns to the distinction with data in §5.3, including the unflattering result that about half of the predicted pairs have only one member in the reference.

### S3: Reference density is treated as a property of the annotation protocol
**Evidence Anchor**: table: Table 15, p. 20 (blocks "Groups per wheel" and "Human references reduced to one emotion")

The authors do not assume that the reference size is the true number of emotions. They note that references are compiled more exhaustively than a single answer, thin them, and show that the best rate moves and that the lead over CLIP-F shrinks, with one negative case. The advice to report reference density is useful to anyone who builds subjective-label benchmarks.

### S4: The intended use is bounded, and the costs are disclosed
**Evidence Anchor**: text: Ethical Considerations, p. 9 "Emotion labels describe how observers perceive a scene and may differ from what a person feels."

The section limits the decoders to recorded media, excludes decisions about individuals and leaves the final say to annotators. Appendix B.5 openly gives the additional GPU time.

### W1: References cannot show that a pair is a genuine mixture
**Severity**: Minor
**Evidence Anchor**: text: §5.3 "Mixtures and alternatives", p. 8 "co-occurrence in the answers is a useful, though imperfect, indicator of a genuine mixture"
**Confidence**: 4 (human label variation and mixed-emotion research)

A reference that contains both groups is taken as evidence of a mixture. Appendix B.1 describes MER2025-FG references as a pool: annotators select or add words, and a second round keeps words chosen by at least two annotators. Two words in one reference may therefore have been supported by different annotators who read the scene differently. That is the label variation the introduction cites Plank (2022) for, not a mixed feeling. The analysis shows that co-naming predicts joint presence in the reference, which is worth reporting, but no more.

The other half has a similar problem. Finding exactly one group of a pair in the reference is called "expected of alternatives", yet an ordinary wrong word next to a right one gives the same pattern. The share of pairs with neither group is not printed. From the printed ranges I estimate roughly a seventh to a third.

Suggestion: write "joint presence in the reference" instead of "genuine mixture", report the "neither" share, and say that separating mixtures from disagreement needs annotations per annotator. If the distributors provide such annotations for any benchmark, a small check would be valuable but is not required.

### W2: "Too few emotions" means too few for the metric, not fewer than people report
**Severity**: Minor
**Evidence Anchor**: table: Table 7, p. 17 (Groups column, CLIP-F and BALANCE on OV) read against Table 15, p. 20 (Human reference row)
**Confidence**: 4 (recomputed from printed values)

The abstract says that maximizing the F-score of each clip "yields too few emotions". An outside reader will take this to mean fewer than the human references contain. On MER2025-FG that is so (1.71 and 1.77 groups per wheel against 2.19). On OV-MERD+, the benchmark highlighted in the abstract, CLIP-F names 1.66 and 1.74 groups against 1.66 in the reference, so its average count already matches. BALANCE names 1.91 and 2.04, more than the references do.

This does not contradict the method. Under uncertainty, a set chosen to maximize a score can be larger than the reference because it hedges. It does mean that the returned number is a hedging size and not an estimate of how many emotions observers perceive, which matters given the title. One or two sentences in §5.3 and a more precise phrase in the abstract would settle it.

### W3: The advantage over CLIP-F lies at benchmark level, and the main text does not say so
**Severity**: Minor
**Evidence Anchor**: text: Appendix C.2, p. 16 "at most 0.2 points lower than with CLIP-F"
**Confidence**: 4 (reading of the reported per-clip scores)

The corpus-level view is the point of the paper, so a gain in EW-F is the right primary result. The stated use, however, is to assist annotators, who look at one clip at a time. For them the relevant finding is in the appendix: the F-score of single clips is no clear reason to prefer BALANCE to CLIP-F, although it does favour BALANCE over MBR. The choice between the two decoders is then a choice between more complete and more precise suggestions. Table 7 shows this exchange, for example 73.9 to 71.5 in precision and 57.7 to 63.6 in recall on MER2025-FG.

Suggestion: move the per-clip result into §4.2 with one sentence on what it means for a user, and say when an annotator would prefer the shorter list.

### W4: A long list is an ambiguous signal for the human reviewer
**Severity**: Minor
**Evidence Anchor**: text: Ethical Considerations, p. 9 "a long list signals uncertainty"
**Confidence**: 3 (human oversight of automated suggestions; no user data in the paper to check against)

Figure 4a supports the statement on average. But §1 says that a set with several emotions can also stand for feelings that occur together, so list length alone does not tell a reviewer which case applies. The failure mode is concrete. On the least consistent fifth of the clips, BALANCE returns 4.1–4.8 words while its precision is 41–53% (§5.1, §5.3). Roughly half of the suggested groups are thus absent from the reference exactly where the list is longest. Research on automation bias suggests that people tend to accept plausible suggestions, and annotators who do so would carry these extra emotions into new references.

The authors already propose to report the support of each emotion, which is the right direction. I suggest adding the share of answers that name two emotions together, quoting the precision figure in the ethics section, and noting that support understates rare groups (Figure 3b).

### W5: What the emotion wheels leave out is not discussed
**Severity**: Minor
**Evidence Anchor**: table: Table 4, p. 14 (row "Reference words in the mapping")
**Confidence**: 4 (emotion lexicons and cross-cultural emotion research)

About a quarter of the reference words in MER2025-FG and MER2026-FG, and about a ninth in OV-MERD+, have no place in the official mapping and do not affect the score. The paper states this in the appendix, but §5.1 and §5.3 discuss coverage and "how many emotions" without the reminder that both refer to mapped words only. The five wheels are also never identified or characterised beyond the first one, so a reader from psychology cannot judge what a group stands for.

In addition, the clips are mainly Chinese, whereas the models receive English subtitle translations (Appendix B.2) and the words are grouped on wheels with English labels. The Limitations section mentions other languages as future work, which I do not count against the paper, but not this translation step inside the present study. Suggestion: name the wheels and their level-1 group counts in Appendix A.1, say what kinds of words fall outside the mapping, and add one sentence on translation to the Limitations.

### Assumptions and stakeholders

- **Explicit assumption.** Sampled answers serve as evidence about the unknown reference. The authors test this with calibration and find that it holds only approximately, which is handled well.
- **Implicit assumption.** More complete lists are better for the people who use them. This is true for EW-F and for pooled references. It is an open question for a single annotator (W3, W4).
- **Who benefits and who pays.** Researchers who cannot train a model benefit most. They pay in inference time, which is reported. Annotators who review long lists carry a cost that is not discussed. The people shown are mostly actors in films and television series, so transfer to spontaneous expression is unknown; the text restricts use to recorded media and names recording conditions as unexplored.

### Cross-disciplinary reading

These are suggestions and not missing-reference criticisms. Larsen et al. (2001) discuss when opposite feelings are really co-present, which bears on W1. Barrett et al. (2019) review the limits of inferring emotion from expression. Jackson et al. (2019) study how emotion concepts differ across languages, which bears on W5. Parasuraman and Manzey (2010) review complacency and bias in the use of automated aids, which bears on W4.

~~~yaml suggested-references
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
- title: "Emotion semantics show both cultural variation and universal structure"
  authors: ["Jackson, J. C."]
  year: "2019"
  doi: "10.1126/science.aaw8160"
  arxiv_id: null
- title: "Complacency and Bias in Human Use of Automation: An Attentional Integration"
  authors: ["Parasuraman, R.", "Manzey, D. H."]
  year: "2010"
  doi: "10.1177/0018720810376055"
  arxiv_id: null
~~~

### Questions for the authors

1. For what share of the predicted pairs does the reference contain neither group, with and without co-naming?
2. Do the distributors of any of the three benchmarks provide the choices of individual annotators?
3. For an annotator who sees one clip, when would you recommend BALANCE over CLIP-F?

---

