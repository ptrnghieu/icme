contract_role: perspective

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "the abstract or conclusion speaks more broadly than the tests and the qualifier appears only elsewhere in the paper"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_parallel_conflicts: []

[REVIEW-TARGET-BINDING v1]
target_review_id=f1-arr-15e75ad-r1
consumer_id=external_panel
role=R3
context_ref=phase0/review_target_context.json
context_sha256=35f86b3ad75de3608af96243c37b65ebd283f416570a7d5edc2245ab595a90e8
resolved_digest=ddf1b4b6e84d833dce6c8641bfc65ac43e7ab90db95ad8eafcb83a6b52f4fbbf
selected_criterion_ids=["official.arr.form.excitement","official.arr.form.limitations-impact","official.arr.form.overall","official.arr.form.reproducibility","official.arr.form.soundness","official.arr.guidelines.invalid-criticisms","broad.claim-evidence-alignment","broad.limitation-calibration","broad.method-evidence-alignment","broad.submission-traceability"]
[/REVIEW-TARGET-BINDING]

Calibration status: `NOT_CALIBRATED`

### Summary

I read the paper as an affective scientist who studies how observers name emotions. Derived numbers below are my own recomputation from the printed tables. I cannot judge the proofs or the baseline code.

A model watches a clip and lists emotion words. The score maps these words and the observers' words to groups, averages precision and recall over the benchmark, and then combines them. The paper shows that under this score every clip should use the same exchange rate between precision and recall. It fixes the rate at one and obtains the best score among label-free decoders. An outsider can follow all of this.

For my field the most interesting result is not the decoder. It is that the number of labels to predict belongs to the way a benchmark was annotated, and that the model's own answers do not reveal it (§5.4). The main problem is that page 1 tells a different story. There, several labels are the mixed feelings of one person. In the results, they are often alternatives among which the answers do not decide. The paper says so, but only near the end. That reading is the right one and belongs at the front. No EW-F result would change.

### How the checks of my plan came out

- **Check 1, terms**: a warn trigger holds. The introduction uses the emotion-wheel F-score without saying what a wheel is or that words are compared by group (W6). I also considered block, because emotions are counted in words in one place and in groups in another (W4). It does not hold: the claim that the best rate follows density means the same in both units.
- **Check 2, task and score**: no trigger holds. Input, output, labels and score can be recovered from §3.1, §4.1, App. A.1 and App. B.1, and Figure 2 with App. A.5 is a complete worked example. How the references of OV-MERD+ were made is missing (W5), but an outsider can still say what an improvement consists of.
- **Check 3, borrowed claims**: a warn trigger holds. The opening premise about single labels has no source (W3). Only the motivation rests on it.
- **Check 4, reach**: a warn trigger holds, the one quoted under D4 (W2). Block does not hold, because p. 15 contains the qualifier.
- **Check 5, consequences**: no trigger holds. The paper says what to report (p. 14), how to read a long prediction and who may be harmed (p. 15), and where the finding may not carry over (pp. 14–15).

### Assumption audit

- **Explicit**: the references differ from the answers only in density (Proposition 2). The Limitations say so, and App. D.6 shows where this ends: at 0.98 groups per wheel the best rate is about 1.3 on thinned MER2025-FG and 0.8 on EmoS-MELD.
- **Implicit**: a second label is a second emotion in the person (W1); more words are more emotions (W4); an omission costs as much as a false attribution (W7); there is always an emotion to name (W8).
- **Paradigmatic**: agreement with pooled labels is correctness. In my field the spread among observers is data in its own right, and work on human label variation in NLP says the same (Plank, 2022).

### S1: The results are turned into a reading rule for users

The paper tells the person who receives the output what a long list means: the model is less certain, and the words are candidates. In my experience few papers on emotion recognition take this step. Here it follows from the paper's own analysis (§5.3 and §5.4).

**Evidence Anchor**: text: p. 15, Ethical Considerations "a list of plausible emotions and not as a finding that all of them are present"

### S2: The number of labels is shown to depend on how the references were made

Thinning the references of MER2025-FG from 2.2 to 0.7 groups per wheel lowers the best rate from 2.0 to 1.1 with the same clips and the same answers. Changing the vote threshold on EmoS-MELD moves it too (Table 31). This is a controlled demonstration, and it leads to usable advice: report the density with every tuned cutoff (p. 14). It matters to anyone who scores sets of labels against pooled annotations, in any task.

**Evidence Anchor**: table: Table 30, p. 37, selected rate from 1.12 (one distinct emotion kept) to 2.00 (full references)

### S3: An outsider can follow the decision and check it by hand

