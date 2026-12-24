# Editorial Decision Package

## Calibration Resolution

calibration_status: NOT_CALIBRATED

No closed calibration profile is bound to this panel, so its verdicts carry no measured error rate.

## Review Panel Provenance

- **Typed artifact**: `provenance.json` (`review-panel-provenance/1.0`)
- **Artifact SHA-256**: `1a5a95953df63e0fd29a30391147546cc7111fbae4d0173987c0834c5211346e`
- **Panel ID**: `arr-sim-r2`
- **Contract**: `reviewer/reviewer_full/v2`, SHA-256 `d958bc2ade7d9d154954c33fd424766697a8b6ef664854800a3106d804ee7e5c`
- **Normalized manifest SHA-256**: `f1c19bbddc926a9a1d90bbb0b66bb5c015eedbfbfcef08dfbaa0e4b17b42383b`
- **Execution topology SHA-256**: `531cad8d4f49d42fc0bbf0bac6fba6ef61ed264d5c81090d90b6c4c4b8e2de17`
- **Fresh-context scope**: `within_panel_attempt_only` (retries and earlier rounds are not compared)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | a74517795311fb1a6 | false | unknown | anthropic | none |
| R1 | methodology | model | a5e068ff4c668d5a7 | false | unknown | anthropic | none |
| R2 | domain | model | aee3e53284e7dd808 | false | unknown | anthropic | none |
| R3 | perspective | model | aa140f82b23d4d26e | false | unknown | anthropic | none |
| DA | da | model | a23c6d8ec5804f709 | false | unknown | anthropic | none |

| Provenance axis | Status |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | unknown |
| Provider distinct | false |
| Human-reviewer distinct | false |

All five seats were run by the same provider.

- **Binary independence claim**: Not computed. Different roles prove only role separation; agreement between seats is not evidence of independent judgement.
- **Correlated-error disclosure**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.

## Sprint-Contract Mechanical Audit

**Binding check.** The EIC, R1, R2, R3 and DA cards each contain one valid marker with the correct role. All five carry `target_review_id=arr-sim-r2` and the same context hash, resolved digest and ordered list of ten criteria as the binding record. No parallel conflicts exist. The check has no bearing on any score.

**Role-scoped score matrix.** Only assessed scores of eligible seats are shown.

| Dimension | Priority | EIC | R1 | R2 | R3 | DA | Worst eligible score |
|---|---|---|---|---|---|---|---|
| D1 methodology_rigor | mandatory | – | warn | – | – | – | warn |
| D2 domain_accuracy | mandatory | – | – | warn | – | – | warn |
| D3 argumentative_coherence | mandatory | – | warn | – | – | warn | warn |
| D4 cross_disciplinary_relevance | high | – | – | – | warn | – | warn |
| D5 writing_and_structure | normal | warn | – | – | – | – | warn |
| D6 venue_fit_and_contribution | mandatory | warn | – | – | – | – | warn |

**Failure conditions.**

| Condition | Severity | Quantifier | Evaluation | Fired |
|---|---|---|---|---|
| F1: any mandatory dimension has a fatal block | 95 | any | no block was given | false |
| F2: any mandatory dimension scores 'block' | 90 | any | no block was given | false |
| F3: two or more mandatory dimensions score 'warn' or worse | 70 | majority | D1, D2 and D6 (owner seat alone) and D3 (both seats) are at warn: four dimensions | true |
| F4: any high-priority dimension scores 'block' | 60 | any | D4 is at warn | false |
| F5: any dimension scores 'warn' or worse | 40 | any | all six are at warn | true |
| F0: every dimension scores 'pass' | 10 | all | none passes | false |

F3 has the highest severity among the fired conditions, and its action is a major revision. The DA reports no CRITICAL row.

dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Mixed Feelings: Deciding How Many Emotions to Predict in Open-Vocabulary Multimodal Emotion Recognition" to ACL Rolling Review. Five role-separated seats, including a Journal-Fit Reviewer (EIC) and a Devil's Advocate (DA), reviewed it. Their provenance is reported above.

### Decision: Major Revision

### Consensus Analysis

#### Points of Agreement (Consensus)

- [CONSENSUS-4] None. All four non-DA seats report the missing BALANCE scores, but they differ on severity, so that point is arbitrated below.
- [CONSENSUS-3] EIC, R2 and R3 — the main text claims parity with fine-tuned systems but gives no cost ratio. Appendix B.5 reports 10.6 times the GPU time of AffectGPT-RL. R1 is silent. — SC-11

#### Below the Consensus Bar (#1100)

"DA-corroborated" means that an issue row of the DA reports the same sub-claim. The DA is not an independent seat and does not change the count.

- [CORROBORATED] EIC, R2 — "On par with the strongest fine-tuned systems" is firmer than 70.07 against 70.68 on one benchmark. — SC-10
- [CORROBORATED] EIC, R1 — The loss from a constant size is reported in the more favourable unit, and the best constant is not discussed. — SC-13, SC-14
- [CORROBORATED] EIC, R3 — Words and wheel groups give different answers to "how many", and the group counts of CLIP-F are not printed. — SC-15, SC-16
- [CORROBORATED] EIC, R3 — The longest predictions occur where precision is lowest, and the paper gives no guidance on this. — SC-19
- [CORROBORATED] EIC, R1 — Parity with tuned voting holds on average but not per benchmark. — SC-23
- [CORROBORATED] R2, R3 — The single-observer explanation is stated as fact, and the main text does not say how the references were made. — SC-29, SC-30
- [SINGLE-REVIEWER] EIC — The separate effect of the shared rate is not measured. — SC-3
  - DA-corroborated (EIC Major, DA Major).
- [SINGLE-REVIEWER] R1 — "On par" at equal groups hides one significant loss and one significant win. — SC-4
  - DA-corroborated (R1 Minor, DA Major).
- [SINGLE-REVIEWER] R1 — The conclusion attributes recall-favouring rates to the count gap, and §5.3 does not discuss the offsets in Figure 4(c) and 4(f). — SC-6
  - DA-corroborated (R1 Major, DA Major).
