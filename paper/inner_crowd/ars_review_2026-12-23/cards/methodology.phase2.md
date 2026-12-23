contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "the report lacks something that added text or re-analysis of existing outputs would supply"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "an abstract worded against a limitation that the authors disclose elsewhere"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_parallel_conflicts: []

[REVIEW-TARGET-BINDING v1]
target_review_id=f1-arr-15e75ad-r1
consumer_id=external_panel
role=R1
context_ref=phase0/review_target_context.json
context_sha256=35f86b3ad75de3608af96243c37b65ebd283f416570a7d5edc2245ab595a90e8
resolved_digest=ddf1b4b6e84d833dce6c8641bfc65ac43e7ab90db95ad8eafcb83a6b52f4fbbf
selected_criterion_ids=["official.arr.form.excitement","official.arr.form.limitations-impact","official.arr.form.overall","official.arr.form.reproducibility","official.arr.form.soundness","official.arr.guidelines.invalid-criticisms","broad.claim-evidence-alignment","broad.limitation-calibration","broad.method-evidence-alignment","broad.submission-traceability"]
[/REVIEW-TARGET-BINDING]

Calibration status: NOT_CALIBRATED

### Overall judgement

The paper treats the number of predicted emotions as a decision problem under EW-F. It proves that the best decisions share one exchange rate between precision and recall, fixes this rate at one, and tests the resulting decoder on four benchmarks with two model families.

The mathematics is correct; I re-derived each step and tested it numerically. The experiments are careful: all decoders work on the same answers, differences carry paired intervals, competitors with a free parameter get its best value, and decoders are compared at equal size. The empirical core therefore stands. BALANCE beats MBR in all eight cases and CLIP-F on the three MER benchmarks, and the best rate follows annotation density.

The weak part is the step from the theory to the benchmarks. The premise of Proposition 2 fails on the dense benchmarks by the paper's own numbers (W1). The optimality of equal weights depends on an assumed symmetry that the abstract does not name and the measurements do not show (W2). Each point would remain if the other were fixed. The other weaknesses are gaps in reporting that can be closed with existing outputs.

My scoring plan names a block for a derivation whose assumption the data violate without comment (D1, condition f) and for a claim on an assumption that is neither supported nor flagged (D3, condition d). Neither is met. Limitations states the density assumption, App. D.6 describes how human references depart from the answers, Proposition 2 states the range of κ, and no empirical result uses the guarantee. Both dimensions are therefore a warn.

### Statistical reporting

Judgement on broad.method-evidence-alignment: MEETS, with two gaps (W3, W7). Effects are given in points of EW-F with paired 95% intervals (Tables 16–18, 24 and 31), and variation between runs as a standard deviation over three runs. The missing correction for multiple comparisons is stated, and the printed intervals reproduce the Holm result for CLIP-F (five of eight). Intervals for tuned decoders hold the selected value fixed, which the paper says. Interpolating within every resample (Table 24) is the right procedure. One stated limitation is stricter than necessary: if sampling noise is independent across clips, a bootstrap over clips already contains the variation between runs.

The averages in Tables 1 and 27 and the ranges quoted in §4.2, §5.3 and §5.4 agree with the printed cells. The receipts below cover OV-MERD+, where one clip moves a share by 0.19 points; on the larger benchmarks the printed precision leaves such a check without power. The intervals themselves and the scores of other systems in Table 2 are not verifiable from the PDF.

### S1: The propositions and their proofs are correct

I checked Lemmas 1 and 2, both directions of Proposition 1, the corner argument, the tie example that makes the bound tight, and the extension to five wheels. Numerically, Lemma 1 and Eq. 6 hold to machine precision, the minimum of Eq. 6 at λ = 1 equals the stated formula for five pairs (c, d), and other rates have smaller minima. Exhaustive search on 150 small problems with one wheel and 60 with three wheels found no violation of Proposition 1 or of the guarantee for several wheels. The guaranteed shares in Table 6 follow from Eq. 6.

**Evidence Anchor**: equation: Eq. 6 with Lemmas 1 and 2 (App. A.2, p. 19–20)

