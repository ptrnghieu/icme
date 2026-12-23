contract_role: eic

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "states a supporting result without saying where it is shown"

### D6: venue_fit_and_contribution
score: pass

## Review Body

criteria_parallel_conflicts: []

[REVIEW-TARGET-BINDING v1]
target_review_id=f1-arr-15e75ad-r1
consumer_id=external_panel
role=EIC
context_ref=phase0/review_target_context.json
context_sha256=35f86b3ad75de3608af96243c37b65ebd283f416570a7d5edc2245ab595a90e8
resolved_digest=ddf1b4b6e84d833dce6c8641bfc65ac43e7ab90db95ad8eafcb83a6b52f4fbbf
selected_criterion_ids=["official.arr.form.excitement","official.arr.form.limitations-impact","official.arr.form.overall","official.arr.form.reproducibility","official.arr.form.soundness","official.arr.guidelines.invalid-criticisms","broad.claim-evidence-alignment","broad.limitation-calibration","broad.method-evidence-alignment","broad.submission-traceability"]
[/REVIEW-TARGET-BINDING]

Calibration status: `NOT_CALIBRATED`

### Summary

The paper asks how many emotion words a system should output for a clip when there is no fixed label set. It treats this as a decision under EW-F, an F-score computed from precision and recall averaged over the whole benchmark. It shows that the best decisions use one trade-off between precision and recall for all clips, sets that trade-off to equal weights, and applies the rule to 16 sampled answers of a frozen model. The decoder, BALANCE, needs no training. It moves Qwen2.5-Omni-7B on OV-MERD+ from 61.75 to 70.07; the best trained system in Table 2 has 70.68.

The study is careful. All decoders see the same answers, the simple alternatives are included, and most differences have intervals. The analysis of annotation density is the part that most readers can use. The main problem lies in two headline claims. The claim that equal weights have the best worst-case guarantee depends on a condition that the abstract and the Conclusion omit and that the paper's own measurements do not support (W1). The claim of the highest score among label-free decoders fails on one of the four benchmarks (W2). Both can be corrected with outputs that the authors already have. The remaining points are minor and concern what the reader is told and where.

### Basis of the two scores

D5 is a warn because two numbers in the main text have no table or appendix behind them (W6). No other D5 condition holds. Each headline claim can be followed from the main body, the differences quoted in §4 and §5 that I recomputed agree with the tables up to rounding, and the limits and possible harms are discussed with reference to this decoder. The author's statement of scope sets aside my Phase 1 condition on the page limit, so length had no effect on any score.

D6 is a pass because none of its conditions holds. The question, the data and the findings concern free text produced by language models. The nearest earlier results are cited with a sentence on the difference; the condition on this point came closest to applying (W7). The simple alternatives, greedy output and a fixed number of words, are compared in Table 1, Figure 11 and Table 24. The abstract names the benchmarks and model families that were tested. W1 and W2 bear on D3, which I do not score, and I kept them out of both scores.

I checked each weakness against the venue's list of invalid criticisms. The narrow topic, the simple method and the untested transfer to other tasks do not count against the paper here.

### S1: The decision under study matters about as much as training does
Decoding alone moves a frozen Qwen2.5-Omni-7B on OV-MERD+ by 8.3 points. MER-R1, which trains Qwen2.5-Omni in two stages, is only 0.6 points higher. The task's own numbers justify making the number of emotions an object of study.
**Evidence Anchor**: table: Table 2, p. 8, rows MER-R1 (70.68) and Qwen2.5-Omni-7B without and with BALANCE (61.75 and 70.07)

### S2: The comparison is fair and includes the simple alternatives
Every decoder receives the same 16 answers. The table covers greedy output, counts of words and of groups, selection and fusion by an LLM, MBR and a per-clip objective, and it gives tuned versions as upper bounds. Table 24 adds comparisons at equal size, and Appendix C.4 adds a concurrent method.
**Evidence Anchor**: table: Table 1, p. 6, label-free and label-informed blocks

