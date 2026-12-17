<!-- notebook 41 output (code commit 9ebb690; checkpoint_000060_reward_0.592.pth; Kaggle 2 x T4, 4 vCPU Intel Xeon 2.00 GHz), copied 2026-12-17; aggregate only -->
# End-to-end latency from the raw mp4, both systems in one session (48 OV-MERD+ timing clips, seed 0; one clip per call)

Plan: `ideas/F1_e2e_latency_plan_2026-12-17.md`. Descriptive, no labels read.

## Summary (s/clip, mean)

| stage | AffectGPT-RL | CONSTRUCT N=8 | CONSTRUCT N=16 | Greedy (Omni-7B) |
|---|---|---|---|---|
| preprocessing from the mp4 (CPU): ffmpeg audio / OpenFace faces | 0.14 / 5.48 | — | — | — |
| media read (frames + audio from the mp4) | 0.09 | 0.56 | 0.56 | 0.56 |
| encoders + prefill | 0.26 + 0.18 | 3.56 (prefill, shared) | 3.56 | 3.56 |
| generation (incl. prefill for Omni) | 1.26 | 6.47 | 7.24 | 5.32 |
| extraction | 0.52 | (in total) | (in total) | 0.46 |
| **end-to-end latency** | **7.75** | **7.87** | **8.93** | **6.34** |
| GPU-seconds (2 GPUs) | 4.07 | 14.60 | 16.71 | 11.55 |

- AffectGPT-RL preprocessing: mean 5.62 s (median 4.10, max 16.84); OpenFace is CPU-only and its time grows with clip length.
- Fidelity of the fresh preprocessing: 47/47 clips have exactly the released number of face frames; mean absolute pixel difference
  on common frames median 0.05 (max 16.47); 0 face and 0 audio fallbacks.
- CONSTRUCT generation: 48/48 clips; 7.98/8 and 15.90/16 samples ended per clip; greedy 30 output tokens, N=8 230 tokens per clip.
- Engines as released: AffectGPT-RL official transformers code (fp16, two GPUs); CONSTRUCT vLLM 0.34, tensor parallel 2; both eager.

## Raw reports

# AffectGPT-RL latency on OV-MERD+ (checkpoint_000060_reward_0.592.pth; ['Tesla T4', 'Tesla T4']; torch 2.8.0+cu128, transformers 4.53.2, float16; 47 clips after 1 warm-up)

| stage | mean (s/clip) | median | p90 |
|---|---|---|---|
| audio from the mp4: ffmpeg 16 kHz mono (CPU) | 0.14 | 0.14 | 0.17 |
| faces from the mp4: OpenFace FeatureExtraction + npy (CPU) | 5.48 | 3.97 | 10.08 |
| load face/audio/frame (CPU) | 0.09 | 0.08 | 0.15 |
| encoders + Q-Formers | 0.26 | 0.26 | 0.27 |
| prefill (1 new token) | 0.18 | 0.17 | 0.22 |
| generate (official call) | 1.26 | 1.27 | 1.40 |
| decode (generate - prefill) | 1.08 | 1.10 | 1.22 |
| extraction, 1 description (Qwen2.5-7B, vLLM, 2 T4) | 0.52 | 0.53 | 0.63 |

- output tokens per clip: mean 12, median 12, max 14
- end-to-end latency per clip (ffmpeg + OpenFace + load + encode + generate + extraction): 7.75 s; GPU-seconds (x2, load on CPU excluded): 4.07
- raw-video mode: the clip is preprocessed from its mp4 as the MER tools do (ffmpeg, OpenFace), timings included above; face fallback 0, audio fallback 0 of 47 clips; face frames fresh / released (median) 83 / 83; mean absolute pixel difference on common frames (median) 0.05

# Cost tables (notebook 34; B = 1, one clip per call; caches reset before each timed call)

## O7a (backbone tensor parallel 2; extractor 2; N = 16)

Parts (mean s/clip): media 0.56; prefill 3.56; greedy 5.32; N=16 7.24; N=8 6.47; joint nan; USC-self call nan; extraction N=16 1.12, one description 0.46; USC-text call nan; CPU decision (ms): CONSTRUCT 4.1, MBR 2.6, TOPK+VOTE 34.2, KOFN 0.0
Counts: {'media': 48, 'prefill': 48, '16': 48, '8': 48, 'greedy': 48}

| decoder | latency s/clip | GPU-s/clip | vs Greedy |
|---|---|---|---|
| Greedy | 6.34 | 11.55 | 1.00x |
| CONSTRUCT N=8 | 7.87 | 14.60 | 1.24x |
| CONSTRUCT N=16 | 8.93 | 16.71 | 1.41x |
| CONSTRUCT | 8.92 | 16.71 | 1.41x |
| Top-k / Majority | 8.95 | 16.71 | 1.41x |
| k-of-N | 8.92 | 16.71 | 1.41x |
