contract_role: domain

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "One of the neighbouring lines of work listed under (e) bears directly on the method used but is not cited, at least one publication from it that appeared three months or more before the submission deadline can be named, and citing it would change how the contribution is positioned but not whether the findings hold."

### D3: argumentative_coherence
score: not_assessed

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
role=R2
context_ref=phase0/review_target_context.json
context_sha256=35f86b3ad75de3608af96243c37b65ebd283f416570a7d5edc2245ab595a90e8
resolved_digest=ddf1b4b6e84d833dce6c8641bfc65ac43e7ab90db95ad8eafcb83a6b52f4fbbf
selected_criterion_ids=["official.arr.form.excitement","official.arr.form.limitations-impact","official.arr.form.overall","official.arr.form.reproducibility","official.arr.form.soundness","official.arr.guidelines.invalid-criticisms","broad.claim-evidence-alignment","broad.limitation-calibration","broad.method-evidence-alignment","broad.submission-traceability"]
[/REVIEW-TARGET-BINDING]

Calibration status: NOT_CALIBRATED

**Domain assessment.** The paper asks how many emotions an OV-MER system should output. Its answer is a decoder that assembles a set of words from 16 sampled answers by maximising expected precision plus expected recall. The linear trade-off for averaged metrics and the assembly of sets from samples are inherited, and the paper says so. New for OV-MER are the reading of EW-F as a corpus-level metric, the fixed equal-weight decoder that follows from it, and a careful study of what the sampled answers and the size of the references do to the score. I recomputed what the tables allow (F from P and R in Table 26, the averages of Table 1, the differences and ranges quoted in §4 and §5) and found no numerical error. My two main concerns are about scope. Both the empirical case for λ = 1 and the average advantage of the shared trade-off at equal group counts come from EmoS-MELD.

**Why D2 is warn.** Warn condition (4) holds (W6; W5 is a related line), and so does warn condition (1) (W4). I considered block condition (5) for the claim in W11 and do not apply it: the claim holds against every competing decoder in Table 1, the exception is a variant of the same method that needs the whole test set, and the paper prints the numbers. Block condition (4) does not apply either, because §5.4 and the Ethical Considerations say that the references record perceived emotion and that their number is a property of the annotation. W1 and W2 concern statements in §5.3 and §5.4 whose exceptions are printed in the tables; they weaken the analysis but meet no block condition.

### S1: Inherited results are credited where they are used
**Evidence Anchor**: text: §3.3, p. 3, "Similar linearizations are known for corpus-level BLEU"

The linear trade-off, the assembly of sets from samples (Raina and Gales, 2023), the loss bound for approximate rates and the concurrent threshold of Kotte (2026) are each named next to the step that uses them. The paper makes no priority claim.

### S2: The strongest prior-art decoder is built, and the two design choices are separated
**Evidence Anchor**: table: Table 4, p. 10

CLIP-F, the expected per-clip F-score over assembled sets, is what the literature already offers, and it beats MBR in all eight cases of Table 1. Including it makes the reported margin honest. Table 4 crosses output space and objective, so the reader sees what each contributes to the gain over MBR. The voting rules also get group-level versions and tuned cutoffs.

### S3: Benchmarks and scoring are documented to the depth that OV-MER needs
**Evidence Anchor**: text: App. C.5, p. 26, "MER2025 ranks systems by the average of EW-F at the two levels"

The definition of EW-F matches the official one as I know it from the OV-MER and AffectGPT papers. The paper prints the extraction prompt, tests the four-label limit (Table 20), reports level 2 and per-clip F-scores (Table 16), and states clip overlap, excluded clips and mapping coverage (App. B.1, Table 9).

### S4: Solid evidence that voting on words discards information
**Evidence Anchor**: table: Table 19, p. 29

Group support separates correct from incorrect candidates much better than word support (AUROC 0.76–0.83 against 0.58–0.62 with the main backbone). Answers to other clips and overall group frequency serve as controls. This is directly useful for OV-MER ensembles that still vote on words.