### S3: The effect of annotation density is tested inside a benchmark
Thinning the MER2025-FG references and changing the vote threshold on EmoS-MELD vary the density without changing the sampled answers. The best rate moves in the predicted direction both times. This supports two reporting practices that any author in this area can adopt (§5.4).
**Evidence Anchor**: figure: Figure 7(c), p. 13, thinned MER2025-FG references and EmoS-MELD vote thresholds

### S4: A finding for people who train these models
In the AffectGPT family, the 16 answers of the checkpoint with reinforcement learning cover the same groups on 36% of the clips, and its best attainable set scores 80.11. For the checkpoint without that stage the values are 0.8% and 89.54. This suggests that reinforcement learning raises the single answer and lowers what sampling can still recover.
**Evidence Anchor**: table: Table 3, p. 8, columns Same groups and Best set

### S5: Known results are credited where they are used
The linear form of the optimal decision is attributed to work on corpus-level BLEU and on multi-label metrics. The reader can therefore see what is new: expectations over sampled answers, the fixed rate, and the density study.
**Evidence Anchor**: text: §3.3, p. 3, "Similar linearizations are known for corpus-level BLEU"

### S6: The limits and the risk are stated for this decoder
The Limitations name the size effect, the weaker per-clip results and the use of MER2025-FG in development. The ethics section draws a consequence from the method itself: a long output signals uncertainty.
**Evidence Anchor**: text: Ethical Considerations, p. 15, "a list of plausible emotions and not as a finding that all of them are present"

### S7: The main idea can be checked by hand
The example with two emotions shows in a few lines why the shared and the per-clip objective choose differently, and its numbers are right.
**Evidence Anchor**: text: §3.5, p. 4, "Their sum rises from 1.38 to 1.50"

### W1: The worst-case guarantee depends on a condition that the headline sentences omit
**Problem**: Proposition 2 is proved for ranges in which s and κ may lie equally far above and below one, and for references that differ from the answers in density alone. The abstract, the contribution list and the Conclusion mention only the unknown density. The range for κ decides the result. By my calculation with Eq. 6 and d = 2, lowering its upper end from 1.5 to 1.0 moves the best rate from 1 to about 0.7. The paper knows more than the proposition assumes: κ is computed without labels, and Table 6 puts it between 0.70 and 0.93 in all eight cases. Over that range the guaranteed share is 92% for λ = 0.8 and 89% for λ = 1. At the rates that maximize J, where Eq. 3 gives κ = √λ, the printed values yield about 98% or more in all eight cases; for λ = 1 the lowest is 92.2%. The experiments do not confirm λ = 1 as the safest rate either, and they point the other way. A fixed rate of 1.25 has a higher mean EW-F (+0.31 and +0.25, Table 27), and its largest loss against a benchmark's own best rate (Table 1) is 1.2 and 1.1 points, against 2.1 and 1.65 for λ = 1. That rate is known only in hindsight, so I do not recommend it. The proposition itself is not in doubt: Eq. 6 held in all 4,000 random cases that I generated.
**Why it matters**: The guarantee is the stated reason for the value of λ and one of the two theoretical claims in the abstract. With the measured κ it favours rates below one, while the mean EW-F favours rates above one. λ = 1 is a defensible neutral default between the two, and that is a different claim.
**Suggestion**: State the condition next to the claim wherever the claim appears. Say in §3.4 that κ was below one in every case and what Eq. 6 then implies. Present λ = 1 as a neutral default that the experiments support. A stronger version would extend Proposition 2 to the κ that each rate attains and add the other fixed rates to Table 6.
**Severity**: Major
**Evidence Anchor**: text: Abstract, p. 1, "weighing the two equally has the best worst-case guarantee among fixed trade-offs"
**Confidence**: 4 (recomputed from Eq. 6 and the printed tables; I did not follow the proof line by line)

