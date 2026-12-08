# Addendum 4 trên Omni-7B (mô tả, theo addendum 5), 2026-12-08

Đăng ký: `ideas/F1_prereg2_2026-12-06.md` mục 9 (commit e790802): chạy `v7_addendum4.py` trên Omni-7B với k, τ chỉnh lại trên dev của 7B, **chỉ mô tả**; dòng "D7/H5" do script in ra không phải quyết định ở 7B. Chỉ số tổng hợp.

## Tóm tắt
- Chỉnh trên dev 7B: k = 2, τ = 0,10. Trên dev, hai luật hơn CONSTRUCT −3,27 / −3,17.
- OV-MERD+: CONSTRUCT − KOFN +0,50 [−0,91; +1,98], − THR +0,76 [−0,76; +2,33]. Ngưỡng oracle chọn trên chính tập: KOFN k = 3 68,20 (CONSTRUCT +0,31), THR τ = 0,35 68,70 (CONSTRUCT **−0,18**).
- EmoS-MELD-2: CONSTRUCT − KOFN +4,80, − THR +4,94; so với ngưỡng oracle +2,59 / +2,24.
- Chiều theo độ dày lặp lại: KOFN −3,27 / +0,50 / +4,80; THR −3,17 / +0,76 / +4,94.
- RQ2 lai: 110% / 102% / 100% hiệu CONSTRUCT − MBR; clip không mới cùng chữ ký với MBR 98,4 / 99,0 / 98,4%; R̂(CONSTRUCT) < R̂(MBR) ở 1,7 / 0,8 / 1,6% clip.
- **Lưu ý về bootstrap hai tầng:** CONSTRUCT − MBR trên OV-MERD+ cho +1,20 [+0,30; +2,31], trong khi điểm gốc là +0,30. Lấy lại 16 mẫu có lặp làm đám đông kém đa dạng và hạ MBR nhiều hơn CONSTRUCT (trung bình MBR 66,94 so với điểm gốc 68,21), nên trung bình và khoảng của bootstrap hai tầng bị lệch. Chỉ dùng độ lệch chuẩn của nó (phần do mẫu: 0,24–0,49) làm thước đo nhiễu lấy mẫu; không dùng nó để đọc lại D8.

