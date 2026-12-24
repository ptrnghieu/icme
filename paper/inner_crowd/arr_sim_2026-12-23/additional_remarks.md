# Remarks of the two additional seats (sent to the area chair; not ARR reviews)


# Venue-fit seat

The length conditions in my Phase 1 plan are set aside, as instructed; no score depends on them.

**Summary.** The paper asks how many emotions a system should name in open-vocabulary multimodal emotion recognition (OV-MER). It treats this as a decision under the corpus-level metric EW-F. Proposition 1 shows that all clips should share one exchange rate between precision and recall. BALANCE fixes that rate at one, scores candidate word sets against 16 sampled answers of a frozen model, and needs no training or labels. With Qwen2.5-Omni-7B and MiniCPM-o-2.6 it has the best EW-F among label-free decoders on three benchmarks, 1.7 points above the closest one (CLIP-F) and 3.2 and 3.7 points above MBR on average. The analysis then asks where the gain comes from. It finds that the sampled answers understate how often annotators report an emotion, and that a per-clip F objective suffers more from this error. I recomputed the headline averages, the constants that follow from Propositions 1 and 2, the cost ratios and the equal-size averages from the printed tables. They agree with the text. My reservations concern the scope and wording of some headline sentences and how far the finding reaches. They do not concern whether the central result holds.

**Venue fit.** Decoding by expected utility, self-consistency, MBR and corpus-level versus instance-level metrics are established topics for this readership, and the task outputs words. The fit is good. The narrow task is not a deficit in itself.

**Originality.** The ingredients are known, and the paper mostly says so: linearising a corpus-level metric (Tromble et al., 2008; Koyejo et al., 2015), combining sample parts by expected F-score (Raina and Gales, 2023), and the average of precision and recall as a measure (MER2024). What is new is their use for OV-MER, the minimax argument for equal weights, and above all the diagnosis in §5.4. The first contribution bullet ("characterize its optimal solutions") would be more accurate if it said that Proposition 1 adapts a known type of result.

**Significance.** The reusable lesson is that a corpus-level F-score calls for one shared rate, but that miscalibrated sample frequencies matter more than the choice between corpus and clip objective. That can interest anyone who builds label sets from samples. The evidence comes from one task and one metric, which the Limitations state openly. I count this towards excitement only, not as a weakness.

**Preliminary signal.** Minor revision.

#### S1: A clear question that existing systems handle by hand-set rules
The introduction shows that the size of a prediction is normally a by-product of label limits, length penalties or vote cutoffs. The paper turns this into a stated decision problem, and each of the three contributions is answered by an identifiable section (§3, §4, §5).
**Evidence Anchor**: text: §1, page 1, "In practice, the number of emotions is mostly left to hand-set rules"

#### S2: The central comparison is consistent and well controlled
All sampling-based decoders use the same 16 answers. BALANCE leads the label-free block in all six cases, and the paired intervals against CLIP-F and MBR exclude zero. The gains also appear on the two benchmarks that were not used to fix the settings.
**Evidence Anchor**: table: Table 17, page 27, with Table 1, page 6

#### S3: The authors test their own explanation and report what it costs them
Calibrating the support moves the best rate from 1.2–2.2 to 0.77–1.00. It also shrinks the lead over CLIP-F to 0.25 and 0.58 points. The paper reports both results and concludes that most of the advantage is robustness and not the metric mismatch. This is the most informative part of the paper.
**Evidence Anchor**: table: Table 29, page 35, with Table 26, page 34

#### S4: Unusually candid limitations and specific ethical guidance
The Limitations name the dependence on one metric, the equal-size result against CLIP-F, the clips on which BALANCE is worse than MBR, the GPU cost and the partly seen benchmark. The ethics section gives advice particular to this decoder: a long prediction is a list of plausible emotions.
**Evidence Anchor**: text: Ethical Considerations, page 15, "A long prediction should therefore be read as a list of plausible emotions"

