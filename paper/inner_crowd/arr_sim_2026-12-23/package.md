# Editorial Decision Package

## Calibration Resolution

calibration_status: NOT_CALIBRATED

No closed calibration profile exists for this panel, so neither the seats' scores nor this decision carry a measured error rate.

## Review Panel Provenance

- **Typed artifact**: `provenance.json` (`review-panel-provenance/1.0`), mode `reviewer_full`, contract `reviewer/reviewer_full/v2`
- **Artifact SHA-256**: `3b9912b9c0ca1933bc38e7a2edfc8adbdee13107fadbc347d640a4841ca3ad3d` (computed from the file as supplied)
- **Panel ID**: `arr-sim-r1`
- **Contract SHA-256**: `d958bc2ade7d9d154954c33fd424766697a8b6ef664854800a3106d804ee7e5c`
- **Normalized manifest SHA-256**: `24c4f6849207ed5d30f2b270035c95c1b4cb4c29cc88fc8790b95938ad6cd5c7`
- **Execution topology SHA-256**: `531cad8d4f49d42fc0bbf0bac6fba6ef61ed264d5c81090d90b6c4c4b8e2de17`
- **Fresh-context scope**: `within_panel_attempt_only` (does not compare retries or prior rounds)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | a6307664fb38bd97b | false | unknown | anthropic | unknown |
| R1 | methodology | model | a7cd79d752a63cc66 | false | unknown | anthropic | unknown |
| R2 | domain | model | a84e9de3c7f8451f7 | false | unknown | anthropic | unknown |
| R3 | perspective | model | ac056dd479fd2367d | false | unknown | anthropic | unknown |
| DA | da | model | a6ac5247c82766ea5 | false | unknown | anthropic | unknown |

| Provenance axis | Status |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | unknown |
| Provider distinct | false |
| Human-reviewer distinct | false |

All five seats were run by the same provider.

- **Binary independence claim**: Not computed. Persona or role diversity proves only `role_separated`; the panel must not be relabelled as independent.
- **Correlated-error disclosure**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.

## Sprint-Contract Mechanical Audit

**Binding check.** All five cards carry a marker for their own role (EIC, R1, R2, R3, DA). The review id (`arr-sim-r1`), context hash (`35f86b3a…90e8`), resolved digest (`ddf1b4b6…fbbf`) and the ordered list of ten criterion ids are identical in all five and match the binding manifest. No parallel conflicts are declared. The binding is valid. EIC, R2 and R3 report a mismatch between that id and one that a form script writes; this is a tooling matter and does not affect the cards.

**Role-scoped score matrix** (– = not eligible, not assessed)

| Dimension | Priority | eic | methodology | domain | perspective | da | Verdict |
|---|---|---|---|---|---|---|---|
| D1 methodology_rigor | mandatory | – | warn | – | – | – | warn |
| D2 domain_accuracy | mandatory | – | – | warn | – | – | warn |
| D3 argumentative_coherence | mandatory | – | warn | – | – | warn | warn |
| D4 cross_disciplinary_relevance | high | – | – | – | warn | – | warn |
| D5 writing_and_structure | normal | warn | – | – | – | – | warn |
| D6 venue_fit_and_contribution | mandatory | warn | – | – | – | – | warn |

**Failure conditions**

| Condition | Severity | Quantifier | Evaluation | Fired |
|---|---|---|---|---|
| F1 any mandatory dimension has a fatal block | 95 | any | no block, no fatal declaration | false |
| F2 any mandatory dimension scores block | 90 | any | no block | false |
| F3 two or more mandatory dimensions score warn or worse | 70 | majority | D1 1/1, D2 1/1, D3 2/2, D6 1/1: four dimensions | true |
| F4 any high-priority dimension scores block | 60 | any | D4 is warn | false |
| F5 any dimension scores warn or worse | 40 | any | all six | true |
| F0 every dimension scores pass | 10 | all | none does | false |

F3 has the highest severity among the fired conditions, and its action is major revision. The DA card has no CRITICAL row.

dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Mixed Feelings: Deciding How Many Emotions to Predict in Open-Vocabulary Multimodal Emotion Recognition" to ACL Rolling Review. Five role-separated seats reviewed it. "Reviewer 1–3" denotes the seats R1–R3, and "item R1–R3" denotes the rows of the roadmap in Part 2. SC numbers refer to the Working Inventory.

### Decision: Major Revision

### Consensus Analysis

#### Points of Agreement (Consensus)

- [CONSENSUS-4] None.
- [CONSENSUS-3] The abstract claims parity "with the strongest fine-tuned systems" and does not give the inference cost, which is 10.6 times the GPU time of AffectGPT-RL (§4.4, p. 8). Raised by EIC, Reviewer 2 and Reviewer 3; Reviewer 1 is silent. SC-6.

No seat disputes the central result: the highest EW-F among label-free decoders in all six cases, with paired intervals against MBR, CLIP-F and greedy decoding that exclude zero (Table 17, p. 27).

#### Below the Consensus Bar (#1100)

- [CORROBORATED] EIC, Reviewer 2 — "On par" rests on one benchmark and compares 16 answers with single answers. SC-7
- [CORROBORATED] EIC, Reviewer 2 — The challenge system that selects labels "with EW-F in mind" is not described. SC-10
- [CORROBORATED] EIC, Reviewer 3 — BALANCE is timed with the short-answer prompt, but its accuracy with that prompt is not given. SC-11
- [CORROBORATED] Reviewer 2, Reviewer 3 — The density gap is worded as an error of the answers, although the references are pooled and, on two benchmarks, seeded by systems. SC-20
- [CORROBORATED] Reviewer 2, Reviewer 3 — The spoken language of the clips is not stated. SC-22
- [CORROBORATED] Reviewer 2, Reviewer 3 — The annotation of OV-MERD+ is not described. SC-23
- [CORROBORATED] Reviewer 2, Reviewer 3 — No source from emotion research or from work on annotator disagreement is cited. SC-26
- [CORROBORATED] Reviewer 2, Reviewer 3 — The framing suggests mixed emotions, while most predicted pairs are not both in the reference. SC-27
- [CORROBORATED] EIC, Reviewer 3 — Figure 1 uses "groups" before the term is explained. SC-34
- [SINGLE-REVIEWER] Reviewer 1 — No control isolates the value of a clip-specific number of emotions. SC-1
- [SINGLE-REVIEWER] Reviewer 2 — BALANCE is not compared with CLIP-F or MBR on references sparser than the answers. SC-4
  - DA-corroborated: the DA reports the same sub-claim (M3; Major in both cards). The DA is not an independent seat and does not change the count.
