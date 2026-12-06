# Addendum 2: kết quả (chạy một lần trên mỗi tập test), 2026-12-06

Đăng ký trước: `ideas/F1_prereg2_2026-12-06.md` mục 6 (commit 057ad01). Dữ liệu: output Omni-3B vLLM.

## Quyết định
| Mã | Tập | Kết quả [95% CI] | Kết luận |
|---|---|---|---|
| D5 (RQ1) | OV-MERD+ | AUROC nhóm 0,867, từ 0,600; hiệu **+0,267 [+0,250; +0,284]** | **HOLDS** |
| D5 (RQ1) | EmoS-MELD-2 | AUROC nhóm 0,842, từ 0,581; hiệu **+0,260 [+0,251; +0,270]** | **HOLDS** |
| D6 (E6) | OV-MERD+ | U0 − W-F1 **+1,36 [+0,26; +2,40]** | **HOLDS** |
| D6 (E6) | EmoS-MELD-2 | U0 − W-F1 **+1,01 [+0,46; +1,59]** | **HOLDS** |

## Tóm tắt mô tả qua ba tập
Cột lần lượt là dev MER2025-FG / OV-MERD+ / EmoS-MELD-2 (6,23 / 3,84 / 1,31 nhãn GT/clip).

| Đại lượng | dev | OV-MERD+ | EmoS-MELD-2 |
|---|---|---|---|
| Độ phủ nhóm wheel-1 đúng: N = 1 / 4 / 16 | 43 / 71 / 88% | 57 / 78 / 91% | 60 / 83 / 94% |
| Độ phủ từ đúng (khớp nguyên văn), N = 16 | 36,3% | 42,1% | 21,3% |
| U0 EW-F: N = 1 / 2 / 4 / 8 / 16 | 52,0 / 60,0 / 61,5 / 63,9 / 65,3 | 58,2 / 63,3 / 65,5 / 66,8 / 67,7 | 51,1 / 55,1 / 57,1 / 58,6 / 59,5 |
| MBR EW-F: N = 1 / 2 / 4 / 8 / 16 | 52,3 / 54,7 / 58,8 / 61,1 / 63,4 | 58,2 / 60,2 / 63,7 / 65,5 / 66,6 | 51,5 / 52,1 / 55,8 / 57,7 / 58,5 |
| Tập U0 chạm trần 6 nhãn | 0,1% | 0,2% | 0,6% |
| U0 với n_cand 12 / tất cả | 65,25 / 65,27 | 67,65 / 67,62 | 59,50 / 59,45 |
| U0 với k_max 4 / 6 / 12 | 65,10 / 65,25 / 65,25 | 67,58 / 67,65 / 67,65 | 59,44 / 59,50 / 59,50 |
| ECE của tần suất nhóm | 0,101 | 0,061 | 0,143 |
| Utility recall-only (G-R) − U0 | +0,78 | −6,54 | −12,74 |

## Bảng đầy đủ

### Dev: E6 / E8
## E6. Utility ablation inside CONSTRUCT

| utility | EW-F L1 | P | R | labels per set | U0 - this [95% CI] |
|---|---|---|---|---|---|
| U0 | 65.25 | 73.15 | 58.90 | 2.49 | — |
| W-F1 | 62.54 | 69.96 | 56.54 | 3.41 | +2.71 [+1.95, +3.55] |
| W-JAC | 58.71 | 71.05 | 50.02 | 2.71 | +6.54 [+5.51, +7.58] |
| G1-F1 | 59.97 | 71.69 | 51.62 | 1.75 | +5.29 [+4.58, +6.05] |
| G-P | 53.14 | 76.47 | 40.74 | 1.23 | +12.11 [+11.02, +13.23] |
| G-R | 66.04 | 54.51 | 83.85 | 5.24 | -0.78 [-2.09, +0.54] |

## E8. RQ1: does the crowd predict which labels are right?

units (clip, candidate label): 16526; share correct (wheel-1 group in GT): 48.2%
- AUROC word frequency 0.576; AUROC group frequency 0.865; group - word +0.290 [+0.278, +0.301] (clip bootstrap)
- ECE of group frequency (10 bins): 0.101