#### S5: Enough detail to rebuild the pipeline
The appendix gives prompts verbatim, sampling settings, hyperparameter grids, pseudocode, the treatment of clips without groups, and a stage-by-stage cost table.
**Evidence Anchor**: text: Appendix B.3, page 22, "The label-informed variant of BALANCE uses"

#### W1: The abstract and conclusion present the loss bound and the "safest" rate without the condition that fails in practice
The abstract says of equal weights that "we bound what this can lose", and the conclusion repeats this without a condition. Proposition 2 bounds the loss only when decisions are optimal for the distribution that generates the references. The paper itself shows that the sampled answers are biased. On MER2025-FG with the main backbone the stated bound is 0.71 points (Table 6), yet a rate selected with labels gains 2.10 points of EW-F (69.41 against 67.31, Table 1). "Safest" has the same problem. In Table 28 the fixed rates 1.25 and 1.5 are never worse than one in any of the six cases, and a rate of 1.25 gains 0.28–0.92 points. The Limitations say that the bound does not cover errors of the belief, and §5.4 explains when a higher rate is preferable. So the science is not wrong, but a reader of the abstract or conclusion will expect a guarantee on EW-F that does not exist. Suggested fix: add "if the sampled answers are calibrated" or similar in the abstract, contribution 2 and the conclusion. Also state in §5.4 that a mild recall tilt was at least as good in every tested case.
- **Severity**: Minor
- **Evidence Anchor**: text: Conclusion, page 14, "what this choice can lose is bounded by the difference between average precision and recall"
- **Confidence**: 5 (recomputed from Tables 1, 6 and 28; claim-scope assessment)

#### W2: The front matter leaves the source of the gain over the closest decoder less clear than the analysis does
The abstract leads from the corpus-level argument straight to the empirical win. The body shows that this argument alone explains little. At an equal number of groups BALANCE and CLIP-F do not differ on average (my mean over the six cases is 0.01). With calibrated support the lead is 0.25 and 0.58 points. The exact maximiser of the derived objective scores 0.2–1.4 points below the fixed rate of one. §5.3, §5.4 and the Limitations say this openly. The last sentence of the abstract hints at the robustness effect but does not say that it accounts for most of the advantage. Suggested fix: say plainly in the abstract and in contribution 2 that the gain over the per-clip objective comes mainly from keeping more emotions under understated support. This is the more interesting message.
- **Severity**: Minor
- **Evidence Anchor**: table: Table 24, page 33, rows CLIP-F, with Table 6, page 19
- **Confidence**: 4 (cross-reading of abstract, §5.3, §5.4 and Limitations)

#### W3: "On par with the strongest fine-tuned systems" omits the conditions that a reader needs
The claim compares 16 sampled answers with single answers on one benchmark of 532 clips. The body adds what is needed: 10.6 times the GPU time of AffectGPT-RL, and plain MBR on the same answers at 68.10, which already equals the published AffectGPT-RL score of 68.05. With 16 answers for both models the difference is 1.4 points, with an interval of [−0.78, 3.64]. "On par" is defensible as a number (70.07 against 70.68), but the abstract gives no hint of the cost or that sampling supplies most of the rise: MBR accounts for about 6.4 of the 8.3 points. Suggested fix: one clause on inference cost and one on what MBR reaches.
- **Severity**: Minor
- **Evidence Anchor**: text: Abstract, page 1, "on par with the strongest fine-tuned systems"
- **Confidence**: 4 (numbers checked in §4.3, §4.4 and Tables 1–3 and 10; published scores of other systems are not verifiable from the PDF)

#### W4: The in-task system closest in intent is mentioned but not described
The related work concedes that one recent challenge system already selects its label set with EW-F in mind, and then moves on. A reader who wants to judge the novelty of "how many emotions" as a decision needs to know what that system optimises: a clip score or the corpus score, with or without labels, by search or by threshold. The paper describes its differences from Raina and Gales and from Kotte more concretely. I do not know the cited system well enough to say that it anticipates this work, so this is a request for positioning and not a claim of missing novelty. Suggested fix: two sentences that state the mechanism and the difference.
- **Severity**: Minor
- **Evidence Anchor**: text: §2, page 2, "a recent challenge system selects its label set with EW-F in mind"
- **Confidence**: 4 (the passage is explicit; the content of the cited system is not verifiable from the PDF)

