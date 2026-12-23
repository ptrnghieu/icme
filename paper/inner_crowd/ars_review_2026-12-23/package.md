# Editorial Decision Package

## Calibration Resolution

calibration_status: NOT_CALIBRATED

No closed profile artifact binds this panel to measured reviewer accuracy, so no score, severity or confidence below is a calibrated value.

## Review Panel Provenance

- **Typed artifact**: `provenance.json`, schema `review-panel-provenance/1.0`, rendered as supplied; this step did not replay its builder
- **Artifact SHA-256**: `7c859318c5aaa0bdb3093891a61db83266ffa241c2eab79408e236815edd2a71`
- **Panel ID**: `f1-arr-15e75ad-r1`
- **Contract**: `reviewer/reviewer_full/v2`, contract SHA-256 as recorded `d958bc2ade7d9d154954c33fd424766697a8b6ef664854800a3106d804ee7e5c` (the copy read here carries a `generated_at` field and has other raw bytes)
- **Normalized manifest SHA-256**: `f0848e01fb475e2425be798305bba2c1e93e0c2a95b83cbcff9e46bf3dc3329f`
- **Execution topology SHA-256**: `531cad8d4f49d42fc0bbf0bac6fba6ef61ed264d5c81090d90b6c4c4b8e2de17`
- **Fresh-context scope**: `within_panel_attempt_only` (says nothing about retries or earlier rounds)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | af01d0e205af11dcb | false | unknown | anthropic | unknown |
| R1 | methodology | model | a572265c77e716859 | false | unknown | anthropic | unknown |
| R2 | domain | model | a5f3d418444aa5778 | false | unknown | anthropic | unknown |
| R3 | perspective | model | a94e2932b9e1b43f4 | false | unknown | anthropic | unknown |
| DA | da | model | a78470a44f474646a | false | unknown | anthropic | unknown |

| Provenance axis | Status |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | unknown |
| Provider distinct | false |
| Human-reviewer distinct | false |

- **Provider**: all five seats were run by the same provider (`anthropic`). No human reviewer took part.
- **Binary independence claim**: Not computed. Role diversity proves only that the roles were separated.
- **Correlated-error disclosure**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.

## Sprint-Contract Mechanical Audit

**Binding check.** The five cards carry valid markers for the roles EIC, R1, R2, R3 and DA. All five name the same `target_review_id` (`f1-arr-15e75ad-r1`), context hash (`35f86b3a…`), resolved digest (`ddf1b4b6…`) and the same ten criterion ids in the same order. Every card reports an empty list of parallel conflicts. The criteria-aware synthesis can proceed.

**Role-scoped score matrix.** Only eligible seats are shown; the `not_assessed` values of ineligible seats are excluded.

| Dimension | Priority | Eligible seats and scores | Worst eligible score |
|---|---|---|---|
| D1 methodology_rigor | mandatory | R1: warn | warn |
| D2 domain_accuracy | mandatory | R2: warn | warn |
| D3 argumentative_coherence | mandatory | DA: warn; R1: warn | warn |
| D4 cross_disciplinary_relevance | high | R3: warn | warn |
| D5 writing_and_structure | normal | EIC: warn | warn |
| D6 venue_fit_and_contribution | mandatory | EIC: pass | pass |

**Failure conditions.**

| Condition | Severity | Quantifier | Evaluation | Fired |
|---|---|---|---|---|
| F1: any mandatory dimension has a fatal block | 95 | any | no block was given | false |
| F2: any mandatory dimension scores block | 90 | any | no block was given | false |
| F3: two or more mandatory dimensions score warn or worse | 70 | majority | D1 (1 of 1), D2 (1 of 1) and D3 (2 of 2) hold, D6 does not: three dimensions | true |
| F4: any high-priority dimension scores block | 60 | any | D4 is warn | false |
| F5: any dimension scores warn or worse | 40 | any | D1 to D5 are warn | true |
| F0: every dimension scores pass | 10 | all | five dimensions are warn | false |

F3 has the highest severity among the fired conditions and sets the decision. The DA card has no CRITICAL row.

dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=pass]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Mixed Feelings: Deciding How Many Emotions to Predict in Open-Vocabulary Multimodal Emotion Recognition" to ACL Rolling Review. Five role-separated seats reviewed it: a journal-fit reviewer (EIC), three reviewers for methodology (R1), domain (R2) and perspective (R3), and a Devil's Advocate (DA). Their provenance is reported above and is not a claim of independence. Sub-claims (SC) are listed in the Working Inventory.

### Decision: Major Revision

### Consensus Analysis

The denominator is always the four non-DA seats. Silence is not agreement.

#### Points of Agreement (Consensus)

- [CONSENSUS-4] §5.4 (p. 13) says that the clips stay the same when the vote threshold changes. With three votes, only 913 of the 1,931 clips are scored (Table 31, p. 37). The DA reports the same (major). — SC-16
- [CONSENSUS-3] The short-answer prompt has a latency for BALANCE but no EW-F for it (§4.4, p. 7; EIC, R1, R2; R3 silent). — SC-12
- [CONSENSUS-3] BALANCE can output only words of the scorer's mapping, and the paper does not present this as a limit of an open-vocabulary decoder (§3.4, p. 4; EIC, R2, R3; R1 silent). — SC-14
- [CONSENSUS-3] §1 (p. 2) states density in words, while the metric counts groups (EIC, R2, R3; R1 silent). — SC-15

#### Below the Consensus Bar (#1100)

- [CORROBORATED] EIC, R1 — The sentences that claim the guarantee omit its conditions. The DA reports the same. — SC-1
- [CORROBORATED] EIC, R1 — κ can be measured without labels and lies below one in all eight cases, which favours a rate below one. The DA reports the same. — SC-2
- [CORROBORATED] EIC, R3 — The main text does not say that 2,268 of 5,000 EmoS clips have no agreed emotion. — SC-8
- [CORROBORATED] EIC, R2 — The caption of Figure 1 does not name the rule behind panel (d). — SC-10
- [CORROBORATED] EIC, R2 — The nearest earlier system, Wan et al. (2026), is not described. — SC-11
- [CORROBORATED] EIC, R3 — The caption of Figure 2 does not say that CLIP-F scores highest on the example clip. — SC-17
- [CORROBORATED] EIC, R2 — The abstract claims parity without the cost. — SC-18
- [CORROBORATED] R1, R2 — BALANCE is missing for AffectGPT in Table 3. — SC-24
- [CORROBORATED] R2, R3 — The abstract speaks of what a person feels; the references record what observers perceive. — SC-31
- [CORROBORATED] R2, R3 — The premise that one label is rarely enough has no source. — SC-32
- [SINGLE-REVIEWER] R1 (major) — Table 6 states guaranteed shares for benchmarks that violate the premise of the guarantee. — SC-19
  - DA-corroborated (DA: major): the DA reports the same sub-claim. The DA is not an independent seat and does not change the count.
- [SINGLE-REVIEWER] R2 (minor) — The paper does not say how much of the transfer loss density explains. — SC-26
  - DA-corroborated (DA: major): the DA reports the same sub-claim. The DA is not an independent seat and does not change the count.
- [SINGLE-REVIEWER] EIC — Two numbers in the main text have no source in a table or appendix (SC-9); release and redistribution are only partly declared (SC-13).
- [SINGLE-REVIEWER] R1 — The contrast with CLIP-F also changes the weighting of answers (SC-20); thinning changes the scored pairs of clip and wheel (SC-21); the bootstrap treats clips of one series as independent (SC-22); the choice of temperature and min-p is undocumented (SC-23); the fallback rate of USC is missing (SC-25).
- [SINGLE-REVIEWER] R2 — Uncited or unstated relations: semantic entropy (SC-27), choosing the number of labels (SC-28), MBR and Raina and Gales (SC-29), the MER 2024 track (SC-30).
- [SINGLE-REVIEWER] R3 — Group counts are missing in Table 1 (SC-33); the language and the annotation procedure of the MER data are missing (SC-34); the five wheels are never named (SC-35); the rate is not linked to the harm that the paper names (SC-36); the proposed safeguard is worded too strongly (SC-37).

#### Points of Disagreement

