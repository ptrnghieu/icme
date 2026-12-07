## Contract Paraphrase

D1 (methodology_rigor): Seen from domain accuracy, this asks whether the experimental design, data handling, statistics and reproducibility support would satisfy a careful peer reviewer in multimodal affect research. It is owned and scored by the methodology seat; I only note domain facts that bear on it, such as whether a benchmark protocol is described as the community actually uses it.

D2 (domain_accuracy): This is my dimension. Claims must match the current state of open-vocabulary emotion recognition and LLM decoding research; prior systems, benchmarks, metrics and published numbers must be reported faithfully with the right protocol; emotion-wheel grouping, set-level precision/recall metrics and dataset descriptions must use terminology correctly and contain no factual errors.

D3 (argumentative_coherence): The central thesis must hang together, the evidence must actually back each claim, and no core claim may rest on an unsupported premise, including premises about who gains, who pays and who is excluded. The devil's advocate and methodology seats score it; domain facts I find may inform their reading.

D4 (cross_disciplinary_relevance): Framing, definitions and implications should be understandable to readers from neighbouring fields such as affective science, decision theory or general NLP, and any claim reaching across fields needs support. The perspective seat scores it.

D5 (writing_and_structure): Organisation, clarity, quality of figures and tables, and adherence to venue conventions. The editor-in-chief seat scores it.

D6 (venue_fit_and_contribution): Whether the work suits the configured venue and offers an original, significant advance for its readers. The editor-in-chief seat scores it; in this unbound call I make no venue-fit claim.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Faithful reporting of prior open-vocabulary MER systems, MER challenge datasets and splits, emotion-wheel metric definitions, and published baseline scores with matching protocol, plus correct positioning against inference-time aggregation and F-measure-optimal set prediction literature.
what_triggers_block: A published baseline number, dataset statistic, or metric definition is misreported or compared under a different protocol in a way that changes a headline comparison, or a closely related prior method is omitted or misdescribed so that the novelty claim is overstated.
what_triggers_warn: Minor terminology slips, imprecise attribution of a prior result, missing caveats about how compared numbers were selected, or incomplete coverage of adjacent prior work that does not alter the main conclusions.
what_triggers_fatal: The core contribution is already published in affect or emotion recognition work, or the central result depends on a fundamentally wrong account of the benchmark metric or data such that the claimed finding does not hold.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