The clip annotated as happy and nervous in §1, the 11-of-16 example with its one-third and one-eighth rule in §3.5, Figure 2 and Figure 8 make a corpus-level objective concrete. I recomputed the example in §3.5, and its numbers are right.

**Evidence Anchor**: figure: Figure 8, p. 18, the three numbered steps from words to groups to the averaged score

### S4: The paper says openly what the gain is not

On OV-MERD+ and EmoS-MELD with the main backbone, BALANCE is further from the reference than MBR on more clips than it is closer (46.6 against 45.1% and 45.1 against 36.2% of the clips where the two differ). The Limitations repeat this, and §4.4 gives the price: 43.1 GPU-seconds per clip against 4.1 for AffectGPT-RL. A reader from another field is not led to believe that a higher EW-F means a better answer for every clip.

**Evidence Anchor**: table: Table 21, p. 31, rows closer to the reference and further from the reference, columns OV and EmoS of Qwen2.5-Omni-7B

### W1: Page 1 presents the predicted set as mixed feelings, but the results show that it is often a list of alternatives

The title, the first sentence of §1 and the example of a clip annotated as *happy* and *nervous* present several predicted emotions as emotions that one person has at once. The results describe something else:

- In §3.5 (p. 4) the same two words return. Eleven answers say only *happy*, five say only *nervous*, none says both, and BALANCE returns both.
- Of the pairs of groups that BALANCE covers on a wheel, 37–48% are not named together by even two of the 16 answers. The reference contains both groups of a pair in 28.1, 23.1, 18.7 and 3.0% of the cases on the four benchmarks (28.2, 21.1, 16.4 and 2.1% with MiniCPM-o-2.6). For MBR these shares are 42.0, 40.0, 28.2 and 5.2% (39.7, 33.0, 20.4 and 3.7%), higher in all eight cases (Table 25, p. 35). In fairness, BALANCE finds more true pairs in total, because it names 2.2–2.6 times as many. §5.3 reports the confirmed share only for BALANCE, only split by co-naming, and only on the MER benchmarks.
- Ignoring which groups were named together changes EW-F by at most 0.3 points (Table 4, p. 10). Co-occurrence thus plays almost no part in the gain, and the score gives the same credit to a mixture and to a hedge.
- Within a benchmark, the number of groups that BALANCE names is unrelated to the number in the reference (ρ from −0.10 to +0.06; Table 28, p. 36).

The authors know this. §5.3 names the two sources of a pair, and p. 15 says plainly that some predicted emotions are alternatives. My objection is not to that limitation but to its place: the title, the abstract, the introduction and the conclusion do not carry it.

**Why it matters**: BALANCE's longest lists (4.1–5.0 words, §5.3) come from the fifth of the clips on which the answers agree least, and there its per-clip F-score is lowest on every benchmark (Figure 9, p. 30). A reader of page 1 will take such a list for a rich emotional state. It is the case in which the model knows least. I rate this Major because it changes what the title, the abstract and the conclusion may claim; the EW-F results stand.

**Suggestion**: say in the abstract, after the *happy* and *nervous* example and in the conclusion that a predicted set may hold alternatives as well as emotions that occur together. Give the confirmed shares of Table 25 in §5.3 for BALANCE and MBR on all four benchmarks. The title can stay if the introduction resolves its double meaning. Machine learning has two names that would settle the matter in one sentence: multi-label prediction, where all labels hold, and set-valued prediction, where one holds and the set hedges (Mortier et al., 2021).

A stronger version would use the votes behind Table 31. On EmoS-MELD the gain of BALANCE over CLIP-F is 1.04 points when one vote suffices and −0.15 when all three observers must agree (1.21 and −0.16 with MiniCPM-o-2.6). This suggests that the added words are what one observer saw and the others did not. If a direct count confirms it, the list shows the range of human perception, which would be a better story than mixture.

**Severity**: Major
**Evidence Anchor**: text: p. 1, §1 "A nervous laugh can mix amusement with unease" set against p. 15, Limitations "Some of the predicted emotions are therefore alternatives and not emotions that occur together"
**Confidence**: 4 — core expertise in the perception of blended emotions; all shares recomputed from Table 25

### W2: The abstract speaks of what a person feels, but the tests measure what observers perceive

The abstract says that a short answer overlooks part of what a person feels and that a long one attributes emotions that are not present. The experiments compare a model's words with observers' words, mostly for acted scenes from films and series. The paper states this difference only on p. 15, under Ethical Considerations. The introduction, §3.1 and §4.1 never say that the references record perceived emotions.