- **Weight of the finding that λ = 1.25 does better on the printed scores (SC-3)**: EIC includes it in a major weakness; R1 rates it minor because it is hindsight on four benchmarks.
  - **Editor's Resolution**: R1's reading holds for this sub-claim. — The numbers are right: 1.25 has the higher mean (+0.31 and +0.25, Table 27), and its largest loss against a benchmark's own best rate (Table 1) is 1.2 and 1.1 points, against 2.1 and 1.65 for λ = 1. The DA's slightly different values come from Table 27 alone. But this rate is known only from the labels. The defect is that §5.4 (p. 14) prints the mean, without intervals, and omits the largest loss. The major weight belongs to the guarantee (SC-1, SC-2).
- **How to present λ = 1 (SC-4)**: EIC and R1 want a neutral default that the experiments support. R2 wants the choice for an unknown annotation protocol, not the default for OV-MER, because only EmoS-MELD speaks for it.
  - **Editor's Resolution**: Use "a neutral default for an unknown annotation protocol", and report the MER benchmarks and EmoS-MELD separately. — Table 27 supports R2: the rates 1.25 and 1.5 are above λ = 1 in all six MER pairs (once by only 0.01) and below it on EmoS-MELD with both backbones. Support from the experiments is therefore true of the four-benchmark average against lower rates, not of OV-MER as a whole. I do not require the paper to name the closed inventory as the cause. EmoS-MELD also differs in language, source and vote rule, as R2-W3 says itself.
- **Weight of the false "highest" claim (SC-5)**: EIC rates it major, R1 and R2 minor. R2 notes that the claim holds against every competing decoder in Table 1 and that the exception needs the whole test set.
  - **Editor's Resolution**: The correction is required; the comparisons themselves are not in doubt. — The paper calls the maximizer of J computable without labels (§3.4, p. 4) and gives no reason for leaving it out of Table 1. It is 0.22 and 0.37 points above BALANCE on EmoS-MELD (Table 6), without an interval. Against CLIP-F the intervals there include zero (Table 17). The abstract's sentence is thus wrong as worded, and it is the main empirical claim. R1 and R2 are right that the differences are small.
- **Weight of the account of the gain over CLIP-F (SC-6)**: R2 rates it major, EIC and R1 minor. All three agree on the numbers.
  - **Editor's Resolution**: Required as a correction of reporting, not as a refutation of the shared rate. — At equal groups the MER mean is 0.01, and one interval excludes zero against BALANCE (Table 24). The text gives only the mean of 0.3, although for equal words it reports the significant cases. R2's card overstates one thing: it does not mention that §5.3 (p. 11) already says that the advantage "comes mainly from the number of words it keeps". The tuned comparison favours the shared rate in all eight cases, six of them with intervals that exclude zero (Table 17).
- **Weight of the framing on page 1 (SC-7)**: R3 rates it major, EIC and R2 minor. The remedies agree.
  - **Editor's Resolution**: Required, at the size of a few sentences; the title can stay. — The Limitations and the Ethical Considerations (p. 15) state the point openly, so the limitation itself does not count against the paper. The abstract, §1 and the Conclusion omit it, although Tables 25 and 28 show that a predicted set is often a list of alternatives and that its size is unrelated to the reference. R3 also says that no EW-F result changes.

### Decision Rationale

The decision is the output of the panel contract. Condition F3 fires when two or more mandatory dimensions are at warn or worse, and three are. On methodology (D1), R1 finds the proofs and comparisons correct, but Table 6 prints guaranteed shares for benchmarks that violate the premise (R7), and several reporting gaps remain. On domain accuracy (D2), R2 finds neighbouring work uncited that changes how the contribution is positioned (S21, S22), and a wrong statement about the vote test (R6). On coherence (D3), R1 and the DA both find that the abstract claims more than the body supports (R1); the DA adds the claim of the highest score (R3). F3 outranks F5, so the outcome is not a minor revision. No seat gave a block, so F1, F2 and F4 did not fire and rejection is not at issue.

The seats disagreed about severity and wording and hardly about facts. The disputed numbers held when I recomputed them from the printed tables. I resolved the five splits by comparing the headline sentences with Tables 1, 6, 17, 24, 25 and 27.

What stands is also clear from the cards. The propositions are correct, every decoder uses the same answers, the gain over MBR excludes zero in all eight main cases, and the best rate follows annotation density in several tests.

All seven required items can be met by rewording and by rescoring stored predictions. None needs new data, new sampling or a new experiment. The proposals that go beyond the paper's own claims are marked `consider`.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The guarantee that justifies λ = 1 is claimed without its conditions, and the reported benchmarks do not meet them | EIC, R1, DA | text: Abstract, p. 1, "weighing the two equally has the best worst-case guarantee among fixed trade-offs"; table: Table 6, p. 20 | R1, R7 |
| R3 | The claim of the highest EW-F among label-free decoders fails on EmoS-MELD | EIC, R1, R2, DA | table: Table 6, p. 20, rows EW-F: λ = 1 minus J⋆, column EmoS (−0.22 and −0.37) | R3 |
| R4 | The test that isolates the shared rate is reported only as a mean that hides its split between benchmarks | EIC, R1, R2, DA | table: Table 24, p. 34, block with equal groups per wheel, row CLIP-F (β) | R4 |

## Part 2: Revision Roadmap

