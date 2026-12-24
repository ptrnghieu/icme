# ARR simulation: three official reviews

Each reviewer saw the PDF only, not the other reviews.


# Reviewer 1 (methodology and statistics)

## ARR form

Reviewer Confidence: 4
Soundness: 3.5
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons:
- Soundness: The propositions are correct (S1) and the headline comparison is carefully controlled, with paired intervals and results on benchmarks not used for tuning (S2). The explanation through calibrated support is tested from several sides (S3). I stop at 3.5 because the value of a clip-specific size is not isolated (W1) and because "safest fixed rate" is stated more broadly than Proposition 2 and Table 28 allow (W2).
- Excitement: The corpus-level view of EW-F is clear and useful, and the analysis of understated support could interest others who work on set-valued aggregation. The method is a small change of utility within an existing set-combination scheme. By the paper's own account its advantage over CLIP-F disappears at equal size, and the study covers one task and one metric.
- Overall Assessment: A rigorous and unusually transparent study with a consistent gain of about 1.7 points over the closest label-free alternative and 3-4 points over MBR. The two Major findings (W1, W2) concern how the result is interpreted, not whether it exists, and both can be fixed with existing samples and rewording. This places it at borderline conference and clearly above the Findings bar.
- Reproducibility: Prompts, model versions, grids, algorithms and scoring rules are given in detail, and a code release is stated. The benchmarks are available only under challenge terms, and the preliminary tuning and two smaller details are not described (W6), so I expect the main results to be reproducible with some variation.
Limitations and Societal Impact: The limitations section is specific and candid. It covers the single metric, the shared source of the benchmarks, the scope of the bound, the GPU cost and the single-run analyses. The ethics section names harmful uses and warns that a long prediction lists plausible emotions and does not establish that all are present. The one shortfall is that the condition on the bound appears there but not in the abstract or the contribution list (W2).
What would raise or lower the Overall Assessment:
- Raise: a fixed-size version of the same objective, compared at matched average size with paired intervals, that shows a clear benefit of clip-specific size (W1). Alternatively, an honest narrowing of the "rule rather than a number" claim if it does not.
- Raise: restating "safest" and "we bound what this can lose" as properties of the label-free objective under symmetric uncertainty, with the Table 28 evidence for higher rates next to it (W2).
- Raise slightly: CLIP-F rows in the transfer table (W3).
- Lower: if the fixed-size control matches BALANCE and the conclusion stays unchanged (W1), or if other rates or objectives had been compared with labels before rate 1 was adopted and this was not disclosed (W6).

## Review

The paper treats the size of a predicted emotion set as a decision problem under a corpus-level F-score. It derives a linearized objective, fixes the exchange rate at one, and tests the decoder on three benchmarks with two model families, plus a smaller backbone in the appendix. The headline result, the highest EW-F among label-free decoders, is well supported: identical samples, paired clip-level intervals, and gains that hold on the two benchmarks not used for tuning. I checked the proofs line by line and by enumeration on small random problems, and they hold. My two main concerns are about what the evidence says beyond that headline. First, the per-clip choice of the number of emotions is never separated from the choice of which emotions to name. Second, equal weights are called the safest fixed rate, but this holds only for the label-free surrogate under a symmetric assumption, and the paper's own tables point elsewhere for EW-F. Both are repairable without new data. My Phase 1 plan names no condition about length, so none had to be set aside.

#### S1: The theory is correct and its approximations are quantified
**Evidence Anchor**: equation: Eq. 3 and Eq. 6; Lemma 1, Lemma 2, Propositions 1 and 2 (pages 3-4 and 18-19)
Lemma 1 and both directions of Proposition 1 are right, including the bound on the second-order term. In 1,000 random four-clip problems solved by enumeration I found no violation of the 1/n converse, of Proposition 2(a), or of the share in Eq. 6. The 96% and 87% figures recompute. The gap to the exact maximizer of J is measured (Table 6) and not merely bounded, and the five-wheel weighting mismatch is disclosed.

#### S2: The decoder comparison is well controlled
**Evidence Anchor**: table: Tables 1, 17 and 24
All sampling-based decoders share the same answers. The comparison with CLIP-F is repeated with exhaustive search for both (Appendix A.3) and at equal predicted size. Averages without the benchmark used for tuning are reported, and tuned variants are labelled as upper bounds. A Holm correction covers the six key comparisons; from the printed intervals I agree that all six survive.

#### S3: The explanation for recall-leaning tuned rates is tested from several sides
**Evidence Anchor**: table: Tables 26, 31 and 32
Cross-fitted calibration moves the best rate from 1.2-2.2 to 0.77-1.00 in all six cases. Simulated references reproduce the original preference for recall, and thinned references weaken or reverse it. Results are stable across folds, link function and cross-benchmark calibration. This is enough support for the word "mainly" in the abstract.

#### S4: Reporting is transparent and internally consistent
**Evidence Anchor**: text: Limitations, page 14 "at an equal number of groups, the two decoders do not differ on average"
I recomputed the averages, ranges and differences quoted in the text from Tables 1, 4, 6, 8, 16, 17, 21, 22, 24, 28, 32 and 33 and found no contradiction beyond rounding. Unfavourable results are stated plainly.

