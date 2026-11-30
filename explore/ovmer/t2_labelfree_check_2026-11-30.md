# Tier 2 label-free check (2026-11-30), written BEFORE t3_score.py is run

No ground truth was read. Inputs: t2_out.tar (labels_S{0,1,2}_X{0,1,2}.jsonl, oov_map.json).

| file | clips | labels/sample | empty % | OOV-only % | groups/sample (wheel 1) | pairwise agreement |
|---|---|---|---|---|---|---|
| S0/X0 | 1000 | 2.57 | 0.7 | 1.9 | 1.41 | 0.527 |
| S0/X1 | 1000 | 2.57 | 0.7 | 2.0 | 1.40 | 0.527 |
| S0/X2 | 1000 | 2.57 | 0.7 | 1.9 | 1.41 | 0.527 |
| S1/X0 | 1000 | 2.44 | 0.2 | 0.7 | 1.37 | 0.579 |
| S1/X1 | 1000 | 2.44 | 0.2 | 0.8 | 1.37 | 0.580 |
| S1/X2 | 1000 | 2.44 | 0.2 | 0.7 | 1.37 | 0.579 |
| S2/X0 | 1000 | 2.52 | 0.4 | 1.2 | 1.40 | 0.551 |

OOV map (t3_oov_map.py, frozen rule e5-large-v2, cosine >= 0.88): 1,594 strings, 1,310 mapped (92.1% of 47,254 occurrences).
**Quality problem seen on inspection:** several mappings reverse or change the meaning, e.g. good -> bad, formal -> casual,
in control -> out of controls, neutral -> balanced, down -> lower, urgent -> important. The threshold is too permissive for e5,
whose cosine stays high for antonyms. As pre-registered, the map is NOT changed: t3_score.py runs with it, and O1 is adopted
only if it raises dev EW-F with CI lower bound > 0. If O1 fails, the result says nothing about a better-built map; any new map
would be a separate, newly registered test.
