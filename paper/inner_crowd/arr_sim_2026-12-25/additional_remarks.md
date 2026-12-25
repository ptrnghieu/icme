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
Reasons: Soundness: The central claim, best label-free EW-F on three benchmarks with two model families, is supported by a controlled comparison with paired intervals and many robustness checks (S2). The explanation is tested by calibration and by varying reference density (S3). The overstatements in W2 and the missing precision and recall values in W3 are small and repairable. Excitement: The question is well posed and the analysis of understated support is interesting (S1, S3). The method is a simple instance of a known principle, and its lead over the closest control is small once size or calibration is matched (W1); the reach beyond one task is left mostly implicit (W5). Overall Assessment: This is a careful and complete paper that clearly meets the bar for Findings, and the analysis lifts it to borderline conference. The modest size of the new part (W1) keeps it from a clear conference score. Reproducibility: Prompts, sampling settings, model versions, candidate limits, search and baselines are specified, and the paper states that code is released. Small deviations are likely from sampling, and the benchmarks must be obtained under the terms of their distributors.
Limitations and Societal Impact: The paper is open about its scope: mainly Chinese film and television clips, two families of open models, one metric, and no use of reference density. The ethics section separates perceived from felt emotion and rules out decisions about individuals. The discussion should add that longer predictions mostly list alternatives and that precision is only 41–53% on the least consistent clips (W4). I see no need for a separate ethics review.
What would raise or lower the Overall Assessment: It would rise to 4 if the main text reported the transfer and per-clip comparisons with CLIP-F and restated the contribution accordingly (W1), gave precision and recall per decoder (W3), and brought the summary claims in line with the tables (W2). A concrete account of which results carry over to other set-valued NLP tasks would also help (W5). It would fall to 3 if another reviewer named earlier work that already uses expected precision plus recall over sampled sets for a metric of this form, or if the lead over CLIP-F proved to depend on an implementation choice in that baseline (W1).

The paper asks how many emotion words a system should output in open-vocabulary multimodal emotion recognition when it has no labels, only 16 answers sampled from a frozen model. Because EW-F averages precision and recall over clips before combining them, optimal decisions trade the two at one shared rate. BALANCE fixes that rate at one and searches small word sets for the highest expected precision plus recall. It is the best label-free decoder on three benchmarks with two model families. The analysis then explains why label-tuned rates favour recall: sampled answers name fewer emotions than references do.

I recomputed the averages, margins and ranges in §4.2, §5.2 and §5.3 that the printed tables allow, and found no mismatch that matters. The main text reads well on its own, and each contribution can be traced to a section and a table or figure. The work fits an ACL audience: it is a decoding paper in the MBR and self-consistency tradition. My reservations concern the size of the new part and the strength of a few summary sentences. None invalidates the results, so I grade all of them Minor. Length is outside this review and played no role.

### S1: A clear question that separates metric from evidence
**Evidence Anchor**: text: §1, p. 2 "EW-F defines the value of a prediction, and several answers sampled from a frozen MLLM serve as evidence about the unknown reference."

Output size is usually hidden in prompt limits, length penalties or tuned cutoffs. Treating it as a decision, and asking separately what the metric wants and what the samples can tell, is useful and carries through the whole paper.

### S2: Consistent gains in a controlled comparison
**Evidence Anchor**: table: Table 6, p. 17, label-free block

All sampling-based decoders in Table 1 use the same 16 answers. BALANCE beats MBR and CLIP-F in all six settings with paired intervals above zero. The order also holds with a smaller backbone, finer emotion groups, a second prompt and two trained models.

### S3: An analysis that tests its own explanation
**Evidence Anchor**: table: Table 14, p. 19

The authors calibrate the support, thin the references and build references of varying density. They report results that cut against their method, such as the smaller lead over CLIP-F after calibration and the lack of a universally best rate. This is the most lasting part of the paper.