### W2: BALANCE is not the highest label-free decoder on EmoS-MELD
**Problem**: §4.2 claims the highest EW-F among label-free decoders on all four benchmarks and with both model families, and the abstract and the Conclusion repeat it. The paper describes a second label-free decoder, the exact maximizer of J. §3.4 says that its rate "could also be computed without labels", and §4.2 says that it "has no hyperparameter either". It uses the answers of the whole test set, but the claim does not exclude that. On EmoS-MELD it scores 0.22 and 0.37 points above BALANCE with the two model families. The paper gives no interval for these two differences. A fixed rate of 0.8, close to the rate that maximizes J, is also higher there, and its intervals exclude zero with both families (Table 31, first run). Against CLIP-F the intervals on EmoS-MELD include zero with both families, and the smaller backbone ties (Tables 13 and 17). On the per-clip F-score CLIP-F leads there by 0.85 points with the main backbone, with an interval that excludes zero (Table 16).
**Why it matters**: This is the main empirical claim. EmoS-MELD is the only benchmark with sparse references, so the breadth of the claim rests on it. The claim holds for the three MER benchmarks and for the average. The body reports each of these facts, so the error is in the headline and nothing is concealed.
**Suggestion**: Put the maximizer of J into the label-free block of Table 1, with intervals. Restrict the claim in the abstract, §4.2 and the Conclusion to the three MER benchmarks and the average, and say that on EmoS-MELD BALANCE is level with the per-clip objective and slightly below the maximizer of J.
**Severity**: Major
**Evidence Anchor**: table: Table 6, p. 20, rows for EW-F with λ = 1 minus J⋆, column EmoS (−0.22 and −0.37)
**Confidence**: 5 (read directly from the printed tables)

### W3: §4.2 and §5.3 give different accounts of the gain over CLIP-F
**Problem**: §4.2 names the rate that varies between clips as the difference between the two decoders and credits this difference with about half of the average gain over MBR. §5.3 says that the gain comes mainly from predicting more words and to a smaller part from the shared rate. §5.3 also gives only the mean, 0.3, for the comparison at an equal number of groups, which is the unit that the metric counts. Four of those eight differences are negative, and the one on MER2025-FG with the main backbone excludes zero in favour of CLIP-F (−0.66 [−1.18, −0.13]). The mean comes from EmoS-MELD; over the three MER benchmarks it is 0.01.
**Why it matters**: One rate for all clips is the central idea. On the MER benchmarks it is worth on average 0.01 points at equal groups, 0.33 at equal words and 0.65 when both decoders are tuned. The idea is right and its measured effect is small. The Limitations say this; the abstract and the Conclusion do not.
**Suggestion**: Use the account of §5.3 in §4.2, report signs and intervals for equal groups, and carry the sentence of the Limitations on predicting more emotions into the Conclusion.
**Severity**: Minor
**Evidence Anchor**: table: Table 24, p. 34, block with an equal number of groups per wheel, row CLIP-F (β)
**Confidence**: 4 (averages recomputed from the printed differences)

### W4: The abstract and the Conclusion omit the clip-level answer to the title question
**Problem**: Within a benchmark, the number of groups that BALANCE predicts is unrelated to the number in the reference (ρ between −0.10 and +0.06). The size follows the disagreement among the answers. §5.4 and the Limitations say so. The abstract, which presents the problem as one about what a person feels, and the Conclusion do not.
**Suggestion**: Add one sentence to each: the decoder chooses the size that suits the metric and the model's uncertainty, and it does not estimate how many emotions a clip shows.
**Severity**: Minor
**Evidence Anchor**: table: Table 28, p. 36, rows for ρ with references, groups in BALANCE
**Confidence**: 4 (metric analysis is within my expertise)

