## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by me): From a methodology standpoint this asks whether the experimental design can actually answer the questions posed. I read it as covering split hygiene and leakage control, fairness of baseline comparisons (same backbone, same sample budget, same extraction step, same evaluation script), whether any tuning touched evaluation data, how uncertainty is quantified (paired resampling at the right unit, intervals rather than point deltas, multiple-comparison awareness), whether pre-registered decision rules are stated with their thresholds and honoured, and whether enough detail (prompts, sampling settings, seeds, engine versions, cost accounting) is given for an independent group to rerun the pipeline.

D2 (domain_accuracy, mandatory, owned by the domain seat): This concerns whether statements about the affective-computing and decoding literature, published numbers of prior systems, dataset properties and terminology are correct. I do not score it, but I note that comparisons against published figures are only meaningful when protocols match, which links back to my D1 checks.

D3 (argumentative_coherence, mandatory, shared with the devil's advocate): For me this means checking that every headline claim is licensed by an analysis that was designed to test it, that descriptive or post-hoc observations are not promoted to confirmatory findings, that negative or failed pre-specified tests are reported alongside the positive ones, and that causal or mechanistic explanations are not inferred from correlational or exploratory evidence. Premises on which the central argument depends must be supported by evidence presented in the work itself.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat): This asks whether framing and definitions are accessible to readers from adjacent areas such as decision theory, set-valued prediction or general LLM decoding, and whether any claim of generality beyond the task studied is substantiated. Not mine to score.

D5 (writing_and_structure, normal, owned by the editor seat): Organisation, clarity, figure and table quality, and conformance to venue conventions. Not mine to score, though unclear reporting of statistical procedures will surface under D1.

D6 (venue_fit_and_contribution, mandatory, owned by the editor seat): Whether the work suits the target venue and contributes something original and significant. Not mine to score; I make no venue-fit judgement in this phase.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Official or clearly documented splits with no overlap between any development data used for choices and the evaluation sets; compute-matched baselines sharing backbone, sample count, extraction and scorer; paired bootstrap or permutation at the item level with intervals and stated resample counts; pre-registered hypotheses with thresholds fixed before evaluation and amendments dated; at least two evaluation sets and preferably two backbones; prompts, decoding parameters, engine versions, cost per item, and code or scripts described enough to reproduce.
what_triggers_block: Any selection of hyperparameters, checkpoints or decision rules using evaluation-set labels without disclosure, or the absence of any uncertainty estimate for the central comparison, or baselines run under a materially different budget or pipeline from the proposed method without acknowledgement.
what_triggers_warn: Uncertainty reported but at the wrong unit or with unstated procedure, missing seeds or decoding settings, only one backbone or one evaluation set for a claim stated generally, comparison with externally published numbers whose protocol is not verified to match, or undocumented deviations from a stated pre-registration.
what_triggers_fatal: Demonstrated leakage of evaluation labels or evaluation items into method design such that the reported gains cannot be separated from test-set fitting, or a central result that cannot be reproduced from the described procedure because the decision rule itself is unspecified.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: A one-to-one mapping from each stated contribution to a designed test; clear separation of confirmatory from descriptive or exploratory analyses; failed pre-specified tests reported with the same prominence as successes; mechanism claims backed by controlled manipulations rather than post-hoc correlation; consistency between abstract, introduction, results and limitations in the size and scope of claimed effects.
what_triggers_block: A headline claim whose only support is an exploratory or post-hoc analysis presented as confirmatory, or a central premise contradicted by the work's own reported numbers without reconciliation.
what_triggers_warn: Overstated generality relative to the number of datasets or models tested, mechanism language attached to descriptive decompositions, or selective emphasis that omits a reported negative result from the abstract or conclusion.
what_triggers_fatal: The core thesis is logically incompatible with the evidence the work itself reports, so that no reframing within the existing results could support it.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
