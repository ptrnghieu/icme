# Hai ghế phụ (không tính là review ARR)

# Journal-Fit Reviewer

Reviewer Confidence: 4
Soundness: 4
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: The label-free claim is supported by a controlled comparison with intervals in all six cases (S2), and the explanation is tested by several interventions (S3). W1 and W3 concern how the results are summarized and do not overturn them. Excitement: The separation of metric and evidence is instructive (S1), but the underlying principle is known, as the authors say, and the gain over the per-clip decoder mostly amounts to a better default size (W1). The wider use for set-valued outputs is only hinted at (W2). Overall Assessment: The paper is sound, well written and clearly above the Findings bar for me. The limited reach of the shared-rate advantage (W1) and the implicit relevance beyond one task (W2) keep it at borderline conference. Reproducibility: Prompts, sampling settings, candidate limits, baselines and the search are specified, and code release is stated. Access to the benchmarks depends on the challenge terms, and the availability of the sampled answers is unclear (W5).
Limitations and Societal Impact: The limitations are specific: one task and metric, mainly Chinese films and television, two open model families, and no use of reference density. The ethics section separates perceived from felt emotion, excludes decisions about individuals and proposes sending uncertain cases to human review. It could also name misuse such as monitoring people without consent. Overall the discussion is adequate for a decoding method.
What would raise or lower the Overall Assessment: It would rise to 4 if the transfer result were reported in the main text with absolute scores and the message about the shared rate were adjusted to it (W1), together with a concrete account of when the recipe applies to other set-valued tasks (W2). It would fall to 3 if the transferred per-clip decoder turned out to match or exceed the default rate of one on most benchmarks and the framing stayed as it is (W1). W3, W4 and W5 would not change the score by themselves.

The paper asks how many emotion words a system should output in open-vocabulary multimodal emotion recognition when no labels are available. It observes that the standard metric averages precision and recall over the benchmark before combining them. It then shows that optimal decisions share one precision-recall exchange rate across clips, and proposes a training-free decoder that fixes this rate at one. The decoder leads all label-free alternatives on three benchmarks and two model families. A long analysis asks why.

The work fits the venue: sampling-based decoding, minimum Bayes risk and set-valued outputs are live topics for this readership. The general principle is not new, and the authors say so, naming the corpus-level BLEU and multi-label precedents. What is new is its transfer to sets of emotions scored against sampled answers, the bound on the cost of equal weights, and the diagnosis of why per-clip objectives under-predict. This is a sound and useful contribution of moderate size. I recomputed the averages in Table 1, the EW-F values that follow from the precision and recall in Table 7, and the cost ratios from Table 5. They agree with the text up to rounding.

My reservations concern how far the main result reaches, not whether it is correct. My Phase 1 plan contains no length condition, so nothing had to be set aside.

### S1: A clear question with a clean separation of metric and evidence
The introduction separates what the metric rewards from what the sampled answers fail to show, and the paper keeps to this split. Proposition 2 turns it into a usable statement: with human references, equal weights cost at most 0.3 points, so any larger gain has to come from better evidence.
**Evidence Anchor**: equation: Proposition 2, §3.4, p. 4

### S2: A controlled decoder comparison with consistent results
All sampling decoders use the same 16 answers, and label-free and label-informed settings are kept apart. The lead over the closest decoder holds in all six cases, with intervals that exclude zero.
**Evidence Anchor**: table: Table 6, p. 17

### S3: The analysis tests its own explanation
The authors calibrate the support, correct the number and the relative support separately, thin the references and build synthetic ones. They report outcomes that reduce their own advantage, for example that calibration nearly closes the gap to the per-clip decoder.
**Evidence Anchor**: table: Table 15, p. 20

### S4: Prior principles are credited
The linearization is presented as an application of known results, with named precedents, and concurrent label-free thresholding is compared empirically and not only cited.
**Evidence Anchor**: text: §3.3, p. 4, "Similar linearizations are known for corpus-level"

### W1: The advantage of the shared rate nearly disappears once the per-clip decoder has a sensible size, and the most practical such test is only in the appendix
The headline gain over the per-clip F-score decoder is 1.7 points. The paper shows that it vanishes at equal numbers of groups (−0.7 to 0.6 points) and shrinks to 0.25 and 0.50 points with calibrated support. Appendix C.1 adds a third case: when both decoders take their one hyperparameter from the other two benchmarks, the lead is 0.12 [−0.09, 0.32] with the main backbone and 1.29 [1.02, 1.54] with the second model.

This transfer setting is the realistic one for a practitioner, because labeled OV-MER sets already exist. §4.2 does not mention it. It reports only tuning on the evaluated benchmark, where BALANCE is best in five of six cases, and gives no intervals for its margin over the tuned per-clip decoder. The absolute transferred scores are also missing, so a reader cannot tell whether a transferred rate beats the default of one. Table 15 suggests that it may, since a rate of 1.25 is better than one in all six cases.