### W5: The main text does not say how often no emotion was agreed
**Problem**: 2,268 of the 5,000 EmoS clips (45%) have no emotion with two votes and are left out. §4.1 gives 1,931 clips and 1.3 words per clip and does not mention the removal. The Limitations say that empty references are not scored, but not how many there are. If the average of the scored clips holds for all clips with a reference, the density over the 5,000 clips is about 0.7 words.
**Why it matters**: Zero is a possible answer to the title question, and the paper asks others to report density.
**Suggestion**: Give the count in §4.1 and recommend reporting the share of empty references together with the density.
**Severity**: Minor
**Evidence Anchor**: text: Appendix B.1, p. 22, "For 2,268 of the clips, no emotion is chosen by two annotators."
**Confidence**: 5 (stated in the appendix)

### W6: Three supporting results do not say where they come from
**Problem**: The 27–61% of clips without a majority word (§4.2) and the 4.5–5.6 words of the exact-word variant (§5.2, p. 10) appear in no table or appendix. The caption of Figure 1 does not name the rule that varies the prediction size; Appendix D.5 says that it is the count rule of Agent-MER. Under that rule the best sizes in panel (d) are about 3 and 7 words. For BALANCE they are 2.7 and 3.7 (Table 23), so the opening figure shows a larger effect than the paper's own decoder has.
**Suggestion**: Add the two numbers to an appendix table and name the rule in the caption.
**Severity**: Minor
**Evidence Anchor**: text: §4.2, p. 6, "On 27–61% of the clips, no word is named by half of the answers"
**Confidence**: 5 (searched the full text of the PDF)

### W7: The nearest earlier system in the task is not described
**Problem**: §2 names one earlier system in the task that "selects its label set with EW-F in mind" and stops there. That is the work closest to the title question. §1 says that none of the decoders it lists accounts for how EW-F aggregates clips. The reader cannot tell whether this system is an exception.
**Suggestion**: Give its rule, say whether it uses labels, and say why it is not a baseline. Two sentences are enough.
**Severity**: Minor
**Evidence Anchor**: absence: §2, paragraph on open-vocabulary MER — expected a description of how Wan et al. (2026) select the label set and why the system is not compared; checked §1, §2, §3.5, §4.1, Table 1, Appendix B.3 and Appendix C.4
**Confidence**: 3 (the cited paper cannot be checked from the PDF)

### W8: The only setting with equal latency has no score for BALANCE
**Problem**: Figure 3(c) shows that BALANCE is about as fast as AffectGPT-RL with the short-answer prompt. For this prompt §4.4 gives EW-F only for CLIP-F (66.0 and 66.6, against 68.0 for AffectGPT-RL). The answers exist, and the search takes about 20 ms per clip.
**Suggestion**: Report BALANCE on the same answers, so that the latency and the score describe one system.
**Severity**: Minor
**Evidence Anchor**: text: §4.4, p. 7, "With this prompt, the frozen model scores 66.0 and 66.6"
**Confidence**: 4 (checked §4.4, Figure 3, Table 10 and Appendix B.5)

### W9: Release and redistribution are only partly declared
**Problem**: Only Appendix B.1 says that code is released, and it gives no location. By that sentence the sampled answers, on which every comparison rests, are not released; no reason is given for EmoS-MELD, whose terms differ from those of the MER data. The same paragraph says that the MER terms forbid redistribution and exempts the example in Figure 2 without naming a basis. The reader is not told how to obtain the MER data.
**Suggestion**: Add a short availability paragraph to the main text: what is released and where, what is withheld and why, how to request the data, and on what basis the example is shown.
**Severity**: Minor
**Evidence Anchor**: text: Appendix B.1, p. 22, "only code and aggregate results are released with this paper"
**Confidence**: 4 (searched the PDF for release and licence statements)

### W10: The decoder can output only words that the metric can score
**Problem**: BALANCE builds its sets from words in the official mapping. That mapping misses about 24% of the reference-word occurrences on MER2025-FG and MER2026-FG (Table 9) and 7–17% of the words in the sampled answers (Appendix B.3). A word given by all 16 answers is dropped if the mapping lacks it. The Limitations mention the mapping only as something that the results depend on.
**Why it matters**: Readers of this venue will take open-vocabulary output literally.
**Suggestion**: Say so in §3.4. A well-supported word outside the mapping can be added to the output without any effect on EW-F.
**Severity**: Minor
**Evidence Anchor**: text: Algorithm 1, p. 21, "the K mapped words contained in the most answers"
**Confidence**: 4 (follows from Algorithm 1 and Appendix A.1)