**Why it matters**: perceived and felt emotion are different quantities, and facial movements alone are weak evidence of the second (Barrett et al., 2019). The wording on absent emotions is also too strong. On EmoS-MELD the two-vote rule removes about half of the categories that some observer chose (2.59 against 1.31 per clip, Table 31), so a predicted emotion can count as an error although one of the observers saw it.

**Suggestion**: write in the abstract about emotions that observers perceive, and add one clause to §3.1 that defines the reference as observers' perception of a character.

**Severity**: Minor
**Evidence Anchor**: text: p. 1, Abstract "saying too little overlooks part of what a person feels"
**Confidence**: 5 — core expertise in perceived versus felt emotion

### W3: The premise that one label is rarely enough has no source, and the paper's own votes do not clearly support it

The first sentence of the abstract carries the motivation, and the introduction repeats it through examples. No study of human emotion is cited for it. The only benchmark for which separate votes are reported points the other way, at least for agreed labels. Of the 5,000 re-annotated MELD clips, 2,268 (45%) have no emotion that two of the three observers chose, neutral and unsure not counted (App. B.1). The remaining references contain 1.31 categories on average, so at least about 69% of them contain exactly one. The average observer chose about 1.5 categories per scored clip, while the three together chose 2.6. This is my calculation from Table 31: (2.59 + 1.31 + 1.08 × 913/1,931) / 3. When votes are pooled, part of the density is therefore observers who see different things, not one observer who sees several.

**Suggestion**: cite evidence for the premise, for example Larsen et al. (2001) on feeling happy and sad at the same time and Cowen and Keltner (2017) on gradients between categories, and soften the wording. Report the number of categories per annotator. Say in §4.1, not only in the appendix, how many clips were left out because no emotion was agreed.

**Severity**: Minor
**Evidence Anchor**: text: p. 1, Abstract "Human emotions are expressed and perceived in ways that a single label rarely captures in full."
**Confidence**: 4 — core expertise; the calculation assumes three votes per clip, as App. B.1 states

### W4: Table 1 suggests that BALANCE names too few emotions, while the unit of the metric shows too many on two benchmarks

In a paper about how many emotions to predict, the unit matters. Table 1 counts words: 2.7 per prediction against 4.1 per reference. The score and §5.4 work with groups per wheel. There BALANCE names 2.07, 1.74, 1.92 and 2.16 groups with the main backbone, and the references 2.19, 1.74, 1.66 and 0.98. The main table thus suggests a third too few. In groups it is a fifth too many on average and 2.2 times as many on EmoS-MELD, where precision is 49.8 (Table 26). Figure 7a shows both curves, but no sentence states the result. The densities quoted in §1 also differ by a factor of 4.8 in words and only 2.2 in groups.

**Suggestion**: add groups per prediction and per reference to Table 1, and state the EmoS-MELD case in §5.4. It is the clearest instance of the second error that the abstract warns about.

**Severity**: Minor
**Evidence Anchor**: table: Table 28, p. 36, rows References and BALANCE (groups per wheel), read against the Words column of Table 1, p. 6
**Confidence**: 5 — recomputed from the printed tables

### W5: The language of the MER benchmarks and the annotation procedure of OV-MERD+ are not reported

§5.4 calls the number of emotions a property of the annotation procedure, and the conclusion proposes to condition the decoder on the guidelines. To use this, a reader has to know the procedures. App. B.1 describes them for MER2025-FG, MER2026-FG and EmoS. For OV-MERD+, on which the headline gain from 61.75 to 70.07 rests, the paper says only that the references are human-verified. The language of the MER clips is never named: the paper says that the benchmarks differ in language and that the English subtitles are a translation. In which language the observers named emotions is not stated either. (From my own knowledge, not verifiable from the PDF, the clips come from Chinese films and series.)

**Why it matters**: this is not a request for more languages. At equal density the best rate still differs (about 1.3 against 0.8, App. D.6), and the missing facts are candidates for the rest. Cultures differ in how often people report mixed emotions (Miyamoto et al., 2010). The options that respondents are given change what and how much they choose (Russell, 1993; Smyth et al., 2006), and here some annotators started from merged system outputs and others from fixed categories. The caveat about other cultures on p. 15 also says little while the culture at hand has no name.

**Suggestion**: extend Table 9 by source, spoken language, language of the labels, starting list, label set, number of annotators and agreement rule, in the spirit of a data statement (Bender and Friedman, 2018).

