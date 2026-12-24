# Hai ghế phụ (không tính là review ARR)

# Journal-Fit Reviewer

Reviewer Confidence: 4
Soundness: 3.5
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Datasets: 1
Software: 3
Needs Ethics Review: No
Reasons: Soundness: the claim of the best label-free EW-F is well supported by paired intervals, a third backbone and a finer metric level (S2), and the analysis tests its own explanation (S3). It is not a 4 because the presentation credits the corpus-level principle with a lead that the size controls largely remove (W1), and because smaller claims are uneven (W2 to W4). Excitement: the question and the diagnosis of understated support are interesting and reusable, but the optimality result is a known linearisation and the shared rate alone adds little on the main backbone (W1). The wider lesson is only sketched (W8). Overall Assessment: the work is sound enough for Findings without new data, and its thoroughness and candour bring it to borderline conference level. W1 keeps it from a clear conference score, since it concerns what the main comparison means. Reproducibility: prompts, sampling settings, model revision, candidate limits, baselines and search ranges are given in Appendix B, and code is to be released. Some variation should be expected from sampling and from benchmarks that are distributed under challenge terms.
Limitations and Societal Impact: The Limitations section is honest about the single task, the Chinese film and television material and the two model families, and I do not count these against the paper. The ethics paragraph sensibly restricts use to research on recorded media and separates perceived from felt emotion. Missing is a plain statement that a list of several emotions mostly reflects alternatives rather than a mixture, and that the lists are longest where precision is lowest (W7).
What would raise or lower the Overall Assessment: It would rise to 4 if the EW-F of the exact maximiser of J were reported and the contribution list and conclusion stated plainly that the lead over CLIP-F comes from prediction size (W1), with the two missing results filled in (W3). It would fall to 3 if the authors kept the present framing after seeing these controls (W1), or if the missing AffectGPT or short-answer results turned out to be unfavourable and had been left out knowingly (W3). Correcting the parity wording (W2) and the points on units and clarity (W4 to W6) would improve the paper but would not change my score.

**Summary.** The paper asks how many emotion words a system should output in open-vocabulary multimodal emotion recognition when no labels are available. The metric EW-F averages precision and recall over a benchmark before combining them, so the optimal decisions share one exchange rate across clips. BALANCE fixes that rate at one and searches sets of words pooled from 16 sampled answers of a frozen model. It is the best label-free decoder in all six main benchmark-model pairs. A long analysis then asks what the samples do and do not say about the reference. I recomputed the averages, differences and ranges that the main text takes from Tables 1, 6, 10, 11, 12 and 14. They agree up to rounding, with one small exception listed under Minor Issues. The submission is careful and candid. My main concern is not whether BALANCE wins but what the win shows, and how the opening and closing pages present it.

**Fit.** The topic belongs at an ACL venue. It concerns decoding from language models, set-valued generation and corpus-level evaluation metrics, and it speaks to the MBR and self-consistency literature. The length condition in my Phase 1 plan is set aside, as the payload instructs.

**Originality.** The linearisation behind Proposition 1 is known, and the authors say so, citing work on corpus-level BLEU and on multi-label metrics. With the rate set to one, BALANCE maximises the expected mean of precision and recall per clip, a quantity that §3.4 says was already used to rank systems for this task. The new elements are the application to EW-F, the bound on the cost of equal weights, the combination over emotion groups, and above all the diagnosis in §5. I judge that diagnosis to be the main scientific value of the paper. The first two contributions are competent but incremental.

**Dimension scores.** D6 is a warn because of W1, W2 and W7. The block trigger about an advantage that disappears against a reported comparator does not apply: the untuned label-free comparator stays 1.7 points behind on average, and §5.3 itself narrows the claim. D5 is a warn because of W5 and W6. The headline numbers are consistent, and each contribution can be traced to a section.

### S1: A clearly posed question that systems usually settle by hand
**Evidence Anchor**: text: §1, p. 2, "Any such rule settles two questions at once."
Separating the value of recall under the metric from the shortfall of the samples relative to the reference is useful. The rest of the paper follows this separation consistently, and other set-prediction work could adopt it.