### S2: Decoders are compared on the same answers, with paired intervals and at equal size

A set-overlap score moves with the number of labels, which often undermines such comparisons. Here Table 24 sets each competitor to the size that BALANCE chooses, in words and in groups, and an exhaustive search rules out the optimiser as an explanation (App. A.3).

**Evidence Anchor**: table: Table 17, all rows (p. 28)

### S3: Competitors with a free parameter get its best value on the test benchmark

The cutoffs of Agent-MER and MultiMER and the β of CLIP-F are set with the labels of the evaluated benchmark and marked as upper bounds. The paper reports where this beats BALANCE, for example MultiMER by 1.8 points on MER2026-FG.

**Evidence Anchor**: table: Table 1, block Label-informed (p. 6)

### S4: The link between density and the best rate is tested in four ways

Four benchmarks, references built from the answers, thinned references and the vote thresholds of annotators all move the best rate in the same direction. The step from one to two votes keeps the same 1,931 clips and has intervals, so it supports the claim on its own.

**Evidence Anchor**: table: Table 29, best rate by size of the references (p. 36)

### S5: Settings are fixed without three of the four benchmarks, and the procedure can be rebuilt

The constants were set on MER2025-FG with the 3B model and carried over, and the 800 EmoS clips of the preliminary work are excluded. Prompts, grids, tie-breaking, exclusions and commits are given. N, K and M have sensitivity tables, and code is announced.

**Evidence Anchor**: text: App. B.2, p. 22 "and then applied unchanged"

### S6: The limitations are specific and include results that do not favour the method

They state that the gains are measured with the metric from which the decoder is derived, that the per-clip score improves less, and that most of the gain over CLIP-F comes from larger predictions.

**Evidence Anchor**: text: Limitations, p. 14 "at equal size the difference is small"

### W1: Table 6 states guaranteed shares for benchmarks that violate the premise of the guarantee

**Severity**: Major
**Evidence Anchor**: table: Table 6, row Guaranteed share (%), columns MER25, MER26 and OV (p. 20)
**Confidence**: 5 — core expertise: linearised set metrics and worst-case rates

**Problem**: Proposition 2 is about references that name every group s times as often as the sampled answers, so that expected precision is multiplied by s and expected recall is unchanged (§3.4). The paper's own numbers reject this premise for the dense benchmarks.

- Where s is above 1, no such references exist once a group is named by more than 1/s of the answers. On MER2025-FG, J = 0.790 and κ = 0.83 (Tables 6 and 27) give an expected precision of J(1 + κ)/2 = 0.72. The premise then requires a precision of 1.57 × 0.72 = 1.13 and a recall of 0.87; Table 26 reports 0.71 and 0.63. The required precision also exceeds 1 on MER2026-FG (1.07) and, with MiniCPM-o-2.6, on MER2025-FG (1.13). The only construction offered, random dropping, covers s below 1.
- The shares are not attained. The ratio of λ = 1 to the best selected rate in Table 1 is an upper limit for the attained share. It is 97.0, 99.1 and 98.7% on the three MER benchmarks and 97.5, 99.6 and 98.0% with MiniCPM-o-2.6. Table 6 guarantees 99.9, 99.9, 99.8, 99.9, 99.8 and 99.6%. On MER2025-FG, λ = 1 loses 2.1 points where the guarantee permits less than 0.1.
- In Table 29 (main backbone), density grows 1.8-fold from one answer to four merged answers, but the best rate grows 3.2-fold, or 2.8-fold when decoded and merged answers are disjoint. Under the premise the rate cannot grow faster than s, because κ falls as λ rises (Lemma 2).

**Why it matters**: Limitations says that the guarantee needs the assumption, and App. D.6 describes departures from it. Neither says that the reported data reject it, and §3.4 still gives the shares as facts about the benchmarks. A reader of Table 6 concludes that λ = 1 is within 0.1% of the optimum on MER2025-FG.