### S5: Negative results are reported where they limit the method
**Evidence Anchor**: table: Table 28, p. 36

The number of groups in the answers, the entropy of the votes and a regression on these quantities all fail to predict how many groups a reference names. The paper also shows that the gain nearly vanishes for a model trained with reinforcement learning (Table 3), and that where BALANCE and MBR differ, BALANCE is the one further from the reference on 38–47% of the clips (Table 21).

### S6: The comparison with trained systems includes an equal-budget check
**Evidence Anchor**: table: Table 3, p. 8

The published scores in Table 2 rest on one answer. Table 3 re-runs the public AffectGPT and AffectGPT-RL checkpoints with the official code and 16 answers. With BALANCE on both sides, the frozen model is 1.4 points above AffectGPT-RL and the interval includes zero (§4.3). This supports the words "on par" better than Table 2 can.

### W1: The empirical case for λ = 1 rests on EmoS-MELD, the one benchmark with a closed label inventory
**Severity**: Major
**Evidence Anchor**: table: Table 27, p. 36, block EW-F relative to λ = 1
**Confidence**: 4 — OV-MER benchmark construction and decoding; numbers recomputed

§5.4 defends the fixed rate with averages over four benchmarks: a rate taken from the other three "brings no gain", and the best single rate in hindsight is "only 0.3 points better on average". Both averages hide a split.

- On the three MER benchmarks, λ = 1.25 and λ = 1.5 score above λ = 1 in all six pairs of backbone and benchmark. The mean gain of λ = 1.5 is 0.97 points with the main backbone and 0.84 with MiniCPM-o-2.6. That is about half of what BALANCE gains over CLIP-F on the same benchmarks (1.68 and 1.70, from Table 17). The rate taken from the other benchmarks is never worse there (+0.01 to +0.62, Table 5).
- Only EmoS-MELD reverses the sign (−2.39 and −1.22). Its references come from the fixed GoEmotions inventory: 26 distinct words, against 193 to 583 on the others (Table 9). Its 1.3 words per clip follow from the two-vote rule that the authors apply (App. B.1). With one vote, the cost of λ = 1.5 drops from 1.39 to 0.15 points and the interval includes zero (Table 31, main backbone).
- Sparse references alone do not produce the reversal. MER2025-FG references thinned to about the same density still prefer a rate above 1 and lose only 0.10 points at λ = 1.5 (Table 30).

The paper prints these numbers and says that higher rates help where references are dense. It does not say that the only empirical case against a moderately higher rate is a data set with a closed inventory. On the three benchmarks with open-vocabulary references, the evidence favours a recall-leaning rate, and λ = 1 is a hedge against another kind of annotation.

Fix: call EmoS-MELD a closed-inventory stress test in §4.1, give the averages of §5.4 for the three MER benchmarks separately, and present λ = 1 as the choice for an unknown annotation protocol, not as the default for OV-MER. A stronger option is a further test set with sparse but free-form references.

### W2: At equal group counts the shared trade-off has no overall advantage on the three MER benchmarks, and the text gives another picture
**Severity**: Major
**Evidence Anchor**: table: Table 24, p. 34, lower block, row CLIP-F
**Confidence**: 4 — F-measure optimisation and set decoding; numbers recomputed

The argument of the abstract is that a per-clip objective does not fit EW-F and that one trade-off shared by all clips does. §5.3 says of the rate that varies between clips: "This difference determines the gain over" CLIP-F (p. 12). Table 24 is the test, because it removes differences in size. EW-F counts groups, so the lower block is the relevant one. There, BALANCE minus CLIP-F is:

- main backbone: −0.66 [−1.18, −0.13], −0.14 and −0.06 on the MER benchmarks, +1.10 on EmoS-MELD;
- MiniCPM-o-2.6: +0.29, +0.63 [0.10, 1.15] and −0.01 on the MER benchmarks, +1.06 on EmoS-MELD.