- [SINGLE-REVIEWER] EIC — CLIP-F is a greedy search (SC-18), conditions for transfer to other tasks (SC-20), an unexplained remainder after calibration (SC-21), pair statistics without a table (SC-22).
- [SINGLE-REVIEWER] R1 — One sampling run for the second model family (SC-24), averages that include the tuning benchmark (SC-25), the symmetric range in Proposition 3 (SC-26), the claim about reference density (SC-27).
- [SINGLE-REVIEWER] R2 — No interval for AffectGPT-RL against CLIP-F (SC-9), a second like-for-like comparison (SC-12), group-level voting (SC-28), set-valued prediction (SC-32), output vocabulary (SC-33).
- [SINGLE-REVIEWER] R3 — BALANCE exceeds the reference size on OV-MERD+ (SC-17), dependence of the size gap on the annotation protocol (SC-31), harms and anchoring (SC-35), language and acting conditions (SC-36).

#### Points of Disagreement

- **How serious is it that the gain over CLIP-F is a size effect? (SC-1, SC-2; severity)** EIC and R2 rate it Major: the framing credits the corpus-level principle, and the transferred comparison appears only in Appendix C.1. R1 rates it Minor, because §5.3 already says that larger predictions account for the gain.
  - **Editor's Resolution**: The revision is required. R1 is right about §5.3 (p. 7). The contribution list (p. 2), §4.2 (p. 5) and the conclusion (p. 8) do not say it, however, and the first contribution depends on it. Table 13 shows one significant difference in each direction among six at equal groups. With transferred hyperparameters the lead on the main backbone is 0.12 [−0.09, 0.32].
- **Does the abstract name the right cause? (SC-5; existence)** R1 (Major) says that the calibration test cannot single out the count of emotions; the DA agrees. R2 writes that the last sentence of the abstract gives the right explanation. EIC credits the abstract with naming understated support.
  - **Editor's Resolution**: R1 is right. The abstract does not name understated support, as EIC states; it says "mainly because sampled answers name fewer than human references do". §5.3 supports the broader statement only, because isotonic calibration changes level and shape together. In Figure 4(f), references thinned to about 1.3 groups still favour rates of about 1.4 and 1.2, against about 0.8 for references of that size built from answers. The authors' new analysis agrees with R1; its numbers are unchecked.
- **How serious are the missing BALANCE scores? (SC-7, SC-8; severity)** R2 rates them Major; EIC, R1 and R3 rate them Minor.
  - **Editor's Resolution**: The revision is required. R1 is right that no headline number rests on these cells. But the proposed decoder is the one missing where CLIP-F is scored: in Table 10 and with the short-answer prompt, the only setting in which its latency is close to AffectGPT-RL. The statements about trained models and cost cannot be judged without the values. The remedy needs no new sampling.
- **Are most predicted pairs "alternatives"? (SC-34; existence and remedy)** R3 (Minor) says that the test cannot show this, since an unconfirmed pair may contain two wrong groups. EIC W7 asks the authors to state that most pairs are alternatives, and R2 lists the statement as a strength.
  - **Editor's Resolution**: R3 is right. §5.3 (p. 8) reports only how often both groups are in the reference. The guidance that EIC asks for should use R3's wording. The authors' breakdown (51–55% of pairs with one supported group, 20–29% with none) supports R3 but is unchecked.

### Decision Rationale

The decision follows the panel contract. Every dimension received a warning and none a block; warnings on four mandatory dimensions fire F3, whose action is a major revision. No fatal or blocking defect was found, so the contract gives no ground for rejection. A minor revision is excluded because F3 outranks F5.

The substance fits this outcome. R1 checked the proofs and found them correct. The lead over label-free decoders holds on three benchmarks and two model families, with paired intervals above zero in Table 6. No seat disputes it.

Three problems remain. First, EIC and R2 (Major) show that the gain over CLIP-F disappears on the main backbone at equal prediction size, which the summary sections omit. Second, R1 (Major) shows that the abstract names a narrower cause than the experiments identify; EIC and R2 accepted the sentence, but the PDF supports R1. Third, all four non-DA seats miss BALANCE scores in two settings where its closest competitor is scored; R2 rates this Major.

The author response bears on these points without removing them. It reports an exact maximizer of J that isolates the shared rate, and an analysis that separates count from spread. It concedes that one sentence of the conclusion is wrong. These numbers are the authors' statements and are not in the manuscript. The two missing scores are promised, not given. The first two problems can be repaired by rewriting and by reporting existing analyses, and the third by decoding answers that already exist. The revised manuscript needs a check against these commitments.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The summary sections do not say that the gain over CLIP-F comes from larger predictions | EIC, R1, R2, DA | table: Table 13, p. 19, rows for CLIP-F at equal words and equal groups | R1 |
| R2 | The abstract and conclusion name a cause that the experiments do not isolate | R1, DA | text: Abstract, p. 1 "mainly because sampled answers name fewer than human references do" | R2 |
| R3 | BALANCE is not scored on AffectGPT or with the short-answer prompt | EIC, R1, R2, R3 | table: Table 10, p. 17, AffectGPT row, BALANCE column; Appendix B.5 with Table 5, pp. 15–16 | R3 |

---

## Part 2: Revision Roadmap