**Suggestion**: Say in §3.4 and in the caption of Table 6 that the shares hold only for references generated by the density model, with the condition that s times the support of a group is at most one. Print the attained share beside the guaranteed one. For dense references, use a construction that exists, such as the unions of answers in Table 29.

### W2: The optimality of equal weights comes from an assumed symmetry that the abstract does not mention

**Severity**: Major
**Evidence Anchor**: text: Abstract, p. 1 "when annotation density is unknown, weighing the two equally has the best worst-case guarantee among fixed trade-offs"
**Confidence**: 5 — core expertise: minimax choice of a fixed rate

**Problem**: Proposition 2 has two unknowns, the density s and the ratio κ of expected precision to expected recall that the decoder attains. λ = 1 comes out because both get ranges that are symmetric about one. The abstract, the contribution list, the end of §2 and the conclusion name density only. But κ needs no labels, so whoever fixes the rate can measure it on unlabelled clips, and Table 6 finds it between 0.70 and 0.93 in all eight cases and on every wheel. With that range and s between 1/2 and 2, the smallest value of Eq. 6 is largest at λ ≈ 0.66 (94%, against 89% at λ = 1). The rule λ = sℓu in App. A.2 gives 0.65 at s = 1. Because κ itself moves with λ, I also simulated five collections of answers (250 clips, 16 answers each) in which s alone is unknown. The best rate was 0.70 to 0.82, at or next to the rate that maximises J.

**Why it matters**: If only density is unknown, as the abstract says, the theory favours roughly the rate at J⋆, which is 0.68–0.87 in Table 6. §5.4 argues against that rate because it scores lower on the MER benchmarks. What supports λ = 1 is therefore the experiment and not the guarantee.

**Suggestion**: Name both ranges and their symmetry wherever the guarantee is claimed, and give the measured κ next to them. Then either present λ = 1 as a neutral default that the experiments support, or report the rate that is best when s alone is unknown, which follows without labels from p̄ and r̄ at each rate.

### W3: Neighbouring rates get intervals only when they lose

**Severity**: Minor
**Evidence Anchor**: text: §5.4, p. 14 "Even in hindsight, the best single rate is only 0.3 points better on average"
**Confidence**: 5 — recomputed from Tables 1 and 27

The average loss of 0.4 points at λ = 0.8 comes with two intervals that exclude zero. The average gains at λ = 1.25 and 1.5 come with none, although they appear in both model families (+0.31 and +0.34; +0.25 and +0.32). By the paper's own criterion, the lowest attained share over the benchmarks, λ = 1.25 also does better than λ = 1: 98.3 against 97.0%, and 97.8 against 97.5% with MiniCPM-o-2.6. This is hindsight on four benchmarks and does not refute the default, but the text gives a stronger impression of λ = 1 than Table 27 supports.

**Suggestion**: Add intervals for 1.25 and 1.5 and a row with the lowest attained share to Table 27.

### W4: The claim of the highest label-free score does not hold on EmoS-MELD

**Severity**: Minor
**Evidence Anchor**: text: §4.2, p. 5 "highest EW-F among label-free decoders on all four benchmarks and with both model families"
**Confidence**: 5 — read off Tables 6 and 17

On EmoS-MELD the margin over CLIP-F is +0.32 [−0.01, 0.65] and +0.31 [−0.21, 0.85], as §4.2 itself reports. The paper's own maximiser of J needs no labels either, is missing from Table 1, and scores 0.2 and 0.4 points above BALANCE there (Table 6). The abstract, the first sentence of §4.2 and the conclusion nevertheless claim all four benchmarks.

**Suggestion**: Claim the three MER benchmarks and a tie on EmoS-MELD, and add the maximiser of J to Table 1.

### W5: At an equal number of groups, the average advantage over CLIP-F comes from EmoS-MELD alone

**Severity**: Minor
**Evidence Anchor**: table: Table 24, block Equal number of groups per wheel, row CLIP-F (β) (p. 34)
**Confidence**: 4 — averages recomputed; the effect of the weighting cannot be seen from the PDF

