# Reviewer Configuration Cards (accepted by the user 2026-12-07; location anchors remapped to the revised PDF, commit 3e0d839)

The user accepted the Phase 0 cards and asked to review the revised PDF. The focus items are unchanged; only their location anchors were remapped to the new section/table/figure numbering (old §4.2 → §3.3; old §5 → §4.1; old §6 → §4.2; old §7 → §4.3/§5; old §8 → §4.4; Table 4 (gap) → Table 5; Figure 3 (density) → Figure 4; new Figure 3 = emotion wheel; new Table 4 = ablations).

Target: ACL 2027 via ARR; track: none given; article type: long paper (8 pages). No Target Criteria Brief → criteria_binding_unavailable.
Coverage: all body text, Tables 1–7, Figures 1, 3, 4 and Appendices A–E read. Figure 2 is a PLACEHOLDER in this build (real case study only in the submitted PDF): review its layout and caption only. Cells marked [pending] are results not yet available (USC-text, USC-self, Omni-7B).

### Card #1 — Journal-Fit Reviewer (role: eic)
Identity: Area Chair for ACL 2027 (ARR), sentiment analysis / multimodality area; has chaired papers on MLLM evaluation and affective NLP.
Review Focus:
1. Check whether the contribution is presented as a general NLP contribution (set decoding from multiple samples) or as a trick specific to OV-MER [§1 contribution list; §2].
2. Check whether the positioning against published systems (AffectGPT, AffectGPT-RL) is fair and protocol-matched [Table 2; Figure 1] [unverified].
3. Check whether the paper fits 8 pages, whether the main text stands without the appendix, and how ready it is given the [pending] cells [Abstract; Tables 1–2].
Will particularly care about: whether the message is broad enough for ACL readers outside MER, and whether conclusions depend on the missing numbers (7B, USC).
Possible blind spots: details of the bootstrap statistics and pre-registration.

### Card #2 — Peer Reviewer 1, Methodology (role: methodology)
Identity: NLP evaluation-methodology researcher, specialising in paired bootstrap, pre-registered tests and the design of inference-time decoder comparisons (MBR, self-consistency).
Review Focus:
1. Check the dev/test separation, configuration choice on dev and freezing before test scoring [§4.1; Appendix C].
2. Check whether paired bootstrap, confidence intervals and the number of runs (one sampling pass, not several seeds) support 1–2 point differences [§4.2, Table 1; §4.3, Table 3].
3. Check the definition of S − S_perm (20 permutations) and how the input-independent share is interpreted [§4.1 Evaluation; Table 1; §4.2].
4. Check that baselines run under the same conditions (same 16 samples, same extractor, MBR including greedy) and that USC is implemented faithfully [§3.3; §4.1 Baselines]; check the ablations isolate each claimed component [§5, Table 4].
Will particularly care about: whether "the whole gain sits on novel clips" and "search is not the bottleneck" rest on adequately powered measurements.
Possible blind spots: MER literature context and the affective plausibility of emotion wheels.

### Card #3 — Peer Reviewer 2, Domain (role: domain)
Identity: Multimodal emotion recognition researcher familiar with the MER challenge series, OV-MER, AffectGPT and emotion-wheel metrics.
Review Focus:
1. Check that the EW-F description (5 wheels, level-1, corpus-averaged P/R) matches the official code and how prior papers report it [§3.1, Eq. 1, Figure 3].
2. Check coverage of 2024–2026 OV-MER literature (RL training, agents, ensembles, prompting benchmarks) and the statements made about each paper [§2].
3. Check the three datasets (MER2025-FG dev, OV-MERD+, EmoS-MELD-2): label source, reference density, leakage, and how EmoS-MELD-2 is built [§4.1 Datasets; Appendix B].
4. Stakeholder: check whom the paper assumes benefits (users of OV-MER systems, groups with little compute) and who bears costs or is left out (people whose emotions are recognised; languages and cultures outside English/Chinese in the data) [§1; Limitations].
Will particularly care about: whether score comparisons with trained systems are protocol-matched (resolution, prompt, extractor), and whether EmoS-MELD-2 is a valid OV-MER benchmark.
Possible blind spots: decision theory for the F-measure.

### Card #4 — Peer Reviewer 3, Cross-disciplinary (role: perspective)
Identity: Statistical learning theory researcher specialising in Bayes-optimal prediction for multi-label and set-valued outputs under the F-measure (plug-in rules, EUM vs DTA).
Review Focus:
1. Check the Proposition on the inclusion between the selection and construction decision spaces, and how far it predicts the RQ2 result [§3.3; §4.3, Table 3].
2. Check the link between the per-clip utility R̂ and the corpus ratio metric EW-F, and the explanation of RQ3 via reference density [§3.4; §4.4; Figure 4].
3. Check the positioning against F-measure optimisation literature (Jansche 2007; Ye et al. 2012; Dembczyński et al. 2011; Waegeman et al. 2014) [§2, third paragraph].
Will particularly care about: whether CONSTRUCT is essentially a known plug-in rule, and whether the novelty lies in the emotion-group utility and the empirical analysis.
Possible blind spots: MLLM pipeline engineering, GPU cost.

## Stakeholder Coverage
Seat: Card #3 (Peer Reviewer 2), Review Focus item 4.