### S4: Prior work is credited openly
**Evidence Anchor**: text: §2, p. 2 "For several metrics built from such averages, the best decisions maximize a linear utility whose weights are shared by all instances"

The paper says that its first proposition builds on known results for corpus-level metrics, and it compares experimentally with a concurrent label-free threshold (Table 9).

### W1: The gain specific to the shared rate is small, and the most telling numbers are only in the appendix
**Severity**: Minor
**Evidence Anchor**: text: Appendix C.1, p. 16 "leads CLIP-F by 0.12 [−0.09, 0.32] and 1.29 [1.02, 1.54] points with the two model families"
**Confidence**: 4 (checked against Tables 1, 13 and 14; familiar with MBR decoding)

The introduction builds the case for BALANCE on how EW-F aggregates clips. CLIP-F is the control that isolates this idea, and the default lead over it is 1.7 points. Four results show that much of this lead is prediction size under understated support, not the shared rate itself. The lead shrinks to 0.12 points on the main backbone when both decoders take their hyperparameter from the other benchmarks. It is close to zero in most cases at equal group counts (Table 13). It is 0.25 and 0.50 points after calibration. By the F-score of single clips, BALANCE is up to 0.2 points below CLIP-F (Appendix C.2). The main text reports the second and third results and the abstract hints at the cause, so this is no concealment. The first and fourth never reach the main text. Since the theory is an acknowledged instance of known results, readers need these numbers to judge what is new. Suggested fix: put the transfer result and the per-clip result in §4.2 or §5.3, and say plainly that λ = 1 helps mainly because it is a robust default when support is understated.

### W2: Some summary sentences are one step stronger than the tables
**Severity**: Minor
**Evidence Anchor**: text: §6, p. 8 "weighs the two equally, at a provably limited cost"
**Confidence**: 4 (compared the sentences with Tables 2, 3, 6 and 14)

(a) The proof limits only the metric part of the cost, at most 0.3 points with human references. The total distance to the best rate reaches 2.0 points (Table 14). The abstract has the needed qualifier, "this weighting alone"; the conclusion drops it. (b) §4.2 calls label-free BALANCE on par with tuned voting schemes. On the average this is fair, but with Qwen2.5-Omni-7B it is significantly below MultiMER on two of three benchmarks (−0.81 and −1.82, Table 6). (c) "On par with the strongest fine-tuned systems" rests on one benchmark and on scores copied from other papers, with 16 answers against mostly one. The text names the sampling difference, but the GPU time, 10.6 times that of AffectGPT-RL with the description prompt, appears only in Appendix B.5. One added clause per claim would repair this.

### W3: A paper about trading precision for recall does not report either per decoder
**Severity**: Minor
**Evidence Anchor**: absence: Tables 1, 2 and 7–10 — expected average precision and recall of each decoder against the human references; checked main text, Figures 1–6, Tables 1–15 and Appendices A–D
**Confidence**: 4 (looked through all tables and figures)

Table 1 gives EW-F and word counts only. Figure 1a shows precision and recall for a vote threshold on one benchmark, and Table 11 shows the precision of BALANCE on two quintiles. The reader therefore cannot see how much precision BALANCE gives up for its recall relative to CLIP-F or MBR, or on which side of balance it lands. That is the decision a user of the method has to make. The numbers already exist as inputs to EW-F, so a small table would suffice.

### W4: What a longer prediction means is missing from the framing and the limitations
**Severity**: Minor
**Evidence Anchor**: text: §5.3, p. 8 "Most predicted pairs therefore represent alternatives"
**Confidence**: 4 (read the Limitations and Ethical Considerations sections against §5)

The title and opening motivate the task with mixed emotions. The authors' own analysis finds that references contain both groups in only 21–39% of the co-named predicted pairs and 9–17% of the others. BALANCE also adds the most words where answers disagree most, and there its precision is 41–53%. A flat list of words does not tell a user whether it expresses a mixture or doubt. The paper reports these facts honestly in §5, but neither the conclusion nor the Limitations section draws the practical boundary. Two sentences there would do, linked to the per-emotion support that the ethics section already proposes to report.