EW-F counts groups, so this row is the one that isolates the shared rate. §5.3 gives only its average, 0.3 points. That average consists of +1.10 and +1.06 on EmoS-MELD and of 0.01 over the six MER cases, where one interval excludes zero for BALANCE and one against it (−0.66 [−1.18, −0.13] on MER2025-FG). The text does not mention the adverse interval, although for equal words it reports that every interval that excludes zero favours BALANCE. The contrast also changes more than the rate: Eq. 7 gives every answer the same weight, while Eq. 4 weights an answer by the number of wheels that it covers. The part of the gain that §5.3 attributes to the shared rate therefore rests on one benchmark. The comparison of tuned decoders in Table 17 does favour the shared rate, so the principle is not refuted.

**Suggestion**: Report the split and the adverse interval, and run CLIP-F once with the weighting of Eq. 4.

### W6: Thinning and vote thresholds change which clips are scored, not only density

**Severity**: Minor
**Evidence Anchor**: table: Table 31, row Clips with a reference (p. 37)
**Confidence**: 4 — exclusion rule of App. A.1 simulated

§5.4 says that the clips stay the same. EW-F, however, drops a clip from every wheel on which its reference has no group (App. A.1). With all three votes, 913 of 1,931 clips remain. With one emotion per MER2025-FG reference, 0.72 groups per wheel means that 28% of the pairs of clip and wheel are unscored, and this is the only point of the emotion-thinned series at which λ = 2 falls below λ = 1 (Table 30). Part of the change can thus come from the scored set.

The same rule matters for s. App. A.2 excludes emptied references from recall only, but under the metric they leave precision too. In my simulation with 1.4 groups per answer and a keep probability of 0.64, the size ratio as the paper measures it is 0.64, but precision is multiplied by 0.87. The claim about density survives, because the step from one to two votes keeps all clips.

**Suggestion**: Score all conditions on the pairs that they share, and measure density on scored references.

### W7: The bootstrap treats clips from the same series as independent

**Severity**: Minor
**Evidence Anchor**: absence: App. C.6 — expected a statement on clips that share a film, episode or speaker; checked §4.1, App. B.1, App. C.6, Tables 17–18, Limitations
**Confidence**: 4 — paired resampling over benchmarks; the size of the effect cannot be seen from the PDF

Most clips come from films and television series, and EmoS-MELD from a single one, so clips share characters and scenes. If paired differences correlate within a source, the intervals are too narrow. The large differences are unlikely to change. Intervals that barely exclude zero might, such as [0.06, 4.40] against AffectGPT-RL (§4.3) and [0.02, 0.71] in App. C.7.

**Suggestion**: Resample by dialogue on EmoS-MELD and by source elsewhere if the file names allow it, or state the independence assumption.

### W8: The choice of the sampling settings is not documented

**Severity**: Minor
**Evidence Anchor**: absence: App. B.2 — expected the values tried for temperature and min-p and the score that decided; checked §4.1, App. B.2, App. C.1–C.3, Limitations
**Confidence**: 5 — searched the full text for both settings

These settings control how much the answers differ, and disagreement controls how many words BALANCE returns: 1.3–1.8 on consistent clips and 4.1–5.0 on the least consistent ones (§5.3). They are thus a second control of size, fixed on the benchmark with the densest references. N, K and M have sensitivity tables; these two do not. If BALANCE's own score decided, the comparison on MER2025-FG favours it. The other three benchmarks were not used for this choice, which limits the effect.

**Suggestion**: List the values tried, the criterion and the decoder whose score was used.

### W9: BALANCE is missing in two places where CLIP-F is reported instead

**Severity**: Minor
**Evidence Anchor**: table: Table 3, row AffectGPT, column BALANCE (p. 8)
**Confidence**: 5 — both gaps read off the paper

The cell for AffectGPT is empty, and Limitations gives no reason. For the short-answer prompt, §4.4 gives the accuracy of CLIP-F only (66.0 and 66.6, against 68.0 for AffectGPT-RL), although Figure 3c and Table 10 label the timed system BALANCE. The reader cannot judge the proposed decoder on a supervised model or at equal latency. The search takes about 20 ms per clip on answers that already exist, so both numbers are within reach.

