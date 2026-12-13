<!-- notebook 36, run 1 (code commit d9fbeba); aggregate only; label-free probe -->
# Inner-crowd diversity probe (label-free; N = 16)

| run | clips | words/answer | empty answers | distinct wheel-1 groups (N answers) | clips with identical answers | novel clips (CONSTRUCT) | CONSTRUCT words |
|---|---|---|---|---|---|---|---|
| AGPT | 48 | 3.19 | 0.0% | 3.83 | 0.0% | 27.1% | 2.65 |
| AGRL | 48 | 2.74 | 0.0% | 2.12 | 33.3% | 2.1% | 2.35 |

Reference (same script, Omni-7B, official description prompt): same 48 clips 18.8% novel, 3.25 distinct wheel-1 groups, 0.0% identical; all 532 clips 25.8%.

- AGRL (AffectGPT-RL, Stage-2 epoch 60; 412/412 tensors matched; reproduces 67.96 on all clips, notebook 31): 2.1% novel clips,
  33.3% of clips with 16 answers of identical group signature, 2.12 distinct wheel-1 groups -> below the 10% threshold of probe 6: stop.
- AGPT (emercoarse epoch 60): INVALID. 410/412 tensors matched (video_llama_proj.weight/.bias not in the Stage-1 face model), and the
  single-answer reproduction on 532 clips gives 53.74 [51.04, 56.58] against the published 62.52. Rerun with the MER-Caption+ face
  checkpoint (epoch 35, all tensors match) as amendment A1.
