# Addendum 4 (phản hồi reviewer), chạy một lần trên test, 2026-12-07

Đăng ký trước: `ideas/F1_prereg2_2026-12-06.md` mục 8 (commit 9377420), amendment A4-1 (commit 684545b). Script `explore/ovmer/v7_addendum4.py`, k = 2, τ = 0,15 (chỉnh trên dev). Dữ liệu: Omni-3B vLLM, 16 mẫu + greedy. Chỉ số tổng hợp.

## Quyết định
| Mã | Kết quả | Kết luận |
|---|---|---|
| D7 | OV-MERD+: CONSTRUCT − KOFN +1,22 [−0,22; +2,65], − THR +0,63 [−0,84; +2,12]; EmoS-MELD-2: +5,20 [+4,27; +6,09], +3,90 [+3,07; +4,69] | **KHÔNG ĐẠT** (OV-MERD+) |
| H5 | KOFN: dev −2,77 < OV +1,22 < EmoS +5,20; THR: −3,31 < +0,63 < +3,90 | **ĐẠT** |

## Mô tả
- Ngưỡng tốt nhất chọn trên chính tập test (cận trên): OV-MERD+ KOFN k = 2 66,43, THR τ = 0,35 67,39 (CONSTRUCT 67,65: +1,22 / +0,26); EmoS-MELD-2 KOFN k = 3 56,77, THR τ = 0,35 57,53 (CONSTRUCT 59,50: +2,73 / +1,96).
- Tham số gốc của hai bài (k = 7/16; τ = 0,29): CONSTRUCT hơn ở cả hai tập test (+8,96 / +0,46 OV; +6,08 / +2,15 EmoS); trên dev THR-pub hơn CONSTRUCT 1,86.
- RQ2: lai (CONSTRUCT trên clip mới, MBR trên clip còn lại) − MBR = 100% / 99% / 100% hiệu CONSTRUCT − MBR (dev / OV / EmoS); clip không mới có cùng chữ ký nhóm với MBR 97,7 / 99,2 / 98,4%; R̂(CONSTRUCT) < R̂(MBR) ở 2,4 / 0,4 / 1,9% clip.
- Bootstrap hai tầng (200 lượt): CONSTRUCT − MBR +2,83 ± 0,47 / +1,41 ± 0,62 [+0,28; +2,61] / +0,94 ± 0,33 [+0,36; +1,63]; CONSTRUCT − GREEDY +12,07 / +4,58 [+2,44; +6,72] / +4,32 [+3,07; +5,49]. Độ lệch chuẩn chỉ do lấy lại mẫu: 0,26–0,43 cho mỗi decoder.
- Trung bình bootstrap hai tầng thấp hơn điểm gốc (lấy lại 16 mẫu có lặp làm đám đông kém đa dạng); chỉ dùng độ lệch chuẩn và khoảng.
- Từ mỗi mẫu (mẫu không rỗng): 2,54 / 2,47 / 2,62; từ mỗi tham chiếu 6,23 / 3,84 / 1,31. Trùng tên clip dev / OV-MERD+: 0.
- MBR trên EmoS-MELD-2 tính lại bằng hàm utility dạng bitmask: 58,51 (Bảng 1: 58,52, khác ở cách phá hòa do làm tròn số thực); hiệu CONSTRUCT − MBR giữ nguyên 0,98.