The mean over the six MER cases is +0.01 (+0.33 at equal numbers of words). On these benchmarks, a per-clip objective with a larger β does on average as well as the shared rate at this size, so the gain of BALANCE in Table 1 comes from predicting more groups. The reported "average is 0.3 points" comes from EmoS-MELD. The text also omits the negative result. For equal words, it says that the intervals that exclude zero are "always in favor of" BALANCE. For equal groups, it gives only the average, although one interval excludes zero against BALANCE on MER2025-FG.

Two points count for the authors. The Limitations concede that the difference at equal size is small, and the tuned variants favour the shared rate (+0.11 to +1.20, six of eight intervals, Table 17). The evidence is mixed, and the text should say so.

Fix: report the lower block of Table 24 per benchmark in §5.3, with the loss, and state that at λ = 1 the gain over CLIP-F on the MER benchmarks comes from the number of groups. A stronger option is to compare both objectives over the whole range of group counts on all three runs, and to add CLIP-F with one fixed β as a label-free baseline.

### W3: The paper does not say how much of the transfer loss density explains
**Severity**: Minor
**Evidence Anchor**: table: Table 30, p. 37, row Words, k = 2
**Confidence**: 4 — benchmark annotation; shares recomputed from Tables 30 and 31

The abstract says that density "helps explain why settings tuned on one benchmark can be harmful on another". The direction is well shown, the size is left open. The tables allow an estimate. When MER2025-FG references are thinned to 1.03 groups per wheel, the effect of λ = 2 against λ = 1 falls from +2.38 to −0.47 points. On EmoS-MELD, at 0.98 groups, it is −2.54. Density thus accounts for a little over half of the change between the two benchmarks, but for less than a fifth of the actual loss on EmoS-MELD. The rate 1.5 gives the same picture (+1.73, −0.10 and −1.39). The theory also misses the level: the rule λ = sℓu of App. A.2, with s and κ from Table 6, gives rates of 0.35 to 1.08, below the best rate (0.8 to 2.0) in all eight cases. The Limitations say only that density does not account for "all of the difference between benchmarks".

Fix: report these shares in §5.4 and name the other candidates: closed inventory, language, vote rule, and the merged system outputs from which the annotators of the two densest benchmarks started (App. B.1).

### W4: The three-vote condition changes the clips, not only the density
**Severity**: Minor
**Evidence Anchor**: text: §5.4, p. 13, "while the clips, the language, and the answers stay the same"
**Confidence**: 5 — direct comparison of the sentence with Table 31

Table 31 scores 1,931 clips for one vote and for two votes, but 913 for three. Between two and three votes the references hardly get sparser (0.98 to 0.91 groups per wheel), yet the cost of λ = 1.5 grows from 1.39 to 2.35 points with the main backbone. That growth reflects which clips and labels remain, so these figures should not support the sentence "Density alone is thus sufficient". Correct the text and score all three conditions on the same 913 clips, which needs no new answers.

### W5: The agreement analysis does not mention semantic entropy
**Severity**: Minor
**Evidence Anchor**: absence: §2 and §5.1 — expected a citation of work that measures the agreement of sampled answers by meaning; checked §2, §5.1, App. D.1 and the reference list (p. 15–18)
**Confidence**: 4 — uncertainty estimation from sampled answers

§5.1 groups sampled answers by meaning, takes the entropy over the groups and offers it to "flag uncertain predictions". From my own knowledge, this is the idea of semantic entropy: Kuhn et al. (2023) cluster sampled answers by meaning and use the entropy over the clusters as uncertainty, and Farquhar et al. (2024) use it to detect unreliable answers. Cite this work and say what differs here: the classes are fixed and made by people (emotion wheels), and the test is against emotion references.

### W6: The question of how many labels to output has a literature that is not cited
**Severity**: Minor
**Evidence Anchor**: absence: §2 (F-Measure Optimization) and §5.4 (Estimating the reference size) — expected work on choosing the number of labels to output; checked §2, §3.5, §5.4 and the reference list (p. 15–18)
**Confidence**: 4 — multi-label and set-valued prediction

From my own knowledge, three lines are close:

- Set-valued prediction chooses the subset of classes with the best expected utility when precision and recall compete (del Coz et al., 2009; Mortier et al., 2021). The happy/nervous example in §3.5 is this problem.
- Multi-label work sets the cutoff so that the number of predicted labels matches that of labelled data (Read et al., 2011). §5.4 looks for this kind of remedy.
- Yuan et al. (2020) study how many keyphrases to generate and how to score a variable number.

The average number of labels per item is usually called label cardinality (Tsoumakas and Katakis, 2007). Citing this work would show that the novelty lies in the corpus-level metric, the sampled evidence and the study of OV-MER references, not in the question itself.

### W7: The closest decoders are described too briefly to show what is new
**Severity**: Minor
**Evidence Anchor**: text: §2, p. 2, "although a recent challenge system selects its label set with EW-F in mind"
**Confidence**: 3 — decoding literature known; the content of Wan et al. (2026) cannot be checked here

This clause is all that the paper says about Wan et al. (2026), apparently the OV-MER system closest to its idea. It does not say which utility is used, whether it is computed per clip or over the corpus, whether labels are needed, or why the system is not a baseline. The Introduction, where the gap is stated, does not mention it. I cannot check that paper, so this is a gap in the description and not a claim of overlap.

Two other relations need one sentence each. As I remember their abstract, Raina and Gales (2023) also vary the reward to trade precision against recall. If so, BALANCE differs from their decoder by the reward P + R and by matching groups (not verifiable from the PDF). And BALANCE is itself MBR decoding with the utility ½(P + R) over an enlarged hypothesis space, in the sense of Bertsch et al. (2023). §3.5 comes close to this but never says it.

Fix: add a small table with hypothesis space, utility and labels needed for each decoder.

### W8: The equal-weight objective was already the score of an earlier open-vocabulary track
**Severity**: Minor
**Evidence Anchor**: text: §2, p. 2, "OV-MER was introduced together with an evaluation based on emotion wheels"
**Confidence**: 4 — MER challenge series, from memory

From my own knowledge, not verifiable from the PDF: the MER 2024 challenge (Lian et al., 2024) had an open-vocabulary track before the paper cited here. Participants could give any number of labels in any category. Systems were ranked by the mean of set-level accuracy (precision in this paper) and set-level recall, with synonym groups from an LLM. That score is ½(P + R). It is additive over clips, so Eq. 4 is its exact expected-utility decision, clip by clip. The paper should cite the track and state this link, which gives the equal weights a second and simpler reading.

### W9: The decoder can only output words from the scorer's own mapping
**Severity**: Minor
**Evidence Anchor**: text: §3.4, p. 4, "words that appear in the most answers and belong to the official mapping"
**Confidence**: 5 — stated in the paper; coverage read from Table 9

The task asks for free-form words, but the candidates are limited to the word list of the official EW-F mapping. The list omits 7–9% of the words sampled from the main backbone, 13–17% of those from MiniCPM-o-2.6 (App. B.3) and 55% of the distinct reference words of MER2025-FG (Table 9). EW-F ignores these words too, so no score shows the restriction. The contribution list says that BALANCE needs "neither training nor labels". It should add that it needs the metric's mapping at decoding time, and the Limitations should name the closed output list.

### W10: The mixed-emotion framing has no source, and co-occurrence is not what the method improves
**Severity**: Minor
**Evidence Anchor**: text: Abstract, p. 1, "saying too little overlooks part of what a person feels"
**Confidence**: 4 — affective computing and emotion annotation

The references record what observers perceive. The Ethical Considerations say so, but the abstract speaks of what a person feels. The premise that one label rarely suffices and the two opening examples have no source, and the reference list contains no work from psychology (for example Larsen et al., 2001, on mixed feelings, or Cowen and Keltner, 2017, on blended categories). Table 25 also qualifies the title. When BALANCE predicts two groups on a wheel, both are in the reference less often than for MBR in all eight cases (with the main backbone, 28.1% against 42.0% on MER2025-FG and 3.0% against 5.2% on EmoS-MELD). §5.3 gives these shares for BALANCE only. The Limitations do say that some predicted emotions are alternatives.

