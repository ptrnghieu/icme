<!-- v31_corpus_construct.py, post hoc and descriptive (not pre-registered), 2026-12-18; aggregate only -->
# Corpus-aware CONSTRUCT (7B; v31_corpus_construct.py; post hoc, descriptive; aggregate only)

A = CONSTRUCT. CC-full: coordinate ascent of the plug-in corpus EW-F over all clips (transductive). CC-xfit: 2-fold cross-fitting, each clip decided against the other half's statistics. CC-loso: each clip decided against statistics of the other three benchmarks. Same decision space as CONSTRUCT (top-12 words, at most 6); no labels.

## MER2025-FG (1000 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 64.67 | | 2.36 | | | |
| CC-full | 65.84 | +1.17 [+0.60, +1.71] | 2.67 | 64.3% | 25.4% / 9.8% | -0.06 / -0.03 / +0.09 / +0.43 / +1.11 |
| CC-xfit | 66.03 | +1.36 [+0.78, +1.92] | 2.72 | 63.7% | 27.6% / 8.3% | -0.02 / +0.00 / +0.13 / +0.52 / +1.18 |
| CC-loso | 66.28 | +1.61 [+1.04, +2.17] | 2.78 | 63.6% | 29.4% / 6.8% | -0.01 / +0.05 / +0.20 / +0.59 / +1.24 |

## MER2026-FG (997 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 72.13 | | 2.08 | | | |
| CC-full | 73.33 | +1.20 [+0.57, +1.86] | 2.33 | 67.8% | 22.1% / 9.2% | -0.07 / -0.07 / +0.05 / +0.26 / +1.10 |
| CC-xfit | 73.40 | +1.27 [+0.65, +1.97] | 2.38 | 67.1% | 24.0% / 8.1% | -0.07 / -0.04 / +0.10 / +0.33 / +1.19 |
| CC-loso | 73.05 | +0.92 [+0.33, +1.55] | 2.28 | 68.6% | 20.4% / 10.3% | -0.07 / -0.09 / +0.04 / +0.20 / +0.95 |

## OV-MERD+ (532 clips; CC-full converged in 3 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 68.52 | | 2.25 | | | |
| CC-full | 69.57 | +1.05 [+0.35, +1.82] | 2.46 | 71.1% | 19.0% / 9.6% | -0.03 / -0.08 / -0.10 / +0.25 / +0.99 |
| CC-xfit | 69.67 | +1.16 [+0.42, +1.94] | 2.49 | 71.8% | 19.9% / 8.1% | -0.02 / -0.06 / -0.08 / +0.28 / +1.08 |
| CC-loso | 69.80 | +1.29 [+0.53, +2.08] | 2.50 | 70.9% | 20.7% / 8.3% | +0.00 / -0.06 / -0.06 / +0.28 / +1.07 |

## EmoS-MELD (1931 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 59.99 | | 2.54 | | | |
| CC-full | 60.40 | +0.41 [+0.00, +0.80] | 2.80 | 67.4% | 22.4% / 8.8% | -0.06 / -0.05 / +0.06 / +0.33 / +1.04 |
| CC-xfit | 60.26 | +0.28 [-0.13, +0.70] | 2.84 | 67.3% | 24.1% / 7.5% | -0.04 / -0.02 / +0.09 / +0.40 / +1.10 |
| CC-loso | 60.22 | +0.23 [-0.18, +0.66] | 2.90 | 66.6% | 26.6% / 6.0% | -0.02 / +0.02 / +0.15 / +0.50 / +1.16 |

## Pooled over the four sets (unweighted mean of per-set differences)

- CC-full - A: +0.96 [+0.67, +1.27]
- CC-xfit - A: +1.02 [+0.71, +1.33]
- CC-loso - A: +1.01 [+0.71, +1.32]

# Corpus-aware CONSTRUCT (3B; v31_corpus_construct.py; post hoc, descriptive; aggregate only)

A = CONSTRUCT. CC-full: coordinate ascent of the plug-in corpus EW-F over all clips (transductive). CC-xfit: 2-fold cross-fitting, each clip decided against the other half's statistics. CC-loso: each clip decided against statistics of the other three benchmarks. Same decision space as CONSTRUCT (top-12 words, at most 6); no labels.

## MER2025-FG (1000 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 65.25 | | 2.49 | | | |
| CC-full | 66.62 | +1.37 [+0.83, +1.95] | 2.82 | 58.3% | 28.4% / 12.2% | -0.14 / -0.09 / +0.17 / +0.43 / +1.26 |
| CC-xfit | 67.17 | +1.92 [+1.33, +2.56] | 2.90 | 57.5% | 31.3% / 10.1% | -0.11 / -0.05 / +0.26 / +0.52 / +1.41 |
| CC-loso | 67.39 | +2.14 [+1.55, +2.81] | 2.99 | 56.5% | 34.5% / 8.2% | -0.09 / +0.03 / +0.32 / +0.65 / +1.56 |

## MER2026-FG (997 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 72.37 | | 2.26 | | | |
| CC-full | 73.04 | +0.67 [+0.20, +1.20] | 2.45 | 66.9% | 20.9% / 11.8% | -0.08 / -0.05 / +0.05 / +0.23 / +0.81 |
| CC-xfit | 73.20 | +0.83 [+0.31, +1.38] | 2.50 | 65.8% | 23.0% / 10.7% | -0.07 / -0.04 / +0.10 / +0.32 / +0.90 |
| CC-loso | 72.95 | +0.58 [+0.10, +1.10] | 2.41 | 67.5% | 19.5% / 12.6% | -0.09 / -0.07 / +0.03 / +0.17 / +0.70 |