### W5: Relevance beyond OV-MER is asserted in one sentence
**Severity**: Minor
**Evidence Anchor**: text: Limitations, p. 8 "which makes other tasks with set-valued outputs a natural extension"
**Confidence**: 3 (judgement about readership)

A narrow topic is not a defect and I do not ask for another task. Still, the shared-rate argument transfers to any F-score of averaged precision and recall, whereas the case for λ = 1 also depends on how sample size relates to reference size. Naming one or two NLP tasks scored in this way, and stating which part of the analysis would carry over, would help the wider ACL audience.

### Questions for Authors

1. What are the average precision and recall of BALANCE, CLIP-F and MBR on each benchmark?
2. Why do the two model families differ so much in the transfer comparison of Appendix C.1 (0.12 against 1.29 points)?
3. If a practitioner has a small labeled set from another benchmark, would you still recommend λ = 1 over a transferred rate such as 1.25?

---

# Devil's Advocate

Calibration status: `NOT_CALIBRATED`.

**What holds.** The empirical claim that BALANCE is the best of the tested label-free decoders survived my attempts to break it. The lead over CLIP-F has intervals above zero in all six cases (Table 6). It persists with the smaller backbone (Table 7), with level-2 groups (Table 8), and when both decoders search exhaustively (Appendix A.3). I found no error in Propositions 1 and 2. The paper also prints most of the evidence that I use against it, which deserves credit.

**Strongest counter-argument.** The paper tells a story about aggregation: EW-F is a corpus-level metric, so one precision-recall rate must be shared by all clips, and decoders that maximize each clip's F-score fail because they ignore this. The paper's own controls suggest a plainer story: BALANCE wins because it names more emotions, and naming more pays on these benchmarks. Give CLIP-F a recall weight that equalizes the average number of groups, and it draws level: BALANCE is significantly ahead in one case of six and significantly behind in another (Table 13). Choose one hyperparameter for each decoder on the other two benchmarks, and the lead with the main backbone is 0.12 [−0.09, 0.32] (Appendix C.1). Calibrate the support, and it is 0.25 [−0.01, 0.50] (§5.3). An F-beta objective for each clip, which has no shared precision-recall rate, therefore recovers nearly all of the benefit on the main backbone. What remains of the principle is a convenient default size. That default is itself below the best one: the rate 1.25 beats the rate 1 in all six cases (Table 14). Its justification is a worst-case result that assumes accurate expectations, and §5.3 shows that these expectations are not accurate. On this reading the contribution is a sensible, parameter-free recall bias with a good empirical record. That is useful, but it is less than the abstract and the first contribution lead a reader to expect.

**Why warn and not block.** The three MAJOR rows concern how the result is explained and guaranteed, not whether it exists. Each can be closed by restating a claim or by reanalysing results already in hand. The central label-free ranking stands without them. No single row makes acceptance impossible, so the CRITICAL table is empty.

**How I read M1.** The values from Figure 4 are my readings of the plotted points, so they are approximate. The thinned references do support part of the authors' account: the advantage over CLIP-F shrinks and the best rate falls as references become sparser. My objection is to the word "mainly" and to equating understated support with naming fewer emotions. Calibration against references cannot settle this, because it repairs both causes at once: too few emotions named, and votes that are badly calibrated for other reasons.

**Alternative explanations that the paper does not separate.** (1) Overconfident votes. Figure 3(b) shows low support understated and the highest support somewhat overstated. An evidence source of any size can produce that pattern when its votes are too concentrated. (2) A plain size effect, as described above.