#### W1: No control isolates the value of a clip-specific number of emotions
**Severity**: Major
**Evidence Anchor**: text: Conclusion, page 13 "The answer is a rule rather than a number: an emotion is kept when the recall it is expected to add outweighs the precision"
**Confidence**: 4 — design of set-valued decision experiments; I searched all tables and appendices for this control
The title asks how many emotions to predict, and the conclusion answers with a clip-dependent rule instead of a number. The direct test is the same objective and candidates with the size fixed to one constant for all clips. This is not reported. The fixed-size baselines that do exist also change the ranking. Top-k voting ranks words by raw frequency and spends slots on synonyms, and Group Top-k ignores groups that are already covered. Their deficits therefore mix "which emotions" with "how many".

The paper's own numbers suggest that the adaptive part may be small:
- At equal average groups per wheel, Top-k voting trails by 0.6-2.9 points, and by 0.58 [-0.35, 1.55] on MER2026-FG with the main backbone (Table 24).
- CLIP-F at its default distributes size over clips differently (Figure 6c), yet once its average number of groups is equalized it matches BALANCE on average.
- The number of groups BALANCE predicts is uncorrelated with the number in the reference, with a correlation between -0.06 and +0.06 (Table 30).

These results are compatible with average size and group-aware selection explaining most of the gain. Table 14 does not answer this, because M is a cap and not a fixed size. I suggest adding the maximizer of p + r over sets of exactly k words, for each k and at matched average size, with paired intervals. If the fixed-size variant is close, the "rule rather than a number" statement should be narrowed.

#### W2: "Safest fixed rate" holds for the surrogate J under a symmetric assumption, not for EW-F as measured
**Severity**: Major
**Evidence Anchor**: table: Table 28, rows "Distance from the maximum of J" and "EW-F relative to λ = 1"
**Confidence**: 5 — proof checked and table values recomputed
The contribution list says the paper shows that equal weights are the safest fixed trade-off, and §5.4 concludes that without labels they are "the safest choice". Proposition 2(b) establishes a minimax property when the precision-recall ratio may fall equally far on either side of one, and when the decoder's belief is the distribution being scored. Neither condition describes the experiments. Against the sampled answers the ratio lies below one in all six cases. Against human references the belief is biased in one known direction.

Table 28 shows the consequence. A rate of 0.8 is closer to the maximum of J in all six cases, and a rate of 1.25 has higher EW-F in all six. If "safe" means the smallest worst-case loss, and the best tested rate in Table 28 is the reference, the largest EW-F loss is 2.01 points at rate 1, 1.09 at 1.25 and 0.43 at 1.5. Even with references thinned to one emotion, rate 1.5 loses at most 0.90 points against rate 1 (Table 32).

The abstract's "we bound what this can lose" follows a sentence about EW-F, but the bound of 0.2-1.0 points concerns J, whereas a tuned rate gains up to 2.4 points of EW-F. The Limitations section does say that the bound does not cover errors of the belief, and §5.4 recommends a higher rate for dense references. That is why I do not treat this as more serious. The abstract, the contribution list and §5.4 should carry the same condition: minimax-optimal for the label-free objective under symmetric uncertainty. Rate 1 can then be defended as neutral, not as safest.

#### W3: The strongest tuned competitor is missing from the transfer analysis
**Severity**: Minor
**Evidence Anchor**: table: Table 33 (page 37), decoder column
**Confidence**: 4 — direct reading of the table and Appendix D.8
Table 33 transfers the hyperparameters of Agent-MER, MultiMER and BALANCE between benchmarks but leaves out CLIP-F with β, the closest competitor. This matters because §5.4 attributes the advantage over CLIP-F to robustness of the shared rate, while Table 24 shows equality at equal groups. The advantage may reflect only that β = 1 is a worse default size than λ = 1. A transferred or fixed β above one would distinguish the two readings. Adding the CLIP-F rows needs no new sampling.

#### W4: The abstract's "more than twice as much" has no uncertainty and varies by case
**Severity**: Minor
**Evidence Anchor**: table: Table 26, rows "EW-F of BALANCE" and "EW-F of CLIP-F"
**Confidence**: 4 — recomputed from printed first-run values
Averages of 2.4 against 1.1 and 2.0 against 0.9 points support the phrase. From Table 26 the six per-case ratios range from about 1.8 (OV-MERD+, MiniCPM-o-2.6) to 4.3 (OV-MERD+, main backbone). The difference between the decoders has intervals, but the ratio does not. The loss of the per-clip objective is also measured in EW-F, not in the measure it optimizes. An interval for the ratio, or the wording "about twice as much EW-F on average", would settle this.

#### W5: The two objectives also differ in how wheels are normalized
**Severity**: Minor
**Evidence Anchor**: equation: Eq. 7 against Eq. 4 and Appendix A.3
**Confidence**: 4 — derived from the definitions
CLIP-F averages each answer over the wheels that this answer covers. BALANCE sums over wheels and divides by N. The row "per-clip F-score as objective" in Table 4 therefore changes the utility and the wheel weighting together, although §4.2 says the comparison "shows the effect of the objective". The effect is probably small, since 83-96% of answers cover a given wheel, but one run with matched normalization would remove the doubt.

#### W6: The preliminary tuning on labelled data is not described
**Severity**: Minor
**Evidence Anchor**: absence: §4.1 and Appendix B.2 — expected the settings tried, the selection criterion and whether λ was varied; checked §4.1, Appendices B.2, B.3 and C.3 and Limitations
**Confidence**: 4 — reproducibility check
N, K, M, the temperature and min-p were fixed on MER2025-FG, which has labels, but the alternatives tried and the criterion are not stated. Nor is it stated whether other rates or objectives were compared at that stage. The flat sensitivity in Table 14 and the averages without this benchmark limit the damage. A short paragraph would clarify how far the decoder "requires neither training nor labels". Two smaller details are also missing: the formula of the label-free threshold in Appendix C.4 and the type of bootstrap interval.