Fix: speak of perceived emotion in the abstract, add sources, and report the comparison with MBR in §5.3.

### W11: The claim of the "highest EW-F among label-free decoders" has an exception inside the paper
**Severity**: Minor
**Evidence Anchor**: table: Table 6, p. 20, rows with the EW-F of λ = 1 minus that of the maximiser of J
**Confidence**: 5 — direct reading of Tables 5, 6 and 13

The abstract and the conclusion state the claim without a limit. The exact maximiser of J needs no labels either (Table 5), and it scores 0.22 and 0.37 points above BALANCE on EmoS-MELD. With the smaller backbone, CLIP-F is level there (59.50 against 59.49, Table 13). The claim does hold against every competing decoder in Table 1 and, on the average of the four benchmarks, against the maximiser of J. Say that, and add the maximiser of J to Table 1, since it is the decoder that Proposition 1 prescribes.

### W12: Figure 3(c) shows the latency of BALANCE without its accuracy
**Severity**: Minor
**Evidence Anchor**: text: §4.4, p. 7, "With this prompt, the frozen model scores 66.0 and 66.6"
**Confidence**: 5 — §4.4, App. B.5 and Table 3 read together

For the short-answer prompt, the only EW-F given is that of CLIP-F. Table 3 has the same gap for AffectGPT. In both cases the answers are already sampled and the search takes about 20 ms per clip, so the values are cheap to add. They matter because these are the only tests of the decoder with another prompt and with a model trained by supervised fine-tuning alone. The Limitations mention the second gap. No reason is given for either.

### W13: The motivation counts words, although the metric counts groups
**Severity**: Minor
**Evidence Anchor**: figure: Figure 1(d), p. 1
**Confidence**: 4 — figure compared with Tables 5 and 23

Figure 1(d) suggests that the best prediction size moves from about 3 words on EmoS-MELD to about 7 on MER2025-FG. The curves use the Agent-MER rule, which keeps synonyms, and only App. D.5 says so. With BALANCE the best size moves by one word, from 2.70 to 3.70 (Table 23). In the same way, the range of 1.3 to 6.2 reference words in the Introduction is a factor of 4.8, but EW-F sees 0.98 to 2.19 groups per wheel, a factor of 2.2 (Table 5). Name the rule in the caption and give the range in groups.

### Literature Coverage
- Reference date: unknown (the manuscript states no date). Coverage date: 2026-12-23, the review date.
- Coverage: OV-MER systems, MBR decoding and F-measure optimisation are covered well and up to date. Missing are semantic uncertainty (W5), set-valued and label-count prediction (W6), the 2024 open-vocabulary track (W8) and the psychology of mixed emotion (W10). Every work that I suggest appeared in 2024 or earlier, so none can postdate the manuscript.
- Integration: Related Work is organised by theme and selective. The gap is convincing against OV-MER systems and less clear against general decoding (W7).
- Later work the authors may want to note: None.

### Questions for Authors
1. Which utility do Wan et al. (2026) maximise, per clip or over the corpus, and with or without labels?
2. Is the two-vote rule for EmoS the rule of the release, and does the EmoS paper itself report EW-F?
3. The caption of Table 2 calls its sources peer-reviewed. MER-R1 is listed as ICLR 2027 with an arXiv number from June 2026. Is its acceptance public? (Not verifiable from the PDF.)
4. Were the published scores in Table 2 computed with the same extractor, mapping and wheel level as yours?
5. What does CLIP-F score with one fixed β above 1 for all benchmarks? This is the per-clip counterpart of a fixed λ. The tables report β = 1, β tuned on each benchmark, and β matched in size.
6. How often did USC fall back to the first description? Its average of 57.42 is close to that of one sampled answer (56.33 in the first run, from Table 11).