## OV-MERD+ (532 clips; CC-full converged in 3 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 67.65 | | 2.30 | | | |
| CC-full | 68.40 | +0.75 [+0.07, +1.48] | 2.57 | 67.3% | 22.4% / 10.0% | -0.11 / -0.05 / +0.07 / +0.18 / +1.24 |
| CC-xfit | 68.48 | +0.83 [+0.11, +1.59] | 2.62 | 66.7% | 24.8% / 8.1% | -0.08 / -0.01 / +0.10 / +0.25 / +1.33 |
| CC-loso | 68.33 | +0.67 [+0.03, +1.38] | 2.57 | 66.9% | 23.1% / 9.4% | -0.10 / -0.05 / +0.08 / +0.20 / +1.21 |

## EmoS-MELD (1931 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 59.50 | | 2.60 | | | |
| CC-full | 60.25 | +0.76 [+0.37, +1.14] | 2.89 | 64.5% | 24.9% / 9.6% | -0.09 / -0.08 / +0.06 / +0.44 / +1.08 |
| CC-xfit | 60.09 | +0.60 [+0.22, +0.99] | 2.93 | 64.4% | 26.4% / 8.1% | -0.06 / -0.06 / +0.11 / +0.51 / +1.16 |
| CC-loso | 59.96 | +0.46 [+0.05, +0.86] | 2.97 | 64.1% | 27.6% / 7.4% | -0.05 / -0.04 / +0.13 / +0.58 / +1.23 |

## Pooled over the four sets (unweighted mean of per-set differences)

- CC-full - A: +0.89 [+0.62, +1.17]
- CC-xfit - A: +1.04 [+0.77, +1.33]
- CC-loso - A: +0.96 [+0.70, +1.24]

# Corpus-aware CONSTRUCT (MC; v31_corpus_construct.py; post hoc, descriptive; aggregate only)

A = CONSTRUCT. CC-full: coordinate ascent of the plug-in corpus EW-F over all clips (transductive). CC-xfit: 2-fold cross-fitting, each clip decided against the other half's statistics. CC-loso: each clip decided against statistics of the other three benchmarks. Same decision space as CONSTRUCT (top-12 words, at most 6); no labels.

## MER2025-FG (1000 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 62.68 | | 2.79 | | | |
| CC-full | 64.23 | +1.55 [+0.96, +2.15] | 3.07 | 53.0% | 30.4% / 15.7% | -0.06 / -0.01 / +0.06 / +0.34 / +1.06 |
| CC-xfit | 64.31 | +1.63 [+1.05, +2.24] | 3.10 | 53.0% | 31.8% / 14.3% | -0.01 / -0.01 / +0.11 / +0.37 / +1.10 |
| CC-loso | 64.39 | +1.72 [+1.13, +2.31] | 3.12 | 52.9% | 32.2% / 14.1% | -0.01 / +0.01 / +0.12 / +0.38 / +1.13 |

## MER2026-FG (997 clips; CC-full converged in 4 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 69.81 | | 2.62 | | | |
| CC-full | 70.96 | +1.15 [+0.61, +1.69] | 2.84 | 60.4% | 24.8% / 13.9% | -0.07 / -0.07 / +0.11 / +0.27 / +0.84 |
| CC-xfit | 71.06 | +1.26 [+0.73, +1.79] | 2.87 | 60.1% | 26.3% / 13.0% | -0.03 / -0.06 / +0.13 / +0.32 / +0.90 |
| CC-loso | 70.70 | +0.89 [+0.35, +1.43] | 2.78 | 60.5% | 22.4% / 16.4% | -0.09 / -0.11 / +0.05 / +0.20 / +0.72 |

## OV-MERD+ (532 clips; CC-full converged in 3 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 62.13 | | 2.64 | | | |
| CC-full | 62.45 | +0.32 [-0.41, +1.06] | 2.88 | 62.0% | 25.2% / 12.4% | +0.01 / -0.08 / +0.08 / +0.13 / +1.08 |
| CC-xfit | 62.49 | +0.35 [-0.37, +1.14] | 2.93 | 61.7% | 27.3% / 11.1% | +0.03 / -0.07 / +0.11 / +0.23 / +1.14 |
| CC-loso | 62.50 | +0.36 [-0.37, +1.12] | 2.87 | 61.7% | 24.6% / 12.8% | +0.00 / -0.08 / +0.03 / +0.12 / +1.09 |

## EmoS-MELD (1932 clips; CC-full converged in 3 sweeps)

| decoder | EW-F | minus A [95% CI] | words | same set as A | more / fewer words | word change by crowd-entropy quintile (low -> high) |
|---|---|---|---|---|---|---|
| A (CONSTRUCT) | 48.54 | | 3.09 | | | |
| CC-full | 49.21 | +0.67 [+0.28, +1.06] | 3.34 | 55.5% | 28.3% / 14.4% | -0.08 / +0.02 / +0.09 / +0.32 / +0.88 |
| CC-xfit | 49.19 | +0.65 [+0.27, +1.05] | 3.37 | 55.2% | 29.6% / 13.4% | -0.05 / +0.06 / +0.12 / +0.36 / +0.90 |
| CC-loso | 49.07 | +0.53 [+0.11, +0.96] | 3.62 | 50.5% | 40.0% / 8.2% | +0.05 / +0.24 / +0.38 / +0.77 / +1.20 |

## Pooled over the four sets (unweighted mean of per-set differences)

- CC-full - A: +0.92 [+0.62, +1.24]
- CC-xfit - A: +0.97 [+0.67, +1.29]
- CC-loso - A: +0.88 [+0.58, +1.20]