Rows follow source order (EIC, R1, R2, R3, DA) and are not a ranking. Severity and confidence are those of the driving finding, named first in the Source column; differing severities follow in brackets. No machine-readable roadmap file is attached, because no block manifest of the manuscript exists for this run.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | State in the contribution list (§1, p. 2), §4.2 (p. 5) and §6 (p. 8) that the gain over CLIP-F comes from larger predictions and that the decoders are close at equal size. Move the transferred comparison from Appendix C.1 (p. 16) to §4.2. Promised by the authors. | SC-1, SC-2 | Major | table: Table 13, p. 19, rows for CLIP-F at equal words and equal groups | 4 — metric-aware decoding; figures rechecked | EIC W1; R2 W1 (Major), R1 W2 (Minor), DA M2 (Major) | must_fix | section: §1, §4.2, §6 | claim_scope_unsupported: claim, first contribution and conclusion |
| R2 | Replace the count-based cause in the abstract (p. 1) and correct the sentence on tuned rates in §6 (p. 8). In §5.3 (p. 8), discuss what remains in Figure 4(c) and 4(f) (p. 7) when references are thinned. If the new cause names count and spread, include the analysis that separates them. Promised by the authors. | SC-5, SC-6 | Major | text: Abstract, p. 1 "mainly because sampled answers name fewer than human references do" | 4 — plug-in and calibration analysis | R1 W1; DA M1 (Major) | must_fix | section: Abstract, §5.3, §6 | claim_scope_unsupported: claim, last sentence of the abstract |
| R3 | Report BALANCE for AffectGPT in Table 10 (p. 17) and for the short-answer prompt in Appendix B.5 (p. 16), with intervals against CLIP-F, also for AffectGPT-RL. Adjust the statements on trained models and cost in §4.2 (p. 6) to the outcome. Promised by the authors; no values given. | SC-7, SC-8, SC-9 | Major | table: Table 10, p. 17, AffectGPT row, BALANCE column; Appendix B.5 with Table 5, pp. 15–16 | 4 — all 19 pages searched | R2 W2; EIC W3, R1 W4, R3 W5 (Minor) | must_fix | re_analysis: decoding of existing answers for Table 10 and Appendix B.5 | evidence_gap_remains: table, Table 10 and Appendix B.5 |

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Report EW-F of the exact maximizer of J and J of CLIP-F beside Table 3 (p. 13), with a summary in §4.2 (p. 5). Needed if the paper claims a separate effect of the shared rate, as the response proposes. Table promised. | SC-3 | Major | table: Table 13, p. 19, rows for CLIP-F at equal words and equal groups | 4 — figures rechecked | EIC W1; DA M2 (Major) | should_fix | re_analysis: Table 3, §4.2 | evidence_gap_remains: claim, first contribution |
| S2 | Replace "on par" with the wording of §4.2 ("approaching") in the abstract (p. 1) and §6 (p. 8), and give the cost ratio in §4.2 (p. 6). Promised. | SC-10, SC-11 | Minor | text: Abstract, p. 1 "on par with the strongest fine-tuned" | 4 — direct comparison of the passages | EIC W2; R2 W3, R3 W5 | should_fix | sentence: Abstract, §4.2, §6 | claim_scope_unsupported: claim, parity with fine-tuned systems |
| S3 | In §5.3 (p. 7), give the loss from a constant size at equal words and at equal groups, and report the best constant (four words) with intervals. Promised. | SC-13, SC-14 | Minor | figure: Figure 4(b), p. 7, curve for the same size on every clip | 4 — read from the plot and Table 13 | EIC W4; R1 W3 | should_fix | section: §5.3 | reader_traceability_reduced: figure, Figure 4(b) |
| S4 | Define the counting unit in §3.1 (p. 3). Add groups per wheel for CLIP-F and MBR to Table 1 (p. 5) or Table 14 (p. 19). State that BALANCE exceeds the reference size on OV-MERD+, and that the best number under EW-F need not be the number annotators name. Promised, except the MBR values. | SC-15, SC-16, SC-17 | Minor | table: Table 1, p. 5, Words columns for MBR and BALANCE | 4 — all mentions of prediction size checked | EIC W5; R3 W3 | should_fix | section: §3.1, §5.3, Table 14 | interpretive_ambiguity_remains: claim, "how many emotions" |
| S5 | Say in §4.1 (p. 5) that CLIP-F adds words greedily, and give the result with exhaustive search from Appendix A.3 (p. 14). | SC-18 | Minor | text: §4.1, p. 5, "pled words into the set with the highest expected F-" | 5 — the passages are explicit | EIC W6 | should_fix | sentence: §4.1 | reader_traceability_reduced: section, §4.1 |
| S6 | In Limitations or Ethical Considerations (pp. 8–9), say that the longest predictions occur on the least consistent clips, where 41–53% of the groups are correct, and recommend showing the support with every emotion. Use the wording of S19 for pairs. Promised. | SC-19 | Minor | absence: Limitations and Ethical Considerations, pp. 8–9 | 4 — sections reread | EIC W7; R3 W4 | should_fix | sentence: Limitations, Ethical Considerations | reporting_requirement_unmet: section, Limitations |
| S7 | Name the conditions for transfer to other set-valued tasks in Limitations (p. 8), with one example task. | SC-20 | Minor | text: Limitations, p. 8, "which makes other tasks with set-valued outputs a" | 3 — judgement about readership | EIC W8 | consider | sentence: Limitations | claim_scope_unsupported: claim, extension to other tasks |
| S8 | Explain in §5.3 or Appendix D.4 (pp. 8, 18) why 0.25 and 0.58 differ slightly from the values implied by Tables 1 and 14 (0.31 and 0.61). | SC-21 | Minor (section band) | text: §5.3, p. 8, gains from calibration | 4 [CONFIDENCE-SOURCE: report-level] | EIC Minor Issue 1; R3 Question 4 | consider | sentence: Appendix D.4 | reader_traceability_reduced: section, §5.3 |
| S9 | State the per-benchmark result against the tuned voting schemes in §4.2 (p. 6) and point to Table 6 (p. 17). Promised for MultiMER. | SC-23 | Minor | table: Table 6, p. 17, row MultiMER, columns MER25 and MER26 of Qwen2.5-Omni-7B | 5 — read from printed intervals | R1 W5; EIC Minor Issue 3 | should_fix | sentence: §4.2 | claim_scope_unsupported: claim, parity with tuned voting |
| S10 | Replace "on par" at equal groups in §5.3 (p. 7) with the numbers of Table 13 (p. 19), including both significant differences. Promised. | SC-4 | Minor | table: Table 13, p. 19, row "CLIP-F (β), equal groups" | 5 — read from printed intervals | R1 W2; DA M2 (Major) | should_fix | sentence: §5.3 | interpretive_ambiguity_remains: claim, equal-size comparison |
| S11 | Say in §4.2 (p. 5) that the intervals for MiniCPM-o-2.6 cover clips and not sampling, or add two runs. If clips share a source film, consider resampling by source. Qualifier and runs promised; resampling not answered. | SC-24 | Minor | text: §4.2, p. 5 "All of these improvements are statistically significant on every benchmark" | 4 — standard resampling argument | R1 W6 | should_fix | sentence: §4.2 (re_analysis if runs are added) | claim_scope_unsupported: claim, significance for the second family |
| S12 | Add to §4.2 (p. 5) the averages over the two benchmarks not used for tuning. Promised. | SC-25 | Minor | text: §4.1, pp. 4–5 "All hyperparameters are fixed on MER2025-FG with a smaller backbone" | 4 — recomputed from Table 6 | R1 W7 | should_fix | sentence: §4.2 | reader_traceability_reduced: claim, average gain |
| S13 | Name in §3.4 (p. 4) the symmetric range that Proposition 3 assumes. Promised. | SC-26 | Minor | text: §3.4, p. 4 "rate with the best worst-case guarantee" | 4 — proof checked | R1 W8 | should_fix | sentence: §3.4 | claim_scope_unsupported: claim, worst-case guarantee |
| S14 | Restrict the claim on reference density in §5.3 (p. 8) to what the regression shows, and add the within-benchmark check to Appendix D.5 (p. 19). Promised. | SC-27 | Minor | text: §5.3, p. 8 "a regression on their properties explains none of the variance in reference size on an unseen benchmark" | 4 — property of out-of-sample R² | R1 W9 | should_fix | re_analysis: Appendix D.5; sentence: §5.3 | claim_scope_unsupported: claim, density not revealed |
| S15 | Consider running the public AffectGPT-RL checkpoint on MER2026-FG for a second like-for-like comparison beside Table 2 (p. 5). Not answered. | SC-12 | Minor | text: §6, p. 8 "brings a frozen 7B model on par with the strongest fine-tuned systems on OV-MERD+" | 4 — familiar with these systems | R2 W3 | consider | other (inference_existing_checkpoint): MER2026-FG | evidence_gap_remains: claim, parity beyond OV-MERD+ |
| S16 | Explain in §4.2 (p. 6) why Group Top-k scores below word-level Top-k, and note that the label-informed block of Table 1 (p. 5) has no tuned group threshold. The first part is promised. | SC-28 | Minor | table: Table 1, p. 5, rows Top-k voting and Group Top-k | 4 — the cause is R2's inference | R2 W4 | should_fix | sentence: §4.2 | interpretive_ambiguity_remains: table, Table 1 |
| S17 | Present the single-observer reading in §5.3 (p. 8) as a hypothesis beside the annotation pipeline. Describe the construction of the references in §4.1 (p. 4), and tie the size gap to the annotation protocol in the abstract or conclusion. Promised. | SC-29, SC-30, SC-31 | Minor | text: §5.3, p. 8 "An answer resembles the report of a single observer, whereas a reference pools the judgments of several." | 4 — knowledge of MER annotation, plus Appendix B.1 | R2 W5; R3 W2 | should_fix | section: §4.1, §5.3, Abstract or §6 | claim_scope_unsupported: claim, single observer |
| S18 | Discuss set-valued prediction under uncertainty in §2 (p. 2). State in §4.1 (p. 4) that outputs are limited to the official mapping and that conclusions on size concern wheel groups. Promised. | SC-32, SC-33 | Minor | absence: §2 Metric-Aware Decoding, p. 2; table: Table 4, p. 14, row on reference words in the mapping | 4 — knowledge of set-valued prediction and of the metric | R2 W6, R2 W7 | should_fix | section: §2, §4.1 | interpretive_ambiguity_remains: section, §2 and §4.1 |
| S19 | In §5.3 (p. 8), split predicted pairs by both, one or neither group in the reference, with a table in Appendix D, and say that co-occurrence predicts joint presence in the reference. Promised. | SC-34, SC-22 | Minor | text: §5.3, p. 8 "Most predicted pairs therefore represent alternatives, and co-occurrence in the answers is a useful, though imperfect, indicator of a genuine mixture." | 5 — mixed emotions and label variation | R3 W1; EIC Minor Issue 2 | should_fix | re_analysis: Appendix D; sentence: §5.3 | claim_scope_unsupported: claim, alternatives and mixtures |
| S20 | Name anchoring of annotators and misattribution to filmed people as risks in Ethical Considerations (p. 9). Promised. | SC-35 | Minor | absence: Ethical Considerations and Limitations, pp. 8–9 | 4 — effects of emotion technology | R3 W4 | should_fix | sentence: Ethical Considerations | reporting_requirement_unmet: section, Ethical Considerations |
| S21 | Add translated subtitles, the English emotion vocabulary and acted expression to Limitations (p. 8). Promised. | SC-36 | Minor | text: Appendix B.2, p. 14, "the released English translation of the subtitle" | 4 — cross-cultural emotion research | R3 W6 | should_fix | sentence: Limitations | reporting_requirement_unmet: section, Limitations |
| S22 | Add in §6 (p. 8) that the limited cost of equal weights presupposes accurate evidence; against the human references, the best rate gains up to 2.38 points (Table 14, p. 19). | — | Minor | text: §6, p. 8 "at a provably limited cost" | 4 — checked against Tables 3 and 14 | DA smaller point 1 | consider | sentence: §6 | interpretive_ambiguity_remains: claim, limited cost |
| S23 | Move to the main text that BALANCE has no advantage over CLIP-F on the F-score of single clips (Appendix C.2, p. 16). Promised. | — | Minor | text: Appendix C.2, p. 16 "at most 0.2" | 4 — reported by the authors | DA smaller point 4; R3 Question 3 | consider | sentence: §4.2 or §5.3 | reader_traceability_reduced: section, Appendix C.2 |