Rows follow source order (EIC, R1, R2, R3), not importance. No block manifest of the manuscript exists for this run, so no machine-readable roadmap file is emitted. "Minor list" marks a point from a seat's list of minor issues or its comments: it has no severity tag `[SEVERITY-SOURCE: letter-fallback]` and no confidence of its own `[CONFIDENCE-SOURCE: report-level]`.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | State both conditions of Proposition 2 (references that differ from the answers in density only; ranges of s and κ that are symmetric about one) in the Abstract (p. 1), contribution 2 (p. 2), the end of §2 (p. 3), §3.4 (p. 4) and the Conclusion (p. 14). Say in §3.4 that κ needs no labels, was 0.70–0.93 in all eight cases (Table 6, p. 20), and that Eq. 6 (p. 19) then favours a rate below one. | SC-1, SC-2 | major (EIC, R1, DA) | text: Abstract, p. 1, "weighing the two equally has the best worst-case guarantee among fixed trade-offs" | EIC 4 — recomputed from Eq. 6; R1 5 — core expertise; DA 4 — arithmetic on printed values | EIC-W1, R1-W2, DA-M1 | must_fix | section: Abstract, §1, §2, §3.4, Conclusion | claim_scope_unsupported: claim, worst-case guarantee |
| R2 | Rewrite the case for λ = 1 in §5.4 (p. 14). Report the three MER benchmarks separately from EmoS-MELD, say that the rates 1.25 and 1.5 are higher on the former and lower on the latter, and add to Table 27 (p. 36) their intervals and the largest loss of each rate. Call λ = 1 a neutral default for an unknown annotation protocol. In §4.1 (p. 5), describe EmoS-MELD by its fixed label inventory and its two-vote rule. | SC-3, SC-4 | major (EIC, R2, DA); minor (R1) | table: Table 27, p. 36, block EW-F relative to λ = 1; text: §5.4, p. 14, "Even in hindsight, the best single rate is only 0.3 points better on average" | EIC 4 — recomputed; R1 5 — recomputed; R2 4 — recomputed; DA 4 — arithmetic on printed values | EIC-W1, R1-W3, R2-W1, DA-M1 | must_fix | re_analysis: Table 27; wording in §4.1 and §5.4 | claim_scope_unsupported: claim, λ = 1 as default |
| R3 | Limit "highest EW-F among label-free decoders" in the Abstract (p. 1), §4.2 (p. 5) and the Conclusion (p. 14) to the three MER benchmarks and the average. Say that on EmoS-MELD BALANCE is level with CLIP-F and below the maximizer of J. Add that maximizer to the label-free block of Table 1 (p. 6), with intervals in Table 17 (p. 28), or give a reason for setting it apart. | SC-5 | major (EIC, DA); minor (R1, R2) | table: Table 6, p. 20, rows EW-F: λ = 1 minus J⋆, column EmoS (−0.22 and −0.37) | EIC 5, R1 5, R2 5, DA 5 — read directly from the tables | EIC-W2, R1-W4, R2-W11, DA-M2 | must_fix | re_analysis: one row in Tables 1 and 17; three sentences | claim_scope_unsupported: claim, highest label-free EW-F |
| R4 | In §5.3 (p. 11), report the comparison at equal groups by benchmark: 0.01 on average over the MER benchmarks, −0.66 [−1.18, −0.13] on MER2025-FG, and the positive mean from EmoS-MELD (Table 24, p. 34). Give the same account of the gain in §4.2 (p. 5–6). Rest the credit for the shared rate on the tuned comparison (Table 17, p. 28). Say in the Conclusion (p. 14) that most of the gain over CLIP-F comes from predicting more emotions. | SC-6 | major (R2, DA); minor (EIC, R1) | table: Table 24, p. 34, block with equal groups per wheel, row CLIP-F (β) | EIC 4, R1 4, R2 4, DA 5 — recomputed from the table | EIC-W3, R1-W5, R2-W2, DA-M3 | must_fix | section: §4.2, §5.3, Conclusion | evidence_gap_remains: claim, source of the gain over CLIP-F |
| R5 | Say in the Abstract (p. 1), after the two-emotion example in §1 (p. 1) and in the Conclusion (p. 14) that a predicted set may hold alternatives as well as emotions that occur together, and that its size follows the disagreement among the answers, not the number of emotions that the reference names. In §5.3 (p. 12), report how often the reference confirms both groups of a pair, for BALANCE and MBR on all four benchmarks (Table 25, p. 35). | SC-7 | major (R3); minor (EIC, R2) | text: §1, p. 1, "A nervous laugh can mix amusement with unease", against Limitations, p. 15, "alternatives and not emotions that occur together" | EIC 4 — metric analysis; R2 4 — affective computing; R3 4 — core expertise | EIC-W4, R2-W10, R3-W1 | must_fix | section: Abstract, §1, §5.3, Conclusion | interpretive_ambiguity_remains: claim, meaning of the predicted number |
| R6 | Correct the sentence on constant clips in §5.4 (p. 13) and the caption of Table 31 (p. 37). Score the three vote conditions on the pairs of clip and wheel that they share, or take the three-vote column out of the argument that ends in "Density alone is thus sufficient". The exclusion works per wheel, so shared pairs (R1) are stricter than the shared 913 clips (R2, DA). | SC-16 | minor (R1, R2); minor list (EIC, R3); major (DA) | text: §5.4, p. 13, "while the clips, the language, and the answers stay the same"; table: Table 31, p. 37, row Clips with a reference | R1 4 — exclusion rule simulated; R2 5 — direct comparison; EIC 4 and R3 3 `[CONFIDENCE-SOURCE: report-level]`; DA 4 — clip counts read directly | EIC minor list, R1-W6, R2-W4, R3 minor list, DA-M4 | must_fix | re_analysis: Table 31; one sentence in §5.4 | evidence_gap_remains: claim, effect of density alone |
| R7 | Say in §3.4 (p. 4) and in the caption of Table 6 (p. 20) that the guaranteed shares hold only for references generated by the density model, which needs s times the support of a group to be at most one. Print the attained share beside the guaranteed one: with λ = 1 it is at most 97.0, 99.1 and 98.7% on the MER benchmarks, against 99.9, 99.9 and 99.8% guaranteed (MiniCPM-o-2.6: 97.5, 99.6 and 98.0% against 99.9, 99.8 and 99.6%). Add to the Limitations (p. 14) that the premise fails on the dense benchmarks. | SC-19 | major (R1, DA) | table: Table 6, p. 20, row Guaranteed share (%), columns MER25, MER26 and OV | R1 5 — core expertise; DA 4 — arithmetic on printed values | R1-W1, DA-M1 | must_fix | re_analysis: one row in Table 6; wording in §3.4 and Limitations | claim_scope_unsupported: table, Table 6 |

Acceptance criteria:

- **R1** — **Acceptance criteria**: each of the five passages names both conditions, and §3.4 gives the measured range of κ and what Eq. 6 implies for it.
- **R2** — **Acceptance criteria**: §5.4 shows separate values for the MER benchmarks and EmoS-MELD, and Table 27 shows intervals and the largest loss for λ = 1, 1.25 and 1.5.
- **R3** — **Acceptance criteria**: no sentence claims the highest label-free score on EmoS-MELD, and the maximizer of J is in Table 1 or its absence is explained there.
- **R4** — **Acceptance criteria**: §5.3 prints the loss on MER2025-FG, and §4.2, §5.3 and the Conclusion name the same main source of the gain.
- **R5** — **Acceptance criteria**: a reader of the Abstract, §1 or the Conclusion alone learns that a long prediction can be a list of alternatives, and §5.3 gives the confirmed shares for both decoders.
- **R6** — **Acceptance criteria**: the text gives the number of scored clips for each threshold, and any statement about density alone rests on conditions with the same scored pairs.
- **R7** — **Acceptance criteria**: Table 6 shows attained next to guaranteed shares, and §3.4 no longer presents the guarantee as a fact about the four benchmarks.

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Optional, for §3.4 (p. 4), App. A.2 (p. 19–20) and Table 6 (p. 20): compute without labels which fixed rate has the best worst case when s alone is unknown, and add the other fixed rates to Table 6. For dense references, the unions of answers in Table 29 (p. 36) are a construction that exists. | SC-2, SC-19 | major (EIC, R1, DA) | text: Abstract, p. 1, "weighing the two equally has the best worst-case guarantee among fixed trade-offs"; table: Table 6, p. 20, row Guaranteed share (%) | EIC 4 — recomputed; R1 5 — core expertise; DA 4 — arithmetic | EIC-W1, R1-W1, R1-W2, DA-M1 | consider | re_analysis: Table 6, App. A.2 | evidence_gap_remains: claim, choice of the fixed rate |
| S2 | Say in §4.1 (p. 5) and the Limitations (p. 14) that 2,268 of the 5,000 EmoS clips (45%) have no emotion with two votes and are not scored. Recommend in §5.4 (p. 14) that this share be reported with the density. | SC-8 | minor (EIC, R3) | text: App. B.1, p. 22, "For 2,268 of the clips, no emotion is chosen by two annotators." | EIC 5 — stated in the appendix; R3 4 — core expertise | EIC-W5, R3-W3, R3-W8 | should_fix | sentence: §4.1, §5.4, Limitations | reporting_requirement_unmet: dataset, EmoS-MELD |
| S3 | Add a table or appendix source for the 27–61% of clips without a majority word (§4.2, p. 6) and the 4.5–5.6 words of the exact-word variant (§5.2, p. 10). | SC-9 | minor (EIC) | text: §4.2, p. 6, "On 27–61% of the clips, no word is named by half of the answers" | EIC 5 — full-text search | EIC-W6 | should_fix | re_analysis: one appendix table | reader_traceability_reduced: section, §4.2 and §5.2 |
| S4 | Name the rule behind Figure 1(a) and (d) (p. 1) in the caption: the count rule of Agent-MER, now stated only in App. D.5 (p. 32). Add that with BALANCE the best size moves only from 2.70 to 3.70 words (Table 23, p. 34). | SC-10 | minor (EIC, R2) | figure: Figure 1(d), p. 1 | EIC 5 — full-text search; R2 4 — figure compared with tables | EIC-W6, R2-W13 | should_fix | sentence: caption of Figure 1 | interpretive_ambiguity_remains: figure, Figure 1 |
| S5 | Describe Wan et al. (2026) in §2 (p. 2): its rule, whether its utility is per clip or over the corpus, whether it needs labels, and why it is not a baseline. Mention it where §1 (p. 2) states the gap. | SC-11 | minor (EIC, R2) | text: §2, p. 2, "although a recent challenge system selects its label set with EW-F in mind" | EIC 3 and R2 3 — cited paper not checkable from the PDF | EIC-W7, R2-W7 | should_fix | sentence: §1, §2 | interpretive_ambiguity_remains: claim, novelty of the formulation |
| S6 | Report the EW-F of BALANCE with the short-answer prompt in §4.4 (p. 7), next to 66.0 and 66.6 for CLIP-F, so that Figure 3(c) (p. 9) and Table 10 (p. 24) have a score for the system that they time. | SC-12 | minor (EIC, R1, R2) | text: §4.4, p. 7, "With this prompt, the frozen model scores 66.0 and 66.6" | EIC 4 — checked §4.4, Figure 3, Table 10; R1 5 and R2 5 — read off the paper | EIC-W8, R1-W9, R2-W12 | should_fix | re_analysis: §4.4, Table 10 | evidence_gap_remains: figure, Figure 3(c) |
| S7 | Add an availability paragraph to the main text; now only App. B.1 (p. 22) covers it. Say what is released and where, what is withheld and why (the sampled answers, also for EmoS-MELD), how to request the MER data, and on what basis the example clip of Figure 2 (p. 4) is shown. | SC-13 | minor (EIC) | text: App. B.1, p. 22, "only code and aggregate results are released with this paper" | EIC 4 — searched the PDF | EIC-W9; R3 asks the last point as Question 4 | should_fix | section: new paragraph, App. B.1 | reporting_requirement_unmet: manuscript, availability |
| S8 | Say in §3.4 (p. 4) and the Limitations (p. 14) that BALANCE can output only words of the official mapping and needs this mapping when it decodes. Give the coverage: 24.1% of the reference-word occurrences on MER2025-FG (Table 9, p. 22) and 7–17% of the sampled words (App. B.3, p. 23) are outside it. | SC-14 | minor (EIC, R2, R3) | text: §3.4, p. 4, "words that appear in the most answers and belong to the official mapping" | EIC 4 — follows from Algorithm 1; R2 5 — stated in the paper; R3 4 — core expertise | EIC-W10, R2-W9, R3-W6 | should_fix | sentence: §3.4, Limitations | claim_scope_unsupported: claim, open-vocabulary output |
| S9 | Give the density range of §1 (p. 2) also in groups per wheel: a factor of 2.2, not 4.8 (Table 5, p. 12). Name the unit of the ratio 0.64–1.62 in §3.4 (p. 4). | SC-15 | minor (R2, R3); minor list (EIC) | figure: Figure 1(d), p. 1 (R2); table: Table 28, p. 36, rows References and BALANCE (R3) | R2 4 — compared with tables; R3 5 — recomputed; EIC 4 `[CONFIDENCE-SOURCE: report-level]` | EIC minor list, R2-W13, R3-W4 | should_fix | sentence: §1, §3.4 | interpretive_ambiguity_remains: claim, spread of annotation density |
| S10 | Add to the caption of Figure 2 (p. 4) that CLIP-F has the best F-score on the example clip (0.49, against 0.43 for BALANCE and 0.36 for MBR; App. A.5, p. 21). | SC-17 | minor list (EIC, R3) | figure: Figure 2(d), p. 4 | EIC 4 and R3 3 `[CONFIDENCE-SOURCE: report-level]` | EIC minor list, R3 minor list | should_fix | sentence: caption of Figure 2 | interpretive_ambiguity_remains: figure, Figure 2 |
| S11 | Put the cost next to the parity claim in the Abstract (p. 1): 10.6 times the GPU time of AffectGPT-RL (§4.4, p. 7). | SC-18 | minor list (EIC, R2) | text: §4.4, p. 7, "10.6 times the GPU time and 2.9 times the latency" | EIC 4 and R2 4 `[CONFIDENCE-SOURCE: report-level]` | EIC comment, R2 minor list | should_fix | sentence: Abstract | interpretive_ambiguity_remains: claim, parity with trained systems |
| S12 | Run CLIP-F once with the weighting of Eq. 4 (p. 3), or say in §5.3 (p. 11) that Eq. 7 (p. 21) gives every answer the same weight while Eq. 4 weights an answer by the number of wheels it covers. | SC-20 | minor (R1) | table: Table 24, p. 34, block with equal groups per wheel, row CLIP-F (β) | R1 4 — effect not visible in the PDF | R1-W5 | should_fix | re_analysis: Table 24 | evidence_gap_remains: claim, effect of the shared rate |
| S13 | Say in §5.4 (p. 13) that thinning also changes what is scored, and score Table 30 (p. 37) on shared pairs of clip and wheel. Measure s on scored references (App. A.2, p. 20). R1 is right here: App. A.1 (p. 18) drops a clip from every wheel on which its reference has no group, and a mean of 0.72 groups at k = 1 leaves 28% of the pairs unscored. DA-M4 and R3-S2 call the clips fixed, which holds for the clips but not for the scored pairs. | SC-21 | minor (R1) | table: Table 31, p. 37, row Clips with a reference; the card also uses Table 30, p. 37, row Groups, k = 1 | R1 4 — exclusion rule simulated | R1-W6 | should_fix | re_analysis: Table 30, App. A.2 | evidence_gap_remains: claim, effect of density |
| S14 | In App. C.6 (p. 26–27), resample by dialogue on EmoS-MELD and by source elsewhere if the file names allow it, or state that clips are treated as independent. The intervals that barely exclude zero are at risk (§4.3, p. 7; App. C.7, p. 27). | SC-22 | minor (R1) | absence: App. C.6 — expected a statement on clips that share a film, episode or speaker | R1 4 — size not visible in the PDF | R1-W7 | should_fix | re_analysis: Tables 17 and 18 | method_reproducibility_unresolved: section, App. C.6 |
| S15 | List in App. B.2 (p. 22) the values tried for temperature and min-p, the criterion, and the decoder whose score decided. | SC-23 | minor (R1) | absence: App. B.2 — expected the values tried and the score that decided | R1 5 — full-text search | R1-W8 | should_fix | sentence: App. B.2 | method_reproducibility_unresolved: section, App. B.2 |
| S16 | Fill the empty BALANCE cell for AffectGPT in Table 3 (p. 8), or give the reason in the Limitations (p. 15), which mention the gap without one. | SC-24 | minor (R1, R2) | table: Table 3, p. 8, row AffectGPT, column BALANCE | R1 5 and R2 5 — read off the paper | R1-W9, R2-W12; EIC asks it as Question 4 | should_fix | re_analysis: Table 3 | evidence_gap_remains: table, Table 3 |
| S17 | Give in App. B.3 (p. 23) the share of clips on which USC falls back to the first description, for each benchmark and backbone. | SC-25 | minor (R1) | text: App. B.3, p. 23, "the first description is used when no valid choice can be parsed or the prompt is too long" | R1 4 — searched for a count | R1-W10; R2 asks it as Question 6 | should_fix | re_analysis: App. B.3 | evidence_gap_remains: table, USC rows of Table 1 |
| S18 | Optional, for §5.4 (p. 12–14): test the fixed rates on references that are sparse but free-form. This separates sparsity from the closed inventory of EmoS-MELD. | SC-4 | major (R2) | table: Table 27, p. 36, read with Table 9, p. 22, and Tables 30 and 31, p. 37 | R2 4 — benchmark construction | R2-W1 | consider | new_data: a further test set | evidence_gap_remains: claim, λ = 1 with sparse references |
| S19 | Optional, for Table 1 (p. 6): add CLIP-F with one fixed β above 1 for all benchmarks as a label-free baseline, so that a shared and a per-clip rate compete with the same freedom. | SC-6 | major (R2, DA) | table: Table 24, p. 34, block with equal groups per wheel, row CLIP-F (β) | R2 4 — recomputed; DA 5 — recomputed | R2-W2, DA-M3 | consider | re_analysis: Table 1 | evidence_gap_remains: claim, effect of the shared rate |
| S20 | Say in §5.4 (p. 13–14) how much density explains. At about the density of EmoS-MELD, thinned references reproduce a little over half of the change in the effect of λ = 2 and less than a fifth of the loss (Tables 30 and 31, p. 37). Name the other candidates: inventory, language, vote rule, and references that started from merged system outputs (App. B.1, p. 22). Word the last sentence of the Abstract (p. 1) to match. | SC-26 | minor (R2); major (DA) | table: Table 30, p. 37, row Words, k = 2 | R2 4 — recomputed; DA 4 — harm interpolated | R2-W3, DA-M4 | should_fix | section: §5.4, Abstract | claim_scope_unsupported: claim, density and transfer |
| S21 | Cite work on semantic entropy in §2 (p. 2) or §5.1 (p. 8–10), and say what differs: fixed classes made by people, and a test against emotion references. | SC-27 | minor (R2) | absence: §2 and §5.1 — expected work that measures the agreement of sampled answers by meaning | R2 4 — uncertainty estimation | R2-W5 | should_fix | sentence: §2, §5.1 | interpretive_ambiguity_remains: section, §5.1 |
| S22 | Cite work on how many labels to output in §2 (p. 2) and §5.4 (p. 13): set-valued prediction, label cardinality, and keyphrase generation of variable length. This is the gap that R2's warn on D2 names. R3 recommends one of the same works for wording. | SC-28 | minor (R2) | absence: §2 and §5.4 — expected work on choosing the number of labels to output | R2 4 — multi-label prediction | R2-W6 | should_fix | sentence: §2, §5.4 | claim_scope_unsupported: claim, novelty of the question |
| S23 | State in §3.5 (p. 4) that BALANCE is MBR decoding with the utility ½(P + R) over a larger hypothesis space, and how it differs from Raina and Gales (2023). A small table of hypothesis space, utility and labels needed would do. | SC-29 | minor (R2) | text: §2, p. 2, "although a recent challenge system selects its label set with EW-F in mind"; the card names §3.5 for this part | R2 3 — partly from memory | R2-W7 | should_fix | section: §3.5 | interpretive_ambiguity_remains: claim, novelty of the decoder |
| S24 | Check in §2 (p. 2) the open-vocabulary track of MER 2024. By R2's recollection it ranked systems by the mean of set-level precision and recall, which is ½(P + R). I cannot verify this from the PDF. If it holds, cite the track and state the link. | SC-30 | minor (R2) | text: §2, p. 2, "OV-MER was introduced together with an evaluation based on emotion wheels" | R2 4 — from memory | R2-W8 | should_fix | sentence: §2 | interpretive_ambiguity_remains: claim, origin of the objective |
| S25 | Write in the Abstract (p. 1) about emotions that observers perceive, and define the reference in §3.1 (p. 3) as observers' perception of a character. Now only p. 15 says so. | SC-31 | minor (R2, R3) | text: Abstract, p. 1, "saying too little overlooks part of what a person feels" | R2 4 — affective computing; R3 5 — core expertise | R2-W10, R3-W2 | should_fix | sentence: Abstract, §3.1 | claim_scope_unsupported: claim, felt emotion |
| S26 | Support the premise in the Abstract and §1 (p. 1) that one label is rarely enough with work on mixed emotions, and soften it. R3 calculates from Table 31 (p. 37) that one EmoS-MELD annotator chose about 1.5 categories per scored clip, while three together chose 2.6. | SC-32 | minor (R2, R3) | text: Abstract, p. 1, "Human emotions are expressed and perceived in ways that a single label rarely captures in full." | R2 4 — emotion annotation; R3 4 — core expertise | R2-W10, R3-W3 | should_fix | sentence: Abstract, §1 | claim_scope_unsupported: claim, opening premise |
| S27 | Optional, for §5.3 (p. 12) and Table 31 (p. 37): count how many of the groups that BALANCE adds to the MBR answer were chosen by exactly one annotator. | SC-7 | major (R3) | text: Limitations, p. 15, "alternatives and not emotions that occur together"; the card uses Table 31, p. 37, for this part | R3 4 — core expertise | R3-W1 | consider | re_analysis: Table 31 | evidence_gap_remains: claim, meaning of the added emotions |
| S28 | Add groups per prediction and per reference to Table 1 (p. 6), and state in §5.4 (p. 13) that on EmoS-MELD BALANCE names 2.2 times as many groups as the reference (Table 28, p. 36). | SC-33 | minor (R3) | table: Table 28, p. 36, rows References and BALANCE | R3 5 — recomputed | R3-W4 | should_fix | sentence: Table 1, §5.4 | interpretive_ambiguity_remains: table, Table 1 |
| S29 | Extend Table 9 or App. B.1 (p. 22) by the spoken language and the label language of the MER benchmarks, and by the starting list, the number of annotators and the agreement rule of OV-MERD+. | SC-34 | minor (R3) | absence: §4.1 and App. B.1 — expected the language of the MER benchmarks and the annotation procedure of OV-MERD+ | R3 4 — confirmed by text search | R3-W5 | should_fix | section: App. B.1, Table 9 | reporting_requirement_unmet: dataset, MER benchmarks |
| S30 | Name the five wheels, their origin and their level-1 groups in App. A.1 (p. 18), and gloss "wheel" and "group" in §1 (p. 1). | SC-35 | minor (R3) | absence: App. A.1 and Figure 8 — expected the names, the origin and the groups of the five wheels | R3 4 — core expertise | R3-W6 | should_fix | section: App. A.1, §1 | method_reproducibility_unresolved: section, App. A.1 |
| S31 | Say in §3.4 (p. 4) that "safest" refers to the score. Add to the Ethical Considerations (p. 15) that a lower rate fits uses in which a false attribution costs more; Tables 26 and 27 (p. 35–36) give its price. | SC-36 | minor (R3) | text: §3.4, p. 4, "Equal weights are the safest fixed choice" | R3 4 — advisory experience | R3-W7 | should_fix | sentence: §3.4, Ethical Considerations | interpretive_ambiguity_remains: claim, safest choice |
| S32 | Weaken "identifies clips on which predictions are unreliable" in the Ethical Considerations (p. 15), and give the range of the correlation over the benchmarks, −0.13 to −0.46 (Table 19, p. 29). If the safeguard stays, show the entropy of the removed EmoS clips. | SC-37 | minor (R3) | text: Ethical Considerations, p. 15, "identifies clips on which predictions are unreliable" | R3 4 — read from Table 19 and §5.1 | R3-W8 | should_fix | sentence: Ethical Considerations | claim_scope_unsupported: claim, disagreement as a safeguard |
| S33 | Small corrections. EIC: say which run gives 68.0 for AffectGPT-RL (§4.4, p. 7). R1: a measure of spread in Table 10 (p. 24); the bootstrap type and the averaging in App. C.6 (p. 27); whether label-informed values are selected per run (Table 1, p. 6); the unprinted intervals of §4.2 (p. 6) and App. C.4 (p. 26); revisions of the Qwen models (App. B.2, p. 22). On the last point, EIC and R2 write that model revisions are given; App. B.2 prints one only for MiniCPM-o-2.6, so R1 is right. R2: the attribution to Wang et al. (2023) (§1, p. 2); MBR's extra call is the added greedy answer (§4.4, p. 7); the MER2025 ranking rule (§4.1, p. 5); the wording on MELD (App. B.1, p. 22). R3: "synonyms" for words that share a group (§5.3, p. 11; Figure 8, p. 18); a gloss of "annotation density" in the Abstract (p. 1). | — | minor list (EIC, R1, R2, R3) | text: App. B.2, p. 22, "MiniCPM-o-2.6 (revision cf0b69a" | EIC 4, R1 4, R2 4, R3 3 `[CONFIDENCE-SOURCE: report-level]` | minor lists of EIC, R1, R2 and R3 | should_fix | sentence: the places named | editorial_conformance_unmet: manuscript, small corrections |