**Questions for the authors**
1. Is the ratio condition in Proposition 2(b) meant for the decoder's own averages at its own rate, or for one common class of problems? I find that the ordering also holds on the class defined by the averages at rate 1; stating this would remove an ambiguity in "no other fixed rate guarantees".
2. In §5.1 a word counts as correct when its group is in the reference. How do word and group support compare when correctness is judged on words?

**Statistical reporting.** Effect sizes with 95% paired intervals are given for the main comparisons and most ablations, and the clip is the right resampling unit. Most of the many intervals are uncorrected, which the paper says. This does not affect the main comparisons.

### Arithmetic Receipts

#### AR1
procedure_id: grim
evidence_anchor: table: Table 9, row Words per reference, column MER25
reported_inputs: mean 6.23 words per reference; clips scored 1,000
assumptions: each reference contributes an integer word count; the mean is unweighted over the clips scored; rounding rule unstated
derivation: 6.23 x 1000 = 6230, an integer; 6230/1000 = 6.230 lies in the rounding interval
derived_value_or_range: 6.230
comparison_rule: an attainable k/N must lie in the rounding interval of the printed mean
status: consistent
rounding_interval: [6.225, 6.235]
nearest_achievable: 6229/1000 = 6.229 and 6230/1000 = 6.230 and 6231/1000 = 6.231

#### AR2
procedure_id: grim
evidence_anchor: table: Table 9, row Words per reference, column MER26
reported_inputs: mean 5.07 words per reference; clips scored 997
assumptions: each reference contributes an integer word count; the mean is unweighted over the clips scored; rounding rule unstated
derivation: 5.07 x 997 = 5054.79; the adjacent integers 5054 and 5055 give 5.0692 and 5.0702, both inside the rounding interval
derived_value_or_range: 5.0692 to 5.0702
comparison_rule: an attainable k/N must lie in the rounding interval of the printed mean
status: consistent
rounding_interval: [5.065, 5.075]
nearest_achievable: 5054/997 = 5.0692 and 5055/997 = 5.0702

#### AR3
procedure_id: grim
evidence_anchor: table: Table 9, row Words per reference, column OV
reported_inputs: mean 3.84 words per reference; clips scored 532
assumptions: each reference contributes an integer word count; the mean is unweighted over the clips scored; rounding rule unstated
derivation: 3.84 x 532 = 2042.88; the adjacent integers 2042 and 2043 give 3.8383 and 3.8402, both inside the rounding interval
derived_value_or_range: 3.8383 to 3.8402
comparison_rule: an attainable k/N must lie in the rounding interval of the printed mean
status: consistent
rounding_interval: [3.835, 3.845]
nearest_achievable: 2042/532 = 3.8383 and 2043/532 = 3.8402


# Reviewer 2 (emotion recognition)

## ARR form

Reviewer Confidence: 4
Soundness: 3.5
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: The main claims are supported by paired intervals, three benchmarks, two model families and strong tuned baselines (S3), and the authors analyze where their gain comes from (S2). I stay below 4 because the claims of robustness and safety over CLIP-F are tested only where references are denser than the answers (W1). The other weaknesses are local. Excitement: The reading of the metric and the explanation of tuned cutoffs are useful to the OV-MER community (S1, S2). The decoder combines known ingredients, and its gain over the closest alternative disappears at an equal number of groups (W1), so I find the paper interesting more than exciting. Overall Assessment: This is a careful, honest and complete study of a question the subfield has left to hand-set rules, which places it above Findings for me. The narrow benchmark family, the untested sparse-reference case (W1) and the thin positioning against the nearest precedent (W3) keep it at borderline conference. Reproducibility: Prompts, sampling settings, constants, algorithms and hyperparameter grids are given, and a code release is announced. The data must be obtained under the terms of the MER challenges, and sampling adds small variation, so I expect the main results to be reproducible with minor deviations.
Limitations and Societal Impact: The limitations are discussed openly and in more detail than usual, including the one-sided understatement of the references, the small per-clip gains and the limits of the comparison with published systems. The ethics section correctly separates perceived from felt emotion, names harmful uses and warns that a long prediction signals uncertainty. Two additions are needed: the spoken language of the clips (W4) and the fact that part of the reference vocabulary is never scored (W5).
What would raise or lower the Overall Assessment: Raise to 4: a comparison of BALANCE with CLIP-F and MBR on the thinned references that supports the robustness claim, or a clear restriction of that claim to dense references (W1), together with a proper account of Wan et al. (W3) and the missing dataset facts (W4, W5). Lower to 3: evidence that CLIP-F is clearly better on sparse references while the claim "safest" is kept (W1), or evidence that Wan et al. already derive the label set from the corpus-level form of EW-F (W3).

## Review

**Summary.** The paper asks how many emotions an open-vocabulary multimodal emotion recognition (OV-MER) system should output. It treats the question as a decision problem over 16 answers sampled from a frozen model. The metric averages precision and recall over clips before combining them, so the optimal exchange rate between the two is shared by all clips. BALANCE fixes this rate at one and searches sets of sampled words for the highest expected P + R. It beats all label-free decoders on three benchmarks from the MER family with two model families. The analysis then explains why rates tuned with labels exceed one.

As a domain reviewer I find the account of the task and its metric accurate. EW-F is described as I know it from the OV-MER literature, and the link to the MER2024 ranking measure is correct and candidly stated. The mathematical ingredients are known and credited as such. The new content is their transfer to OV-MER and a careful diagnosis of what drives the size of a prediction. The Limitations section is unusually frank. My main reservation is that the advantage over the closest decoder is shown only where references are denser than a sampled answer. The remaining points concern dataset facts and positioning that an OV-MER reader needs, and local edits can repair them. No headline claim is false, hence a warn and not a block on D2.