- [SINGLE-REVIEWER] EIC — source of the gain in the front matter (SC-5); share of the gain that MBR already reaches (SC-8); missing BALANCE score for AffectGPT (SC-12); the many "rates" in §5.4 (SC-13); no pointer to the code (SC-14)
- [SINGLE-REVIEWER] Reviewer 1 — CLIP-F missing from the transfer table (SC-15); "more than twice" without uncertainty (SC-16); different wheel normalization (SC-17); preliminary tuning (SC-18); two missing details (SC-19)
- [SINGLE-REVIEWER] Reviewer 2 — no external reference point on two benchmarks (SC-9); wording of the description prompt (SC-21); reference words that are never scored (SC-24); distinct-word counts and level-2 results (SC-25)
- [SINGLE-REVIEWER] Reviewer 3 — output does not mark alternatives (SC-28); entropy as a safeguard (SC-29); abstention removes the gain (SC-30); MBR cost sentence (SC-31); λ and the cost of false attribution (SC-32); no beneficiary named (SC-33)
- [SINGLE-REVIEWER] EIC, Reviewer 3 (different points) — small clarifications. SC-35

#### Points of Disagreement

- **[SPLIT] "Safest fixed trade-off" (SC-2), severity**: Reviewer 1 rates this Major: the guarantee concerns the label-free objective J under a symmetric range of ratios, and Table 28 favours rates above one on EW-F. Reviewer 2 also asks for a test or narrower wording of "safest", within a Major finding and on another ground (sparse references). EIC reports the same facts and rates them Minor, because the Limitations and §5.4 contain the conditions and "the science is not wrong". The DA rates it Major (M1; not counted).
  - **Editor's Resolution**: required revision, at sentence cost. The claim is a listed contribution (p. 2) and is repeated in §3.4 (p. 4, "no other fixed rate is safer") and §5.4 (p. 13). Recomputed from Table 28, the largest EW-F loss against the best printed rate is 2.01 points at rate 1, 1.09 at 1.25 and 0.43 at 1.5. A contribution that the paper's own table does not support on the reported metric cannot rest on a caveat in the Limitations. EIC is right that rewording suffices.
  - **Note on the proof**: Reviewer 1 finds Proposition 2 correct. The DA objects that its class of problems changes with the rate. Both hold. As printed (p. 4), the ratio is that of each rate's own predictions, so the DA's counterexample is valid. But when the class is fixed by the averages at rate one, as Reviewer 1 suggests in Question 1, I found that every other rate tried (0.25 to 9, c from 1.2 to 3) still has a smaller worst-case share than rate one. One added sentence repairs the statement for J. It does not extend it to EW-F.
- **[SPLIT] The bound on the loss (SC-3), severity**: Reviewer 1 rates the unqualified sentence in the abstract Major; EIC rates the same wording in the abstract and conclusion Minor. The DA rates it Major (M2; not counted). Reviewer 3's ARR form lists "a bounded loss from equal weights" among the supported claims, but the card does not discuss the wording.
  - **Editor's Resolution**: required revision, at sentence cost. The printed bounds are 0.71, 0.20, 0.40, 0.97, 0.47 and 0.61 (Table 6, p. 19), while a better fixed rate gains 2.38, 0.90, 1.02, 1.65, 0.28 and 1.28 points of EW-F (Table 33, p. 37). The observed loss exceeds the bound in five of six cases. §3.4 ties the bound to J and the Limitations exclude errors of the belief, so this is a problem of scope in the headline sentences and not an error in the result.
- **Rates above or below one (SC-2, SC-32), apparent conflict of direction**: EIC, Reviewer 1 and the DA note that a mild recall tilt scores higher; Reviewer 3 asks for rates below one where a false attribution is costly.
  - **Editor's Resolution**: no conflict. The first statement concerns EW-F on these benchmarks, the second concerns use on people. The text should keep the two apart.
- **Explanation by understated support (SC-20), apparent conflict**: Reviewer 1 accepts "mainly" in the abstract (S3); Reviewers 2 and 3 object to calling the gap an error of the answers.
  - **Editor's Resolution**: no conflict. Reviewer 1 judges how much the calibration explains, the others judge what the gap means. Table 31 (p. 36) shows a similar shift of the best rate for references built from two to three of the model's own answers. The explanation stands and its wording must change.

### Decision Rationale

The decision follows mechanically from the panel contract: four mandatory dimensions received "warn", no dimension received "block", and condition F3 therefore prescribes a major revision. The seats' substantive reading is milder than that label. All five accept the main empirical claim, Reviewer 1 verified the proofs, and none reports a Critical finding.

Three Major findings of the counted seats stand behind the required revisions. Reviewer 1 shows that the paper answers its title question with a clip-dependent rule but never tests this rule against a fixed size under the same objective. Reviewer 1 also shows that "safest" and "bounded" hold for the label-free objective and not for EW-F. EIC considered this second point Minor. I resolved the split in favour of a required change, because the wording is a listed contribution and Tables 6, 28 and 33 contradict it on the reported metric. Reviewer 2 shows that robustness over CLIP-F was tested only where references are denser than the answers. The Devil's Advocate reports the second and third point as well, without a vote.

None of this needs new data. The author response supplies the missing control and the missing comparison, and it concedes the wording. These results are favourable on the whole, but they are the authors' statements: they are not in the PDF and no seat has checked them. The manuscript itself is unchanged. The items therefore remain required until the text contains them. A lighter decision is not available under the contract, and a stricter one would need a block that no seat gave.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The value of a clip-specific number of emotions is not isolated | Reviewer 1 (W1) | text: Conclusion, p. 13, "The answer is a rule rather than a number" | item R1 |
| R2 | "Safest" and the loss bound are stated beyond the label-free objective | Reviewer 1 (W2), EIC (W1), Reviewer 2 (W1, "safest" only), DA (M1, M2) | table: Table 28, p. 35; text: Conclusion, p. 14 | item R2 |
| R3 | Robustness over CLIP-F is shown for dense references only | Reviewer 2 (W1), DA (M3) | absence: §5.4 "Thinned references", p. 13; Tables 31 and 32, p. 36 | item R3 |

## Part 2: Revision Roadmap

