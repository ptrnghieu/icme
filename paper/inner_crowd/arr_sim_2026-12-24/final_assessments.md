# Đánh giá cuối của ba reviewer sau phản hồi

# Reviewer 1

## Acknowledgement
Thank you for a direct response that ran the analysis I asked for and reported it even though it overturns a sentence of the paper. I checked the new numbers against the PDF where I could. The averages in G1 and the arithmetic in the W1 table add up, the "Both" row agrees with Table 14 on the best rates, and the W3 differences average to 0.69 and 0.98, which matches Figure 4(b). The new results themselves remain the authors' statements, and the submitted paper is unchanged.

## Status of the weaknesses
| W | Status (resolved / partly resolved / open) | Why (one or two sentences) |
|---|---|---|
| W1 | resolved | The count-matched analysis and its complement answer the question. Correcting the count or the spread closes most of the CLIP-F gap, but only the spread brings the best rate below one; the authors concede that the conclusion's sentence on the rates is wrong and commit to restating the cause in the abstract, §5.3 and §6. |
| W2 | resolved | The maximizer of J isolates the shared rate without labels: 1.2 and 0.9 of the 1.7 points on average, although one of six cases is not significant (+0.21 [−0.52, 0.93]). The authors agree that this works through larger predictions and will move the transferred comparison to §4.2. |
| W3 | resolved | The best constant is now reported with intervals. BALANCE wins on average, but it is significantly worse than four words per clip on MER25 with Omni (−0.78 [−1.47, −0.12]); the constant was chosen with labels, so this is a boundary condition that the text must state, not a defect of the comparison. |
| W4 | open | The answers exist and the search takes about 20 ms per clip, yet neither value is given, although several larger offline analyses were run for this response. The commitment to report both whatever they are, and to draw no conclusion until then, is appropriate but does not supply the evidence. |
| W5 | resolved | The pattern per benchmark for MultiMER will be stated in §4.2; the numbers are already in Table 6. |
| W6 | partly resolved | The qualifier for the main text is adequate. The two additional runs are only promised, so the smallest lead (0.94 [0.15, 1.76] on OV) still rests on one run. |
| W7 | resolved | The averages on the two untouched benchmarks (1.3 and 1.1 over CLIP-F, 2.5 and 3.2 over MBR) equal my own recomputation from Table 6 and will be reported. |
| W8 | resolved | §3.4 will name the symmetric range that Proposition 3 assumes. |
| W9 | resolved | The within-benchmark check shows a weak but non-zero signal (R² 0.02–0.12, rank correlation 0.17–0.34), and the claim will be corrected accordingly. |

## Remaining questions
1. What are the EW-F values of BALANCE for AffectGPT and for the short-answer prompt (W4)?
2. The "as sampled" best rates in the W1 table are 1.87 and 1.61, whereas the rows of Table 14 average 1.74 and 1.63. Is the difference due to treating groups as independent, to exhaustive search, or to how the rate is averaged? Please state this with the table, and add intervals for the differences between BALANCE and CLIP-F.
3. With spread-only correction, CLIP-F is 0.58 points ahead of BALANCE on Omni. Please discuss this case, since it shows that the advantage of equal weights depends on the type of miscalibration.

## Updated scores
Reviewer Confidence: 4
Soundness: 4
Excitement: 3
Overall Assessment: 3.5
Reproducibility: 4
Reason: Soundness rises from 3.5 to 4 because my only Major weakness has been tested with the right analysis and the claim will be narrowed to what it shows, and because G1 and the W3 intervals support the remaining main claims at a clearly stated strength. Overall Assessment stays at 3.5: the conditions I named for a 4 are met by commitments and not yet by the paper, the explanation in the abstract and conclusion has to be rewritten, and W4 is still open. The new results also confirm that the practical gain is modest and comes from predicting more emotions, with a constant size ahead in one of six cases, so Excitement does not change. For a 4 I would need the revised text with the W1 table, the G1 and constant-size results in §4.2 or §5.3, and the two missing BALANCE scores, whatever their values; Reproducibility was already good and is not affected.

# Reviewer 2

## Acknowledgement
I have read the general response and the reply to my review. The response adds one substantive analysis (G1), explains one odd result (W4) and concedes several points directly. The arithmetic of G1 is internally consistent, and it agrees with Tables 1, 3 and 14 up to rounding (0.34 in the response against 0.33 in Table 3). The new EW-F values and intervals themselves cannot be verified from the PDF.