## Output đầy đủ
```
# Addendum 4 (reviewer revision): set-building baselines, two-level bootstrap, RQ2 decomposition
NORM_MAP rules: 211; sets: ['MER2025-FG', 'OV-MERD+', 'EmoS-MELD']

Fixed for all sets: k = 2, tau = 0.15
Clip-name overlap dev / OV-MERD+: 0 of 1000 / 532

## MER2025-FG (1000 clips)

| decoder | EW-F | words per set |
|---|---|---|
| GREEDY | 52.00 | 2.31 |
| TOPK | 57.51 | 2.25 |
| VOTE | 46.97 | 1.21 |
| MBR | 63.36 | 2.71 |
| KOFN | 68.02 | 7.39 |
| THR | 68.56 | 5.17 |
| KOFN-pub | 48.32 | 1.35 |
| THR-pub | 67.12 | 4.13 |
| CONSTRUCT | 65.25 | 2.49 |

- words per sample: 2.53 (non-empty samples 2.54; empty 0.4%); words per reference 6.23

Single-level paired bootstrap over clips (2,000, seed 7): CONSTRUCT - row
- CONSTRUCT - GREEDY = +13.26 [+11.69, +14.78]
- CONSTRUCT - TOPK = +7.74 [+6.62, +8.87]
- CONSTRUCT - VOTE = +18.28 [+16.85, +19.70]
- CONSTRUCT - MBR = +1.89 [+1.25, +2.54]
- CONSTRUCT - KOFN = -2.77 [-3.83, -1.79]
- CONSTRUCT - THR = -3.31 [-4.33, -2.32]
- CONSTRUCT - KOFN-pub = +16.93 [+15.49, +18.36]
- CONSTRUCT - THR-pub = -1.86 [-2.79, -0.99]

RQ2: novel clips 43.0%; hybrid (CONSTRUCT on novel, MBR elsewhere) - MBR = +1.89 of CONSTRUCT - MBR = +1.89 (100%); non-novel clips with the same 5-wheel signature as MBR: 97.7%; R-hat(CONSTRUCT) < R-hat(MBR): 2.4% of clips (mean shortfall there 0.0095)

Two-level bootstrap (200 draws, seed 13: clips and, per clip, the 16 samples): mean +- SD [2.5, 97.5]; SD from sample resampling alone in parentheses
- CONSTRUCT: 64.06 +- 0.83 [62.35, 65.67] (samples only SD 0.34)
- MBR: 61.23 +- 0.88 [59.49, 62.78] (samples only SD 0.40)
- KOFN: 66.87 +- 0.63 [65.59, 67.96] (samples only SD 0.29)
- THR: 67.23 +- 0.68 [65.94, 68.56] (samples only SD 0.30)
- GREEDY: 51.98 +- 0.89 [50.20, 53.50] (samples only SD 0.00)
- CONSTRUCT - MBR: +2.83 +- 0.47 [+1.90, +3.79] (samples only SD 0.34; share of draws > 0: 100.0%)
- CONSTRUCT - KOFN: -2.81 +- 0.70 [-4.06, -1.38] (samples only SD 0.41; share of draws > 0: 0.0%)
- CONSTRUCT - THR: -3.17 +- 0.68 [-4.34, -1.80] (samples only SD 0.42; share of draws > 0: 0.0%)
- CONSTRUCT - GREEDY: +12.07 +- 0.81 [+10.40, +13.62] (samples only SD 0.34; share of draws > 0: 100.0%)
(time 671s)

## OV-MERD+ (532 clips)

| decoder | EW-F | words per set |
|---|---|---|
| GREEDY | 62.16 | 2.20 |
| TOPK | 63.57 | 2.20 |
| VOTE | 57.65 | 1.33 |
| MBR | 66.57 | 2.63 |
| KOFN | 66.43 | 6.74 |
| THR | 67.02 | 4.85 |
| KOFN-pub | 58.69 | 1.48 |
| THR-pub | 67.20 | 3.87 |
| CONSTRUCT | 67.65 | 2.30 |

- words per sample: 2.45 (non-empty samples 2.47; empty 0.5%); words per reference 3.84

Single-level paired bootstrap over clips (2,000, seed 7): CONSTRUCT - row
- CONSTRUCT - GREEDY = +5.49 [+3.50, +7.51]
- CONSTRUCT - TOPK = +4.08 [+2.79, +5.29]
- CONSTRUCT - VOTE = +10.00 [+8.11, +11.89]
- CONSTRUCT - MBR = +1.08 [+0.31, +1.87]
- CONSTRUCT - KOFN = +1.22 [-0.22, +2.65]
- CONSTRUCT - THR = +0.63 [-0.84, +2.12]
- CONSTRUCT - KOFN-pub = +8.96 [+7.11, +10.84]
- CONSTRUCT - THR-pub = +0.46 [-0.75, +1.68]
- oracle on this set (upper bound): KOFN k=2 66.43; THR tau=0.35 67.39; CONSTRUCT - oracle KOFN +1.22, - oracle THR +0.26

RQ2: novel clips 29.3%; hybrid (CONSTRUCT on novel, MBR elsewhere) - MBR = +1.07 of CONSTRUCT - MBR = +1.08 (99%); non-novel clips with the same 5-wheel signature as MBR: 99.2%; R-hat(CONSTRUCT) < R-hat(MBR): 0.4% of clips (mean shortfall there 0.0232)

Two-level bootstrap (200 draws, seed 13: clips and, per clip, the 16 samples): mean +- SD [2.5, 97.5]; SD from sample resampling alone in parentheses
- CONSTRUCT: 66.83 +- 1.30 [64.40, 68.95] (samples only SD 0.43)
- MBR: 65.42 +- 1.42 [62.53, 67.84] (samples only SD 0.50)
- KOFN: 65.07 +- 1.07 [62.66, 67.02] (samples only SD 0.42)
- THR: 66.04 +- 1.14 [63.50, 67.93] (samples only SD 0.39)
- GREEDY: 62.25 +- 1.40 [59.67, 64.66] (samples only SD 0.00)
- CONSTRUCT - MBR: +1.41 +- 0.62 [+0.28, +2.61] (samples only SD 0.45; share of draws > 0: 98.5%)
- CONSTRUCT - KOFN: +1.76 +- 0.94 [+0.17, +3.70] (samples only SD 0.53; share of draws > 0: 98.0%)
- CONSTRUCT - THR: +0.79 +- 0.86 [-0.90, +2.60] (samples only SD 0.51; share of draws > 0: 80.5%)
- CONSTRUCT - GREEDY: +4.58 +- 1.13 [+2.44, +6.72] (samples only SD 0.43; share of draws > 0: 100.0%)
(time 331s)

## EmoS-MELD (1931 clips)

| decoder | EW-F | words per set |
|---|---|---|
| GREEDY | 54.34 | 2.36 |
| TOPK | 56.73 | 2.38 |
| VOTE | 52.30 | 1.35 |
| MBR | 58.51 | 2.79 |
| KOFN | 54.30 | 7.23 |
| THR | 55.60 | 5.05 |
| KOFN-pub | 53.41 | 1.54 |
| THR-pub | 57.34 | 4.06 |
| CONSTRUCT | 59.50 | 2.60 |

- words per sample: 2.61 (non-empty samples 2.62; empty 0.3%); words per reference 1.31

Single-level paired bootstrap over clips (2,000, seed 7): CONSTRUCT - row
- CONSTRUCT - GREEDY = +5.15 [+4.03, +6.24]
- CONSTRUCT - TOPK = +2.76 [+2.02, +3.50]
- CONSTRUCT - VOTE = +7.20 [+6.13, +8.30]
- CONSTRUCT - MBR = +0.98 [+0.52, +1.45]
- CONSTRUCT - KOFN = +5.20 [+4.27, +6.09]
- CONSTRUCT - THR = +3.90 [+3.07, +4.69]
- CONSTRUCT - KOFN-pub = +6.08 [+5.07, +7.12]
- CONSTRUCT - THR-pub = +2.15 [+1.46, +2.84]
- oracle on this set (upper bound): KOFN k=3 56.77; THR tau=0.35 57.53; CONSTRUCT - oracle KOFN +2.73, - oracle THR +1.96

RQ2: novel clips 35.3%; hybrid (CONSTRUCT on novel, MBR elsewhere) - MBR = +0.98 of CONSTRUCT - MBR = +0.98 (100%); non-novel clips with the same 5-wheel signature as MBR: 98.4%; R-hat(CONSTRUCT) < R-hat(MBR): 1.9% of clips (mean shortfall there 0.0105)

Two-level bootstrap (200 draws, seed 13: clips and, per clip, the 16 samples): mean +- SD [2.5, 97.5]; SD from sample resampling alone in parentheses
- CONSTRUCT: 58.59 +- 0.78 [57.17, 60.03] (samples only SD 0.26)
- MBR: 57.66 +- 0.80 [56.11, 59.19] (samples only SD 0.29)
- KOFN: 51.72 +- 0.62 [50.39, 52.97] (samples only SD 0.25)
- THR: 54.39 +- 0.64 [53.09, 55.60] (samples only SD 0.26)
- GREEDY: 54.27 +- 0.87 [52.67, 56.05] (samples only SD 0.00)
- CONSTRUCT - MBR: +0.94 +- 0.33 [+0.36, +1.63] (samples only SD 0.22; share of draws > 0: 100.0%)
- CONSTRUCT - KOFN: +6.88 +- 0.59 [+5.69, +7.97] (samples only SD 0.32; share of draws > 0: 100.0%)
- CONSTRUCT - THR: +4.21 +- 0.54 [+3.12, +5.18] (samples only SD 0.33; share of draws > 0: 100.0%)
- CONSTRUCT - GREEDY: +4.32 +- 0.61 [+3.07, +5.49] (samples only SD 0.26; share of draws > 0: 100.0%)
(time 1319s)

- **D7: CONSTRUCT beats both set-building rules on both test sets: DOES NOT HOLD** (OV-MERD+ KOFN +1.22 [-0.22, +2.65]; OV-MERD+ THR +0.63 [-0.84, +2.12]; EmoS-MELD KOFN +5.20 [+4.27, +6.09]; EmoS-MELD THR +3.90 [+3.07, +4.69])
- **H5 (gap grows as references get sparser): HOLDS** (KOFN: dev -2.77, OV +1.22, EmoS +5.20; THR: dev -3.31, OV +0.63, EmoS +3.90)
```

## Addendum 4b: tập nhãn tham chiếu
# Addendum 4b: reference label sets (aggregate only)

| set | clips | words/ref | in-vocab tokens | in-vocab types | skipped per wheel (1..5) | skipped on all wheels |
|---|---|---|---|---|---|---|
| MER2025-FG | 1000 | 6.23 | 75.9% | 44.6% of 583 | 20, 21, 23, 9, 21 | 2 |
| OV-MERD+ | 532 | 3.84 | 88.7% | 71.5% of 323 | 14, 13, 21, 7, 31 | 1 |
| EmoS-MELD | 1931 | 1.31 | 98.7% | 96.2% of 26 | 142, 129, 360, 157, 571 | 12 |