I set aside any condition about length, as instructed.

#### S1: Correct reading of the metric, with a real consequence for the field
OV-MER work tunes label limits, length penalties and vote cutoffs without asking what the metric implies. The paper shows that corpus-level averaging fixes one rate for all clips, and that a per-clip F-score gives recall less weight where the answers disagree. Table 7 makes this concrete: the median implied rate falls from about 1.05–1.09 on the most consistent clips to 0.44–0.60 on the least consistent. This is useful to anyone who designs decoders or rewards for the task.
**Evidence Anchor**: table: Table 7, p. 20, with Proposition 1 on p. 3

#### S2: Separation of the metric's trade-off from the correction for sparse answers
The calibrated-support experiment, the simulated references and the thinned references together show that a tuned rate above one mostly corrects a density mismatch and is not demanded by EW-F. The advice to report the number of emotions per reference is sensible for benchmark builders.
**Evidence Anchor**: table: Table 5, p. 14, with Tables 26, 31 and 32

#### S3: Baselines close to OV-MER practice, compared on the same samples
The voting rules of Agent-MER and MultiMER are run on the same answers and given their best hyperparameter on each test benchmark, which favors them. The one case where tuned MultiMER beats tuned BALANCE (MER2026-FG, main backbone) is reported openly. Decoders are also compared at equal numbers of words and of groups, and synonyms are separated from distinct emotions there.
**Evidence Anchor**: table: Table 24, p. 33, with Table 1 and Appendix B.3

#### S4: Honest treatment of ambiguity versus co-occurrence
The paper measures how often two predicted groups are both in the reference, and states that some predicted emotions are alternatives and not a mixture. It draws the right practical warning: a long list signals uncertainty. This distinction is often missing in affective computing.
**Evidence Anchor**: table: Table 25, p. 33, with Ethical Considerations on p. 15

#### W1: The advantage over CLIP-F is tested only where references are denser than the answers
All three benchmarks have 1.66–2.19 groups per reference, against 1.31–1.42 per sampled answer (Table 5). A decoder that keeps more low-support emotions is favored in that situation. The paper's own evidence points this way. The gain over CLIP-F is largest on the densest benchmark (2.5–2.8 points on MER2025-FG) and about 1 point on OV-MERD+. It vanishes on average at an equal number of groups (Table 24). With calibrated support it shrinks to 0.25 [−0.01, 0.50] on the main backbone (Table 29).

The authors nevertheless describe most of the advantage as robustness and call equal weights the safest choice without labels. Robustness has been shown for one direction of error only, namely answers that understate the references. The paper already builds the opposite situation by thinning references to one emotion. For those references it reports only BALANCE at different rates, and never BALANCE against CLIP-F or MBR. A reader therefore cannot tell whether the shared rate still wins, ties or loses to a more conservative per-clip objective when annotation is sparse. This matters because single-label or sparse annotation is common in emotion corpora.

The Limitations section says that results may not carry over to other annotation styles and that the gain comes from predicting more emotions. That is fair, but it does not replace a comparison that the stored predictions allow. The claim "best on these three benchmarks" survives. The claims "robust" and "safest" need this test or narrower wording.

Suggested fix: score CLIP-F and MBR on the thinned references of Table 32, and state from which reference density onward BALANCE is preferable.
- **Severity**: Major
- **Evidence Anchor**: absence: §5.4 "Thinned references" (p. 13) and Tables 31–32 (p. 36) — expected a comparison of BALANCE with CLIP-F or MBR on references sparser than the answers; checked §4.2, §5.3, §5.4, Limitations, Appendices C.5, C.6, D.5–D.8 and Tables 16–18, 24, 26, 28–33
- **Confidence**: 4 — checked every table that compares the two decoders

#### W2: The density gap is attributed to the answers without discussing how both sides are produced
The abstract says that the answers understate how often annotators report an emotion, and calls this an error. Two facts about the setup matter for this reading.

First, for MER2025-FG and MER2026-FG the annotators selected or added words starting from the merged outputs of earlier challenge systems (Appendix B.1). Part of the density of these references may therefore come from pooling, not from what one observer reports. Table 31 is compatible with this: references built as the union of two to three sampled answers have a similar size and a similar best rate.

Second, the description prompt asks the model to "predict the emotional state of the individual", in the singular, whereas the AffectGPT-RL prompt quoted in Appendix B.5 asks for "all possible emotional states". The paper rules out the four-label extraction limit as a cause, but not the wording of the description prompt.

The annotation protocol is public, so the reference density is partly known in advance. By the paper's own advice on p. 13, a rate above one is then preferable. Table 28 shows that 1.25 beats 1 in all six cases. The authors concede most of this in §5.4 and the Limitations, so I do not count it as an error in the argument.

Suggested fix: one paragraph on both origins of the gap, and the number of groups per answer under the short-answer prompt, whose samples exist already.
- **Severity**: Minor
- **Evidence Anchor**: text: Appendix B.1, p. 21 "selected or added words starting from the merged outputs of earlier challenge systems"
- **Confidence**: 4 — experience with emotion annotation; checked against Tables 28 and 31