**Severity**: Minor
**Evidence Anchor**: absence: §4.1 and App. B.1 — expected the spoken language of the MER benchmarks, the language of their labels and the annotation procedure of OV-MERD+; checked all 38 pages for language names and for every mention of OV-MERD+, including captions and Table 9
**Confidence**: 4 — core expertise in labelling procedures; the absence was confirmed by text search

### W6: The five wheels decide what counts as one emotion, but the paper never says which wheels they are

The introduction names the emotion-wheel F-score without a gloss; §3.1 and Figure 8 explain it. Beyond citing the papers that introduced the metric, no section names the five wheels, says where they come from or lists the groups of wheels 2 to 5. In psychology a wheel is a model in which neighbourhood and opposition carry meaning (for example Scherer, 2005). Here it is a lookup table, and the paper should say so.

**Why it matters**: Figure 2 shows how much hangs on the table. By their colours, [word withheld] belongs to the group [withheld] and [word withheld] to the group [withheld]. The running example thus counts as two emotions what a classic study of emotion words puts into one anger family (Shaver et al., 1987). Coverage is visible only in Table 9: 24.1% of the word occurrences in the MER2025-FG references are outside the mapping and do not count, and up to 571 of 1,931 EmoS-MELD clips are left out on one wheel. BALANCE can return only mapped words, so its output is less open than the free-form words of the abstract.

**Suggestion**: name the wheels and list their level-1 groups in App. A.1, gloss wheel and group in the introduction, and put the coverage numbers next to the sentence in the Limitations that results depend on the mapping.

**Severity**: Minor
**Evidence Anchor**: absence: App. A.1 and Figure 8 — expected the names, the origin and the groups of the five wheels; checked §1, §3.1, §4.1, App. A.1, App. B.1 to B.3, the Limitations and all captions
**Confidence**: 4 — core expertise in emotion taxonomies; group membership in Figure 2 read from the colours

### W7: Equal weights are called safest, but the harm that the paper names lies on one side

§3 takes EW-F as the utility, and BALANCE gives a point of recall the same weight as a point of precision, so missing an emotion and naming a false one are treated alike. The Ethical Considerations name only the second as harmful. From the side of the observed person, BALANCE moves towards the riskier error: its precision is below that of CLIP-F in all eight cases, by 1.4–2.4 points (Table 8). In Figure 2, the group that it adds to the MBR answer on wheel 1 is [withheld] ([word withheld]), and no word in the human reference falls into it. The remedy is already in the paper but not mentioned: the rate λ expresses how much an omission should count against a false attribution. At λ = 0.5, precision is more than three points higher on every benchmark, for 7–8 points of recall (Table 26); EW-F falls by 1.5–3.8 points on the MER benchmarks and by 0.1 on EmoS-MELD (Table 27).

**Suggestion**: say that safest refers to the score, and add two sentences on choosing a lower rate where a false attribution is the costlier error.

**Severity**: Minor
**Evidence Anchor**: text: p. 4, §3.4 "Equal weights are the safest fixed choice" and p. 15, Ethical Considerations "when a wrong attribution influences decisions about them"
**Confidence**: 4 — experience in advising on the consequences of automatic emotion inference

### W8: The proposed safeguard is weaker than its wording and untested where it is needed most

The Ethical Considerations say that disagreement among the answers identifies unreliable predictions and could be used to withhold them. The evidence per benchmark is modest. The correlation between entropy and per-clip F-score is −0.16 on MER2025-FG (−0.13 with MiniCPM-o-2.6) and −0.46 at best (Table 19). Withholding half of MER2025-FG raises the mean per-clip F-score from 60.7 to 63.7 (§5.1). Agreement is not correctness either: on EmoS-MELD, groups that nearly all answers name are correct about 70% of the time (§5.1). The clips that need the safeguard most, those without an agreed emotion, were removed. They are 45% of the EmoS clips, and BALANCE would name an emotion for each of them. The Limitations say that this case is not evaluated. They give no number and do not connect it to the safeguard.

**Suggestion**: use a weaker verb, give the range over the benchmarks, and add the 45% to the Limitations. If the safeguard stays, show the entropy of the removed EmoS clips next to that of the scored ones.

**Severity**: Minor
**Evidence Anchor**: text: p. 15, Ethical Considerations "identifies clips on which predictions are unreliable"
**Confidence**: 4 — experience in advising on the use of emotion inference; numbers read from Table 19 and §5.1

### Cross-disciplinary connections