No machine-readable roadmap file is supplied, because no block manifest of the manuscript exists for this run. The last column names the kind of consequence (`claim_scope`, `evidence_gap`, `reproducibility`, `positioning`, `reader_misreading`, `presentation`) and its target; these labels are descriptive. "Promised" marks what the author response announces.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Add the fixed-size control: same objective and candidates, one size for all clips, at matched average words and groups, with paired intervals (§5.3, p. 11, with Table 24, p. 33). Fit "a rule rather than a number" (§6, p. 13) to the outcome. Promised: the table. Not promised: new wording of the conclusion. | SC-1 | major | text: Conclusion, p. 13, "The answer is a rule rather than a number" | 4 — design of set-valued decision experiments | R1-W1 | must_fix | re_analysis: stored answers, §5.3 | evidence_gap: answer to the title question |
| R2 | State that the bound and the guarantee concern J under the sampled answers and, for the guarantee, a symmetric range of ratios; call rate one neutral. Places: abstract (p. 1), contribution 2 and end of §2 (p. 2), §3.4 (p. 4), §5.4 (p. 13), §6 (p. 14). Fix the class of problems in Proposition 2(b) (p. 4). Say in §5.4 that a rate of 1.25 is at least as good in all six cases (Table 28, p. 35). Promised: abstract, contributions, §5.4 and conclusion. Not mentioned: §2, §3.4 and Proposition 2(b). | SC-2, SC-3 | major (R1, R2); minor (EIC); DA: major | table: Table 28, p. 35, rows "Distance from the maximum of J" and "EW-F relative to λ = 1"; text: Conclusion, p. 14, "what this choice can lose is bounded" | R1 5 — proof checked, values recomputed; EIC 5 — recomputed; R2 4; DA 4 and 5 | R1-W2, EIC-W1, R2-W1; DA-M1, DA-M2 | must_fix | sentence: six places | claim_scope: contribution 2 and abstract |
| R3 | Report BALANCE against CLIP-F and MBR on the thinned references, with intervals for one and for two emotions per reference (§5.4, p. 13; Table 32, p. 36). Restrict "robustness" (§5.4) and the last sentences of the abstract and conclusion to the densities where they hold. Promised: the table and a sentence that the size of the advantage depends on density. | SC-4 | major; DA: major | absence: §5.4 "Thinned references", p. 13; Tables 31 and 32, p. 36 | R2 4 — every table comparing the two decoders checked; DA 4 | R2-W1; DA-M3 | must_fix | re_analysis: stored predictions, §5.4 | evidence_gap: explanation of the lead over CLIP-F |