### S2: The label-free result is broad and consistent
**Evidence Anchor**: table: Table 6, p. 17, label-free block
BALANCE beats greedy decoding, MBR and CLIP-F on three benchmarks with two model families, and every paired interval excludes zero. The order also holds with a 3B backbone (Table 7), with finer emotion groups (Table 8) and against a concurrent label-free threshold (Table 9).

### S3: The analysis tests the authors' own explanation
**Evidence Anchor**: figure: Figure 4(d)-(f), p. 7
The paper does not stop at tuned rates that favour recall. It calibrates the support, shows that the best rate falls to one or below, and varies the density of the references. The finding that single samples name fewer emotions than pooled human references is the most reusable insight here.

### S4: Unfavourable evidence is reported
**Evidence Anchor**: table: Table 14, p. 19, support as sampled
The authors show that a rate of 1.25 beats their own choice on every benchmark, that CLIP-F is closer to the reference in their example figure, and that matched prediction sizes remove the lead over CLIP-F. This openness makes the paper easy to assess and should be rewarded.

### S5: Group-level evidence versus word-level evidence
**Evidence Anchor**: table: Table 11, p. 18
Group support separates correct from incorrect candidates clearly better than word support, with both backbones. This is a simple, practical lesson for voting schemes in this task.

### W1: The lead over the per-clip objective is an effect of prediction size, and the framing credits the corpus-level principle
**Severity**: Major
**Evidence Anchor**: table: Table 13, p. 19, rows for CLIP-F at equal words and equal groups
**Confidence**: 4 (metric-aware decoding is within my area; all figures were rechecked in the tables)
The abstract and introduction argue that existing decoders ignore how EW-F aggregates clips and that BALANCE respects it. The comparison that isolates this principle is BALANCE against CLIP-F, which uses the same candidates but a per-clip objective. The paper's own controls remove most of that lead:
- At an equal number of groups, the difference on the main backbone is -0.66 (interval below zero), -0.14 and -0.06. On MiniCPM-o-2.6 it is +0.29, +0.63 and -0.01.
- With calibrated support, the difference falls to 0.25 [-0.01, 0.50] and 0.58 [0.17, 0.95].
- With hyperparameters transferred from the other benchmarks, it is 0.12 [-0.09, 0.32] and 0.83 [0.47, 1.20]. This result appears only in Appendix C.1.

So a shared rate as such buys little on the main backbone. What helps is that a rate of one happens to predict more, which offsets the understated support. Figure 4(f) points the same way. For references built from answers of the size of one sampled answer, the best rate is below one. The rate that Proposition 1 would select from the samples would therefore probably predict fewer emotions than BALANCE. The authors compute this exact label-free optimum (Table 3) but give only its value of J, never its EW-F. A reader therefore cannot see whether following the theory more closely helps or hurts.

§5.3 does state that larger predictions account for the improvement and that the decoders are on par at equal size, and the abstract names understated support as the main cause of too few emotions. I count both in the authors' favour. The gap is that neither the contribution list nor the conclusion says how little the shared rate contributes by itself. A reader from another task would leave with the wrong lesson.

*Improvement:* report the EW-F of the exact maximiser of J beside BALANCE, bring the transferred-hyperparameter result into the main text, and rewrite the contribution list and conclusion so that the size effect is explicit.

### W2: Parity with the strongest fine-tuned systems is stated more firmly than the evidence allows
**Severity**: Minor
**Evidence Anchor**: text: Abstract, p. 1, "on par with the strongest fine-tuned"
**Confidence**: 4 (direct comparison of the abstract, §4.2, Table 2 and Table 5)
BALANCE scores 70.07±0.50 and the best trained system 70.68, on one benchmark and without a variance for the latter. §4.2 uses the more accurate word "approaching". The statement also omits the cost. Appendix B.5 reports 10.6 times the GPU time of AffectGPT-RL with the description prompt, while the main text gives only the number of samples and a pointer.
*Improvement:* use the wording of §4.2 in the abstract and conclusion, and state the cost ratio once in the main text.