### Source-Traceability Checklist

- [ ] R1 — obligation `must_fix`: size effect stated in §1, §4.2 and §6; transferred comparison in §4.2
- [ ] R2 — obligation `must_fix`: cause corrected in the abstract, §5.3 and §6
- [ ] R3 — obligation `must_fix`: BALANCE on AffectGPT and with the short-answer prompt, with intervals
- [ ] S1 — obligation `should_fix`: separate effect of the shared rate
- [ ] S2 — obligation `should_fix`: parity wording and cost ratio
- [ ] S3 — obligation `should_fix`: constant size in both units, best constant
- [ ] S4 — obligation `should_fix`: counting unit and group counts
- [ ] S5 — obligation `should_fix`: greedy search of CLIP-F
- [ ] S6 — obligation `should_fix`: prediction length and reliability
- [ ] S7 — obligation `consider`: conditions for transfer
- [ ] S8 — obligation `consider`: remainder after calibration
- [ ] S9 — obligation `should_fix`: tuned voting per benchmark
- [ ] S10 — obligation `should_fix`: equal-group comparison in numbers
- [ ] S11 — obligation `should_fix`: single run for MiniCPM-o-2.6
- [ ] S12 — obligation `should_fix`: averages without the tuning benchmark
- [ ] S13 — obligation `should_fix`: range in Proposition 3
- [ ] S14 — obligation `should_fix`: claim on reference density
- [ ] S15 — obligation `consider`: second like-for-like comparison
- [ ] S16 — obligation `should_fix`: group-level voting
- [ ] S17 — obligation `should_fix`: observer hypothesis and reference construction
- [ ] S18 — obligation `should_fix`: set-valued prediction and vocabulary
- [ ] S19 — obligation `should_fix`: breakdown of predicted pairs
- [ ] S20 — obligation `should_fix`: risks of assisted annotation and misattribution
- [ ] S21 — obligation `should_fix`: language and acting conditions
- [ ] S22 — obligation `consider`: condition of the bound
- [ ] S23 — obligation `consider`: F-score of single clips