#### W5: The proposed decoder is absent from two of the paper's own comparisons
Table 3 has no BALANCE score for AffectGPT, although the 16 answers exist and CLIP-F and MBR were run on them. In §4.4 the latencies of 7.9 and 8.9 s with the short prompt are labelled BALANCE, but the accuracies given for that prompt (66.0 and 66.6) are those of CLIP-F. The accuracy of the method at its most favourable latency is therefore never stated. The Limitations mention the first gap without a reason. By the paper's own figures the search costs about 20 ms per clip on a CPU, so both gaps look easy to close. They do not affect the main result but weaken the sentences on trained models and on cost. Suggested fix: run BALANCE on both existing sets of answers, or explain why this is impossible.
- **Severity**: Minor
- **Evidence Anchor**: table: Table 3, page 8, row AffectGPT, column BALANCE
- **Confidence**: 5 (checked in Table 3, §4.4, Appendix B.5 and C.7)

#### W6: The many "rates" and the density of ranges make §4.2 and §5 slow to read
§5.4 is the conceptual core, but it moves between the fixed rate, the best rate, the prescribed rate, the rate at the optimum of J, the rate implied by CLIP-F, and simulated and calibrated versions. Similar quantities appear with different values: the prescribed rates are 1.17, 1.10 and 0.94 in Table 5, while the squared ratios against the references are 1.29, 1.16 and 0.91 in Table 28. The best rate on MER2025-FG is 2.16 in Table 5 and 2.39 in Table 26. The captions and Appendix D.6 let a patient reader work out that these are different computations, but §5.4 does not point it out. In §4.2 and §5 most sentences carry one or two numeric ranges over six cases, so the takeaways are hard to find. Suggested fix: a short table of definitions for the rates, one sentence on why the values differ, and one takeaway sentence at the start of each analysis paragraph.
- **Severity**: Minor
- **Evidence Anchor**: table: Table 5, page 14, against Table 28, page 35, and Table 26, page 34
- **Confidence**: 4 (reading experience as a non-specialist in emotion recognition)

#### W7: The code release has no pointer
Appendix B.1 says that code and aggregate results are released with the paper, but the PDF gives no anonymous link and mentions no supplementary archive. The code may have been uploaded separately, which I cannot see. Suggested fix: add an anonymous link or name the supplementary file, and say whether the sampled answers can be shared.
- **Severity**: Minor
- **Evidence Anchor**: absence: whole PDF — expected a link or file name for the released code; checked main text, footnotes, Limitations, Ethical Considerations and Appendices A to D
- **Confidence**: 4 (text search of the full PDF)

#### Questions for Authors
1. What does the system of Wan et al. (2026) optimise, and does it need labels?
2. Was the rate of one fixed before any EW-F result was seen, including in the preliminary experiments on MER2025-FG?
3. What does BALANCE score with the short-answer prompt and on the AffectGPT answers?
4. Suggestion only: would the analysis carry over to one text-only set-valued task scored by averaged precision and recall? This would widen the readership considerably.

#### Minor Issues
- "Groups" appears in Figure 1 on page 1, two pages before it is defined; one clause in the caption would help.
- The smaller backbone is used in Figure 2 and §4.1 but is named only in the appendix.
- "Upper bounds" refers to label-tuned decoders in §4.1 and to oracles in §5.2.


# Devil's Advocate

Calibration status: `NOT_CALIBRATED`.