### Minor Issues
- p. 2: "Existing decoders keep frequent words" is attributed to Wang et al. (2023). Self-consistency returns the most frequent final answer, as §2 says correctly. The rule for single words is an adaptation.
- p. 7: MBR is said to need additional LLM calls. The extra call is the greedy answer that the authors add (App. B.3). On OV-MERD+ the score is 68.21 with it (Table 11) and without it (Table 3), so MBR need not be the slower decoder in Figure 3(b).
- §4.1: say that the MER2025 challenge ranks systems by the mean of level 1 and level 2. At present only App. C.5 does.
- Abstract: put the cost next to the parity claim (10.6 times the GPU time of AffectGPT-RL, §4.4).
- App. B.1: MELD is a data set made from a television series, not a television series.
- The name CLIP-F is easy to confuse with the CLIP image encoder.

Works that only the manuscript attests, such as Wan et al. (2026), are left out of this block.

~~~yaml suggested-references
- title: "Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation"
  authors: ["Kuhn, L.", "Gal, Y.", "Farquhar, S."]
  year: "2023"
  doi: null
  arxiv_id: "2302.09664"
- title: "Detecting hallucinations in large language models using semantic entropy"
  authors: ["Farquhar, S.", "Kossen, J.", "Kuhn, L.", "Gal, Y."]
  year: "2024"
  doi: "10.1038/s41586-024-07421-0"
  arxiv_id: null
- title: "Learning Nondeterministic Classifiers"
  authors: ["del Coz, J. J.", "Díez, J.", "Bahamonde, A."]
  year: "2009"
  doi: null
  arxiv_id: null
- title: "Efficient set-valued prediction in multi-class classification"
  authors: ["Mortier, T.", "Wydmuch, M.", "Dembczyński, K.", "Hüllermeier, E.", "Waegeman, W."]
  year: "2021"
  doi: null
  arxiv_id: null
- title: "Classifier chains for multi-label classification"
  authors: ["Read, J.", "Pfahringer, B.", "Holmes, G.", "Frank, E."]
  year: "2011"
  doi: "10.1007/s10994-011-5256-5"
  arxiv_id: null
- title: "One Size Does Not Fit All: Generating and Evaluating Variable Number of Keyphrases"
  authors: ["Yuan, X.", "Wang, T.", "Meng, R.", "Thaker, K.", "Brusilovsky, P.", "He, D.", "Trischler, A."]
  year: "2020"
  doi: "10.18653/v1/2020.acl-main.710"
  arxiv_id: null
- title: "Multi-Label Classification: An Overview"
  authors: ["Tsoumakas, G.", "Katakis, I."]
  year: "2007"
  doi: null
  arxiv_id: null
- title: "Minimum Bayes' risk decoding for system combination of grammatical error correction systems"
  authors: ["Raina, V.", "Gales, M."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "It's MBR All the Way Down: Modern Generation Techniques Through the Lens of Minimum Bayes Risk"
  authors: ["Bertsch, A.", "Xie, A.", "Neubig, G.", "Gormley, M."]
  year: "2023"
  doi: null
  arxiv_id: "2310.01387"
- title: "MER 2024: Semi-Supervised Learning, Noise Robustness, and Open-Vocabulary Multimodal Emotion Recognition"
  authors: ["Lian, Z.", "Sun, H.", "Sun, L."]
  year: "2024"
  doi: null
  arxiv_id: "2404.17113"
- title: "Can people feel happy and sad at the same time?"
  authors: ["Larsen, J. T.", "McGraw, A. P.", "Cacioppo, J. T."]
  year: "2001"
  doi: "10.1037/0022-3514.81.4.684"
  arxiv_id: null
- title: "Self-report captures 27 distinct categories of emotion bridged by continuous gradients"
  authors: ["Cowen, A. S.", "Keltner, D."]
  year: "2017"
  doi: "10.1073/pnas.1702247114"
  arxiv_id: null
- title: "Self-consistency improves chain of thought reasoning in language models"
  authors: ["Wang, X.", "Wei, J.", "Schuurmans, D.", "Le, Q.", "Chi, E.", "Narang, S.", "Chowdhery, A.", "Zhou, D."]
  year: "2023"
  doi: null
  arxiv_id: "2203.11171"
~~~