### Response Letter Template

Please answer every item R1–R3 and S1–S23 in the format of `templates/revision_response_template.md`: the comment, your response, the change made, and its location in the revised manuscript. Where you decline an item, give the reason. Where the author response promised a change, quote the new text or value.

---

## Part 3: Reviewer Report Summary (Appendix)

The cards contain no accept or reject recommendation. The ARR overall score before the author response is given instead; it plays no part in the mechanical decision.

### Journal-Fit Review Report Summary
- Recommendation: not stated (ARR overall 3.5) | Confidence: 4
- Key Point: The label-free result is broad and consistent, but the framing credits the corpus-level principle with a lead that comes from prediction size.

### Reviewer 1 (Methodology) Summary
- Recommendation: not stated (ARR overall 3.5) | Confidence: 4
- Key Point: The proofs and the main comparison are sound, but the cause named in the abstract is not isolated by the calibration test.

### Reviewer 2 (Domain) Summary
- Recommendation: not stated (ARR overall 3.5) | Confidence: 4
- Key Point: The metric is read correctly and prior work is credited, but the gain over the closest decoder is a size effect and BALANCE is not scored in two settings.

### Reviewer 3 (Perspective) Summary
- Recommendation: not stated (ARR overall 3.5) | Confidence: 3
- Key Point: The decoding claim is well supported, but the statements about mixtures, observers and "how many emotions" go beyond what the references can show. One reading in R3 W3 needs a correction: BALANCE does not match or exceed the references in groups on MER2025-FG (2.07 and 2.15 against 2.19, Table 14).

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key Challenge: No Critical challenge. The two Major rows say that the reasons given for the gain are weaker than the results. The DA adds that CLIP-F on the same answers already reaches 68.94, about 86% of the rise from 61.75 to 70.07.

---

## Part 4: ARR Meta-Review

The mechanical decision above follows the panel contract; the ARR score below is a separate judgement.

| Seat | Stage | Confidence | Soundness | Excitement | Overall | Reproducibility |
|---|---|---|---|---|---|---|
| R1 | before response | 4 | 3.5 | 3 | 3.5 | 4 |
| R1 | after response | 4 | 4 | 3 | 3.5 | 4 |
| R2 | before response | 4 | 3.5 | 3 | 3.5 | 4 |
| R2 | after response | 4 | 3.5 | 3.5 | 3.5 | 4 |
| R3 | before response | 3 | 3.5 | 3.5 | 3.5 | 4 |
| R3 | after response | 3 | 3.5 | 3.5 | 3.5 | 4 |
| EIC (not an ARR review) | remarks to the area chair, no update | 4 | 3.5 | 3 | 3.5 | 4 |

### Metareview

The paper asks how many emotion words a system should return in open-vocabulary multimodal emotion recognition when no labels are available. The metric averages precision and recall over a benchmark before combining them, so the best decisions share one exchange rate across clips. BALANCE sets this rate to one and builds a new word set from 16 sampled answers of a frozen model.

**Strengths.** The theory is correct. The comparison is well isolated: all decoders use the same answers, and CLIP-F uses the same candidate words. BALANCE leads the other label-free decoders on three benchmarks and two model families, with paired intervals above zero. The reviewers also value the analysis of support and reference density, and the open reporting of unfavourable results.

**Weaknesses.** The practical gain over the closest decoder is modest: 1.7 points on average, and 1.3 and 1.1 on the two benchmarks not used for tuning. It comes from predicting more emotions, and it disappears at matched size on the main backbone. The abstract and conclusion explain the deficit of per-clip decoding by a count gap that the experiments do not isolate. BALANCE is not scored in two settings where CLIP-F is. Statements about observers, mixtures and parity with fine-tuned systems are too firm.

The strengths outweigh the weaknesses. The main empirical claim stands. The weaknesses concern its explanation and two missing numbers, and all can be repaired without new data. They still matter, because the abstract and conclusion must change and no reviewer has seen the revised text. I add no criticism beyond those of the reviewers.