### W3: Two results that bear on trained systems are missing without a reason
**Severity**: Minor
**Evidence Anchor**: table: Table 10, p. 17, AffectGPT row, BALANCE column
**Confidence**: 4 (both places reread; no explanation found in the text or captions)
MBR and CLIP-F are scored on the 16 answers of AffectGPT, but the BALANCE cell is marked as not evaluated, although the search takes about 20 ms per clip. Similarly, Table 5 gives the cost of BALANCE with the short-answer prompt, the setting in which its latency is close to that of AffectGPT-RL. Appendix B.5 gives accuracy there only for CLIP-F (66.6), which is below one answer of AffectGPT-RL (68.0). The latency comparison is thus made in a setting where the accuracy of BALANCE is not disclosed.
*Improvement:* fill in both values, or explain why they are absent.

### W4: The benefit of varying the number of emotions by clip is reported in its more favourable unit
**Severity**: Minor
**Evidence Anchor**: figure: Figure 4(b), p. 7, curve for the same size on every clip
**Confidence**: 4 (values read from the plot and from Table 13)
§5.3 says that one size for all clips loses 1.1-2.4 points, measured at equal words. At equal groups, the unit used one paragraph later for CLIP-F, the loss is 0.22 to 1.91 points, and one of the six intervals includes zero. In Figure 4(b), a constant four words per clip under the same objective loses only about 0.7 and 1.1 points. That constant is chosen with labels, so it does not compete with BALANCE. It does show how much allocation across clips matters compared with getting the overall size right.
*Improvement:* give both units in §5.3 and mention the best constant size.

### W5: The word counts in the main table seem to contradict the headline finding
**Severity**: Minor
**Evidence Anchor**: table: Table 1, p. 5, Words columns for MBR and BALANCE
**Confidence**: 4 (table and all later mentions of prediction size checked)
The abstract says that maximising each clip's F-score yields too few emotions. MBR does exactly that, yet Table 1 lists the same average number of words for MBR and BALANCE: 2.6 on one backbone and 3.1 on the other. The likely reason is that a sampled answer contains near-synonyms and unmapped words, whereas BALANCE counts words with identical groups once. The paper does not say this, and group counts are given for BALANCE in Table 14 but not for MBR or CLIP-F.
*Improvement:* add a column with groups per wheel to Table 1, since groups are what the metric and the argument use.

### W6: The main text describes CLIP-F as an exact maximiser, but it is a greedy search
**Severity**: Minor
**Evidence Anchor**: text: §4.1, p. 5, "pled words into the set with the highest expected F-"
**Confidence**: 5 (the two passages are explicit)
Appendix A.3 explains that CLIP-F adds words one at a time until the expected score stops rising, whereas BALANCE enumerates all candidate sets. A reader of the main text would take the comparison in Table 1 as one between objectives under equal search. The appendix resolves the substance, because BALANCE stays ahead by 1.0-3.1 points when both search exhaustively.
*Improvement:* add one sentence to §4.1 with this result.

### W7: Limitations and ethics omit how a multi-emotion output can mislead
**Severity**: Minor
**Evidence Anchor**: absence: Limitations and Ethical Considerations, pp. 8-9 — expected a statement that most co-predicted emotions are alternatives and that outputs are longest where precision is lowest; checked Abstract, §5.1, §5.3, Conclusion, Limitations, Ethical Considerations and Appendix A.3
**Confidence**: 4 (sections reread for this point)
The title and opening frame the output as mixed feelings. §5.3 finds that the reference contains both groups in only 21-39% of the predicted pairs that are named together, and in 9-17% of the others. BALANCE also returns its longest lists, 4.1-4.8 words, on the least consistent clips, where its precision is 41-53%. A user, or an annotator assisted by the tool, would see a longer list precisely when about half of it is wrong. The paper reports these facts as analysis but does not turn them into guidance on use. The suggestion to report support is helpful but does not separate a mixture from a doubt.
*Improvement:* add two or three sentences on this failure mode.