## Output đầy đủ
```
# Addendum 4 (reviewer revision): set-building baselines, two-level bootstrap, RQ2 decomposition
NORM_MAP rules: 211; sets: ['MER2025-FG', 'OV-MERD+', 'EmoS-MELD']

## Dev tuning (MER2025-FG)
**k_dev = 2, tau_dev = 0.1**

Fixed for all sets: k = 2, tau = 0.1
Clip-name overlap dev / OV-MERD+: 0 of 1000 / 532

## MER2025-FG (1000 clips)

| decoder | EW-F | words per set |
|---|---|---|
| GREEDY | 54.62 | 2.42 |
| TOPK | 58.14 | 2.28 |
| VOTE | 47.28 | 1.23 |
| MBR | 63.03 | 2.69 |
| KOFN | 67.94 | 7.33 |
| THR | 67.84 | 5.34 |
| KOFN-pub | 48.89 | 1.40 |
| THR-pub | 66.73 | 3.84 |
| CONSTRUCT | 64.67 | 2.36 |

- words per sample: 2.52 (non-empty samples 2.55; empty 0.9%); words per reference 6.23

Single-level paired bootstrap over clips (2,000, seed 7): CONSTRUCT - row
- CONSTRUCT - GREEDY = +10.05 [+8.61, +11.49]
- CONSTRUCT - TOPK = +6.53 [+5.50, +7.57]
- CONSTRUCT - VOTE = +17.39 [+15.92, +18.87]
- CONSTRUCT - MBR = +1.63 [+0.97, +2.27]
- CONSTRUCT - KOFN = -3.27 [-4.28, -2.19]
- CONSTRUCT - THR = -3.17 [-4.22, -2.03]
- CONSTRUCT - KOFN-pub = +15.78 [+14.42, +17.15]
- CONSTRUCT - THR-pub = -2.06 [-2.88, -1.17]

RQ2: novel clips 31.2%; hybrid (CONSTRUCT on novel, MBR elsewhere) - MBR = +1.79 of CONSTRUCT - MBR = +1.63 (110%); non-novel clips with the same 5-wheel signature as MBR: 98.4%; R-hat(CONSTRUCT) < R-hat(MBR): 1.7% of clips (mean shortfall there 0.0093)

Two-level bootstrap (200 draws, seed 13: clips and, per clip, the 16 samples): mean +- SD [2.5, 97.5]; SD from sample resampling alone in parentheses
- CONSTRUCT: 63.74 +- 0.87 [62.18, 65.18] (samples only SD 0.33)
- MBR: 61.77 +- 0.95 [59.91, 63.47] (samples only SD 0.36)
- KOFN: 67.12 +- 0.68 [65.72, 68.46] (samples only SD 0.31)
- THR: 67.30 +- 0.66 [66.05, 68.51] (samples only SD 0.27)
- GREEDY: 54.64 +- 0.99 [52.82, 56.70] (samples only SD 0.00)
- CONSTRUCT - MBR: +1.97 +- 0.43 [+1.10, +2.83] (samples only SD 0.29; share of draws > 0: 100.0%)
- CONSTRUCT - KOFN: -3.38 +- 0.80 [-4.95, -1.81] (samples only SD 0.40; share of draws > 0: 0.0%)
- CONSTRUCT - THR: -3.55 +- 0.77 [-5.03, -2.03] (samples only SD 0.38; share of draws > 0: 0.0%)
- CONSTRUCT - GREEDY: +9.10 +- 0.83 [+7.51, +10.66] (samples only SD 0.33; share of draws > 0: 100.0%)
(time 634s)

## OV-MERD+ (532 clips)

| decoder | EW-F | words per set |
|---|---|---|
| GREEDY | 61.89 | 2.30 |
| TOPK | 64.62 | 2.22 |
| VOTE | 57.20 | 1.30 |
| MBR | 68.21 | 2.54 |
| KOFN | 68.01 | 6.76 |
| THR | 67.75 | 5.07 |
| KOFN-pub | 59.01 | 1.51 |
| THR-pub | 68.49 | 3.72 |
| CONSTRUCT | 68.52 | 2.25 |

- words per sample: 2.43 (non-empty samples 2.44; empty 0.6%); words per reference 3.84

Single-level paired bootstrap over clips (2,000, seed 7): CONSTRUCT - row
- CONSTRUCT - GREEDY = +6.63 [+4.65, +8.78]
- CONSTRUCT - TOPK = +3.89 [+2.65, +5.26]
- CONSTRUCT - VOTE = +11.32 [+9.25, +13.50]
- CONSTRUCT - MBR = +0.30 [-0.36, +1.08]
- CONSTRUCT - KOFN = +0.50 [-0.91, +1.98]
- CONSTRUCT - THR = +0.76 [-0.76, +2.33]
- CONSTRUCT - KOFN-pub = +9.50 [+7.56, +11.62]
- CONSTRUCT - THR-pub = +0.03 [-1.21, +1.28]
- oracle on this set (upper bound): KOFN k=3 68.20; THR tau=0.35 68.70; CONSTRUCT - oracle KOFN +0.31, - oracle THR -0.18

RQ2: novel clips 25.8%; hybrid (CONSTRUCT on novel, MBR elsewhere) - MBR = +0.31 of CONSTRUCT - MBR = +0.30 (102%); non-novel clips with the same 5-wheel signature as MBR: 99.0%; R-hat(CONSTRUCT) < R-hat(MBR): 0.8% of clips (mean shortfall there 0.0196)

Two-level bootstrap (200 draws, seed 13: clips and, per clip, the 16 samples): mean +- SD [2.5, 97.5]; SD from sample resampling alone in parentheses
- CONSTRUCT: 68.14 +- 1.22 [65.90, 70.37] (samples only SD 0.33)
- MBR: 66.94 +- 1.33 [64.66, 69.52] (samples only SD 0.49)
- KOFN: 66.44 +- 1.03 [64.28, 68.31] (samples only SD 0.41)
- THR: 66.75 +- 1.11 [64.48, 68.94] (samples only SD 0.40)
- GREEDY: 61.87 +- 1.57 [59.14, 64.94] (samples only SD 0.00)
- CONSTRUCT - MBR: +1.20 +- 0.53 [+0.30, +2.31] (samples only SD 0.38; share of draws > 0: 100.0%)
- CONSTRUCT - KOFN: +1.70 +- 0.91 [+0.14, +3.34] (samples only SD 0.47; share of draws > 0: 98.5%)
- CONSTRUCT - THR: +1.39 +- 0.94 [-0.25, +3.33] (samples only SD 0.49; share of draws > 0: 93.5%)
- CONSTRUCT - GREEDY: +6.27 +- 1.19 [+3.98, +8.59] (samples only SD 0.33; share of draws > 0: 100.0%)
(time 296s)

## EmoS-MELD (1931 clips)

| decoder | EW-F | words per set |
|---|---|---|
| GREEDY | 54.38 | 2.45 |
| TOPK | 57.07 | 2.39 |
| VOTE | 52.41 | 1.28 |
| MBR | 59.07 | 2.73 |
| KOFN | 55.18 | 7.40 |
| THR | 55.05 | 5.43 |
| KOFN-pub | 53.27 | 1.47 |
| THR-pub | 57.68 | 4.02 |
| CONSTRUCT | 59.99 | 2.54 |

- words per sample: 2.58 (non-empty samples 2.60; empty 0.9%); words per reference 1.31

Single-level paired bootstrap over clips (2,000, seed 7): CONSTRUCT - row
- CONSTRUCT - GREEDY = +5.60 [+4.47, +6.80]
- CONSTRUCT - TOPK = +2.92 [+2.14, +3.70]
- CONSTRUCT - VOTE = +7.58 [+6.48, +8.73]
- CONSTRUCT - MBR = +0.91 [+0.48, +1.36]
- CONSTRUCT - KOFN = +4.80 [+3.99, +5.69]
- CONSTRUCT - THR = +4.94 [+4.04, +5.83]
- CONSTRUCT - KOFN-pub = +6.72 [+5.65, +7.81]
- CONSTRUCT - THR-pub = +2.30 [+1.57, +3.02]
- oracle on this set (upper bound): KOFN k=4 57.40; THR tau=0.45 57.74; CONSTRUCT - oracle KOFN +2.59, - oracle THR +2.24

RQ2: novel clips 32.4%; hybrid (CONSTRUCT on novel, MBR elsewhere) - MBR = +0.91 of CONSTRUCT - MBR = +0.91 (100%); non-novel clips with the same 5-wheel signature as MBR: 98.4%; R-hat(CONSTRUCT) < R-hat(MBR): 1.6% of clips (mean shortfall there 0.0082)

Two-level bootstrap (200 draws, seed 13: clips and, per clip, the 16 samples): mean +- SD [2.5, 97.5]; SD from sample resampling alone in parentheses
- CONSTRUCT: 59.09 +- 0.81 [57.55, 60.50] (samples only SD 0.25)
- MBR: 58.30 +- 0.82 [56.66, 59.92] (samples only SD 0.29)
- KOFN: 52.81 +- 0.60 [51.71, 54.09] (samples only SD 0.25)
- THR: 54.18 +- 0.61 [53.07, 55.43] (samples only SD 0.24)
- GREEDY: 54.37 +- 0.89 [52.64, 55.96] (samples only SD 0.00)
- CONSTRUCT - MBR: +0.79 +- 0.35 [+0.19, +1.52] (samples only SD 0.24; share of draws > 0: 100.0%)
- CONSTRUCT - KOFN: +6.28 +- 0.60 [+5.20, +7.42] (samples only SD 0.33; share of draws > 0: 100.0%)
- CONSTRUCT - THR: +4.92 +- 0.59 [+3.87, +6.04] (samples only SD 0.32; share of draws > 0: 100.0%)
- CONSTRUCT - GREEDY: +4.73 +- 0.62 [+3.52, +5.98] (samples only SD 0.25; share of draws > 0: 100.0%)
(time 1076s)

- **D7: CONSTRUCT beats both set-building rules on both test sets: DOES NOT HOLD** (OV-MERD+ KOFN +0.50 [-0.91, +1.98]; OV-MERD+ THR +0.76 [-0.76, +2.33]; EmoS-MELD KOFN +4.80 [+3.99, +5.69]; EmoS-MELD THR +4.94 [+4.04, +5.83])
- **H5 (gap grows as references get sparser): HOLDS** (KOFN: dev -3.27, OV +0.50, EmoS +4.80; THR: dev -3.17, OV +0.76, EmoS +4.94)
```
