## Contract Paraphrase

D1 (methodology_rigor): From an outside-field vantage, this dimension asks whether the experimental design, data handling, and statistical reporting would survive scrutiny by a careful reviewer in the home field, and whether another group could reproduce the reported numbers from the described procedure. It is mandatory and owned by the methodology seat; I do not score it.

D2 (domain_accuracy): This dimension asks whether the factual claims, terminology, and descriptions of prior systems and benchmarks are correct with respect to the current state of the domain. It is mandatory and owned by the domain seat; I do not score it, though misstatements of adjacent-field theory that I notice would be routed to my own dimension only insofar as they affect accessibility or interdisciplinary substantiation.

D3 (argumentative_coherence): This dimension asks whether the central thesis hangs together, whether the evidence actually supports each core claim, and whether any load-bearing premise, including premises about who gains, who pays, or who is excluded, is left unsupported. It is mandatory and assessed by the devil's advocate and methodology seats; I do not score it.

D4 (cross_disciplinary_relevance): This is the dimension I own. Read through the lens of statistical decision theory for set-valued and multi-label prediction, it asks whether the framing, formal definitions, and stated implications are legible to readers from adjacent fields (learning theory, structured prediction, decoding and aggregation research), and whether any claim that imports or extends ideas from those fields is properly grounded: the decision-theoretic objective is stated explicitly, the relation between the proposed rule and known Bayes-optimal or plug-in rules for F-measure-type utilities is characterised correctly, the distinction between optimising an expected per-instance utility and optimising a corpus-level ratio metric is acknowledged where relevant, and borrowed concepts from cognitive science or ensemble literature are used in a way those communities would recognise.

D5 (writing_and_structure): This dimension asks whether the manuscript is organised clearly, whether its figures and tables communicate well, and whether it follows the conventions of the target venue. It is normal priority and owned by the editor-in-chief seat; I do not score it.

D6 (venue_fit_and_contribution): This dimension asks whether the work fits the configured venue and makes an original, significant contribution for that readership. It is mandatory and owned by the editor-in-chief seat; I do not score it and make no venue-fit claim.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: An explicit statement of the decision objective (which utility, per-instance expected versus corpus-level ratio), correct positioning of the proposed rule against established plug-in and exact F-measure-optimal set prediction results (EUM versus DTA framing, dependence on label marginals versus joint structure), definitions that an adjacent-field reader can follow without domain folklore, borrowed concepts (crowd wisdom, minimum Bayes risk, self-consistency) attributed and used as their source communities define them, and implications stated at a scope the evidence substantiates for readers outside the application area.
what_triggers_block: A core interdisciplinary claim is unsubstantiated or wrong in a way a decision-theory reader would reject, for example asserting optimality or a Bayes-consistency property for the proposed rule without a stated objective or argument, or misattributing a known theoretical result so that the paper's positioning against prior set-prediction theory is materially false.
what_triggers_warn: The framing is substantively sound but adjacent-field readers are underserved, for example the optimised utility is left implicit, the gap between the optimised per-instance quantity and the reported corpus metric is not discussed, relevant prior set-valued or F-measure decision literature is cited only superficially, or borrowed terms are used loosely without definition.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