### Source-Traceability Checklist

This list keeps source order and is not a work order.

- [ ] R1 — obligation `must_fix`: conditions of Proposition 2 and measured κ
- [ ] R2 — obligation `must_fix`: case for λ = 1, MER benchmarks and EmoS-MELD apart
- [ ] R3 — obligation `must_fix`: claim of the highest label-free EW-F
- [ ] R4 — obligation `must_fix`: comparison at equal groups and source of the gain
- [ ] R5 — obligation `must_fix`: meaning of the predicted set in the front matter
- [ ] R6 — obligation `must_fix`: scored clips in the vote test
- [ ] R7 — obligation `must_fix`: guaranteed and attained shares in Table 6
- [ ] S1 — obligation `consider`: best rate when only s is unknown
- [ ] S2 — obligation `should_fix`: share of clips without an agreed emotion
- [ ] S3 — obligation `should_fix`: source of two numbers
- [ ] S4 — obligation `should_fix`: rule in the caption of Figure 1
- [ ] S5 — obligation `should_fix`: description of Wan et al. (2026)
- [ ] S6 — obligation `should_fix`: BALANCE with the short-answer prompt
- [ ] S7 — obligation `should_fix`: availability paragraph
- [ ] S8 — obligation `should_fix`: output limited to mapped words
- [ ] S9 — obligation `should_fix`: unit of density
- [ ] S10 — obligation `should_fix`: caption of Figure 2
- [ ] S11 — obligation `should_fix`: cost in the Abstract
- [ ] S12 — obligation `should_fix`: weighting of answers in CLIP-F
- [ ] S13 — obligation `should_fix`: scored pairs under thinning
- [ ] S14 — obligation `should_fix`: dependence between clips
- [ ] S15 — obligation `should_fix`: choice of temperature and min-p
- [ ] S16 — obligation `should_fix`: BALANCE on AffectGPT
- [ ] S17 — obligation `should_fix`: fallback rate of USC
- [ ] S18 — obligation `consider`: sparse free-form test set
- [ ] S19 — obligation `consider`: CLIP-F with one fixed β
- [ ] S20 — obligation `should_fix`: share explained by density
- [ ] S21 — obligation `should_fix`: semantic entropy
- [ ] S22 — obligation `should_fix`: work on the number of labels
- [ ] S23 — obligation `should_fix`: relation to MBR and to Raina and Gales
- [ ] S24 — obligation `should_fix`: MER 2024 track
- [ ] S25 — obligation `should_fix`: perceived, not felt, emotion
- [ ] S26 — obligation `should_fix`: source for the premise
- [ ] S27 — obligation `consider`: added groups against single votes
- [ ] S28 — obligation `should_fix`: groups in Table 1
- [ ] S29 — obligation `should_fix`: language and annotation of the MER data
- [ ] S30 — obligation `should_fix`: names and groups of the wheels
- [ ] S31 — obligation `should_fix`: rate and harm
- [ ] S32 — obligation `should_fix`: wording of the safeguard
- [ ] S33 — obligation `should_fix`: small corrections