**What holds.** The central empirical claim survives. With 16 answers, BALANCE has the highest EW-F of the label-free decoders on three benchmarks and two model families, and every paired interval against MBR, CLIP-F and greedy decoding excludes zero (Table 17, p. 27). I found no error in Proposition 1. The obvious circularity charge, that the decoder wins only on the metric it is derived from, is largely met by Table 16 (p. 26) and by an open statement in the Limitations. The paper also reports many results that count against it.

**Strongest counter-argument.** The theory does not explain the win, and the paper's own numbers show it. The derived label-free objective is J. Its exact maximiser, which follows Proposition 1 to the letter, scores lower on EW-F than BALANCE in all six cases (Table 6, p. 19). Moving closer to the theoretical optimum therefore makes the reported metric worse. The best rate on human references is above one everywhere (Table 5, p. 14), whereas J prefers a rate below one everywhere. Equal weights sit between the two. They beat CLIP-F because CLIP-F's implied rate falls to 0.44–0.60 on the least consistent clips (Table 7, p. 20), and these references reward naming more. At an equal number of groups the advantage is gone on average (Table 24, p. 33). With calibrated support it shrinks to 0.25 [−0.01, 0.50] points on the main backbone and 0.58 [0.17, 0.95] on MiniCPM-o-2.6 (Table 29, p. 35). A sceptic would conclude that BALANCE is a fixed recall offset that happens to point in the right direction on three benchmarks from one challenge series, all of whose references are denser than a sampled answer. The formal language of safety, bounded loss and robustness is then laid over a choice that the label-free theory itself does not select. The paper concedes most of these facts one by one. It does not carry them into the words "safest", "bounded" and "robustness", and the three rows below concern those words.

**Why warn and not block.** I considered a block for M1, because a contribution bullet is not supported as worded. A proved, narrower statement does stand behind it. M1 and M2 can be repaired by restating scope, and M3 by restating scope or by one added comparison on existing samples. No repair touches the decoder comparison. No finding is Critical alone.

**Smaller points, not decision-bearing.**
- The abstract leads with the corpus-level form of EW-F as the reason for the method. §5.4 finds that the mismatch between the corpus-level and per-clip objectives "accounts for little in EW-F". The last abstract sentence partly corrects this, but the order still suggests the wrong cause.
- The title and introduction ask how many emotions to predict. Per clip, the number of groups BALANCE returns is unrelated to the number in the reference (ρ from −0.06 to +0.06, Table 30, p. 36), while the number of groups per sampled answer carries some signal (ρ from +0.17 to +0.34). §5.4 (p. 13) merges both into one range, "between −0.06 and +0.34", which hides that decoding loses the signal. The paper does say that size reflects disagreement and not reference size.
- "On par with the strongest fine-tuned systems" holds for the named backbone on one benchmark. The same decoder on MiniCPM-o-2.6 gives 63.07 on OV-MERD+ (Table 1, p. 6), below several trained systems in Table 2 (p. 8), and §4.3 does not mention this. The sampling cost and the lack of isolation are disclosed.

**Ignored alternative.** A mild fixed rate such as 1.25 is as label-free at test time as 1. It is never discussed as a candidate default, although Table 28 (p. 35) prints its scores.

**Unexamined premise.** The gap between answers and references is called an error of the answers. For two benchmarks the annotators started from merged outputs of earlier systems (Appendix B.1, p. 21), so part of the gap may be a product of the annotation protocol. The decoder ranking does not depend on this, so it is not a row.

##### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence |
|---|-----------|-------------------|-----------------|------------|

##### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence |
|---|-----------|-------------------|-----------------|------------|
| M1 | D3; logic chain, data-conclusion mismatch | **"Safest" does not follow from Proposition 2(b), and the paper's own tables point to other rates.** (1) The guarantee is conditioned on the precision-recall ratio that each rate's own predictions attain. The set of problems therefore changes with λ, and the guarantees of 96% and 87% are not compared on common ground. Take one clip with two candidate sets whose (p, r) are (0.39, 0.39) and (0.60, 0.20). A rate of 2 returns the first, which is optimal and has ratio 1, so the problem is inside its guarantee for c = 1.5. A rate of 1 returns the second and gets 77% of the best score; its ratio is 3, so the guarantee for c = 1.5 is silent. (2) In Table 28 (p. 35), λ = 1.25 beats λ = 1 on EW-F in all six cases (+0.28 to +0.92). Its largest loss to the best printed rate is about 1.1 points, against 2.0 for λ = 1. If the sampled answers serve as references, its largest distance from the maximum of J is 1.16. Over both scenarios together, 1.25 has the smaller worst loss. (3) In the 36 settings of Table 32 (p. 36), thinned references included, the largest loss relative to the best of the three compared rates is 0.90 for λ = 1.5 and 2.38 for λ = 1. (4) §5.4 argues from precision exceeding recall in three of six cases, but the same section shows that this ratio does not locate the best rate. On MER2026-FG with the main backbone, predictions and references both average 1.74 groups, the condition under which §3.4 calls a rate of one appropriate, and the best rate is still 1.50. "Neutral" is defensible; "safest" is not shown. | text: §5.4, p. 13, "are therefore the safest choice"; contribution list, p. 2, "are the safest fixed trade-off between precision"; compared with Tables 28 and 32 | 4 (recomputed from printed tables; counterexample checked by hand) |
| M2 | D3; claim scope | **The bound on what equal weights can lose is a bound on the surrogate J, not on EW-F, yet the abstract and conclusion state it without this restriction.** Proposition 2(a) needs predictions that maximise p + r under the distribution against which they are scored. BALANCE maximises under the sampled answers, which §5.4 shows to be biased. The observed loss in EW-F exceeds the bound in five of six cases: Table 6 gives 0.71, 0.20, 0.40, 0.97, 0.47 and 0.61, while a better fixed rate gains 2.38, 0.90, 1.02, 1.65, 0.28 and 1.28 (Table 33, gray cells). The conclusion ties the bound to "the difference between average precision and recall". With the averages against human references on MER2025-FG (71.47 and 62.91, Table 27) the formula gives about 0.3 points, against an actual loss of 2.38; the formula is meant per wheel, so this figure is approximate. §3.4 also says that BALANCE "can thus be improved only to the extent that its average precision and recall differ". §3.4 does tie the printed values to J, and the Limitations admit that errors of the belief are not covered, but that is the dominant term, and the headline sentences omit it. | text: §6, p. 14, "what this choice can lose is bounded"; abstract, p. 1, "and we bound what this can lose"; compared with Tables 6, 27 and 33 | 5 (direct comparison of printed values) |
| M3 | D3; rival explanation | **The advantage over CLIP-F is called robustness, but it is tested against an error in one direction only.** §5.4 shows that BALANCE loses less than CLIP-F when the answers understate the references. The rival reading is a directional offset: CLIP-F's implied rate is below one on inconsistent clips, so a decoder with a higher rate gains when references are denser than answers, and could lose when they are sparser. All three benchmarks are of the dense kind. The paper already builds the opposite case, but Tables 31 and 32 vary only the rate of BALANCE and never score CLIP-F. With references thinned to one emotion the best rate of the main backbone falls to 0.88–1.23, a range that contains the median rates implied by CLIP-F (0.88–1.01, Table 7), so a tie or a reversal is plausible. The answer decides whether "highest EW-F among label-free decoders" expresses a property of the objective or of dense references. The equal-size comparison (Table 24) and the calibrated comparison (Table 29) are in line with either reading. The disclosed limitation says that the gain comes from predicting more emotions; it does not say that the ranking may depend on reference density. | absence: §5.4 Thinned references (p. 13) and Tables 31 and 32 (p. 36) — expected EW-F of CLIP-F on references sparser than the sampled answers; checked §§4.2, 5.3 and 5.4, Limitations, Appendices A.4, C.5 and D.5 to D.8, Tables 7, 8, 16, 24, 26 and 29 to 33 | 4 (all decoder comparisons in the PDF checked) |