| group frequency bin | units | mean frequency | share correct |
|---|---|---|---|
| 0.0-0.1 | 4585 | 0.01 | 0.05 |
| 0.1-0.2 | 1932 | 0.15 | 0.37 |
| 0.2-0.3 | 1005 | 0.25 | 0.42 |
| 0.3-0.4 | 1674 | 0.34 | 0.47 |
| 0.4-0.5 | 804 | 0.44 | 0.64 |
| 0.5-0.6 | 1306 | 0.53 | 0.65 |
| 0.6-0.7 | 1359 | 0.65 | 0.77 |
| 0.7-0.8 | 706 | 0.75 | 0.80 |
| 0.8-0.9 | 1618 | 0.84 | 0.88 |
| 0.9-1.0 | 1537 | 0.97 | 0.91 |

### Test B: E6 / E8
## E6. Utility ablation inside CONSTRUCT

| utility | EW-F L1 | P | R | labels per set | U0 - this [95% CI] |
|---|---|---|---|---|---|
| U0 | 67.65 | 68.51 | 66.90 | 2.30 | — |
| W-F1 | 66.30 | 66.94 | 65.76 | 3.15 | +1.36 [+0.26, +2.40] |
| W-JAC | 64.37 | 67.63 | 61.48 | 2.56 | +3.29 [+2.08, +4.56] |
| G1-F1 | 64.51 | 68.41 | 61.30 | 1.72 | +3.14 [+2.14, +4.15] |
| G-P | 60.69 | 73.35 | 51.78 | 1.22 | +6.96 [+5.43, +8.62] |
| G-R | 61.11 | 47.50 | 85.83 | 4.93 | +6.54 [+4.58, +8.50] |

## E8. RQ1: does the crowd predict which labels are right?

units (clip, candidate label): 7768; share correct (wheel-1 group in GT): 43.1%
- AUROC word frequency 0.600; AUROC group frequency 0.867; group - word +0.267 [+0.250, +0.284] (clip bootstrap)
- ECE of group frequency (10 bins): 0.061

| group frequency bin | units | mean frequency | share correct |
|---|---|---|---|
| 0.0-0.1 | 1980 | 0.02 | 0.04 |
| 0.1-0.2 | 774 | 0.15 | 0.24 |
| 0.2-0.3 | 457 | 0.25 | 0.28 |
| 0.3-0.4 | 582 | 0.34 | 0.33 |
| 0.4-0.5 | 330 | 0.43 | 0.49 |
| 0.5-0.6 | 567 | 0.53 | 0.44 |
| 0.6-0.7 | 585 | 0.66 | 0.54 |
| 0.7-0.8 | 448 | 0.75 | 0.62 |
| 0.8-0.9 | 765 | 0.85 | 0.76 |
| 0.9-1.0 | 1280 | 0.98 | 0.92 |

### Test B: độ phủ và hằng số
## Label-free
- labels per sample: mean 2.45; empty samples 0.5%
- distinct in-vocabulary labels in the 16 samples: mean 15.0, median 15; clips with > 12: 65.6%
- U0 set size: mean 2.30; distribution 1: 20.1%, 2: 45.9%, 3: 21.2%, 4: 9.6%, 5: 3.0%, 6: 0.2%
- U0 sets at the cap of 6 labels: 0.2%

## Coverage of the reference labels by the crowd (union of N samples; 20 random subsets for N < 16)

| N | exact GT words | GT wheel-1 groups | GT groups, mean of 5 wheels | U0 EW-F | MBR EW-F |
|---|---|---|---|---|---|
| 1 | 13.4% | 57.1% | 54.9% | 58.15 | 58.16 |
| 2 | 20.1% | 69.1% | 67.3% | 63.27 | 60.15 |
| 4 | 27.0% | 78.4% | 77.2% | 65.48 | 63.71 |
| 8 | 34.6% | 85.6% | 84.5% | 66.81 | 65.52 |
| 16 | 42.1% | 91.0% | 89.9% | 67.65 | 66.57 |

## Coverage by the top-K candidates of the 16-sample crowd

| K | exact GT words | GT wheel-1 groups | GT groups, 5 wheels |
|---|---|---|---|
| 4 | 24.6% | 71.5% | 70.7% |
| 6 | 29.6% | 78.3% | 77.0% |
| 8 | 32.4% | 82.5% | 81.0% |
| 12 | 36.7% | 87.8% | 86.7% |
| 16 | 39.4% | 90.0% | 89.2% |
| 24 | 41.2% | 91.0% | 89.9% |
| all | 41.4% | 91.0% | 89.9% |

## U0 corpus EW-F, one constant varied at a time (default n_cand 12, k_max 6, N 16)