### Response Letter Template

Please answer every item R1–R7 and S1–S33 in the format of `templates/revision_response_template.md`: the transport ref, your decision (`will_address`, `wont_address` or `not_on_point`), the change with its new section and page, and a reason for every item that you decline. A declined item stays visible as unresolved.

Please also answer five questions of the seats, because the answers can change a score:

1. When was λ = 1 fixed, relative to the first EW-F results on the four benchmarks and to the preliminary comparisons on 800 EmoS clips? (EIC)
2. Which rule do Wan et al. (2026) use, per clip or over the corpus, and with or without labels? (EIC, R2)
3. Which decoder's score decided temperature and min-p? (R1)
4. What does CLIP-F score with one fixed β above 1 on all benchmarks? (R2)
5. Do the references of OV-MERD+ rest on outputs of models related to the tested ones? (R3)

## Part 3: Reviewer Report Summary (Appendix)

The cards contain dimension scores and findings but no editorial verdict. The ARR overall score of each seat stands in the place of a recommendation. It had no part in the decision.

### Journal-Fit Review Report Summary
- Recommendation: ARR overall 3 (Findings) | Confidence: 4
- Dimensions: D5 warn, D6 pass
- Key Point: The study is careful and fits the venue, but two headline claims, the worst-case guarantee and the highest score on all four benchmarks, are wider than their support.

### Reviewer 1 (Methodology) Summary
- Recommendation: ARR overall 3.5 (borderline conference) | Confidence: 4
- Dimensions: D1 warn, D3 warn
- Key Point: The proofs are correct and the comparisons are fair; the weak step leads from the theory to the benchmarks, which violate the premise of Proposition 2. All eight arithmetic receipts are consistent.

### Reviewer 2 (Domain) Summary
- Recommendation: ARR overall 3 (Findings) | Confidence: 4
- Dimensions: D2 warn
- Key Point: Both the empirical case for λ = 1 and the average advantage of the shared rate at equal group counts come from EmoS-MELD, and several neighbouring lines of work are not cited.

### Reviewer 3 (Perspective) Summary
- Recommendation: ARR overall 3.5 (borderline conference) | Confidence: 3
- Dimensions: D4 warn
- Key Point: Page 1 presents a predicted set as mixed feelings, while the results show that it is often a list of alternatives; the dependence of the number of labels on the annotation is the finding that matters outside NLP.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Dimensions: D3 warn; no CRITICAL row, four MAJOR rows
- Key Challenge: The arithmetic mean tolerates lower precision and so returns larger sets on benchmarks that are mostly dense; this accounts for the lead over CLIP-F without either proposition.
- Points that only the DA raises, reported here for the authors and not counted: the main text omits that the expected gain on a clip hardly predicts the actual one (Spearman 0.04 to 0.24, Table 21, p. 31); with the main backbone, the per-clip gain over MBR has an interval above zero only on MER2025-FG, the benchmark on which the settings were fixed (Table 16, p. 27); references that started from merged system outputs may favour a decoder that merges outputs (App. B.1, p. 22); the abstract states the 16 answers of BALANCE but not that most trained systems in Table 2 (p. 8) give one.

## Part 4: ARR Meta-Review

This part is advisory. The mechanical decision above follows the panel contract, and the ARR score below is a separate judgement on ARR's own scale. There was no author response and no reviewer discussion in this round.

| Field | EIC | R1 | R2 | R3 |
|---|---|---|---|---|
| Reviewer confidence | 4 | 4 | 4 | 3 |
| Soundness | 3.5 | 3.5 | 3.5 | 3.5 |
| Excitement | 3 | 3 | 3 | 3.5 |
| Overall assessment | 3 | 3.5 | 3 | 3.5 |
| Reproducibility | 4 | 4 | 4 | 4 |
| Datasets | 1 | 1 | 1 | 1 |
| Software | 3 | 3 | 3 | 3 |
| Needs ethics review | No | No | No | No |

### Metareview

The paper asks how many emotion words a system should output for a clip when there is no fixed label set. It shows that under the standard metric, EW-F, the best decisions use one trade-off between precision and recall for all clips. It sets this trade-off to equal weights and applies it to 16 sampled answers of a frozen model. The decoder needs no training and raises Qwen2.5-Omni-7B on OV-MERD+ from 61.75 to 70.07.

The reviewers agree on soundness (3.5 each), and I follow them. The proofs were checked and are correct. All decoders use the same answers, differences have paired intervals, competitors get their best hyperparameters, and sizes are matched. The reviewers' recomputations found no wrong table entry.

The main weakness is that the headline claims more than the body shows, in four places. The worst-case guarantee is stated without its conditions, and the dense benchmarks violate its premise. The highest label-free score does not hold on EmoS-MELD. The advantage of the shared rate over a per-clip objective averages 0.01 points on the three MER benchmarks when the number of groups is equal. Page 1 suggests mixed feelings where a prediction is often a list of alternatives. The paper reports most of these facts itself, in its tables or its Limitations. The authors should be credited for that, but the abstract and the Conclusion have to agree with them.

The strengths outweigh the weaknesses. The corrections are local, they need no new data, and the main results survive them. They do, however, reduce what is distinctive about the theory: the measured κ does not single out equal weights, and most of the gain over the closest decoder comes from predicting more emotions. What remains is a strong, simple decoder and a useful analysis of annotation density.

### Summary of Reasons to Publish

- **A decision that matters.** Decoding alone gains 8.3 points on OV-MERD+ with a frozen model; the best trained system in Table 2 is 0.6 points higher (EIC).
- **Correct theory, honestly attributed.** The shared trade-off is proved, and earlier linearizations are credited where they are used (EIC, R1, R2).
- **A fair evaluation.** The same answers for all decoders, strong and simple baselines, tuned competitors as upper bounds, comparisons at equal size, and two model families. The gain over MBR excludes zero on all four benchmarks with both (EIC, R1, R2).
- **Annotation density.** The best rate follows the density of the references in several tests, and the paper turns this into reporting advice that others can use (EIC, R1, R3).
- **Groups instead of words.** Support for a group separates correct from incorrect candidates far better than support for a word, which bears on ensembles that still vote on words (R2).
- **Candour.** The Limitations and the ethics section are specific, include results against the method, and tell users how to read a long prediction (all four reviewers).

### Summary of Suggested Revisions

In order of weight:

1. State both conditions of the guarantee wherever it is claimed, report that κ was below one in every case, and mark the shares in Table 6 as properties of the density model, with the attained shares beside them (R1, R7).
2. Correct the claim of the highest label-free EW-F and add the maximizer of J to Table 1 (R3).
3. Give one account of the gain over CLIP-F, with the equal-group result for each benchmark, including the significant loss on MER2025-FG (R4).
4. Report the evidence on λ separately for the MER benchmarks and EmoS-MELD, and call λ = 1 a neutral default for an unknown annotation protocol (R2).
5. Say in the abstract, the introduction and the Conclusion that a prediction may list alternatives (R5), and speak of perceived emotion (S25).
6. Correct the statement on the vote test (R6), and say how much of the transfer loss density explains (S20).
7. Complete the positioning: Wan et al. (2026), work on choosing the number of labels, semantic entropy, and the relation to MBR decoding (S5, S21–S23).
8. Fill the cheap gaps: BALANCE with the short-answer prompt and on AffectGPT, the choice of the sampling settings, the 45% of EmoS clips without an agreed emotion, and the limit to mapped words (S6, S16, S15, S2, S8).