The label-free claim stands. The supported message is narrower, however: a shared rate gives a good default size without labels, and is not clearly a better objective once size is set by other means. Suggested fix: move the transfer result into §4.2 with absolute scores for the default rate, the transferred rate and the transferred per-clip decoder, and state this narrower message in the introduction and conclusion.
**Severity**: Major
**Evidence Anchor**: text: Appendix C.1, p. 16, "points with the two model families"
**Confidence**: 4 — checked §4.2, §5.3, Tables 1, 6, 13 and 15 and Appendix C.1

### W2: The value for readers outside this task is left to one sentence
The result depends only on the form of the metric, so it should interest anyone who decodes sets under averaged precision and recall. The introduction and conclusion do not say this. The only pointer is a sentence in the Limitations that calls keyphrase generation a natural extension. That wording is cautious and I do not ask for a new task. A short paragraph on when the recipe applies would help: which metrics have this form, what plays the role of groups, and what happens when samples understate references. It would make the paper more useful to a general audience.
**Severity**: Minor
**Evidence Anchor**: text: Limitations, p. 9, "such as keyphrase generation, a natural extension"
**Confidence**: 4 — checked introduction, conclusion and Limitations

### W3: The cost of a constant prediction size is shown only at an unfavorable size
The conclusion says that the number of emotions should follow the disagreement among the answers. The text supports this with losses of 1.1–2.4 points for a uniform size at the same average number of words. Figure 4b shows that a uniform size of about four words, chosen with the same objective, loses only about one point or less on average, which is less than the per-clip decoder loses. At an equal number of groups, one of the six intervals includes zero (+0.22 [−0.34, 0.78], Table 13). Adaptive size still wins, and the shuffling test is convincing. Since this is the title question, the text should state how close the best constant size comes and that choosing it needs labels.
**Severity**: Minor
**Evidence Anchor**: figure: Figure 4b, p. 7
**Confidence**: 4 — curve values read from the plot, intervals from Table 13

### W4: The cost behind the comparison with fine-tuned systems is not quantified in the main text
The abstract and §4.2 say that 16 answers are used, and §4.2 points to the appendix for the cost. The size of that cost is material to the claim of coming close to fine-tuned systems. GPU time is 10.6 times that of AffectGPT-RL with the prompt behind the 70.07 result. With the cheaper prompt it is 4.1 times, and the score is then level with one answer of that system. One clause in §4.2 with these figures would let readers judge the trade.
**Severity**: Minor
**Evidence Anchor**: table: Table 5, p. 16
**Confidence**: 5 — ratios recomputed from the table

### W5: The release statement is hard to find
The only statement about what will be released is half a sentence in the benchmark description of the appendix. It does not say whether the sampled answers or extracted words can be shared. These would let others compare decoders without repeating the inference. A short availability note in the main text would help.
**Severity**: Minor
**Evidence Anchor**: text: Appendix B.1, p. 14, "only code and aggregate results are released with this paper"
**Confidence**: 4 — checked main text, Ethical Considerations and Appendix B

### Editorial remarks
Structure and writing are good. Title, abstract, contributions and conclusion tell the same story, each contribution leads to a section or figure, and the captions identify metric and data. §5.3 is dense: eight short paragraphs carry many ranges over six cases, and a closing sentence with the practical recommendation for the rate would help. The per-clip decoder is named in the caption of Figure 2 before it is introduced in §4.1.

Question for the authors: with hyperparameters taken from the other two benchmarks, what are the absolute scores, and does the transferred rate improve on the default rate?

---

# Devil's Advocate

Calibration status: `NOT_CALIBRATED`.

**What holds.** The propositions are correct as far as I checked them, and the worked examples in §3.3 and §3.4 recompute. The label-free ranking in Table 1 is consistent over three benchmarks, two model families, a smaller backbone and a finer wheel level, with paired intervals. The authors run the controls that expose most of the weaknesses below. My objections concern what those controls imply for the claims, not their absence. I found no defect that invalidates the core result, so the CRITICAL table is empty.

**Strongest counter-argument.** The paper tells a story about aggregation: EW-F is a corpus-level metric, per-clip decoders ignore this, and a shared precision-recall rate repairs it. The paper's own controls support a plainer story. References in these benchmarks name more groups than one sampled answer does, so any decoder that predicts more gains recall faster than it loses precision. BALANCE beats CLIP-F because it predicts more. Match the number of groups and the difference is −0.66 to +0.63 points, with an interval above zero in one case of six (Table 13). Calibrate the support, so that the expectations are roughly right, and the average lead falls from 1.62 and 1.64 points to 0.25 and 0.50. Correct only the relative support, and CLIP-F wins four cases of six (Table 15). A decoder that gives every clip the same number of words, about four, comes within roughly 0.7 and 1.0 points of BALANCE and passes CLIP-F (Figure 4b). Even the step from the theoretically optimal shared rate of 0.8–0.9 to λ = 1 helps for the same reason: it adds words. On this reading the corpus-level argument is true but accounts for little of the measured advantage, and the method is a good label-free way of leaning towards recall on densely annotated benchmarks. The authors concede part of this in the last sentence of the abstract. They do not say how little remains for the principle that heads their contributions. In fairness, two results resist the plain story: shuffling sizes across clips costs 2.9–3.5 points, and with references thinned to one emotion BALANCE still leads CLIP-F by 0.4 points on average.