### Author Response

The new numbers are the authors' statements. They are not in the PDF, and no reviewer could check them at the source. Where the PDF allows a test, they are consistent: the G1 differences follow from Table 1, the differences for the best constant average to 0.69 and 0.98 as in Figure 4(b), the pair shares fit the ranges in §5.3, and the "Both" row fits the best rates and gains in Table 14.

**Major findings**

- **EIC W1, R2 W1 and DA M2: source of the gain over CLIP-F. Settled in part.** R1 marks the related Minor point as resolved, R2 as partly resolved. The exact maximizer of J, which uses no labels, exceeds CLIP-F by 0.9 to 1.4 points with Omni and by 0.2 to 1.5 with MiniCPM; one of the six intervals includes zero. This answers EIC's request, and the loss of CLIP-F on J (0.5 to 0.9 points) answers the DA's. The shared rate thus has a measurable label-free effect, and R2 raised Excitement for this reason. The authors agree that it acts through prediction size and that matched CLIP-F is on par. Two things stay open. The changes in §1, §4.2 and §6 are promises. The planned sentence also attributes the larger predictions to the shared rate, while G1 assigns 0.5 and 0.8 of the 1.7 points to equal weights. BALANCE scores above the maximizer of J although it is worse on J, so this part offsets understated support and does not follow from the optimality result. R2 and R3 ask the authors to say so, and I agree.
- **R1 W1 and DA M1: cause named in the abstract. The question is settled; the text is not.** The authors ran the analysis that R1 proposed. Correcting only the count reduces the lead over CLIP-F to 0.25 and 0.28 points, and correcting only the spread to −0.58 and 0.01. Only the spread brings the best rate below one. They concede that the sentence in the conclusion is wrong and will restate the cause in the abstract, §5.3 and §6. R1 regards the point as resolved. The revision should also cover three points: the as-sampled rates (1.87 and 1.61) differ from the averages of Table 14 (1.74 and 1.63); the new differences have no intervals; and CLIP-F leads by 0.58 points on Omni when only the spread is corrected. The statement that the corrected count makes CLIP-F name about as many groups as the references comes without a figure.
- **R2 W2: missing BALANCE scores. Open.** All three reviewers mark it open. The authors confirm that the scores were not computed and promise both values "whatever they are". They give neither the values nor a reason, although the answers exist, the search takes about 20 ms per clip, and the response contains several larger analyses. The commitment is proper but is not evidence. The interval for AffectGPT-RL against CLIP-F is also only promised.

**Minor points**

- **Settled by data or clear concession, subject to the revision:** best constant size (R1 W3), averages without the tuning benchmark (R1 W7), range in Proposition 3 (R1 W8), density claim (R1 W9), per-benchmark result for MultiMER (R1 W5), Group Top-k (R2 W4), breakdown of pairs (R3 W1), failure modes (R3 W4), scope (R3 W6), F-score of single clips (R3 Question 3). The best constant beats BALANCE on MER2025-FG with Omni (−0.78 [−1.47, −0.12]); it was chosen with labels, but the text must state it.
- **Settled in part:** parity wording and cost (R2 W3), because the short-answer score is missing; the single-observer reading (R2 W5, R3 W2); set-valued prediction (R2 W6); vocabulary (R2 W7); the single MiniCPM run (R1 W6), because the new runs are only promised.
- **A new point from the response:** CLIP-F names 1.66 and 1.74 groups per wheel on OV-MERD+, against 1.66 in the references. As R3 notes (W3), "too few emotions" holds there only relative to the EW-F optimum. The authors told R3 that BALANCE exceeds the references on this benchmark, but they did not draw this consequence for the abstract.
- **Not answered:** how much the best rate differs between wheels (R1 Question 3; only averages are given), resampling by source (R1 W6), the missing tuned group threshold (R2 W4), and a second like-for-like comparison (R2 W3).

R1 marks accepted promises as resolved and R2 as partly resolved. This is a difference in convention and not in substance.

### Summary of Reasons to Publish

- It turns a choice usually made by hand into an explicit decision problem and separates what the metric rewards from what the samples lack. (R1, R2, R3)
- The proofs are correct, and the cost of the equal weights is bounded and measured. (R1)
- BALANCE needs no training or labels and leads label-free decoders on three benchmarks and two model families, with paired intervals. (R1, R2, R3)
- Sampled answers agree on emotion groups much more than on words, which explains why word voting fails. (R2)
- Reference density is treated as a measured property of a benchmark, a result of use to work on label variation. (R3)
- Unfavourable results are printed. (R1, R2, R3)

### Summary of Suggested Revisions

1. Report BALANCE on the AffectGPT answers and with the short-answer prompt, with intervals against CLIP-F, and adjust the claims to the result (Table 10, Appendix B.5, §4.2).
2. Rewrite the cause of the deficit in the abstract, §5.3 and §6. Add the count and spread analysis with intervals, and discuss the case in which CLIP-F leads.
3. Say in §1, §4.2 and §6 that the gain over CLIP-F comes from larger predictions. Put G1 and the transferred comparison in the main text, and separate the effect of the shared rate from that of the equal weights.
4. Tie "too few emotions" to the metric and the annotation protocol, define the counting unit in §3.1, and print the group counts of CLIP-F.
5. Report the best constant size with intervals in §5.3, the averages without MER2025-FG in §4.2, and the per-benchmark result against MultiMER in §4.2.
6. Use "approaching" for the comparison with fine-tuned systems and give the cost ratio in §4.2.
7. State the single-observer reading as a hypothesis and restate the conclusion on mixtures and alternatives in §5.3.
8. Add the points on set-valued prediction (§2), vocabulary (§4.1), the range in Proposition 3 (§3.4), scope and failure modes (Limitations, Ethical Considerations).
9. Confirm with the organizers that the example clip in Figure 2 may be shown, or replace it (R3 Question 5; promised).

### Overall Assessment

**3.5 = Borderline Conference**