### Overall Assessment

**3 = Findings.** The paper is sound and reproducible, its main results hold, and the needed corrections can be made in a revision without new experiments. This meets what ARR expects of a Findings paper.

I do not go to 3.5. A conference paper should be distinguished in some respect and have no other issues. The two ideas that would distinguish this one are those that the reviews narrow. The guarantee does not describe the benchmarks, and its constant does not follow from the measured quantities. The shared rate has little measured effect beyond set size at the proposed setting. The density analysis is the strongest candidate, but density explains only part of the transfer loss. R1 and R3 lean higher because the evaluation is broad and candid. I agree with that reading and take it as the reason for a clear 3.

I do not go to 2.5 or below. No reviewer found a main result that fails, all four rate soundness at 3.5, and none asks for new data as a condition.

### Conditions that would change the score

- **To 3.5**: the abstract, contribution list, §3.4, §4.2, §5.3, §5.4 and the Conclusion are corrected as in R1–R7, so that the headline rests on the decoder's gain and on the density result, and the positioning is completed.
- **To 4**: in addition, one result that restores a distinguishing claim. Examples from the reviews are a label-free way to set the rate that improves on λ = 1 (R2), evidence with sparse free-form references that equal weights are needed within OV-MER (R2), or the shared trade-off or the density effect on one other set-valued task (EIC). These are options and not requirements.
- **To 2.5 or lower**: λ = 1 turns out to have been chosen after EW-F was seen on the evaluation benchmarks (EIC); temperature and min-p were chosen by BALANCE's own score and the ranking changes at the rejected settings (R1); Wan et al. (2026) already select label sets by an expected benchmark-level score without labels (EIC, R2); CLIP-F with one fixed β matches BALANCE (R2); intervals resampled by source no longer exclude zero against MBR (R1); or the references of OV-MERD+ rest on outputs of models related to the tested ones (R3).

## Working Inventory

Each cell gives the finding, the position and the transported severity. "—" means not mentioned. "list" marks a minor issue or comment without a severity tag `[SEVERITY-SOURCE: letter-fallback]`. A DA cell is never counted. Seat strengths and questions are not positions.

| SC | Sub-claim | EIC | R1 | R2 | R3 | DA | Disposition | Item |
|---|---|---|---|---|---|---|---|---|
| SC-1 | The headline sentences omit the conditions of Proposition 2 | W1 raised, major | W2 corroborated, major | — | — | M1, major | CORROBORATED | R1 |
| SC-2 | κ needs no labels, is below one in all eight cases, and then favours a rate below one | W1 raised, major | W2 corroborated, major | — | — | M1, major | CORROBORATED | R1, S1 |
| SC-3 | λ = 1.25 has the better mean and the smaller largest loss; the text gives only the mean, without intervals | W1 raised, major | W3 disputed (severity), minor | — | — | M1, major | SPLIT | R2 |
| SC-4 | The case for λ = 1 rests on EmoS-MELD; it is not the default for OV-MER | W1 disputed (remedy), major | W2 disputed (remedy), major | W1 raised, major | — | — | SPLIT | R2, S18 |
| SC-5 | BALANCE is not the highest label-free decoder on EmoS-MELD; the maximizer of J is missing in Table 1 | W2 raised, major | W4 disputed (severity), minor | W11 disputed (severity), minor | — | M2, major | SPLIT | R3 |
| SC-6 | The gain over CLIP-F at equal groups comes from EmoS-MELD; the loss on MER2025-FG and one consistent account are missing | W3 raised, minor | W5 corroborated, minor | W2 disputed (severity), major | — | M3, major | SPLIT | R4, S19 |
| SC-7 | The front matter does not say that a set may hold alternatives and that its size follows disagreement | W4 raised, minor | — | W10 corroborated, minor | W1 disputed (severity), major | text only, no row | SPLIT | R5, S27 |
| SC-8 | 45% of the EmoS clips have no agreed emotion; the main text does not say so | W5 raised, minor | — | — | W3 and W8 corroborated, minor | — | CORROBORATED | S2 |
| SC-9 | Two numbers in the main text have no source | W6 raised, minor | — | — | — | — | SINGLE-REVIEWER | S3 |
| SC-10 | The caption of Figure 1 does not name the Agent-MER rule | W6 raised, minor | — | W13 corroborated, minor | — | — | CORROBORATED | S4 |
| SC-11 | Wan et al. (2026) is not described | W7 raised, minor | — | W7 corroborated, minor | — | text only, no row | CORROBORATED | S5 |
| SC-12 | No EW-F of BALANCE with the short-answer prompt | W8 raised, minor | W9 corroborated, minor | W12 corroborated, minor | — | text only, no row | CONSENSUS-3 | S6 |
| SC-13 | Release, access and the basis for the example clip are only partly declared | W9 raised, minor | — | — | — | — | SINGLE-REVIEWER | S7 |
| SC-14 | The output is limited to words of the scorer's mapping | W10 raised, minor | — | W9 corroborated, minor | W6 corroborated, minor | — | CONSENSUS-3 | S8 |
| SC-15 | Density is introduced in words, while the metric counts groups | list, raised | — | W13 corroborated, minor | W4 corroborated, minor | — | CONSENSUS-3 | S9 |
| SC-16 | The three-vote condition scores 913 of 1,931 clips, not the same clips | list, raised | W6 corroborated, minor | W4 corroborated, minor | list, corroborated | M4, major | CONSENSUS-4 | R6 |
| SC-17 | The caption of Figure 2 does not say that CLIP-F scores highest on the example clip | list, raised | — | — | list, corroborated | text only, no row | CORROBORATED | S10 |
| SC-18 | The abstract claims parity without the cost | list, raised | — | list, corroborated | — | — | CORROBORATED | S11 |
| SC-19 | Guaranteed shares are printed for benchmarks that violate the premise | — | W1 raised, major | — | — | M1, major | SINGLE-REVIEWER, DA-corroborated | R7, S1 |
| SC-20 | The contrast with CLIP-F also changes the weighting of answers | — | W5 raised, minor | — | — | — | SINGLE-REVIEWER | S12 |
| SC-21 | Thinning changes the scored pairs; s is not measured on scored references | — | W6 raised, minor | — | — | — | SINGLE-REVIEWER | S13 |
| SC-22 | The bootstrap treats clips of one series as independent | — | W7 raised, minor | — | — | — | SINGLE-REVIEWER | S14 |
| SC-23 | The choice of temperature and min-p is not documented | — | W8 raised, minor | — | — | — | SINGLE-REVIEWER | S15 |
| SC-24 | BALANCE is missing for AffectGPT in Table 3 | — | W9 raised, minor | W12 corroborated, minor | — | text only, no row | CORROBORATED | S16 |
| SC-25 | The fallback rate of USC is not reported | — | W10 raised, minor | — | — | — | SINGLE-REVIEWER | S17 |
| SC-26 | How much of the transfer loss density explains is left open | — | — | W3 raised, minor | — | M4, major | SINGLE-REVIEWER, DA-corroborated | S20 |
| SC-27 | Semantic entropy is not mentioned | — | — | W5 raised, minor | — | — | SINGLE-REVIEWER | S21 |
| SC-28 | Work on how many labels to output is not cited | — | — | W6 raised, minor | — | — | SINGLE-REVIEWER | S22 |
| SC-29 | The relation to MBR and to Raina and Gales is not stated | — | — | W7 raised, minor | — | — | SINGLE-REVIEWER | S23 |
| SC-30 | The MER 2024 track may already have used the same objective | — | — | W8 raised, minor | — | — | SINGLE-REVIEWER | S24 |
| SC-31 | The abstract speaks of felt, the references record perceived emotion | — | — | W10 raised, minor | W2 corroborated, minor | text only, no row | CORROBORATED | S25 |
| SC-32 | The premise that one label is rarely enough has no source | — | — | W10 raised, minor | W3 corroborated, minor | — | CORROBORATED | S26 |
| SC-33 | Table 1 suggests too few emotions, while the group counts show too many on two benchmarks | — | — | — | W4 raised, minor | — | SINGLE-REVIEWER | S28 |
| SC-34 | The language of the MER data and the annotation of OV-MERD+ are missing | — | — | — | W5 raised, minor | — | SINGLE-REVIEWER | S29 |
| SC-35 | The five wheels are never named | — | — | — | W6 raised, minor | — | SINGLE-REVIEWER | S30 |
| SC-36 | "Safest" refers to the score, while the harm lies on one side | — | — | — | W7 raised, minor | text only, no row | SINGLE-REVIEWER | S31 |
| SC-37 | The safeguard is weaker than its wording and untested where it matters most | — | — | — | W8 raised, minor | — | SINGLE-REVIEWER | S32 |