**Suggestion**: Report them or give the reason.

### W10: The failure rate of the USC baseline is not reported

**Severity**: Minor
**Evidence Anchor**: text: App. B.3, p. 23 "the first description is used when no valid choice can be parsed or the prompt is too long"
**Confidence**: 4 — searched the full text for a count

With the main backbone, USC scores only 0.4–2.0 points above a single sampled answer and below greedy decoding on every benchmark (Tables 1 and 11). Frequent use of the first description could explain this, and the reader cannot tell.

**Suggestion**: Give the share of clips with this fallback for each benchmark and backbone.

### Questions for the authors

1. Which fixed rate has the best worst-case share in your eight cases when s alone varies between 1/2 and 2 and p̄ and r̄ are taken from the answers at each rate?
2. Which decoder's score decided temperature and min-p, and which values were compared?
3. Why was BALANCE not run on the answers of AffectGPT and on the short answers?
4. What EW-F does one constant set reach, for example the set that maximises Eq. 4 on the pooled answers of a benchmark? The answers of another clip already cover 64–69% of the reference groups (§5.1), so this floor would help to read gains of 1–5 points. This is a suggestion and not a weakness.

App. D.6 shows that one statistic, the average size of the references, recovers 67% and 48% of the gain from selecting the rate with labels. This is of more practical use than the guarantee and deserves a place in §5.4.

### Minor issues

- §4.4, p. 7: the latencies are similar on average only. The face-crop step of AffectGPT-RL takes 5.5 s on average but 4.0 s in the median (App. B.5). Table 10 needs a measure of spread.
- App. C.6: name the type of bootstrap interval, and say how the benchmarks are resampled for the averages in §5.4.
- Table 1: say whether the values of label-informed decoders are selected per sampling run or once. On OV-MERD+, 71.00 in Table 1 is above the 70.76 that Table 27 implies for λ = 1.5.
- §4.2 (per-clip F-score against greedy decoding) and App. C.4 say that all intervals exclude zero, but these intervals are not printed.
- App. B.2 gives a revision for MiniCPM-o-2.6 but none for the Qwen models.

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 3, row AffectGPT-RL, column Same groups (p. 8)
reported_inputs: 36.1 percent of clips; n = 532 clips (caption of Table 3)
assumptions: every clip counts as 0 or 1 with equal weight; values are rounded to the nearest 0.1, a rule that the paper does not state
derivation: 192/532 = 36.090 percent lies in the rounding interval; 193/532 = 36.278 percent does not
derived_value_or_range: 192 of 532 clips
comparison_rule: an integer count k with 100k/532 inside the rounding interval must exist
status: consistent
rounding_interval: [36.05, 36.15)
nearest_achievable: 192/532 = 36.090 percent and 193/532 = 36.278 percent

### AR2
procedure_id: grim
evidence_anchor: table: Table 3, row Qwen2.5-Omni-7B, column New sets (p. 8)
reported_inputs: 31.6 percent of clips; n = 532 clips (caption of Table 3)
assumptions: every clip counts as 0 or 1 with equal weight; values are rounded to the nearest 0.1, a rule that the paper does not state
derivation: 168/532 = 31.579 percent lies in the rounding interval; 169/532 = 31.767 percent does not
derived_value_or_range: 168 of 532 clips
comparison_rule: an integer count k with 100k/532 inside the rounding interval must exist
status: consistent
rounding_interval: [31.55, 31.65)
nearest_achievable: 168/532 = 31.579 percent and 169/532 = 31.767 percent

### AR3
procedure_id: grim
evidence_anchor: table: Table 3, row AffectGPT, column New sets (p. 8)
reported_inputs: 23.3 percent of clips; n = 532 clips (caption of Table 3)
assumptions: every clip counts as 0 or 1 with equal weight; values are rounded to the nearest 0.1, a rule that the paper does not state
derivation: 124/532 = 23.308 percent lies in the rounding interval; 123/532 = 23.120 percent does not
derived_value_or_range: 124 of 532 clips
comparison_rule: an integer count k with 100k/532 inside the rounding interval must exist
status: consistent
rounding_interval: [23.25, 23.35)
nearest_achievable: 123/532 = 23.120 percent and 124/532 = 23.308 percent