- **Acceptance criteria (item R1)**: the paper prints the per-case differences at equal words and at equal groups with intervals, names the case in which a larger uniform size wins, and the conclusion claims no more than these numbers show.
- **Acceptance criteria (item R2)**: no sentence in the six places lets a reader take the bound or the guarantee as a statement about EW-F, and "safest" is gone or carries its condition.
- **Acceptance criteria (item R3)**: a table gives both comparisons by reference density with intervals, and "robustness" is limited to what it shows.

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Say in the abstract (p. 1) and contribution 2 (p. 2) that the lead over the per-clip objective comes mainly from keeping more emotions when support is understated. | SC-5 | minor | table: Table 24, p. 33, rows CLIP-F, with Table 6, p. 19 | 4 | EIC-W2 | should_fix | sentence: abstract, contribution 2 | reader_misreading: cause of the gain |
| S2 | Qualify "on par" (abstract, p. 1; §4.3, p. 7): GPU cost, one benchmark, 16 answers against one, the systems compared, and what MBR reaches on the same answers. Promised: systems and cost. | SC-6, SC-7, SC-8 | minor | text: Abstract, p. 1, "on par with the strongest fine-tuned systems" | EIC 4; R2 4; R3 4 | EIC-W3, R2-W6, R3-W6 | should_fix | sentence: abstract, §4.3 | claim_scope: comparison with trained systems |
| S3 | State what Wan et al. (2026) optimise (clip or corpus score), whether they use labels, and how BALANCE differs (§2, p. 2). Promised: more detail; no content given. | SC-10 | minor | text: §2, p. 2, "a recent challenge system selects its label set with EW-F in mind" | EIC 4; R2 3 | EIC-W4, R2-W3 | should_fix | sentence: §2 | positioning: novelty against the closest precedent |
| S4 | Report BALANCE with the short-answer prompt (§4.4, pp. 7–8; Appendix B.5, p. 23) and on the AffectGPT answers (Table 3, p. 8), or say why this is impossible. Not addressed in the response. | SC-11, SC-12 | minor | table: Table 3, p. 8, row AffectGPT, column BALANCE; text: §4.4, p. 7, "With this prompt, the frozen model scores 66.0 and 66.6" | EIC 5; R3 4 | EIC-W5, R3-W6 | should_fix | re_analysis: stored answers | evidence_gap: cost claim and trained models |
| S5 | Define the different rates in one place, say why their values differ between Tables 5, 26 and 28 (pp. 14, 34, 35), and open the paragraphs of §4.2 and §5 with their takeaway. | SC-13 | minor | table: Table 5, p. 14, against Table 28, p. 35, and Table 26, p. 34 | 4 | EIC-W6 | should_fix | section: §4.2, §5.4 | presentation: §5.4 |
| S6 | Name the anonymous link or supplementary file of the code, and say whether the sampled answers can be shared (Appendix B.1, p. 21). | SC-14 | minor | absence: whole PDF, no link or file name for the released code | 4 | EIC-W7 | should_fix | sentence: Appendix B.1 | reproducibility: code release |
| S7 | Add CLIP-F with a transferred β to Table 33 (Appendix D.8, p. 37), with intervals, and discuss in §5.4 what it means for the robustness reading. Promised: the rows. | SC-15 | minor | table: Table 33, p. 37, decoder column | 4 | R1-W3 | should_fix | re_analysis: Table 33 | evidence_gap: default size or shared rate |
| S8 | Replace "more than twice as much" (abstract, p. 1) by "about twice as much EW-F on average", or give an interval. Promised. | SC-16 | minor | table: Table 26, p. 34, rows "EW-F of BALANCE" and "EW-F of CLIP-F" | 4 | R1-W4 | should_fix | sentence: abstract | claim_scope: last sentence of the abstract |
| S9 | Report the comparison with CLIP-F under equal wheel weighting (Eq. 7, p. 20; Table 4, p. 10; §4.2, p. 6). The response gives a result but does not promise to print it. | SC-17 | minor | equation: Eq. 7 against Eq. 4 and Appendix A.3 | 4 | R1-W5 | should_fix | re_analysis: one decoding pass | evidence_gap: effect of the objective |
| S10 | Describe the preliminary tuning: settings tried, criterion, and whether rates or objectives were compared before rate one was adopted (§4.1, p. 5; Appendix B.2, p. 21). Add the formula of the label-free threshold (Appendix C.4, p. 24) and the type of bootstrap interval (Appendix C.6, p. 24). Promised: the settings tried. | SC-18, SC-19 | minor | absence: §4.1 and Appendix B.2, settings tried, selection criterion, whether λ was varied | 4 | R1-W6 | should_fix | section: Appendix B.2 | reproducibility: "neither training nor labels" |
| S11 | Word the gap as a property of pooled references (abstract, p. 1; §5.4, p. 13; §6, p. 14), give both readings next to Table 31 (p. 36), discuss the singular wording of the description prompt (Appendix B.4, p. 22), and report groups per answer under the short-answer prompt. Promised: pooling, in the abstract and next to Table 31. | SC-20, SC-21 | minor | text: Appendix B.1, p. 21, "merged outputs of earlier challenge systems"; text: Abstract, p. 1, "the answers understate how often annotators report an emotion" | R2 4; R3 4 | R2-W2, R3-W1 | should_fix | section: §5.4 | reader_misreading: models under-report or benchmarks pool |
| S12 | State the spoken language of the clips and the annotation protocol of OV-MERD+ (§4.1, p. 5; Appendix B.1, p. 21). Promised. | SC-22, SC-23 | minor | absence: §4.1 "Datasets" and Appendix B.1 | R2 4; R3 4 (OV-MERD+), language `[CONFIDENCE-SOURCE: report-level]` | R2-W4, R3-W1, R3 minor issue (i) | should_fix | sentence: §4.1 | reader_misreading: scope of the data |
| S13 | State in the main text that about a quarter of the reference words on two benchmarks is never scored; explain 583 against 193 distinct words; give the level-2 results more prominence (§4.1, p. 5; §4.2, p. 6; Table 9, p. 21; Table 16, p. 26). Promised: the first part. | SC-24, SC-25 | minor | table: Table 9, p. 21, rows "Reference words covered by the mapping" and "Distinct reference words" | 5 | R2-W5 | should_fix | sentence: §4.1, §4.2 | reader_misreading: words per reference |
| S14 | Give an external reference point for MER2025-FG and MER2026-FG, or say why there is none (§4.3, p. 7; Table 2, p. 8). | SC-9 | minor | text: Abstract, p. 1, "on par with the strongest fine-tuned systems" | 4 | R2-W6 | should_fix | sentence: §4.3 | positioning: two of three benchmarks |
| S15 | Cite work on mixed emotions and on human label variation, and say early that the method addresses uncertainty about the reference more than mixture (abstract and §1, p. 1; §2, p. 2; Ethical Considerations, p. 15). Promised: the citations. | SC-26, SC-27 | minor | absence: §1, §2, Ethical Considerations and reference list; text: Abstract, p. 1, "a single label rarely captures" | R2 4; R3 4 | R2-W7, R3-W2, R3-W3 | should_fix | sentence: §1, §2 | reader_misreading: mixture or uncertainty |
| S16 | Return the support of each word, mark pairs never named together, and print precision by disagreement quintile (Algorithm 1, p. 20; Limitations, p. 14; Table 25, p. 33). Promised: support and precision. | SC-28 | minor | text: Limitations, p. 14, "Some of the predicted emotions are therefore alternatives" | 4 | R3-W3 | should_fix | section: §5.3, released decoder | reader_misreading: list read as a mixed state |
| S17 | Limit the claim that disagreement "identifies" unreliable clips, and give the range for MiniCPM-o-2.6 (Ethical Considerations, p. 15; §5.1, p. 9; Appendix D.1 and Table 19, p. 28). Promised: a softer sentence. | SC-29 | minor | text: Ethical Considerations, p. 15, "identifies clips on which predictions are unreliable" | 5 | R3-W4 | should_fix | sentence: p. 15 | claim_scope: only operational safeguard |
| S18 | Report the decoder comparison on retained clips at several coverage levels (§5.2, p. 11; Figure 10, p. 29; Table 22, p. 31). Promised: a statement that the gain shrinks with abstention. | SC-30 | minor | figure: Figure 10, p. 29, read with Table 22 | 4 | R3-W5 | should_fix | re_analysis: stored predictions | evidence_gap: use together with abstention |
| S19 | Correct the statement that MBR needs further LLM calls: its extra time comes from the added greedy answer (§4.4, p. 7; Figure 3b, p. 9; Table 10, p. 23). Promised. | SC-31 | minor | text: §4.4, p. 7, "LLM fusion, and USC require additional LLM calls and are slower" | 4 | R3-W7 | should_fix | sentence: §4.4 | claim_scope: cost comparison |
| S20 | Say that λ should reflect the cost of a false attribution to a person, and name intended users or beneficiaries (§3.4, p. 3; §5.4, p. 13; Ethical Considerations, p. 15). Promised: the first part. | SC-32, SC-33 | minor | text: §3.4, p. 3, "so that missing an emotion is as costly as adding one" | 4 | R3-W8 | should_fix | sentence: Ethical Considerations | reader_misreading: metric neutrality as neutrality for people |
| S21 | Explain "groups" and "wheel" in the caption of Figure 1 (p. 1). | SC-34 | minor `[SEVERITY-SOURCE: letter-fallback]` | figure: Figure 1, p. 1 | 4 `[CONFIDENCE-SOURCE: report-level]` | EIC and R3 minor issues | consider | sentence: caption | presentation: Figure 1 |
| S22 | Small points. Name the smaller backbone in §4.1 (p. 5). Separate the two uses of "upper bounds" (§4.1, p. 5; §5.2, p. 10). Say in contribution 1 (p. 2) that Proposition 1 adapts a known type of result. Report in the caption of Figure 2 (p. 4) that CLIP-F scores higher on the example clip (Appendix A.5, p. 20). Move the correlation of expected and actual gain into §5.2 (p. 11). Consider a prediction that ignores the clip as a baseline, a sentence on the restricted output vocabulary, and a short comparison with conformal prediction. | SC-35 | minor `[SEVERITY-SOURCE: letter-fallback]` | text: §4.1, p. 5; text: Appendix A.5, p. 20; table: Table 21, p. 31 | 4 `[CONFIDENCE-SOURCE: report-level]` | EIC and R3 minor issues and suggestions | consider | sentence: several places | presentation: several places |