#### W3: The closest OV-MER precedent is described in half a sentence
The related work says that a recent challenge system "selects its label set with EW-F in mind" (Wan et al., 2026). This is the nearest precedent for the paper's question, yet the reader learns nothing about it: whether it uses labels, whether it optimizes per clip or over the corpus, or why it is not in Table 1. Meanwhile the introduction says of existing decoders that none accounts for how EW-F aggregates clips, and the abstract sorts them into preset thresholds and per-clip F-score. I cannot verify the content of that paper from the PDF, so I do not claim a conflict. Two or three sentences on the difference would settle the matter.
- **Severity**: Minor
- **Evidence Anchor**: text: §2, p. 2 "although a recent challenge system selects its label set with EW-F in mind"
- **Confidence**: 3 — the cited paper is not available to me

#### W4: The language of the clips and the annotation of OV-MERD+ are never stated
The paper says that models receive the "English subtitle" and, in Appendix B.2, the released English translation. It never says what language is spoken. From my knowledge of the MER series, the clips are Chinese films and television series. A reader of §4.1 could think that audio and subtitle are in the same language. This matters for the audio-plus-text column of Table 2, for the models' use of prosody and for the scope of the conclusions.

The annotation of OV-MERD+, the headline benchmark, is also not described, although that of the other two is. As I recall, its predecessor OV-MERD was built by human–LLM collaboration. If so, all three references are anchored to model outputs, and "human-verified" deserves an explanation. Both points take a sentence each.
- **Severity**: Minor
- **Evidence Anchor**: absence: §4.1 "Datasets" and Appendix B.1 — expected the spoken language of the clips and the annotation procedure of OV-MERD+; checked §4.1, Limitations, Ethical Considerations, Appendices B.1, B.2 and B.4, Table 9, and a text search for "Chinese" and "Mandarin"
- **Confidence**: 4 — the absence is certain; the facts about the corpora come from my own knowledge

#### W5: A quarter of the reference words on two benchmarks is never scored, and the text does not say so
Table 9 shows that the official mapping covers 75.9% and 76.5% of the reference word occurrences on MER2025-FG and MER2026-FG, and only 44.6% of the distinct words on MER2025-FG. The rest neither reward nor penalize a prediction. This is a property of the official metric and not the authors' fault. It nevertheless bears on a paper about how many emotions to predict: the reported 6.2 and 5.1 words per reference overstate what is evaluated, and no passage of the main text mentions the gap.

The groups of level 1 are also coarse, since answers to a different clip already cover 64–69% of the reference groups (§5.1). The level-2 results in Table 16 are therefore valuable and deserve more prominence. A related oddity is that MER2025-FG has 583 distinct reference words and MER2026-FG only 193 for almost the same number of clips and "the same protocol". This should be explained.
- **Severity**: Minor
- **Evidence Anchor**: table: Table 9, p. 21, rows "Reference words covered by the mapping" and "Distinct reference words"
- **Confidence**: 5 — read from the table; the main text was checked for a mention

#### W6: "On par with the strongest fine-tuned systems" is worded more broadly than the evidence
The statement rests on one benchmark and compares 16 answers with single answers. MER-R1 is 0.61 points higher and no interval is available for that difference. For AffectGPT-RL the comparison with equal decoding gives +1.4 [−0.78, 3.64], which is compatible with parity with that system. The cost, 10.6 times the GPU time of AffectGPT-RL, appears only in the body.

The paper also gives no external reference point for MER2025-FG or MER2026-FG and does not say why. A reason may exist, for example that AffectGPT-RL is trained on MER2025-FG, and it should be stated. Naming the compared systems and the cost in the abstract would be enough.
- **Severity**: Minor
- **Evidence Anchor**: text: Abstract, p. 1 "on par with the strongest fine-tuned systems"
- **Confidence**: 4 — numbers checked against Tables 2, 3 and 10

#### W7: The motivation from mixed emotions has no source and does not match what the decoder adds
The paper opens with the claim that a single label rarely captures how emotions are expressed and perceived, and with examples of mixed feelings. No work on mixed emotion or on annotator disagreement is cited. "Rarely" is also strong: as I recall, most examples in GoEmotions carry one label.

The pairs of emotions that BALANCE predicts are mostly not mixtures in the reference. Both groups of a pair are in the reference in 16–28% of cases, against 20–42% for MBR, and pairs that the answers do not name together succeed in only 9–17% (Table 25). The authors acknowledge this at the end of the paper. The introduction should cite sources and say early that the method addresses uncertainty about the reference more than emotional mixture.
- **Severity**: Minor
- **Evidence Anchor**: text: Abstract, p. 1 "Human emotions are expressed and perceived in ways that a single label rarely captures."
- **Confidence**: 4 — Table 25 read directly; the literature remark is from my own knowledge

**Literature.** Reference date: unknown (the manuscript states none); coverage date: 2026-12-23. Coverage of OV-MER systems, MBR decoding and F-measure optimization is good, and concurrent work is not only cited but run (Table 15). The gap lies on the affective side: mixed emotion and human label variation. For set-size selection, the classical result on thresholding for F1 by Lipton and colleagues would also help readers.

**Missing key references.**
- Larsen, McGraw and Cacioppo (2001), on whether opposite emotions co-occur; supports the motivation.
- Demszky et al. (2020), GoEmotions; a multi-label emotion corpus in the ACL community with a known label-count distribution.
- Plank (2022), on human label variation; helps to separate disagreement from error.
- Lipton, Elkan and Naryanaswamy (2014), on optimal thresholds for F1; optional.

**Later work the authors may want to note.** None.