### AR4
procedure_id: grim
evidence_anchor: table: Table 3, row AffectGPT-RL, column New sets (p. 8)
reported_inputs: 5.1 percent of clips; n = 532 clips (caption of Table 3)
assumptions: every clip counts as 0 or 1 with equal weight; values are rounded to the nearest 0.1, a rule that the paper does not state
derivation: 27/532 = 5.075 percent lies in the rounding interval; 28/532 = 5.263 percent does not
derived_value_or_range: 27 of 532 clips
comparison_rule: an integer count k with 100k/532 inside the rounding interval must exist
status: consistent
rounding_interval: [5.05, 5.15)
nearest_achievable: 27/532 = 5.075 percent and 28/532 = 5.263 percent

### AR5
procedure_id: grim
evidence_anchor: table: Table 21, block Qwen2.5-Omni-7B, row BALANCE differs from MBR (%), column OV (p. 31)
reported_inputs: 38.3 percent of clips; n = 532 clips (Table 9)
assumptions: every clip counts as 0 or 1 with equal weight; values are rounded to the nearest 0.1, a rule that the paper does not state
derivation: 204/532 = 38.346 percent lies in the rounding interval; 203/532 = 38.158 percent does not
derived_value_or_range: 204 of 532 clips
comparison_rule: an integer count k with 100k/532 inside the rounding interval must exist
status: consistent
rounding_interval: [38.25, 38.35)
nearest_achievable: 203/532 = 38.158 percent and 204/532 = 38.346 percent

### AR6
procedure_id: grim
evidence_anchor: table: Table 21, block Qwen2.5-Omni-7B, row closer to the reference (%), column OV (p. 31)
reported_inputs: 45.1 percent of the clips on which the groups differ; 38.3 percent of 532 clips differ (row above)
assumptions: 204 is the only count that gives 38.3 percent of 532, so n = 204; equal weights; values are rounded to the nearest 0.1, a rule that the paper does not state
derivation: 92/204 = 45.098 percent lies in the rounding interval; 93/204 = 45.588 percent does not
derived_value_or_range: 92 of 204 clips
comparison_rule: an integer count k with 100k/204 inside the rounding interval must exist
status: consistent
rounding_interval: [45.05, 45.15)
nearest_achievable: 92/204 = 45.098 percent and 93/204 = 45.588 percent

### AR7
procedure_id: grim
evidence_anchor: table: Table 21, block Qwen2.5-Omni-7B, row further from the reference (%), column OV (p. 31)
reported_inputs: 46.6 percent of the clips on which the groups differ; 38.3 percent of 532 clips differ (two rows above)
assumptions: 204 is the only count that gives 38.3 percent of 532, so n = 204; equal weights; values are rounded to the nearest 0.1, a rule that the paper does not state
derivation: 95/204 = 46.569 percent lies in the rounding interval; 96/204 = 47.059 percent does not
derived_value_or_range: 95 of 204 clips
comparison_rule: an integer count k with 100k/204 inside the rounding interval must exist
status: consistent
rounding_interval: [46.55, 46.65)
nearest_achievable: 95/204 = 46.569 percent and 96/204 = 47.059 percent

### AR8
procedure_id: grim
evidence_anchor: table: Table 9, row Words per reference, column OV (p. 22)
reported_inputs: mean of 3.84 words; n = 532 clips scored
assumptions: the number of words of a reference is an integer and every clip has equal weight; values are rounded to the nearest 0.01, a rule that the paper does not state
derivation: 2042/532 = 3.8383 and 2043/532 = 3.8402 both lie in the rounding interval, because one word changes the mean by only 0.0019
derived_value_or_range: a total of 2041 to 2045 words
comparison_rule: an integer total T with T/532 inside the rounding interval must exist
status: consistent
rounding_interval: [3.835, 3.845)
nearest_achievable: 2042/532 = 3.8383 and 2043/532 = 3.8402