### Source-Traceability Checklist

- [ ] R1 — obligation `must_fix`: fixed-size control and matching conclusion
- [ ] R2 — obligation `must_fix`: scope of "safest" and of the bound
- [ ] R3 — obligation `must_fix`: comparison on sparse references and scope of "robustness"
- [ ] S1 — obligation `should_fix`: source of the gain in the front matter
- [ ] S2 — obligation `should_fix`: conditions of "on par"
- [ ] S3 — obligation `should_fix`: Wan et al. (2026)
- [ ] S4 — obligation `should_fix`: missing BALANCE scores
- [ ] S5 — obligation `should_fix`: definitions of the rates
- [ ] S6 — obligation `should_fix`: code pointer
- [ ] S7 — obligation `should_fix`: CLIP-F in the transfer table
- [ ] S8 — obligation `should_fix`: "more than twice"
- [ ] S9 — obligation `should_fix`: matched wheel weighting
- [ ] S10 — obligation `should_fix`: preliminary tuning and two details
- [ ] S11 — obligation `should_fix`: pooled references and prompt wording
- [ ] S12 — obligation `should_fix`: language and OV-MERD+ annotation
- [ ] S13 — obligation `should_fix`: unscored words, distinct words, level 2
- [ ] S14 — obligation `should_fix`: external reference points
- [ ] S15 — obligation `should_fix`: sources and early framing
- [ ] S16 — obligation `should_fix`: support and alternatives in the output
- [ ] S17 — obligation `should_fix`: strength of the entropy safeguard
- [ ] S18 — obligation `should_fix`: comparison under abstention
- [ ] S19 — obligation `should_fix`: MBR cost sentence
- [ ] S20 — obligation `should_fix`: λ and false attribution, beneficiaries
- [ ] S21 — obligation `consider`: caption of Figure 1
- [ ] S22 — obligation `consider`: small clarifications

### Response Letter Template

Please answer every item in the format of `templates/revision_response_template.md`: the item number, what was changed or why it was not, and the new page and paragraph. For results that so far appear only in the author response, name the table in which they are printed.

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: Minor revision (preliminary signal) | Confidence: 4
- Key Point: The central result is sound, but the abstract and conclusion state the bound, the source of the gain and the parity claim more broadly than the body does.

### Reviewer 1 (Methodology) Summary
- Recommendation: none stated beyond the dimension scores (D1 warn, D3 warn) | Confidence: 4
- Key Point: The proofs and the main comparison hold; the clip-specific number is not isolated, and "safest" holds for the surrogate and not for EW-F.

### Reviewer 2 (Domain) Summary
- Recommendation: none stated beyond the dimension score (D2 warn) | Confidence: 4
- Key Point: The account of the metric is accurate, but the advantage over CLIP-F is tested only on references denser than the answers.

### Reviewer 3 (Perspective) Summary
- Recommendation: none stated beyond the dimension score (D4 warn) | Confidence: 4
- Key Point: No Major problem; the paper should say what pooled references count, what a long list means to its reader, and what the headline comparison costs.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key Challenge: No Critical finding; three Major rows argue that "safest", "bounded" and "robustness" are laid over what may be a recall offset that suits dense references.

## Part 4: ARR Meta-Review

The mechanical decision in Part 1 follows the panel contract; the ARR score below is a separate judgement on ARR's scale.

| Seat | Confidence | Soundness | Excitement | Overall Assessment | Reproducibility | Datasets | Software | Ethics review |
|---|---|---|---|---|---|---|---|---|
| Reviewer 1 (Methodology) | 4 | 3.5 | 3 | 3.5 | 4 | 1 | 3 | No |
| Reviewer 2 (Domain) | 4 | 3.5 | 3 | 3.5 | 4 | 1 | 3 | No |
| Reviewer 3 (Perspective) | 4 | 4 | 3 | 3.5 | 4 | 1 | 3 | No |
| `eic` — not an ARR review; remarks for the area chair | 4 | 4 | 3 | 3.5 | 4 | 1 | 3 | No |

These scores were set before the author response. No updated scores and no reported review issues are among the inputs. The half point between the soundness scores reflects whether a reviewer raised Major findings on the scope of the claims.

### Metareview

The paper treats the number of emotions in an open-vocabulary prediction as a decision under a corpus-level F-score. It shows that one exchange rate between precision and recall should apply to all clips, fixes this rate at one, and searches sets of sampled words for the highest expected precision plus recall. The decoder needs no training and no labels. It has the highest EW-F among label-free decoders on three benchmarks with two model families.

The reviewers agree on the strengths. The comparison is well controlled: same samples, paired intervals, and gains on two benchmarks that were not used for the settings. The proofs are correct. The authors test their own explanation and report results that count against them. The reviewers also agree on the limits. The method is a small step from known components, the study covers one task and one metric, and the lead over the closest decoder, CLIP-F, is 1.7 points and disappears on average at an equal number of groups.

The main weaknesses concern what is claimed beyond the headline result. "Safest" and "we bound what this can lose" hold for the label-free objective and not for EW-F (Reviewer 1; also the DA and, as a minor point, `eic`). The value of a clip-specific number of emotions was not isolated (Reviewer 1). The robustness claim was tested in one direction only (Reviewer 2 and the DA). Reviewer 3 has no major concern and asks for a clearer account of pooled references, cost and the meaning of a long prediction.

The strengths outweigh the weaknesses. No weakness touches the main comparison, and all can be repaired with existing samples and rewording. After the response, the open question is less whether the paper is sound than how much it adds over a well-set CLIP-F and over the challenge system of Wan et al. (2026).

### Author Response

The new numbers are the authors' statements. They are not in the PDF, and no reviewer has checked them. I tested them against the paper where it allows this.

**Major findings**

