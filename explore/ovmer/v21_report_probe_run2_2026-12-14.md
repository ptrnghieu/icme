<!-- notebook 36, run 2 (amendment A1, code commit 4d32590); aggregate only -->
# Inner-crowd diversity probe (label-free; N = 16)

| run | clips | words/answer | empty answers | distinct wheel-1 groups (N answers) | clips with identical answers | novel clips (CONSTRUCT) | CONSTRUCT words |
|---|---|---|---|---|---|---|---|
| AGPT35 | 48 | 3.14 | 0.0% | 3.88 | 0.0% | 33.3% | 2.65 |

- Checkpoint: MER-Caption+ face, epoch 35 (Hugging Face MERChallenge/AffectGPT); 412/412 tensors matched (392 LoRA).
- Single-answer reproduction on all 532 OV-MERD+ clips: EW-F 59.86 [57.22, 62.46] against the published 62.52; the 95% CI does not
  contain 62.52 (upper bound 0.06 below). 2.99 words per answer.
- Decision (probe 6, amendment A1): step 2 requires both >= 10% novel clips (met: 33.3%) and a reproduction CI containing 62.52 (not met)
  -> step 2 is NOT opened for AffectGPT. AffectGPT-RL stopped in run 1 (2.1% novel clips).
- Descriptive, label-free: the SFT crowd is more diverse than Omni-7B on the same 48 clips (33.3% vs 18.8% novel; 3.88 vs 3.25 distinct
  wheel-1 groups); the RL crowd is collapsed (2.1% novel; 33.3% of clips with 16 answers of one group signature; 2.12 groups).