### W8: The lesson for readers outside this task is asserted in one sentence
**Severity**: Minor
**Evidence Anchor**: text: Limitations, p. 8, "which makes other tasks with set-valued outputs a"
**Confidence**: 3 (a judgement about readership, not about correctness)
I do not ask for experiments on another task, since the paper does not claim to have run any. It would still help to name the conditions for transfer: a metric that averages precision and recall before combining them, an equivalence between items such as the emotion groups, and samples whose support is reasonably calibrated. The third condition is what §5.3 shows to be fragile.
*Improvement:* one short paragraph with a concrete example task and these conditions.

### Questions for Authors
1. What is the EW-F, against human references, of the predictions that maximise J exactly, and which rate do they imply?
2. Why is BALANCE not evaluated on AffectGPT in Table 10, and what does it score with the short-answer prompt?
3. How many groups per wheel do MBR and CLIP-F predict?

### Minor Issues
- The gains from calibration in §5.3 (2.4 and 1.1 points) and the gap of 1.7 points imply a remaining difference of about 0.3 on the main backbone, not 0.25. This may come from a different baseline or run; a short note would settle it.
- The statistics on mixtures and alternatives in §5.3 have no table or appendix entry, unlike the other analyses.
- "On par with the tuned voting schemes" holds for the averages. On MER2026-FG with the main backbone, MultiMER is ahead by 1.82 points and the interval excludes zero (Table 6).

---

# Devil's Advocate

Calibration status: NOT_CALIBRATED.

**What holds up.** I found no error in the proofs of Propositions 1 to 3 or in the worked numbers of §3.3 and §3.4. The label-free ranking in Table 1 is consistent across three benchmarks and two model families, and it repeats with a smaller backbone (Table 7), at wheel level 2 (Table 8) and under exhaustive search for both decoders (Appendix A.3). The paper also publishes the numbers that hurt it. Both rows below are built from its own Figure 4, Table 13 and Appendix C.1.

**Strongest counter-argument.** The paper opens with a mismatch of aggregation: other decoders optimize each clip, the metric is computed over the benchmark, so one shared rate is needed. That is a correct theorem about J, but the experiments do not show that it is where the gain comes from. When the per-clip F-score decoder receives a recall weight that gives it the same average number of groups as BALANCE, a setting that needs no labels, the two tie. The differences are −0.66, −0.14 and −0.06 on the main backbone and +0.29, +0.63 and −0.01 on MiniCPM (Table 13). When both hyperparameters are transferred from the other two benchmarks, the main-backbone lead is 0.12 [−0.09, 0.32], a figure given only in Appendix C.1. The simpler account is that BALANCE sits at a more recall-leaning operating point, and that the sampled evidence happens to reward such a point. The fallback explanation, that sampled answers name fewer emotions than references do, is not isolated either. When the references are thinned until they name no more than one answer does, more than half of the advantage over CLIP-F remains (Figure 4c). Finally, the abstract credits BALANCE with the rise from 61.75 to 70.07, but CLIP-F on the same 16 answers already reaches 68.94, so about 86% of that rise comes from sampling and standard expected-F decoding. What survives is a useful, simple default with a consistent margin, 1.7 points on average, over per-clip F, whose stated reasons are weaker than its results.

**Why warn and not block.** The performance claims, the theorem and the bound stand. The sentence attacked in M1 does not stand at its asserted strength, so I tested it against my block trigger. That trigger also requires a repair by new analysis, new evidence or substantive narrowing. Here §5.3 already contains the supportable version ("mainly because support is understated"), and carrying it into the abstract and conclusion is rewording. M2 matches the quoted warn trigger directly: §5.3 concedes parity at equal size, and the abstract, contribution list and conclusion omit it. I found no defect that alone defeats the thesis, so the CRITICAL table is empty.

**Smaller points, none of which changes a core claim.**