- **Reviewer 1, W1 (clip-specific number): settled in substance, partly in wording.** The requested control exists. At the same average number of words, BALANCE beats a uniform size by 1.13 to 2.37 points, and all six intervals exclude zero. Shuffling its sizes across clips costs 2.87 to 3.50 points. The word counts quoted (2.6 and 3.1) match Table 1. Three qualifications remain.
  - At an equal number of groups, the comparison that §5.3 uses to set synonyms aside, only a range (+0.3 to +1.9) is given, without cases or intervals.
  - The clip-specific size explains only part of the gain. Set against Table 4 (first sampling run), the uniform-size variant would beat MBR in five of six cases and default CLIP-F on MER2025-FG with both backbones. On that benchmark with the main backbone, four to six words for every clip even beat BALANCE by 0.8 to 1.3 points.
  - The authors promise the table but not a change to "a rule rather than a number" (p. 13).
- **Reviewer 1, W2 ("safest" and the bound; DA M1 and M2; `eic` W1): conceded, settled by promise.** The authors will restrict both claims to the label-free objective in the abstract, contributions, §5.4 and conclusion, and will call a rate of one neutral. This is the right correction. They do not mention §3.4 (p. 4, "no other fixed rate is safer") or the end of §2 (p. 2). Under W6 they add that a rate above one scores higher in all six cases, which agrees with Table 28 for rates of 1.25 and 1.5. This belongs in §5.4.
- **Reviewer 2, W1 (sparse references; DA M3): the comparison is supplied, the claim is settled only in part.** With one emotion per reference, BALANCE minus CLIP-F is between −0.22 and +1.03 points, 0.39 on average, and two of six intervals exclude zero. Against MBR all six differences are positive; two intervals reach zero. The reference densities quoted match Table 32. The lower end for the answers is given as 1.30 groups, whereas Table 5 prints 1.31, which is immaterial. The feared reversal is not observed, though the interval of the one negative case reaches −0.85. This supports "does not lose clearly on sparse references" and not a general advantage. For two emotions per reference, only a range without intervals is given. The authors promise the table and a sentence on density; they do not say that "robustness" will be narrowed.

**Minor findings of the three reviewers**

| Point | What the response gives | Status |
|---|---|---|
| R1-W3 CLIP-F in the transfer table | Averages for BALANCE and CLIP-F of 71.3 and 71.2 (main backbone) and 67.1 and 66.3 (MiniCPM-o-2.6); rows promised. The BALANCE values follow from Tables 1 and 28; the CLIP-F values lie below its tuned scores in Table 1, as they must. No intervals. | Settled as a request. For the main backbone it supports Reviewer 1's reading that the lead reflects the default size of CLIP-F. The response does not draw this consequence for §5.4. |
| R1-W4 "more than twice" | New wording promised | Settled by promise |
| R1-W5 wheel weighting | Lead of 0.7 to 2.4 points in all six cases; five intervals exclude zero | Settled in substance. The case that includes zero is not named. |
| R1-W6 preliminary tuning | Settings tried will be listed; rates were compared "on these benchmarks", all said to be in Table 28 | Partly. It is not said whether this happened before rate one was adopted, or whether objectives were compared. Table 28 prints five rates besides one, while the grid in Appendix B.3 has 15 and Table 27 shows others. Threshold formula and interval type are not answered. |
| R2-W2, R3-W1 pooled references | Conceded; text next to Table 31 and in the abstract | Settled by promise for pooling. The conclusion is not mentioned; prompt wording and groups per answer under the short-answer prompt are not answered. |
| R2-W3 Wan et al. | "In more detail" | Open. The question what that system optimises, and whether it uses labels, could have been answered in the response. |
| R2-W4, R3 minor (i) language, OV-MERD+ | Will be stated | Settled by promise; the facts are not given |
| R2-W5 unscored words | Will be mentioned in the main text | Partly: 583 against 193 distinct words and level 2 are not answered |
| R2-W6 "on par" | Systems and cost will be named | Mostly settled; no reason for the missing reference points on the other two benchmarks |
| R2-W7, R3-W2 sources | Citations promised | Settled by promise; the early sentence on uncertainty against mixture is not promised |
| R3-W3 alternatives in the output | Precision of 41 to 53% in the most uncertain fifth against 78 to 94% in the most certain; support returned per word | Mostly settled; marking of pairs and the clause in the abstract are not mentioned |
| R3-W4 entropy | Softer sentence promised | Settled by promise; the MiniCPM-o-2.6 range is not mentioned |
| R3-W5 abstention | With 20% withheld, leads of 0.1 to 1.6 over CLIP-F and 1.0 to 3.2 over MBR; with half withheld, 0.1 to 1.0 and 0.2 to 1.7 | Settled in substance: the gain shrinks and stays positive. No intervals at 50%. |
| R3-W6 cost, short-answer accuracy | GPU cost in the abstract | Partly. The accuracy of BALANCE with the short-answer prompt is still missing, and the response does not say so. |
| R3-W7 MBR cost sentence | Conceded and corrected | Settled by promise |
| R3-W8 λ and people | λ will be tied to the cost of a false attribution | Partly: no beneficiary is named |

The response also leaves out both of Reviewer 1's questions, Reviewer 2's questions on AffectGPT in Table 3 and on the status of the MER-R1 entry in Table 2, and Reviewer 3's suggestion of a prediction that ignores the clip. The remarks of `eic` and the DA were not addressed to the authors, so I do not hold their silence on these against them.

### Summary of Reasons to Publish

- A clear reading of the standard metric for the task: a corpus-level F-score calls for one exchange rate for all clips, while per-clip objectives discount recall where the answers disagree (all three reviewers).
- A simple decoder without training or labels, with consistent gains over MBR and CLIP-F under a well-controlled comparison.
- An analysis that separates what the metric demands from what understated support demands, and reports the results that weaken the authors' own headline.
- Practical guidance: cost by stage, when sampling is not worth it, and the advice to report the number of emotions per reference.
- Reproducible detail and frank limitations.

### Summary of Suggested Revisions

1. Restrict "safest" and the loss bound to the label-free objective wherever they occur, including §2 and §3.4, and state in §5.4 that a mild recall tilt scored at least as high in all six cases (item R2).
2. Print the fixed-size control, by words and by groups with intervals, and rewrite "a rule rather than a number" so that it credits both average size and its allocation to clips (item R1).
3. Print the comparison on sparse references and the CLIP-F transfer rows, and reword "robustness" accordingly (items R3 and S7).
4. Explain what Wan et al. (2026) optimise and how this paper differs (item S3).
5. Report BALANCE with the short-answer prompt and on the AffectGPT answers (item S4).
6. Put the GPU cost and the compared systems into the abstract, and word the density gap as a property of pooled references (items S2 and S11).
7. Say when and how the rate of one was fixed (item S10), and add the dataset facts and sources (items S12, S13 and S15).

