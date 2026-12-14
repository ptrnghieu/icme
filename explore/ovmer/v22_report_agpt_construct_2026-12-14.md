<!-- notebook 37 (code commit e261e05), probe 6 amendment A2 (descriptive, decided after seeing run 2); aggregate only -->
# AffectGPT + CONSTRUCT on OV-MERD+ (532 clips, 16 answers per clip)

AffectGPT MER-Caption+ face checkpoint, epoch 35 (Hugging Face MERChallenge/AffectGPT), 412/412 tensors; official inference loop of the
AffectGPT-RL release, ovlabel prompt, top-p 0.9, temperature 1, float16 with the LLM split over two T4. Sample 0 is identical to the
single-answer reproduction run on 532/532 clips. Paired bootstrap over clips, 2,000 draws, seed 7.

| decoder | EW-F [95% CI] | words per prediction |
|---|---|---|
| single answer (sample 0) | 59.86 [57.22, 62.46] | 2.99 |
| MBR over the 16 answers | 65.60 [63.11, 67.96] | 3.16 |
| CONSTRUCT (N = 16, K = 12, M = 6, beta = 1) | 66.03 [63.59, 68.33] | 2.51 |

- CONSTRUCT - single answer: +6.17 [+4.33, +8.03]
- CONSTRUCT - MBR: +0.43 [-0.13, +0.92]

Single-answer runs (answer position j = 0..15 as 16 independent official runs): mean 60.63, SD 0.74, min 59.60, max 61.88.
The best of 16 runs stays 0.64 below the published 62.52, so sampling noise plus keeping the best run does not account for the whole gap.