The paper is above Findings level on soundness and care. The central comparison is clean, the theory is correct, and the lead over label-free decoders is not in dispute. The response strengthens the first contribution: by the authors' numbers, the shared rate alone gives a label-free gain on the main backbone in all three benchmarks.

It is not a clear conference paper yet. The linearization is known, as the authors say. The advance over a per-clip F-score is modest and acts only through prediction size. The explanation in the abstract has to be rewritten. The two scores that could limit the claims about trained models and cost are still missing after a response that had room for much larger analyses.

I do not go down to 3, because these defects concern framing and completeness and leave the main claim intact. I do not go up to 4, because the improvements are promises, and all three reviewers kept 3.5 after reading them.

No ethics review is needed.

### Conditions that would change the score

- **Up to 4:** both missing BALANCE scores are reported and the claims match them; the abstract, §5.3 and §6 state the corrected cause; and the G1 table, the matched-size result and the best constant size appear in the main text.
- **Down to 3:** BALANCE does not exceed CLIP-F on AffectGPT or with the short-answer prompt and the claims are not narrowed; or the present framing of the gain and its cause is kept; or further MiniCPM-o-2.6 runs remove the lead over CLIP-F on OV-MERD+ (now 0.94 [0.15, 1.76] from one run).
- **No effect:** more languages, further models, or experiments on another task.

---

## Working Inventory

Cells give the finding number and the transported severity. "disputed" marks a conflict between non-DA seats, "–" silence. The DA is not counted. Evidence anchors and confidences of the driving findings are in Part 2.

| SC | Statement | EIC | R1 | R2 | R3 | DA | Disposition |
|---|---|---|---|---|---|---|---|
| SC-1 | Gain over CLIP-F is a size effect; summary sections omit it | W1 Major | W2 Minor, disputed (severity) | W1 Major | – | M2 Major | SPLIT → R1 |
| SC-2 | Transferred comparison appears only in Appendix C.1 | W1 Major | W2 Minor, disputed (severity) | W1 Major | – | M2 Major | SPLIT → R1 |
| SC-3 | Separate effect of the shared rate is not measured | W1 Major | – | – | – | M2 Major | SINGLE-REVIEWER, DA-corroborated → S1 |
| SC-4 | "On par" at equal groups hides one loss and one win | – | W2 Minor | – | – | M2 Major | SINGLE-REVIEWER, DA-corroborated → S10 |
| SC-5 | The abstract's count-based cause is not isolated | W1, disputed (credits the sentence) | W1 Major | W1, disputed (calls it right) | – | M1 Major | SPLIT → R2 |
| SC-6 | Conclusion on tuned rates; offsets in Figure 4(c) and 4(f) not discussed | – | W1 Major | – | – | M1 Major | SINGLE-REVIEWER, DA-corroborated → R2 |
| SC-7 | BALANCE not scored on AffectGPT | W3 Minor, disputed (severity) | W4 Minor, disputed (severity) | W2 Major | W5 Minor, disputed (severity) | – | SPLIT → R3 |
| SC-8 | BALANCE not scored with the short-answer prompt | W3 Minor, disputed (severity) | W4 Minor, disputed (severity) | W2 Major | W5 Minor, disputed (severity) | – | SPLIT → R3 |
| SC-9 | No interval for AffectGPT-RL against CLIP-F | – | – | W2 Major | – | – | SINGLE-REVIEWER → R3 |
| SC-10 | "On par" with fine-tuned systems is too firm | W2 Minor | – | W3 Minor | – | – | CORROBORATED → S2 |
| SC-11 | Cost ratio missing from the main text | W2 Minor | – | W3 Minor | W5 Minor | – | CONSENSUS-3 → S2 |
| SC-12 | Second like-for-like comparison is feasible | – | – | W3 Minor | – | – | SINGLE-REVIEWER → S15 |
| SC-13 | Loss from a constant size given in the favourable unit | W4 Minor | W3 Minor | – | – | – | CORROBORATED → S3 |
| SC-14 | Best constant size not discussed | W4 Minor | W3 Minor | – | – | – | CORROBORATED → S3 |
| SC-15 | Words and groups give different answers; unit not defined | W5 Minor | – | – | W3 Minor | – | CORROBORATED → S4 |
| SC-16 | Group counts missing for CLIP-F (EIC, R3) and MBR (EIC); also asked in R1 Question 4 | W5 Minor | – | – | W3 Minor | – | CORROBORATED → S4 |
| SC-17 | BALANCE exceeds the references on OV-MERD+; best number is not the annotators' number | – | – | – | W3 Minor | – | SINGLE-REVIEWER → S4 |
| SC-18 | Main text hides that CLIP-F is a greedy search | W6 Minor | – | – | – | – | SINGLE-REVIEWER → S5 |
| SC-19 | Longest lists where precision is lowest; no guidance | W7 Minor | – | – | W4 Minor | – | CORROBORATED → S6 |
| SC-20 | Conditions for transfer to other tasks not named | W8 Minor | – | – | – | – | SINGLE-REVIEWER → S7 |
| SC-21 | Remainder after calibration not explained; also asked in R3 Question 4 | Minor Issue 1 | – | – | – | – | SINGLE-REVIEWER → S8 |
| SC-22 | Pair statistics have no table | Minor Issue 2 | – | – | – | – | SINGLE-REVIEWER → S19 |
| SC-23 | Parity with tuned voting fails per benchmark; EIC names MER2026-FG only, but Table 6 also shows a significant loss on MER2025-FG, as R1 says | Minor Issue 3 | W5 Minor | – | – | – | CORROBORATED → S9 |
| SC-24 | Significance for MiniCPM rests on one run | – | W6 Minor | – | – | – | SINGLE-REVIEWER → S11 |
| SC-25 | Averages include the tuning benchmark | – | W7 Minor | – | – | – | SINGLE-REVIEWER → S12 |
| SC-26 | Symmetric range of Proposition 3 not named in §3.4 | – | W8 Minor | – | – | – | SINGLE-REVIEWER → S13 |
| SC-27 | "Do not reveal this density" is not shown | – | W9 Minor | – | – | prose, Minor | SINGLE-REVIEWER → S14 |
| SC-28 | Group Top-k behaves oddly; no tuned group threshold | – | – | W4 Minor | – | – | SINGLE-REVIEWER → S16 |
| SC-29 | Single-observer explanation stated as fact | – | – | W5 Minor | W2 Minor | – | CORROBORATED → S17 |
| SC-30 | Main text omits how the references were made | – | – | W5 Minor | W2 Minor | – | CORROBORATED → S17 |
| SC-31 | Size gap depends on the annotation protocol; abstract or conclusion should say so | – | – | – | W2 Minor | – | SINGLE-REVIEWER → S17 |
| SC-32 | Set-valued prediction not discussed | – | – | W6 Minor | – | – | SINGLE-REVIEWER → S18 |
| SC-33 | Consequence of the restricted vocabulary not discussed | – | – | W7 Minor | – | – | SINGLE-REVIEWER → S18 |
| SC-34 | Evidence does not separate mixtures, alternatives and errors | W7, disputed (asks for the opposite statement) | – | S4, disputed (credits the statement) | W1 Minor | prose, Minor | SPLIT → S19 |
| SC-35 | Anchoring of annotators and harm to filmed people not named | – | – | – | W4 Minor | – | SINGLE-REVIEWER → S20 |
| SC-36 | Translated subtitles, English vocabulary and acting not named as limits | – | – | – | W6 Minor | – | SINGLE-REVIEWER → S21 |
| — | "Provably limited cost" drops its condition | – | – | – | – | prose, Minor | DA only, not counted → S22 |
| — | No gain over CLIP-F on single clips, stated only in Appendix C.2; also R3 Question 3 | – | – | – | – | prose, Minor | DA only, not counted → S23 |