**Contribution to the field.** The algorithm is simple: expected P + R over subsets of sampled words, where P + R is twice the MER2024 ranking measure. Simplicity is no fault. The lasting value lies in the diagnosis of what a tuned cutoff corrects. The gain in per-clip F-score over CLIP-F is mixed (Table 16: 0.79 and 1.57 points on MER2025-FG, between −0.19 and 0.39 elsewhere). For the individual clip, the improvement over the nearest decoder is therefore small.

**Questions for authors.**
1. How do BALANCE, CLIP-F and MBR compare on the thinned references of Table 32?
2. How does the label-set selection of Wan et al. (2026) work, and could it be run on your samples?
3. BALANCE is missing in the AffectGPT row of Table 3 although 16 answers were sampled and the search takes about 20 ms. Why?
4. How many groups per wheel does an answer name under the short-answer prompt that asks for all possible emotional states?
5. Table 2 is described as reporting results from peer-reviewed papers. Please confirm the status of the MER-R1 entry (ICLR 2027).


# Reviewer 3 (multi-sample decoding, responsible use)

## ARR form

Reviewer Confidence: 4
Soundness: 4
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons:
Soundness: The main claims (highest EW-F among label-free decoders, a bounded loss from equal weights, and gains concentrated where answers vary) are supported on three benchmarks and two model families, with paired intervals, component ablations and shared samples (S2, S4). The weaknesses I found are about wording and interpretation (W1, W4, W7) and do not change any main number. It is not higher because the abstract words a property of pooled references as an error of the answers, and because the accuracy of BALANCE under the timed short-answer prompt is missing (W6).
Excitement: The decision view is clean, and the finding that sampled answers agree on groups much more than on words is useful to anyone who combines set-valued samples. The scope is one task and one metric, the advantage over CLIP-F comes from predicting more emotions, and the gain is small for a trained model with little diversity. The abstention use that could broaden the impact is only sketched (W4, W5).
Overall Assessment: The paper is sound, careful and candid (S1), which makes it clearly acceptable for Findings. I place it at borderline conference because the practical meaning of the output is left partly to the reader (W3, W5, W8) and the reach beyond this benchmark family is untested. None of my findings requires new data.
Reproducibility: Prompts, sampling settings, algorithms, constants and hyperparameter grids are printed, and the authors state that code is released. The benchmarks are available under challenge terms that forbid redistribution, and sampling adds some variation, so I expect the results to be mostly reproducible.
Limitations and Societal Impact: The limitations are specific and honest and deserve credit: the authors report the per-clip result, the GPU cost and the source of the gain over CLIP-F against their own interest. The ethics section names affected settings, separates perceived from felt emotion and explains how to read a long list. Three things are missing: who is meant to benefit, a calibrated statement of how weakly entropy flags bad predictions on MER2025-FG (W4), and the idea that λ should reflect the cost of a false attribution to a person (W8).
What would raise or lower the Overall Assessment: It would rise to 4 if the authors reworded the explanation of label-tuned rates around pooled references (W1), returned support with each emotion and reported precision on the most uncertain clips (W3), and showed the decoder comparison on retained clips at several coverage levels, with a remaining advantage or a clear statement that there is none (W5). It would fall to 3 if BALANCE proved no better than CLIP-F under the short-answer prompt (W6), or if a prediction that ignores the clip came close to the reported EW-F values (suggestion on the interpretability of the scale). Moving the GPU cost into the abstract (W6) and correcting the MBR cost sentence (W7) are expected but would not change the score.

## Review

I read this paper as someone who has deployed multi-sample decoders and who studies how people read model uncertainty. The paper treats the number of emotions to output as a decision under a corpus-level F-score, derives a decoder with no labels and no training, and explains where its gain comes from. For an operator the result is clear and usable: sample 16 answers, count groups rather than words, combine rather than select, and expect little gain if the model hardly varies.

I found no Critical or Major problem. The weaknesses below concern what the output means outside the benchmark: what the references count, what a long list tells a reader, how good the proposed safeguard is, and what the headline comparison costs. The authors already disclose part of several of them, and I say where. The D4 warning rests on W1 and W2 together. The paper borrows from emotion research and from annotation research without citing either, and this affects how one abstract-level explanation is read. My Phase 1 plan contains no length condition, so nothing had to be set aside.

#### S1: Unusually candid account of what the gains mean
**Evidence Anchor**: text: Limitations, p. 14, "The size of a prediction reflects how much the answers disagree, not how many emotions the reference of a clip names."
The authors volunteer facts that weaken their own headline. The gain over CLIP-F disappears at an equal number of groups. On OV-MERD+ with the main backbone, slightly more clips move away from the reference than towards it. AffectGPT-RL uses a fraction of the GPU time. They also separate perceived from felt emotion and name hiring, education, health care and policing as settings for which the decoders are not intended.

#### S2: General-purpose multi-sample decoders are compared fairly and taken apart
**Evidence Anchor**: table: Table 4 and Table 15
All sampling decoders share the same 16 answers. MBR is separated into its two differences from BALANCE, namely the objective and the restriction to one sampled answer. Voting is run on words and on groups, and the concurrent label-free threshold is tried in both forms. The prompts for USC and LLM fusion are printed. A reader from the MBR or self-consistency community can see which design choice matters.

#### S3: Cost is reported in a form an operator can use
**Evidence Anchor**: table: Table 10
Latency is split by stage for most systems and GPU-seconds are given next to it. Hardware, clip count and cache policy are stated, and the prompt behind each number is named. The paper says itself that similar latency hides a very different GPU load. I recomputed the quoted ratios (43.09/4.07 = 10.6 and 22.09/7.75 = 2.9) and they are right.