- Minor (text: p. 8, §6 "at a provably limited cost"; confidence 4, checked against Tables 3 and 14). The conclusion drops the condition. With human references, moving only the rate from 1 to its best value gains 0.28 to 2.38 points (Table 14), against a second bound term of at most 0.28. The inference in §5.3 is valid, because accurate evidence would leave only the second term. The conclusion should still add that the bound assumes accurate evidence. Proposition 3 rests on the same premise, which §3.4 states and §5.3 shows to fail.
- Minor (text: p. 8, §5.3 "Most predicted pairs therefore represent alternatives"; confidence 4, logic of the inference). A pair that is not fully in the reference may have one correct member or none. The share with none is not reported, so error and alternative are not separated.
- Minor (text: p. 8, §5.3 "The answers do not reveal this density"; confidence 3, one probe only). This rests on one linear regression with three features, transferred between benchmarks whose mean densities differ. A negative R² there can come from the shift in means. The evidence supports only the narrower statement that this regression does not transfer.
- Minor (text: p. 16, Appendix C.2 "at most 0.2"; confidence 4, reported by the authors). On the per-clip F-score BALANCE has no advantage over CLIP-F. This is expected from the objectives, but a reader who cares about single clips should meet it in the main text, next to the 41–53% precision on the least consistent fifth.

**Premise about value.** The paper equates the value of a prediction with EW-F. It says so, restricts its claims to that metric and names the restriction under Limitations. I therefore do not raise it as a row. No evidence is offered that people would prefer the longer sets.

**Alternative explanation to address.** Answers from one model may be over-concentrated rather than merely short. Figure 3b shows groups with little support understated and groups with high support somewhat overstated. A pure shortage of named emotions would tend to predict understatement throughout, whereas over-concentration predicts this crossing.

**Set aside.** The conditions on length and on missing supplementary files play no role here. Scores copied from other papers into Table 2 are not verifiable from the PDF.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | Logic chain; rival explanation | The abstract names the shortage of emotions in sampled answers as the main cause of the per-clip decoder's deficit, and the conclusion says this shortage explains why tuned trade-offs favor recall. The support offered is the calibration test (§5.3, Appendix D.4), but isotonic calibration corrects both the overall level of support and its shape, so it cannot single out the count. The paper's own density test does vary the count, and it leaves most of the effect in place. When human references are thinned to about 1.3 groups per wheel, slightly below the 1.36–1.37 of one sampled answer, BALANCE keeps about 55–60% of its advantage over CLIP-F (my reading of the plotted points in Figure 4c). The best rate stays near 1.4 and 1.2, whereas references built from answers at similar density give about 0.85 and 0.8 (Figure 4f). The text cites only that the rate falls under thinning and does not discuss what remains. The count gap is real and contributes, but "mainly" is not shown, and over-concentrated answers are an unaddressed rival. | text: p. 1, Abstract "mainly because sampled answers name fewer than human references do" | 4 (argument analysis; plotted values read from the figure, means over benchmarks) | Not applicable: severity does not rest on a field norm | Not applicable |
| M2 | Core thesis; selective emphasis | The abstract, introduction and first contribution present the shared precision–recall rate as the answer to a mismatch in how other decoders treat EW-F. The controlled comparisons do not show that this principle produces the gain. At an equal average number of groups, the per-clip F-score decoder matches BALANCE: the mean difference is −0.29 on the main backbone and +0.30 on MiniCPM, with one significant difference in each direction among six. With hyperparameters transferred across benchmarks, the main-backbone lead is 0.12 [−0.09, 0.32], although MiniCPM keeps 0.83 [0.47, 1.20]. §5.3 concedes parity at equal group counts, but the summary sections do not, and the transferred result appears only in Appendix C.1. The paper also never reports how much a per-clip rate loses on its own objective J, because Table 3 lists J for BALANCE only. The reader therefore cannot tell how much the main theoretical point is worth in practice, as distinct from a more recall-leaning operating point. | table: Table 13 (p. 19), row CLIP-F (β), equal groups | 4 (recomputed from the table; checked against §5.3 and Appendix C.1) | Not applicable: severity does not rest on a field norm | Not applicable |