**Lesser points, which do not decide anything alone.**

1. The advantage over CLIP-F does not appear at the level of the clip. Appendix C.2 reports that the F-score of single clips is at most 0.2 points lower than with CLIP-F. This is expected, since CLIP-F optimises that quantity, but the main text should say that the gain exists under benchmark-level aggregation only.
2. With hyperparameters selected on the other two benchmarks, the lead over CLIP-F is 0.12 [−0.09, 0.32] with the main backbone and 1.29 [1.02, 1.54] with MiniCPM-o-2.6 (Appendix C.1). The main text reports only the setting tuned on the evaluated benchmark, "five of six cases". The transferred result is the more realistic one and belongs beside it.
3. The guarantee for λ = 1 in §3.4 assumes that the answers represent the references accurately, which §5.3 then shows they do not. If they did, and the whole benchmark were at hand, the averages could be computed from the answers and the J-maximising rate would be preferable. The guarantee therefore concerns a decoder that sees one clip at a time, as Appendix A.2 says and §3.4 does not.
4. The decoding constants were fixed on MER2025-FG, an evaluated benchmark, although with a smaller backbone. This is disclosed, and the other two benchmarks are unaffected.
5. The comparison with fine-tuned systems sets 16 samples against mostly one. With the same prompt, BALANCE and one answer of AffectGPT-RL are level (−0.20 [−2.70, 2.21]) at 4.1 times the GPU time (Appendix B.5). The abstract does state the 16 answers. The scores of other papers in Table 2 are not verifiable from the PDF.

**Ignored alternative path.** The most economical competitor is a constant size: rank words by the same objective and keep four. It needs no labels if four is taken from the limit in the official extraction prompt. See M2.

**Missing perspectives.** Annotators whose guidelines ask for only the dominant emotion, and users who must know whether a list means a mixture or doubt. The reference contains exactly one of the two groups in 51–55% of predicted pairs, and the output itself does not mark which case applies. The ethics section partly answers this by proposing to report support.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | Core thesis; logic chain | The abstract and conclusion lead with the corpus-level argument for one shared rate, and a reader will credit the gain over CLIP-F to it. The controls show that most of this gain is compensation for sparse sampled answers. After calibration the lead shrinks from 1.62 and 1.64 points to 0.25 [−0.01, 0.50] and 0.50 [0.22, 0.75]. With only the relative support corrected, BALANCE trails CLIP-F in four of six cases, by about 0.47 and 0.21 points on average, and the text never mentions that CLIP-F leads there. The J-maximising decoder is offered as evidence for the shared rate, but it too predicts more groups than CLIP-F in every case (Table 7), so it does not separate the two causes. The last sentence of the abstract names the sparse answers but not how little the shared rate contributes once they are corrected. | table: Table 15, p. 20, blocks "Only the relative support corrected" and "Calibrated support" | 4 (recomputed the averages from the printed cells) | not a field-norm finding | not applicable |
| M2 | Alternative paths; selective evidence | §5.3 argues that the number should vary with the clip by comparing BALANCE with a uniform size at the same average number of words or groups, that is, at the size BALANCE happens to choose. The figure shows that a uniform size does better at about four words: roughly 0.7 (main backbone) and 1.0 points (MiniCPM-o-2.6) below BALANCE, on average over the benchmarks. CLIP-F is about 1.7 points below in the same sampling run (Table 14). A constant thus passes the strongest label-free baseline of Table 1 and comes close to the J-maximising decoder, yet neither the text nor Table 1 says so. For a paper whose title question is how many emotions to predict, this is the natural null hypothesis. Adaptation still helps, but by much less than the headline comparisons suggest. | figure: Figure 4(b), p. 7, curves "same size for every clip" near four words | 4 (values read from the plotted curves; the CLIP-F gap computed from Table 14) | not a field-norm finding | not applicable |
| M3 | Logic chain; claim strength | The abstract and conclusion promise a bound on what equal weighting can cost. The second term of Proposition 2 is the gap between the arithmetic and harmonic means at BALANCE's own precision and recall. It bounds the loss only if BALANCE already has the highest mean of precision and recall against the references, that is, if the sampled answers predict them well enough. With the same answers, changing only the weight from 1 to the best rate adds 0.06 to 2.01 points, and at least 0.5 in five of six cases (Table 15), against a stated cost of at most 0.3. The body assigns the excess to the evidence, which is consistent, but the summary claims drop the condition. A practitioner would read them as saying that λ = 1 is within 0.3 points of the best weight, which the paper's own table contradicts. | text: Abstract, p. 1, "we bound what this weighting alone can cost" | 5 (algebra and table entries checked) | not a field-norm finding | not applicable |