### Criterion-bound judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Venue fit | D6 | MEETS | table: Table 1 (S2); figure: Figure 7(c) (S3) | Free-text answers of language models are the input, the output and the object of the findings. | none identified | yes, mandatory dimension |
| Originality | D6 | MEETS | text: §3.3 (S5); absence: §2 (W7) | The question and the density study are new for the task; the known part is credited. | Wan et al. (2026) not checked | yes, mandatory dimension |
| Significance | official.arr.form.excitement | PARTLY_MEETS | table: Table 2 (S1); table: Table 24 (W3) | Useful now to one community; the central idea has a small measured effect. | my own interest enters here | no, advisory criterion |
| Headline claims against evidence | broad.claim-evidence-alignment | PARTLY_MEETS | text: Abstract (W1); table: Table 6 (W2) | Two claims are wider than their support. | proof not followed line by line | yes, both claims need correction |
| Limitations and impact | official.arr.form.limitations-impact | MEETS | text: Ethical Considerations (S6) | Specific to this decoder and these data. | none identified | no, the criterion is met |
| Reproducibility | official.arr.form.reproducibility | MEETS | text: Appendix B.1 to B.5 | Prompts, constants, revisions and algorithms are given. | released code not seen | no, the criterion is met |
| Traceability | broad.submission-traceability | PARTLY_MEETS | text: §4.2 (W6); text: Appendix B.1 (W9) | Two numbers and the release statement are hard to trace. | none identified | no, advisory criterion |

### Further comments

- **Journal fit**: The paper belongs in this venue. Its input is sampled language, its finding that answers agree on groups far more than on words is a finding about lexical variation, and its baselines come from work on self-consistency and MBR decoding.
- **Significance**: The paper is stronger as an analysis of a corpus-level metric than as a new decoder. I would let the density result lead. Table 32 also allows a more exact message than the last sentence of the abstract: inside the three MER benchmarks a transferred rate beats λ = 1 in 11 of 12 cases, and the harm appears mostly on EmoS-MELD.
- **Structure**: Title, abstract, contributions and Conclusion tell the same story apart from W1 to W4. Many results are given as ranges over eight cases. For the gains over MBR and over greedy decoding the low end is EmoS-MELD each time, and naming it would help the reader.
- **Title and abstract**: The title fits. The phrase "tend to converge on the same groups of related emotions" is stronger than §5.1, where two answers to a clip share 38–53% of their groups. The abstract could state the cost next to the 70.07: 10.6 times the GPU time of AffectGPT-RL.

### Questions for the authors

1. When was λ = 1 fixed, relative to the first EW-F results on the four benchmarks and to the preliminary comparisons on 800 EmoS clips?
2. What rule do Wan et al. (2026) use, and does it need labels?
3. Table 2 lists peer-reviewed results only. Does any preprint report a higher EW-F on OV-MERD+? Liu et al. (2026) is cited in §2 and does not appear in the table. If one does, the abstract's comparison with the strongest systems needs the same qualifier as the caption.
4. MBR and CLIP-F were run on the 16 AffectGPT answers. Why was BALANCE not?

### Minor issues

- §3.4, p. 4: the ratio 0.64–1.62 is measured in groups per wheel, while §1 introduces density in words per clip. Name the unit.
- §4.4, p. 7: AffectGPT-RL has 68.0 here, 67.86 in Table 3 and 68.05 in Table 2. Say which run gives 68.0.
- §5.4, p. 13: the text says that the clips stay the same across vote thresholds. With three votes only 913 of the 1,931 clips are scored (Table 31).
- Figure 2: Appendix A.5 reports that CLIP-F has the best F-score on this clip (0.49, against 0.43 for BALANCE). The caption should say so.