#### S4: The paper says when combining answers is not worth it
**Evidence Anchor**: table: Table 3
The link from answer diversity to benefit is shown across models (+10.4 points for the frozen model, +0.8 for AffectGPT-RL) and across clips (Figures 5 and 10). This gives practitioners a label-free test of whether to pay for sampling.

#### S5: The decision problem is accessible to outsiders
**Evidence Anchor**: text: §3.5, p. 5, "11 of 16 answers say only happy and 5 say only nervous"
The happy/nervous examples, Figure 2 and Figure 8 let a reader from decision analysis or HCI follow the metric and the trade-off without knowing OV-MER.

#### W1: A property of pooled references is worded as an error of the model's answers
**Severity**: Minor
**Evidence Anchor**: text: Abstract, p. 1, "the answers understate how often annotators report an emotion, and this error costs"
**Confidence**: 4 — human label variation and annotation aggregation

One sampled answer resembles one observer. The references of MER2025-FG and MER2026-FG are not one observer: annotators selected or added words starting from merged system outputs, and a second round kept words chosen by at least two annotators (Appendix B.1). The annotation protocol of OV-MERD+ is not described at all. How often an individual annotator reports an emotion is therefore never measured. What is measured is how often a pooled, and on two benchmarks machine-seeded, list contains it.

The paper's own control shows that this matters. In Table 31, references built from the model's own answers move the best rate from about 0.8 (one answer) to about 1.3 (two merged), 1.9–2.0 (three) and 2.6–2.7 (four). No model error is involved, and the best rates for the human references (1.2 to 2.2) lie inside this range. Section 5.4 concedes the point in one sentence about references that "merge the judgments of several annotators", but it does not connect that sentence to the protocols of its own datasets. The abstract and the conclusion present only the reading in which the answers are wrong.

The arithmetic is unaffected, since low support does underestimate membership in these references. What changes is the lesson for other fields: "models under-report emotions" and "benchmarks pool observers" are different conclusions. The fix is to say "how often the pooled references contain an emotion" in the abstract and conclusion, to describe the OV-MERD+ protocol, and to state both readings in §5.4 next to Table 31.

#### W2: Emotion research and annotation research are used but not cited
**Severity**: Minor
**Evidence Anchor**: absence: §1, §2, Ethical Considerations and the reference list — expected at least one source from emotion psychology or from research on annotator disagreement; checked §1, §2, §5, §6, Limitations, Ethical Considerations, Appendix B.1 and all reference entries on pp. 15–18
**Confidence**: 4 — read the whole reference list; my own field for the annotation side

The title, the first sentence of the abstract and the opening of the introduction rest on claims about people: emotions mix, and one label rarely captures them. The Ethical Considerations rest on the gap between perceived and felt emotion. All cited works come from machine learning, NLP and multimodal emotion recognition. The statements are reasonable, but an adjacent-field reader cannot tell which are established, and the paper misses support it could easily have. Work on mixed emotions, on the limits of reading emotion from expression, and on human label variation would each strengthen one existing sentence. Two or three citations and one sentence in §2 would suffice.

#### W3: The output does not tell its reader which emotions are alternatives
**Severity**: Minor
**Evidence Anchor**: text: Limitations, p. 14, "Some of the predicted emotions are therefore alternatives and not emotions that occur together"
**Confidence**: 4 — communication of model uncertainty to users; computed from Table 25

"Some" is mild. From Table 25, the reference contains both groups of a predicted pair in only 16.4–28.2% of cases. So for 72–84% of the pairs that BALANCE predicts, at least one of the two groups is not in the reference. For MBR the figure is 58–80%, with fewer than half as many pairs per clip.

A user who receives [the prediction for the example clip] will naturally read a mixed state, and the title invites that reading. The Ethical Considerations explain the correct reading, but Algorithm 1 returns a bare set, so the explanation does not travel with the output. The information already exists: group support, and whether two groups were named together. I suggest that the released decoder return the support of each word and mark pairs that were never named together. The abstract should also say in one clause that a longer list signals disagreement. It would further help to print precision by disagreement quintile, because BALANCE writes its 4.1–4.7 words on the clips where its per-clip F-score is lowest.

#### W4: The proposed safeguard is worded more strongly than its evidence
**Severity**: Minor
**Evidence Anchor**: text: Ethical Considerations, p. 15, "identifies clips on which predictions are unreliable (§5.1) and could be used to withhold them"
**Confidence**: 5 — selective prediction; recomputed from Table 19

Entropy ranks clips only weakly on MER2025-FG. Its Spearman correlation with the per-clip F-score there is −0.16 and −0.13 for the two model families, against −0.29 to −0.46 on the other benchmarks. On MER2025-FG, discarding half of the clips raises the mean F-score only from 60.7 to 63.7, so the retained predictions are only slightly more reliable. Appendix D.1 states that entropy recovers 17–43% of the possible improvement and restricts this to the main backbone. The same calculation for MiniCPM-o-2.6 gives 13–31%.

This matters because it is the only operational protection the paper offers to people whose emotions are inferred. "Is associated with lower accuracy, more clearly on OV-MERD+ than on MER2025-FG" would be accurate, together with the MiniCPM-o-2.6 range.

#### W5: Withholding uncertain clips removes the clips on which the decoder earns its gain
**Severity**: Minor
**Evidence Anchor**: figure: Figure 10 (gain over MBR by diversity quintile), read with Table 22
**Confidence**: 4 — deployed selective prediction with multi-sample decoding