- n_cand: 4: 66.82, 6: 67.39, 8: 67.61, 12: 67.65, 16: 67.70, 24: 67.67, all: 67.62
- k_max: 1: 58.73, 2: 65.47, 3: 67.23, 4: 67.58, 6: 67.65, 8: 67.65, 12: 67.65
- reference: GREEDY 62.16; mean GT labels per clip 3.84

### Test C: E6 / E8
## E6. Utility ablation inside CONSTRUCT

| utility | EW-F L1 | P | R | labels per set | U0 - this [95% CI] |
|---|---|---|---|---|---|
| U0 | 59.50 | 50.69 | 72.23 | 2.60 | — |
| W-F1 | 58.49 | 49.54 | 71.62 | 3.29 | +1.01 [+0.46, +1.59] |
| W-JAC | 58.06 | 51.03 | 67.54 | 2.72 | +1.44 [+0.74, +2.11] |
| G1-F1 | 58.58 | 52.19 | 67.27 | 1.99 | +0.92 [+0.33, +1.51] |
| G-P | 54.08 | 55.70 | 52.56 | 1.16 | +5.41 [+4.39, +6.52] |
| G-R | 46.76 | 31.76 | 88.76 | 5.27 | +12.74 [+11.55, +13.86] |

## E8. RQ1: does the crowd predict which labels are right?

units (clip, candidate label): 29266; share correct (wheel-1 group in GT): 31.4%
- AUROC word frequency 0.581; AUROC group frequency 0.842; group - word +0.260 [+0.251, +0.270] (clip bootstrap)
- ECE of group frequency (10 bins): 0.143

| group frequency bin | units | mean frequency | share correct |
|---|---|---|---|
| 0.0-0.1 | 6268 | 0.02 | 0.02 |
| 0.1-0.2 | 3402 | 0.15 | 0.11 |
| 0.2-0.3 | 1832 | 0.25 | 0.16 |
| 0.3-0.4 | 2827 | 0.34 | 0.22 |
| 0.4-0.5 | 1344 | 0.44 | 0.21 |
| 0.5-0.6 | 2467 | 0.53 | 0.31 |
| 0.6-0.7 | 2416 | 0.66 | 0.40 |
| 0.7-0.8 | 1264 | 0.75 | 0.45 |
| 0.8-0.9 | 3104 | 0.84 | 0.59 |
| 0.9-1.0 | 4342 | 0.97 | 0.78 |

### Test C: độ phủ và hằng số
## Label-free
- labels per sample: mean 2.61; empty samples 0.3%
- distinct in-vocabulary labels in the 16 samples: mean 16.4, median 16; clips with > 12: 75.7%
- U0 set size: mean 2.60; distribution 1: 9.6%, 2: 44.0%, 3: 28.3%, 4: 13.6%, 5: 3.9%, 6: 0.6%
- U0 sets at the cap of 6 labels: 0.6%

## Coverage of the reference labels by the crowd (union of N samples; 20 random subsets for N < 16)

| N | exact GT words | GT wheel-1 groups | GT groups, mean of 5 wheels | U0 EW-F | MBR EW-F |
|---|---|---|---|---|---|
| 1 | 2.3% | 59.8% | 54.3% | 51.12 | 51.47 |
| 2 | 4.3% | 73.4% | 67.6% | 55.07 | 52.12 |
| 4 | 7.9% | 82.8% | 77.8% | 57.13 | 55.79 |
| 8 | 13.4% | 89.5% | 85.1% | 58.60 | 57.71 |
| 16 | 21.3% | 93.7% | 90.2% | 59.50 | 58.52 |

## Coverage by the top-K candidates of the 16-sample crowd

| K | exact GT words | GT wheel-1 groups | GT groups, 5 wheels |
|---|---|---|---|
| 4 | 4.1% | 75.2% | 69.2% |
| 6 | 7.0% | 82.2% | 76.2% |
| 8 | 10.5% | 86.0% | 80.6% |
| 12 | 15.6% | 90.8% | 86.1% |
| 16 | 18.6% | 92.9% | 88.7% |
| 24 | 20.8% | 93.7% | 90.2% |
| all | 21.0% | 93.7% | 90.2% |

## U0 corpus EW-F, one constant varied at a time (default n_cand 12, k_max 6, N 16)

- n_cand: 4: 58.79, 6: 59.14, 8: 59.26, 12: 59.50, 16: 59.47, 24: 59.45, all: 59.45
- k_max: 1: 53.12, 2: 58.67, 3: 59.25, 4: 59.44, 6: 59.50, 8: 59.50, 12: 59.50
- reference: GREEDY 54.34; mean GT labels per clip 1.31