**Minor points.**
- "On par with the strongest fine-tuned systems" rests on one benchmark and on a published number for MER-R1 (70.68 against 70.07) without a paired test. The body says "approaching" for the same comparison. The abstract states the 16 answers, but the GPU time (10.6 times that of AffectGPT-RL with the description prompt) appears only in Appendix B.5.
- "On par with the tuned voting schemes" is true on average. Table 6 shows MultiMER significantly ahead on two of three benchmarks with the main backbone and significantly behind on the third.
- The title and opening promise mixed feelings, whereas §5.3 concludes that most predicted pairs are alternatives. The output does not tell the reader which is which. Absence of a pair from the reference also does not prove that the pair was an alternative; one or both groups may simply be wrong.
- The statement that a reference pools the judgments of several observers fits the MER2025-FG procedure in Appendix B.1. It is not shown for OV-MERD+, whose words were extracted by an LLM from checked descriptions.

**Missing perspectives (no core claim depends on them).** Viewers or annotators who would read a longer list. On the least consistent fifth of the clips, where BALANCE adds the most words, its precision is 41–53%.

**Unexamined premise.** The "right" number of emotions is whatever an annotation protocol produced. The paper largely concedes this in its paragraph on reference density, so I do not raise it as a defect.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| M1 | Logic chain; rival explanation | The abstract says that per-clip F-score maximization yields too few emotions "mainly because sampled answers name fewer than human references do", and the conclusion says that this explains why tuned rates favor recall. The density controls do not establish this. When human references are thinned to about 1.3 groups per wheel, roughly the size of one sampled answer (1.31–1.42, Table 14), BALANCE still leads CLIP-F by about 0.9–1.0 of the original 1.7 points. At that size the best rate for human references is still about 1.4 and 1.2, against about 0.8 for references built from the answers. So with the difference in number removed, more than half of the gap and a rate above one remain. On OV-MERD+ the difference in number is small (1.66 against 1.42 groups), yet the best rate is 1.63. Miscalibrated votes, independent of how many emotions are named, are an unaddressed rival. The calibration test cannot separate the two because it fits support to the references and repairs both. | figure: Figure 4(c) and 4(f), p. 7, points near 1.3 groups per reference | 4 (values read from plotted points; table values exact) | | |
| M2 | Core thesis; parsimony | The paper presents the shared rate across clips as the reason to depart from per-clip F-score decoding. Its controls attribute the gain to prediction size instead. At equal average groups, BALANCE minus CLIP-F (β) is −0.66, −0.14, −0.06, +0.29, +0.63 and −0.01, with one interval above zero and one below. With hyperparameters selected on the other benchmarks, the lead on the main backbone is 0.12 [−0.09, 0.32]; this appears only in Appendix C.1, although the lead with MiniCPM-o-2.6 is a clear 1.29. §5.3 admits parity at equal groups but calls the pattern the behavior derived in §3.3. It never says what this means for the first contribution: a per-clip objective with a recall weight does about as well, so the practical value of sharing one rate is not shown beyond choosing a good size without labels. | table: Table 13, p. 19, rows for CLIP-F (β) at equal words and equal groups | 4 (all values printed) | | |
| M3 | Claim against evidence; guarantee | The conclusion says that equal weighting comes at a provably limited cost, and the contributions say that the paper bounds this cost. Proposition 2 limits only the gap between the arithmetic and harmonic means of BALANCE's own precision and recall; its first term is unrestricted. If only the weight changes and the sampled evidence stays the same, the best rate gains 2.01, 0.62, 0.71, 1.26, 0.06 and 0.51 points (Table 14). The corresponding bounds are 0.28, 0.11, 0.05, 0.19, 0.10 and 0.18 (Table 3), so five of six exceed them, one by about seven times. §3.4 and §5.3 explain that the remainder is assigned to the evidence. That is a definition of cost, not a limit on what a user loses by choosing equal weights. With human references the term also needs labels to compute. The abstract and conclusion do not carry this qualification. | text: §6, p. 8, "BALANCE weighs the two equally, at a provably limited cost" | 5 (follows from Proposition 2 and printed tables) | | |