On clips without a new set, BALANCE beats MBR by only 0.00–0.13 EW-F points with the main backbone. New sets make up 85–96% of the most diverse quintile and are almost absent among similar answers. An operator who follows the ethics advice and withholds high-disagreement clips would thus keep mostly clips on which BALANCE and MBR agree. Diversity in Figure 10 and vote entropy in §5.1 are different measures, so the overlap needs checking, but Figure 6c shows a similar pattern for disagreement against CLIP-F.

The paper discusses the two recommendations in separate sections and never relates them. EW-F of BALANCE, CLIP-F and MBR on the retained clips at a few coverage levels would tell users whether the decoder still matters once they abstain. It can be computed from existing predictions.

#### W6: The parity headline leaves out its price, and the matched-prompt accuracy of BALANCE is not given
**Severity**: Minor
**Evidence Anchor**: text: §4.4, pp. 7–8, "With this prompt, the frozen model scores 66.0 and 66.6 with CLIP-F on 8 and 16 answers"
**Confidence**: 4 — inference cost of deployed systems

The abstract calls 70.07 "on par with the strongest fine-tuned systems" and mentions only the 16 answers. That score requires 10.6 times the GPU time and 2.9 times the latency of AffectGPT-RL. Under the prompt for which Figure 3c shows similar latency, the frozen model scores below AffectGPT-RL (66.6 against 68.0). The text discloses all this and Limitations repeats most of it, so it is a matter of placement, but many operators will read only the abstract.

There is also a gap. Figure 3c and Table 10 time BALANCE under the short-answer prompt, while the accuracy under that prompt is given for CLIP-F only, and no reason is stated. As the search takes about 20 ms, BALANCE could be scored on the same answers. Please add the number and a clause on GPU time in the abstract.

#### W7: MBR is called slower because of an optional extra answer
**Severity**: Minor
**Evidence Anchor**: text: §4.4, p. 7, "LLM fusion, and USC require additional LLM calls and are slower"
**Confidence**: 4 — MBR implementation; checked against Tables 3, 10 and 11

MBR needs no further LLM call once the samples exist. Its extra 1.1 s (23.23 against 22.09) appears to come from the authors' choice to add the greedy answer to its candidates (Appendix B.3). That answer contributes nothing visible: MBR scores 68.21 on OV-MERD+ both with it (Table 11) and without it (Table 3). At equal inputs, MBR and BALANCE should cost the same apart from the search. The accuracy comparison is unaffected, but the cost sentence and the MBR marker in Figure 3b should be corrected or explained.

#### W8: Neutrality for the metric is not separated from neutrality for people, and no beneficiary is named
**Severity**: Minor
**Evidence Anchor**: text: §3.4, p. 3, "so that missing an emotion is as costly as adding one"
**Confidence**: 4 — cost-sensitive decisions and responsible AI

In decision analysis a utility belongs to whoever makes the decision or bears its consequences. Here EW-F is the utility, which is right for a benchmark. In use, missing one emotion and wrongly reporting another rarely cost the same, and the second cost falls on the person being described. The paper owns the right instrument, since λ is exactly this exchange rate and Table 27 shows what each value does to precision and recall. Yet §5.4 discusses choosing λ only from the density of references. The advice to go above one means attributing more emotions, some of them wrong.

Relatedly, the manuscript names who may be harmed but never who is meant to use such a system or benefit from it. A short paragraph saying that λ should be set by the relative cost of false attribution, with a value below one where that cost is high, would turn a benchmark constant into a usable control.

#### Detailed Comments

**Assumption audit.** The explicit assumption that sampled answers stand in for the unknown reference is tested thoroughly. The main implicit assumption is that a pooled word list is what people report (W1). A second is that the evaluation lexicon is acceptable as an output vocabulary: BALANCE may only output words in the official mapping, which contains 44.6% of the distinct reference words on MER2025-FG (Table 9). The consequence for an "open-vocabulary" user deserves a sentence.

**Interpretability of the scale (suggestion, not a weakness).** The answers to another clip already cover 64–69% of the reference groups. An EW-F for a prediction that ignores the clip, such as a constant set or shuffled clips, would tell outsiders how far 62 or 70 lies above what base rates give.

**Cross-disciplinary connection.** Conformal prediction also returns sets that grow with uncertainty, and there the set is explicitly a list of alternatives. A comparison in two sentences would clarify what BALANCE does and does not promise, in particular that it offers no coverage guarantee.

**Minor issues.** (i) The spoken language of the clips is never stated, only that subtitles are English translations; please state it and relate it to the remark on other cultures. (ii) In the example of Figure 2, CLIP-F scores higher than BALANCE on the clip (0.49 against 0.43); this appears only in Appendix A.5 and belongs in the caption. (iii) Figure 1 uses "groups" and "wheel" before the introduction explains them. (iv) The correlation of 0.04–0.15 between expected and actual per-clip gain (Appendix D.3) should appear in "Individual clips", §5.2.

**Questions for the authors.** (1) What was the annotation protocol of OV-MERD+, and how many people contributed to one reference? (2) What does BALANCE score with the short-answer prompt? (3) What does the decoder return when no sampled word is in the mapping? (4) What is the precision of BALANCE in the most uncertain quintile?

#### Cross-Disciplinary Reading Recommendations
- Plank (2022), on human label variation: a vocabulary for W1.
- Barrett et al. (2019), on inferring emotion from facial movements: supports the ethics section.
- Larsen, McGraw and Cacioppo (2001), on feeling happy and sad at once: supports the mixed-emotion premise.
- Geifman and El-Yaniv (2017), on selective classification: a frame for W4 and W5.
- Angelopoulos and Bates (2021), on conformal prediction: sets that express uncertainty.