### Overall Assessment

**3.5 = Borderline Conference**

The paper is clearly above the bar for Findings. All three reviewers judge it sound and reproducible, and the response strengthens it: the missing control favours the method, no clear reversal appears on sparse references, and the over-broad claims are conceded without reservation.

I stop short of 4 for three reasons. First, the response narrows the contribution as well as supporting it. When both decoders receive a hyperparameter selected on the other benchmarks, CLIP-F comes within 0.1 points of BALANCE on the main backbone and within 0.8 on MiniCPM-o-2.6. On sparse references the lead is about 0.4 points and mostly not significant, and at an equal number of groups it was already gone on average. The practical message becomes that equal weights are a better label-free default than the per-clip F-score. That is useful but modest, in line with the reviewers' unanimous excitement of 3. Second, the headline sentences must be rewritten in the abstract, the contributions, §5.4 and the conclusion, and so far this is a promise. Third, the difference from the closest precedent is still unknown, although Reviewer 2 asked about it directly.

I do not go down to 3, because the analysis of what a tuned cutoff corrects is of use beyond this decoder, and the reviewers found no flaw in the main result.

No `AC note` is added; the reviewers missed nothing crucial that I would need to raise.

### Conditions that would change the score

- **Up to 4**: the revised text carries the narrowed claims in all places; the control, the sparse-reference table and the CLIP-F transfer rows are printed with intervals and discussed in §5.4; the description of Wan et al. shows a substantive difference; and BALANCE with the short-answer prompt agrees with the present account.
- **Down to 3**: Wan et al. turn out to use the same corpus-level objective without labels; or BALANCE is no better than CLIP-F with the short-answer prompt; or the rate of one was adopted after rates had been compared with labels and this stays undisclosed; or "safest", the bound and "robustness" remain as printed.
- **Below 3**: the printed tables contradict the numbers of the response, or a prediction that ignores the clip comes close to the reported scores.

## Working Inventory

Positions: + raised or corroborated; ≠ disputed (here always severity); seats not named are silent. The number after each finding is its confidence. DA rows are shown but not counted. Severity is transported. RL = report-level confidence, LF = severity by letter-fallback.