---

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Kuhn, L. et al. (2023) "Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation" arXiv:2302.09664 | Found in an index |
| R2 | 2 | Farquhar, S. et al. (2024) "Detecting hallucinations in large language models using semantic entropy" doi:10.1038/s41586-024-07421-0 | Found in an index |
| R2 | 3 | del Coz, J. J. et al. (2009) "Learning Nondeterministic Classifiers" | Found in an index |
| R2 | 4 | Mortier, T. et al. (2021) "Efficient set-valued prediction in multi-class classification" | Found in an index |
| R2 | 5 | Read, J. et al. (2011) "Classifier chains for multi-label classification" doi:10.1007/s10994-011-5256-5 | Found in an index |
| R2 | 6 | Yuan, X. et al. (2020) "One Size Does Not Fit All: Generating and Evaluating Variable Number of Keyphrases" doi:10.18653/v1/2020.acl-main.710 | Found in an index |
| R2 | 7 | Tsoumakas, G. et al. (2007) "Multi-Label Classification: An Overview" | Found in an index |
| R2 | 8 | Raina, V. et al. (2023) "Minimum Bayes' risk decoding for system combination of grammatical error correction systems" | Found in an index |
| R2 | 9 | Bertsch, A. et al. (2023) "It's MBR All the Way Down: Modern Generation Techniques Through the Lens of Minimum Bayes Risk" arXiv:2310.01387 | Found in an index |
| R2 | 10 | Lian, Z. et al. (2024) "MER 2024: Semi-Supervised Learning, Noise Robustness, and Open-Vocabulary Multimodal Emotion Recognition" arXiv:2404.17113 | Found in an index |
| R2 | 11 | Larsen, J. T. et al. (2001) "Can people feel happy and sad at the same time?" doi:10.1037/0022-3514.81.4.684 | Found in an index |
| R2 | 12 | Cowen, A. S. et al. (2017) "Self-report captures 27 distinct categories of emotion bridged by continuous gradients" doi:10.1073/pnas.1702247114 | Found in an index |
| R2 | 13 | Wang, X. et al. (2023) "Self-consistency improves chain of thought reasoning in language models" arXiv:2203.11171 | Found in an index |
| R3 | 1 | Larsen, J. T. et al. (2001) "Can People Feel Happy and Sad at the Same Time?" doi:10.1037/0022-3514.81.4.684 | Found in an index |
| R3 | 2 | Cowen, A. S. et al. (2017) "Self-report captures 27 distinct categories of emotion bridged by continuous gradients" doi:10.1073/pnas.1702247114 | Found in an index |
| R3 | 3 | Barrett, L. F. et al. (2019) "Emotional Expressions Reconsidered: Challenges to Inferring Emotion From Human Facial Movements" doi:10.1177/1529100619832930 | Found in an index |
| R3 | 4 | Miyamoto, Y. et al. (2010) "Culture and Mixed Emotions: Co-Occurrence of Positive and Negative Emotions in Japan and the United States" doi:10.1037/a0018430 | Found in an index |
| R3 | 5 | Russell, J. A. (1993) "Forced-Choice Response Format in the Study of Facial Expression" | Found in an index |
| R3 | 6 | Smyth, J. D. et al. (2006) "Comparing Check-All and Forced-Choice Question Formats in Web Surveys" | Found in an index |
| R3 | 7 | Shaver, P. et al. (1987) "Emotion Knowledge: Further Exploration of a Prototype Approach" doi:10.1037/0022-3514.52.6.1061 | Found in an index |
| R3 | 8 | Scherer, K. R. (2005) "What are emotions? And how can they be measured?" doi:10.1177/0539018405058216 | Found in an index |
| R3 | 9 | Plank, B. (2022) "The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation" doi:10.18653/v1/2022.emnlp-main.731 arXiv:2211.02570 | Found in an index |
| R3 | 10 | Bender, E. M. et al. (2018) "Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science" doi:10.1162/tacl\_a\_00041 | Found in an index |
| R3 | 11 | Mortier, T. et al. (2021) "Efficient set-valued prediction in multi-class classification" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 45 of 45 findings from 5 reviewers: it marked 2 as contradicted, and 5 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 1 · W2: The optimality of equal weights comes from an assumed symmetry that the abstract does not mention
  > “since the right weight is unknown without labels, fixes it at the value with the best worst-case guarantee” (§2, paragraph F-Measure Optimization, last sentence)
- Reviewer 1 · W3: Neighbouring rates get intervals only when they lose
  > “+0.45 \[0.07, 0.82\]” (Table 31, Qwen2.5-Omni-7B, row 'λ = 0.8 minus λ = 1', column 'At least two (default)')

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 24: EWF (the initials before its parentheses do not spell it)
- Body, line 525: USC (the initials before its parentheses do not spell it)
- Body, line 950: SFT (the initials before its parentheses do not spell it)
- Body, line 1452: MBR (the initials before its parentheses do not spell it)
- Body, line 2305: MM (the initials before its parentheses do not spell it)
- Body, line 2563: MRAC (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 4 | Not defined | ACL | 1 |
| Body | 16 | Not defined | MER | 63 |
| Body | 16 | Not defined | OV | 88 |
| Body | 31 | Not defined | EW | 82 |
| Body | 35 | Not defined | MERD | 40 |
| Body | 68 | Not defined | EmoS | 82 |
| Body | 115 | Defined again | MLLM | 9 |
| Body | 153 | Not defined | LLM | 27 |
| Body | 204 | Not defined | BLEU | 2 |
| Body | 318 | Not defined | OVMER | 3 |
| Body | 321 | Not defined | LiN | 3 |
| Body | 483 | Not defined | LIP | 71 |
| Body | 547 | Not defined | FG | 68 |
| Body | 554 | Not defined | MELD | 49 |
| Body | 577 | Not defined | ANCE | 5 |
| Body | 577 | Not defined | BAL | 5 |
| Body | 617 | Not defined | MER25 | 33 |
| Body | 619 | Not defined | MER26 | 32 |
| Body | 878 | Defined after first use | RL | 28 |
| Body | 904 | Not defined | OPPO | 2 |
| Body | 923 | Not defined | CPU | 3 |
| Body | 933 | Not defined | GPU | 13 |
| Body | 975 | Not defined | LLaMA | 1 |
| Body | 980 | Not defined | EmoX | 1 |
| Body | 987 | Not defined | GRPO | 6 |
| Body | 992 | Not defined | MAPPO | 1 |
| Body | 1042 | Not defined | VEENA | 1 |
| Body | 1042 | Not defined | VL | 1 |
| Body | 1043 | Not defined | LAMR | 1 |
| Body | 1168 | Not defined | AUROC | 9 |
| Body | 1234 | Not defined | CLIP | 7 |
| Body | 2304 | Not defined | ACM | 8 |
| Body | 2383 | Not defined | NLP | 1 |
| Body | 2433 | Defined again | ICML | 6 |
| Body | 2439 | Not defined | CVF | 1 |
| Body | 2439 | Not defined | IEEE | 1 |
| Body | 2477 | Defined again | ICML | 6 |
| Body | 2482 | Defined again | ICLR | 4 |
| Body | 2516 | Defined again | ICML | 6 |
| Body | 2527 | Defined again | ICLR | 4 |
| Body | 2562 | Not defined | DCPM | 1 |
| Body | 2578 | Defined again | ICLR | 4 |
| Body | 2608 | Not defined | MAGIC | 1 |
| Body | 2630 | Not defined | ZeroES | 1 |
| Body | 2659 | Not defined | GPT | 1 |
| Body | 2669 | Defined again | ICML | 6 |
| Body | 2698 | Defined again | ICML | 6 |
| Body | 3162 | Not defined | WLij | 2 |
| Body | 3174 | Not defined | WL | 1 |
| Body | 3376 | Not defined | GPL | 1 |
| Body | 3399 | Not defined | vLLM | 2 |
| Body | 4731 | Not defined | ECE | 4 |