## Status of the weaknesses
| W | Status (resolved / partly resolved / open) | Why (one or two sentences) |
|---|---|---|
| W1 | partly resolved | The exact maximizer of J, with no labels and no fixed rate, exceeds CLIP-F in five of six cases with intervals above zero, on average by 1.2 (Omni) and 0.9 (MiniCPM) of the 1.7 points. This is the evidence I found missing, so my statement that support for the shared rate is weak was too strong as regards its label-free effect. The effect still acts only through prediction size, parity at matched size remains, and the corrected framing in §1, §4.2 and §6 is a promise. |
| W2 | open | The authors confirm that BALANCE was not evaluated on AffectGPT or with the short-answer prompt, and they promise both values. They give neither the values nor a reason, although the 16 answers exist, decoding takes about 20 ms per clip, and other new decoding results are in the response. |
| W3 | partly resolved | "Approaching", the 16 answers in the abstract and conclusion, and the cost ratio in §4.2 would fix the wording. Until the short-answer result is known, parity at the cheaper setting remains untested. |
| W4 | resolved | The authors confirm that near-synonyms fill the slots, and the reported 1.0 to 1.1 groups per wheel explain the low score. The label-informed block still has no tuned group threshold, but no claim depends on it. |
| W5 | partly resolved | Presenting the single-observer reading as a hypothesis beside the annotation pipeline is the right correction. It is promised, not yet made. |
| W6 | partly resolved | The authors agree to discuss this line of work and accept the stated differences. This is a small addition to §2 that I cannot yet see. |
| W7 | partly resolved | The promised statement in §4.1, including the 11 to 24% of reference words and the restriction to wheel groups, would settle the point. |

## Remaining questions
1. What does BALANCE score on the 16 AffectGPT answers and on the 16 short-answer responses, with intervals against CLIP-F? If it is not better than CLIP-F there, how will the statements on trained models and on cost change?
2. In G1, BALANCE exceeds the exact maximizer of J in all six cases, clearly in four. Will the paper say that this extra gain comes from equal weights partly offsetting understated support, and not from better optimization of the metric?

## Updated scores
Reviewer Confidence: 4
Soundness: 3.5
Excitement: 3.5
Overall Assessment: 3.5
Reproducibility: 4
Reason: Excitement rises by half a point because G1 shows that the shared rate has a measurable label-free effect, so the first contribution is more than a conceptual derivation. Soundness stays at 3.5: G1 removes much of my concern in W1, but W2, the other finding that kept the score below 4, is unchanged. The Overall Assessment also stays, since the paper itself has not changed and the comparison with trained systems is still incomplete. For a 4, I would need BALANCE reported in both missing settings with claims that match the outcome, and the G1 table and the matched-size result in the main text.

# Reviewer 3

## Acknowledgement
I thank the authors for a direct and useful response. It gives new tabulations where I asked for them (W1, W3, Question 4) and concedes W2 without defending the original wording. I checked the new numbers against the PDF where possible. The G1 differences agree with Table 1, the confirmed pairs (16-28%) lie within the range I had estimated from §5.3, and the baselines of 1.62 and 1.67 reproduce the printed 0.25 and 0.58.

## Status of the weaknesses
| W | Status (resolved / partly resolved / open) | Why (one or two sentences) |
|---|---|---|
| W1 | resolved | The breakdown answers my question: about half of the predicted pairs contain one confirmed group, and 20-29% contain none, so "most pairs are alternatives" was too strong. The promised wording (co-occurrence predicts joint presence in the reference, and a genuine mixture needs other labels) is what the data support. |
| W2 | partly resolved | The authors agree to present the observer explanation as a hypothesis and to describe the construction of the references in the main text. This is a promise without new evidence, and they do not say whether the last sentence of the abstract will change. |
| W3 | partly resolved | The unit will be defined and the CLIP-F values are now given, but they raise a new point. On OV-MERD+, CLIP-F names 1.66 and 1.74 groups per wheel against 1.66 in the references, so there it does not name fewer groups than annotators do. "Too few emotions" in the abstract then holds only relative to the EW-F optimum, and it should say so. |
| W4 | resolved | The promised text connects prediction length with low reliability, recommends showing support with every emotion, and names anchoring and misattribution as risks. That is all I asked for. |
| W5 | open | The authors confirm that BALANCE was not evaluated in the two settings and promise the values, but they do not give them or explain the omission. CLIP-F was scored on sampled answers in both settings and the search is cheap, so I had expected these two numbers in a response that contains many other new ones. |
| W6 | resolved | The three missing conditions (translated subtitles, English emotion vocabulary, acted expression) will be named in the Limitations. |

## Remaining questions
1. What does BALANCE score with the short-answer prompt on OV-MERD+ and on AffectGPT, on the same answers as CLIP-F?
2. How will the final sentence of the abstract be reworded, given that CLIP-F names at least as many groups as the references on OV-MERD+ and that the explanation by a single observer is now a hypothesis?
3. In G1, equal weights score above the maximizer of J on the human references, although they are slightly worse on J itself. Will the paper say that this extra gain reflects the density of these references and does not follow from the shared-rate argument?

## Updated scores
Reviewer Confidence: 3
Soundness: 3.5
Excitement: 3.5
Overall Assessment: 3.5
Reproducibility: 4
Reason: No score changes. The response confirms my reading of W1 to W3 and improves the planned text. G1 also usefully separates the contribution of the shared rate (about 1.2 and 0.9 of 1.7 points) from that of equal weights. Against this, W5 is still open, one MiniCPM interval for the shared rate alone includes zero (OV-MERD+, +0.21 [−0.52, 0.93]), and the new CLIP-F group counts show that the abstract needs a more careful statement. For an Overall Assessment of 4 I would need the two missing BALANCE scores, with the claim limited accordingly if the lead over CLIP-F does not hold there, and an abstract and conclusion that tie "too few emotions" to the metric and the annotation protocol.