| SC | Statement | Positions (finding, confidence) | Severity | Disposition |
|---|---|---|---|---|
| SC-1 | Value of a clip-specific number not isolated | R1 + (W1, 4) | major | SINGLE-REVIEWER → R1 |
| SC-2 | "Safest" broader than Proposition 2(b) and Table 28 allow | R1 + (W2, 5); R2 + (W1, 4); EIC ≠ (W1, 5); DA (M1, 4) | R1, R2 major; EIC minor; DA major | SPLIT, resolved → R2 |
| SC-3 | Bound concerns J, but is stated without this restriction | R1 + (W2, 5); EIC ≠ (W1, 5); DA (M2, 5) | R1 major; EIC minor; DA major | SPLIT, resolved → R2 |
| SC-4 | No comparison with CLIP-F or MBR on sparse references; robustness shown in one direction | R2 + (W1, 4); DA (M3, 4) | R2 major; DA major | SINGLE-REVIEWER, DA-corroborated → R3 |
| SC-5 | Front matter unclear about the source of the gain | EIC + (W2, 4) | minor | SINGLE-REVIEWER → S1 |
| SC-6 | "On par" without the inference cost | EIC + (W3, 4); R2 + (W6, 4); R3 + (W6, 4) | minor | CONSENSUS-3, R1 silent → S2 |
| SC-7 | "On par" rests on one benchmark and on 16 answers against one | EIC + (W3, 4); R2 + (W6, 4) | minor | CORROBORATED → S2 |
| SC-8 | MBR already supplies most of the rise | EIC + (W3, 4) | minor | SINGLE-REVIEWER → S2 |
| SC-9 | No external reference point on MER2025-FG and MER2026-FG | R2 + (W6, 4) | minor | SINGLE-REVIEWER → S14 |
| SC-10 | Wan et al. (2026) not described | EIC + (W4, 4); R2 + (W3, 3) | minor | CORROBORATED → S3 |
| SC-11 | Accuracy of BALANCE with the short-answer prompt missing | EIC + (W5, 5); R3 + (W6, 4) | minor | CORROBORATED → S4 |
| SC-12 | BALANCE missing for AffectGPT in Table 3 | EIC + (W5, 5); R2 asks the same in Question 3, not counted | minor | SINGLE-REVIEWER → S4 |
| SC-13 | Many rates with differing values; dense prose | EIC + (W6, 4) | minor | SINGLE-REVIEWER → S5 |
| SC-14 | No pointer to the code | EIC + (W7, 4) | minor | SINGLE-REVIEWER → S6 |
| SC-15 | CLIP-F missing from the transfer table | R1 + (W3, 4) | minor | SINGLE-REVIEWER → S7 |
| SC-16 | "More than twice" without uncertainty | R1 + (W4, 4) | minor | SINGLE-REVIEWER → S8 |
| SC-17 | Objectives also differ in wheel normalization | R1 + (W5, 4) | minor | SINGLE-REVIEWER → S9 |
| SC-18 | Preliminary tuning not described | R1 + (W6, 4); EIC asks about the rate in Question 2, not counted | minor | SINGLE-REVIEWER → S10 |
| SC-19 | Threshold formula and interval type missing | R1 + (W6, 4) | minor | SINGLE-REVIEWER → S10 |
| SC-20 | Property of pooled references worded as an error of the answers | R2 + (W2, 4); R3 + (W1, 4) | minor | CORROBORATED → S11 |
| SC-21 | Singular wording of the description prompt not discussed | R2 + (W2, 4) | minor | SINGLE-REVIEWER → S11 |
| SC-22 | Spoken language not stated | R2 + (W4, 4); R3 + (minor issue i, RL 4) | R2 minor; R3 minor LF | CORROBORATED → S12 |
| SC-23 | Annotation of OV-MERD+ not described | R2 + (W4, 4); R3 + (W1, 4) | minor | CORROBORATED → S12 |
| SC-24 | A quarter of the reference words never scored, not said in the text | R2 + (W5, 5) | minor | SINGLE-REVIEWER → S13 |
| SC-25 | Distinct-word counts unexplained; level-2 results underused | R2 + (W5, 5) | minor | SINGLE-REVIEWER → S13 |
| SC-26 | No sources from emotion or annotation research | R2 + (W7, 4); R3 + (W2, 4) | minor | CORROBORATED → S15 |
| SC-27 | Framing as mixture, output as uncertainty | R2 + (W7, 4); R3 + (W3, 4) | minor | CORROBORATED → S15 |
| SC-28 | Output does not mark alternatives or support | R3 + (W3, 4) | minor | SINGLE-REVIEWER → S16 |
| SC-29 | Entropy safeguard worded too strongly | R3 + (W4, 5) | minor | SINGLE-REVIEWER → S17 |
| SC-30 | Withholding uncertain clips removes the gain | R3 + (W5, 4) | minor | SINGLE-REVIEWER → S18 |
| SC-31 | MBR called slower because of an optional extra answer | R3 + (W7, 4) | minor | SINGLE-REVIEWER → S19 |
| SC-32 | λ discussed without the cost of false attribution | R3 + (W8, 4) | minor | SINGLE-REVIEWER → S20 |
| SC-33 | No user or beneficiary named | R3 + (W8, 4) | minor | SINGLE-REVIEWER → S20 |
| SC-34 | "Groups" and "wheel" used in Figure 1 before they are explained | EIC + (minor issue, RL 4); R3 + (minor issue iii, RL 4) | minor LF | CORROBORATED → S21 |
| SC-35 | Collected small clarifications and suggestions | EIC + (minor issues, originality note, RL 4); R3 + (minor issues ii and iv, detailed comments, RL 4); different points | minor LF | SINGLE-REVIEWER each → S22 |

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Larsen, J. T. et al. (2001) "Can people feel happy and sad at the same time?" doi:10.1037/0022-3514.81.4.684 | Found in an index |
| R2 | 2 | Demszky, D. et al. (2020) "GoEmotions: A Dataset of Fine-Grained Emotions" doi:10.18653/v1/2020.acl-main.372 arXiv:2005.00547 | Found in an index |
| R2 | 3 | Plank, B. (2022) "The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation" arXiv:2211.02570 | Found in an index |
| R2 | 4 | Lipton, Z. C. et al. (2014) "Thresholding Classifiers to Maximize F1 Score" arXiv:1402.1892 | Found in an index |
| R3 | 1 | Plank, B. (2022) "The "Problem" of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation" | Found in an index |
| R3 | 2 | Barrett, L. F. et al. (2019) "Emotional Expressions Reconsidered: Challenges to Inferring Emotion From Human Facial Movements" doi:10.1177/1529100619832930 | Found in an index |
| R3 | 3 | Larsen, J. T. et al. (2001) "Can people feel happy and sad at the same time?" | Found in an index |
| R3 | 4 | Geifman, Y. et al. (2017) "Selective Classification for Deep Neural Networks" arXiv:1705.08500 | Found in an index |
| R3 | 5 | Angelopoulos, A. N. et al. (2021) "A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification" arXiv:2107.07511 | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 31 of 31 findings from 5 reviewers: it marked 0 as contradicted, and 0 cannot be checked from the manuscript alone.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 1004: USC (the initials before its parentheses do not spell it)
- Body, line 1537: SFT (the initials before its parentheses do not spell it)
- Body, line 2226: MBR (the initials before its parentheses do not spell it)
- Body, line 3436: MM (the initials before its parentheses do not spell it)
- Body, line 3989: MRAC (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 4 | Not defined | ACL | 1 |
| Body | 8 | Not defined | MER | 48 |
| Body | 8 | Not defined | OV | 86 |
| Body | 16 | Not defined | EW | 85 |
| Body | 22 | Not defined | MERD | 38 |
| Body | 64 | Defined again | MLLM | 8 |
| Body | 258 | Not defined | LLM | 26 |
| Body | 343 | Not defined | EWF | 1 |
| Body | 350 | Not defined | BLEU | 2 |
| Body | 523 | Not defined | OVMER | 3 |
| Body | 526 | Not defined | LiN | 3 |
| Body | 858 | Not defined | LIP | 75 |
| Body | 933 | Not defined | FG | 57 |
| Body | 998 | Not defined | ANCE | 11 |
| Body | 998 | Not defined | BAL | 11 |
| Body | 1121 | Not defined | MER25 | 32 |
| Body | 1125 | Not defined | MER26 | 32 |
| Body | 1470 | Not defined | OPPO | 2 |
| Body | 1470 | Defined after first use | RL | 29 |
| Body | 1594 | Not defined | CPU | 3 |
| Body | 1604 | Not defined | GPU | 13 |
| Body | 1665 | Not defined | LLaMA | 1 |
| Body | 1670 | Not defined | EmoX | 1 |
| Body | 1677 | Not defined | GRPO | 6 |
| Body | 1682 | Not defined | MAPPO | 1 |
| Body | 1732 | Not defined | VEENA | 1 |
| Body | 1732 | Not defined | VL | 1 |
| Body | 1733 | Not defined | LAMR | 1 |
| Body | 1906 | Not defined | AUROC | 9 |
| Body | 1958 | Not defined | CLIP | 7 |
| Body | 2354 | Not defined | OVMERD | 1 |
| Body | 3435 | Not defined | ACM | 8 |
| Body | 3563 | Not defined | NLP | 1 |
| Body | 3614 | Not defined | CVF | 1 |
| Body | 3614 | Not defined | IEEE | 1 |
| Body | 3730 | Defined again | ICML | 6 |
| Body | 3776 | Defined again | ICML | 6 |
| Body | 3835 | Defined again | ICML | 6 |
| Body | 3848 | Defined again | ICLR | 4 |
| Body | 3905 | Defined again | ICLR | 4 |
| Body | 3988 | Not defined | DCPM | 1 |
| Body | 4004 | Defined again | ICLR | 4 |
| Body | 4030 | Not defined | MAGIC | 1 |
| Body | 4044 | Not defined | ZeroES | 1 |
| Body | 4070 | Not defined | GPT | 1 |
| Body | 4081 | Defined again | ICML | 6 |
| Body | 4094 | Defined again | ICML | 6 |
| Body | 4786 | Not defined | WLij | 2 |
| Body | 4799 | Not defined | WL | 1 |
| Body | 5055 | Not defined | vLLM | 2 |
| Body | 6636 | Not defined | ECE | 4 |