Two unrated comments are recorded here only: agreement of the scorer with the official code (R1, Reproducibility) and a sentence in §4.1 that Agent-MER and MultiMER are reduced to their voting rules (R2, Detailed Comments).

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | del Coz, J. J. et al. (2009) "Learning Nondeterministic Classifiers" | Found in an index |
| R2 | 2 | Mortier, T. et al. (2021) "Efficient set-valued prediction in multi-class classification" | Found in an index |
| R3 | 1 | Aroyo, L. et al. (2015) "Truth Is a Lie: Crowd Truth and the Seven Myths of Human Annotation" doi:10.1609/aimag.v36i1.2564 | Found in an index |
| R3 | 2 | Larsen, J. T. et al. (2001) "Can people feel happy and sad at the same time?" doi:10.1037/0022-3514.81.4.684 | Found in an index |
| R3 | 3 | Barrett, L. F. et al. (2019) "Emotional Expressions Reconsidered: Challenges to Inferring Emotion From Human Facial Movements" doi:10.1177/1529100619832930 | Found in an index |
| R3 | 4 | Mohammad, S. M. (2022) "Ethics Sheet for Automatic Emotion Recognition and Sentiment Analysis" doi:10.1162/coli\_a\_00433 | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 32 of 32 findings from 5 reviewers: it marked 0 as contradicted, and 5 cannot be checked from the manuscript alone.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 1316: MBR (the initials before its parentheses do not spell it)
- Body, line 2023: MM (the initials before its parentheses do not spell it)
- Body, line 2682: MRAC (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 4 | Not defined | ACL | 1 |
| Body | 19 | Not defined | OV | 39 |
| Body | 19 | Defined after first use | MER | 27 |
| Body | 25 | Not defined | LLM | 15 |
| Body | 27 | Not defined | EW | 43 |
| Body | 37 | Not defined | MERD | 10 |
| Body | 120 | Not defined | MER25 | 20 |
| Body | 120 | Not defined | MER26 | 20 |
| Body | 339 | Not defined | BLEU | 2 |
| Body | 575 | Not defined | OVMER | 4 |
| Body | 591 | Not defined | LiN | 1 |
| Body | 860 | Not defined | FG | 7 |
| Body | 996 | Not defined | USC | 9 |
| Body | 1031 | Not defined | LIP | 34 |
| Body | 1183 | Not defined | LLaMA | 1 |
| Body | 1185 | Not defined | EmoX | 1 |
| Body | 1213 | Not defined | OPPO | 2 |
| Body | 1217 | Not defined | RL | 14 |
| Body | 1224 | Not defined | VEENA | 1 |
| Body | 1224 | Not defined | VL | 1 |
| Body | 1228 | Not defined | LAMR | 1 |
| Body | 1299 | Not defined | AUROC | 7 |
| Body | 1532 | Not defined | CLIP | 5 |
| Body | 2022 | Not defined | ACM | 8 |
| Body | 2143 | Not defined | NLP | 1 |
| Body | 2194 | Not defined | CVF | 1 |
| Body | 2194 | Not defined | IEEE | 1 |
| Body | 2267 | Defined again | ICML | 6 |
| Body | 2353 | Not defined | ECML | 1 |
| Body | 2354 | Not defined | PKDD | 1 |
| Body | 2377 | Defined again | ICML | 6 |
| Body | 2394 | Defined again | ICML | 6 |
| Body | 2423 | Defined again | ICLR | 4 |
| Body | 2480 | Defined again | ICLR | 4 |
| Body | 2529 | Not defined | MAGIC | 1 |
| Body | 2549 | Defined again | ICLR | 4 |
| Body | 2560 | Not defined | ZeroES | 1 |
| Body | 2618 | Not defined | GPT | 1 |
| Body | 2640 | Defined again | ICML | 6 |
| Body | 2663 | Defined again | ICML | 6 |
| Body | 2681 | Not defined | DCPM | 1 |
| Body | 3376 | Not defined | vLLM | 1 |
| Body | 3398 | Not defined | EWF | 1 |
| Body | 3579 | Not defined | GPU | 5 |
| Body | 3586 | Not defined | CPU | 2 |