- **Response formats.** Emotion research and survey research have long known that the options offered to respondents shape their answers (Russell, 1993; Smyth et al., 2006). §5.4 shows the same effect from the model's side. Saying so would tell readers that the result is not a quirk of four benchmarks.
- **What users receive.** The sampled answers already contain the support of every group and show which groups were named together. Returning both with the prediction would let a user tell a well-supported pair from two guesses.
- **Harm without error.** The Ethical Considerations tie harm to wrong attributions. A correct inference can harm too. EU law prohibits AI systems that infer emotions at work and in education, apart from medical and safety reasons, whether they are right or wrong (my own knowledge, not verifiable from the PDF).

### Questions for the authors

1. Which EW-F do the answers of another clip reach, and which does one EmoS-MELD annotator reach against the other two? §5.1 reports that another clip's answers cover 64–69% of the reference groups. A floor and a human ceiling would tell an outsider what 61.75 and 70.07 mean.
2. When several people are in view, whose emotion do the answers describe? The prompt asks about the individual in the video (App. B.4). Could part of the disagreement come from answers about different people?
3. Do the references of OV-MERD+ rest on outputs of models related to the ones tested here, as merged system outputs were the starting point for MER2025-FG and MER2026-FG?
4. The MER terms forbid redistribution, and App. B.1 names the example in Figure 2 as an exception. Do the terms, or a permission, cover printing its two video frames?

### Minor issues

- §5.4, vote thresholds: the text says that the clips stay the same, but with three votes only 913 of the 1,931 clips have a reference (Table 31).
- Figure 2: the caption could add that on wheel 1 only the group [withheld] is shared with the reference, and that CLIP-F scores highest on this clip (0.49, against 0.43 for BALANCE and 0.36 for MBR; App. A.5).
- Words that share a group are called synonyms (§5.3, Figure 8). In Figure 8, *amazed* and *confused* share a group and are not synonyms.
- The abstract could gloss annotation density at first use as the number of emotions that the references name.

### Reading recommendations

What I say about these works comes from my own knowledge and cannot be verified from the PDF. Each is named above at the point where it would help.

~~~yaml suggested-references
- title: "Can People Feel Happy and Sad at the Same Time?"
  authors: ["Larsen, J. T.", "McGraw, A. P.", "Cacioppo, J. T."]
  year: "2001"
  doi: "10.1037/0022-3514.81.4.684"
  arxiv_id: null
- title: "Self-report captures 27 distinct categories of emotion bridged by continuous gradients"
  authors: ["Cowen, A. S.", "Keltner, D."]
  year: "2017"
  doi: "10.1073/pnas.1702247114"
  arxiv_id: null
- title: "Emotional Expressions Reconsidered: Challenges to Inferring Emotion From Human Facial Movements"
  authors: ["Barrett, L. F.", "Adolphs, R.", "Marsella, S.", "Martinez, A. M.", "Pollak, S. D."]
  year: "2019"
  doi: "10.1177/1529100619832930"
  arxiv_id: null
- title: "Culture and Mixed Emotions: Co-Occurrence of Positive and Negative Emotions in Japan and the United States"
  authors: ["Miyamoto, Y.", "Uchida, Y.", "Ellsworth, P. C."]
  year: "2010"
  doi: "10.1037/a0018430"
  arxiv_id: null
- title: "Forced-Choice Response Format in the Study of Facial Expression"
  authors: ["Russell, J. A."]
  year: "1993"
  doi: null
  arxiv_id: null
- title: "Comparing Check-All and Forced-Choice Question Formats in Web Surveys"
  authors: ["Smyth, J. D.", "Dillman, D. A.", "Christian, L. M.", "Stern, M. J."]
  year: "2006"
  doi: null
  arxiv_id: null
- title: "Emotion Knowledge: Further Exploration of a Prototype Approach"
  authors: ["Shaver, P.", "Schwartz, J.", "Kirson, D.", "O'Connor, C."]
  year: "1987"
  doi: "10.1037/0022-3514.52.6.1061"
  arxiv_id: null
- title: "What are emotions? And how can they be measured?"
  authors: ["Scherer, K. R."]
  year: "2005"
  doi: "10.1177/0539018405058216"
  arxiv_id: null
- title: "The 'Problem' of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation"
  authors: ["Plank, B."]
  year: "2022"
  doi: "10.18653/v1/2022.emnlp-main.731"
  arxiv_id: "2211.02570"
- title: "Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science"
  authors: ["Bender, E. M.", "Friedman, B."]
  year: "2018"
  doi: "10.1162/tacl_a_00041"
  arxiv_id: null
- title: "Efficient set-valued prediction in multi-class classification"
  authors: ["Mortier, T.", "Wydmuch, M.", "Dembczyński, K.", "Hüllermeier, E.", "Waegeman, W."]
  year: "2021"
  doi: null
  arxiv_id: null
~~~
