# BALANCE: deciding how many emotions to predict in open-vocabulary MER

Code for the paper "Mixed Feelings: Deciding How Many Emotions to Predict in Open-Vocabulary Multimodal Emotion Recognition"
(anonymous submission).

A multimodal LLM describes a clip 16 times; each description is turned into a few emotion words. BALANCE combines these answers into one
set of words. Among sets of at most six words, it returns the one that maximizes expected precision plus expected recall over the emotion
groups of the five official wheels, with the sampled answers as the only evidence. It needs no training, no labels and no tuning.

```python
from balance import EmotionWheel, balance

wheel = EmotionWheel("data/external/wheel_mapping.npz")
balance([["happy", "excited"], ["joyful"], ["nervous", "happy"], ["happy", "surprised"]], wheel)
```

## Quick start (CPU, about two minutes)

```bash
pip install -r requirements.txt
python data/download.py                                                      # emotion wheels, from the official repository
python data/prepare_emos_meld.py --references demo/references --no-videos    # human references of EmoS-MELD
python -m pytest tests -q
python experiments/main_table.py                                             # EmoS column of Table 1, from the answers in demo/
python figures/make_all.py                                                   # all figures, from results/
```

`demo/` holds the emotion words that the four models produced for the 1,932 EmoS-MELD clips, so every decoder can be run without a GPU.
Every script in `experiments/` accepts `--data`, `--models`, `--benchmarks` and `--out`; the default data directory is `demo/`.

## Files

| Folder | Content |
|---|---|
| `balance/` | EW-F (`metric.py`, `wheel.py`), sampled answers and candidate sets (`answers.py`), all decoders (`decoders.py`) |
| `generation/` | prompts, sampling, extraction, USC, LLM fusion and latency with vLLM |
| `data/` | download and preparation of the benchmarks |
| `experiments/` | one script per group of tables and analyses; prints the numbers and writes them as JSON |
| `figures/` | one script per figure; reads `results/` |
| `results/` | aggregate results of the paper (no clip-level data) |
| `demo/` | emotion words sampled on EmoS-MELD |
| `tests/` | the metric, the search and both propositions, checked on made-up data |

## Where each result comes from

| Script in `experiments/` | Results |
|---|---|
| `main_table.py` | Tables 1, 9, 10, 11; Figure 3a, b |
| `objective.py` | Tables 2, 3, 6, 12, 16, 18 |
| `size.py` | Tables 4, 16, 19; Figures 1a, 5b, 8 |
| `calibration.py` | Table 5a; Figures 9, 10a |
| `rates.py` | Table 5b; Figures 5c, 10c; transfer of tuned parameters (Appendix A.3.1) |
| `evidence.py` | Tables 7, 17, 21; Figures 1b–d, 4, 5a |
| `threshold.py` | Table 13 |
| `other_models.py` | Table 14; Figure 3c |
| `density.py` | Tables 20, 22, 23; Figures 5d, 9, 10b |
| `n_answers.py` | Figure 7a |
| `generation/latency.py` | Table 8, Figure 7b (`results/latency.json`) |

Table 15 quotes published results. Figure 6 is an illustration (`figures/fig6_wheel.tex`). The clip of Figure 2 may not be redistributed, so
`figures/fig2_method.py` draws a made-up clip; `figures/example.py` computes the numbers of the figure for any clip of a run.

`bash run_all.sh DATA RESULTS` runs all experiments; `RESULTS=... FIGURES=... python figures/make_all.py` draws the figures from them.
Equally good word sets are resolved in a fixed order, which can move single scores of Clip-F and MBR by up to 0.05 EW-F points from the
paper. LLM fusion with MiniCPM-o-2.6 on EmoS-MELD (Table 1) is not part of `demo/`.

## Generating the answers (two 16 GB GPUs)

```bash
pip install -r generation/requirements.txt                                   # Python 3.12, ffmpeg
python data/prepare_emos_meld.py --media media/meld                          # also writes data/clips/EmoS.jsonl
W=work/omni7b/EmoS/run1
python generation/sample.py  --model omni7b --clips data/clips/EmoS.jsonl --seed 1000 --out $W/descriptions.jsonl
python generation/extract.py --descriptions $W/descriptions.jsonl --out $W/words.jsonl
python generation/usc.py --selector backbone --model omni7b --clips data/clips/EmoS.jsonl --descriptions $W/descriptions.jsonl --out $W/usc.jsonl
python generation/usc.py --selector text --clips data/clips/EmoS.jsonl --descriptions $W/descriptions.jsonl --out $W/usc_text.jsonl
python generation/fusion.py --descriptions $W/descriptions.jsonl --out $W/fusion.jsonl
python generation/merge.py --words $W/words.jsonl --usc $W/usc.jsonl --usc-text $W/usc_text.jsonl --fusion $W/fusion.jsonl --out runs/omni7b/EmoS/run1.jsonl
python experiments/main_table.py --data . --models omni7b --benchmarks EmoS
```

Models: `omni7b`, `omni3b`, `minicpmo`, `gemma4`. The three runs use seeds 1000, 2000 and 3000. Every step resumes where it stopped.
Clips whose prompt exceeds the context can be repeated with `--max-model-len 24576`. Gemma 4 runs with
`--max-model-len 8192`, and on GPUs without bfloat16 it needs `python generation/patch_vllm_t4.py` first.
Sampling on other hardware gives different answers from the same distribution, so scores vary within the run-to-run spread of Table 9.

AffectGPT and AffectGPT-RL (Table 14) were sampled with their released checkpoints and inference code.

## Data

| Benchmark | Access |
|---|---|
| EmoS-MELD (`EmoS`) | open for research: references from [EmoS](https://github.com/NLP2CT/EmoS), videos from [MELD](https://huggingface.co/datasets/declare-lab/MELD); `data/prepare_emos_meld.py` |
| MER2025-FG (`MER25`), MER2026-FG (`MER26`), OV-MERD+ (`OV`) | on request from the [MER challenge](https://huggingface.co/datasets/MERChallenge/MER2026); `data/prepare_mer.py` |

The MER license forbids redistribution. This repository therefore contains no media, labels or model outputs for these clips, only
aggregate results. Runs and references have one JSON object per line:

```
runs/<model>/<benchmark>/run<i>.jsonl     {"id", "greedy", "samples": [16 strings], "usc", "usc_text", "fusion"}
references/<benchmark>.jsonl              {"id", "emotions": [...]}
```

Strings are comma-separated emotion words; `usc` and `usc_text` are the index of the selected answer. The last three fields are optional.

## License

The code is released under the MIT License. The emotion-wheel mapping, the word normalization of MultiMER, EmoS, MELD, the MER benchmarks and
the models keep their own licenses and are downloaded from their original sources.
