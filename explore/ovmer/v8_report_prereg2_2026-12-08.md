# Prereg 2 (D1–D4) và addendum 5 (D8), chấm một lần, 2026-12-08

Đăng ký trước: `ideas/F1_prereg2_2026-12-06.md` mục 1–4 (D1–D4) và mục 9 (D8, amendment A5; commit e790802 trước khi chấm). Dữ liệu: notebook 25 lần 3–4 (vLLM; Omni-3B và Omni-7B tensor parallel 2 × T4). Chỉ số tổng hợp. **Mọi dòng USC-self 7B bị bỏ:** EmoS-MELD-2 mới có 864/1.931 clip (amendment A5); D2 phần USC-self 7B chấm khi đủ.

## Quyết định
| Mã | Backbone | Kết quả [95% CI] | Kết luận |
|---|---|---|---|
| D1 | 7B | U0 − GREEDY: OV-MERD+ +6,63 [+4,65; +8,78]; EmoS-MELD-2 +5,60 [+4,47; +6,80] | **ĐẠT** |
| D2 | 3B | U0 − USC-self gộp +8,21 [+6,98; +9,47]; U0 − USC-text gộp +7,73 [+6,54; +8,98] | **ĐẠT** |
| D2 | 7B | U0 − USC-text gộp +7,45 [+6,34; +8,67]; U0 − USC-self gộp +7,51 [+6,34; +8,79] (chấm 2026-12-08 sau khi đủ 1.931/1.931 clip, notebook 25 lần 5) | **ĐẠT** |
| D3 | 7B | U0 − MBR gộp: clip mới +1,21 [−0,31; +2,80]; clip còn lại −0,01 [−0,06; +0,04] | **KHÔNG ĐẠT** (clip mới) |
| D4 | 7B | U2m3 − U0 trên EmoS-MELD-2 −3,85 [−4,66; −3,04] | **ĐẠT** |
| D8 | 7B | U0 − MBR: OV-MERD+ +0,30 [−0,36; +1,08]; EmoS-MELD-2 +0,91 [+0,48; +1,36] | **KHÔNG ĐẠT** (OV-MERD+) |

## Mô tả
- Omni-7B, EW-F (dev / OV-MERD+ / EmoS-MELD-2): CONSTRUCT 64,67 / 68,52 / 59,99; MBR 63,03 / 68,21 / 59,07; GREEDY 54,62 / 61,89 / 54,38; USC-text 54,57 / 59,59 / 54,02; TOPK 58,14 / 64,62 / 57,07; VOTE 47,28 / 57,20 / 52,41; U2m3 68,76 / 69,71 / 56,14.
- 7B, U2m3 − U0 theo độ dày 6,23 / 3,84 / 1,31: +4,09 / +1,20 / −3,85 (3B: +3,88 / +0,53 / −4,03) → chiều đảo theo độ dày lặp lại trên backbone thứ hai.
- 7B, U0 − MBR: dev +1,64 [+0,98; +2,27]; clip mới 31,2 / 25,8 / 32,4%. Trên dev, clip không mới −0,23 [−0,56; −0,02].
- USC chọn câu trả lời theo vị trí (không dùng nhãn): USC-text chọn Response 0 ở 75–78% (3B) và 84–87% (7B) clip; USC-self 3B chọn Response 15 ở 63–68% clip.

## Output đầy đủ (không gồm dòng USC-self 7B)
### 3B
```
# Prereg 2, backbone 3B

## MER2025-FG (1000 clips; novel 43.0%)

| row | EW-F L1 | P | R | labels per set | S - S_perm |
|---|---|---|---|---|---|
| U0 | 65.25 | 73.15 | 58.90 | 2.49 | 23.58 |
| GREEDY | 52.00 | 66.19 | 42.82 | 2.31 | 18.92 |
| TOPK | 57.51 | 71.51 | 48.10 | 2.25 | 22.03 |
| VOTE | 46.97 | 68.31 | 35.82 | 1.21 | 19.75 |
| MBR | 63.36 | 74.22 | 55.28 | 2.71 | 23.89 |
| USC-self | 53.68 | 65.94 | 45.27 | 2.56 | 19.27 |
| USC-text | 53.36 | 65.90 | 44.83 | 2.53 | 19.45 |
| U2m3 | 69.14 | 66.17 | 72.41 | 3.73 | 21.66 |
USC coverage (records, unparsed, too long): self (1000, 1, 1), text (1000, 0, 0)

## OV-MERD+ (532 clips; novel 29.3%)

| row | EW-F L1 | P | R | labels per set | S - S_perm |
|---|---|---|---|---|---|
| U0 | 67.65 | 68.51 | 66.90 | 2.30 | 34.15 |
| GREEDY | 62.16 | 67.34 | 57.80 | 2.20 | 33.78 |
| TOPK | 63.57 | 67.63 | 60.03 | 2.20 | 33.23 |
| VOTE | 57.65 | 67.66 | 50.27 | 1.33 | 32.52 |
| MBR | 66.57 | 68.93 | 64.44 | 2.63 | 34.31 |
| USC-self | 58.33 | 62.03 | 55.10 | 2.47 | 29.24 |
| USC-text | 58.94 | 62.45 | 55.86 | 2.53 | 29.56 |
| U2m3 | 68.18 | 61.22 | 77.04 | 3.37 | 30.59 |
USC coverage (records, unparsed, too long): self (532, 0, 0), text (532, 0, 0)

## EmoS-MELD (1931 clips; novel 35.3%)

| row | EW-F L1 | P | R | labels per set | S - S_perm |
|---|---|---|---|---|---|
| U0 | 59.50 | 50.69 | 72.23 | 2.60 | 32.13 |
| GREEDY | 54.34 | 49.35 | 60.57 | 2.36 | 29.84 |
| TOPK | 56.73 | 50.40 | 65.04 | 2.38 | 31.22 |
| VOTE | 52.30 | 51.48 | 53.21 | 1.35 | 30.47 |
| MBR | 58.52 | 51.00 | 68.81 | 2.79 | 32.08 |
| USC-self | 52.39 | 46.82 | 59.55 | 2.60 | 27.61 |
| USC-text | 52.75 | 46.84 | 60.45 | 2.64 | 27.97 |
| U2m3 | 55.47 | 41.96 | 82.05 | 3.86 | 26.55 |
USC coverage (records, unparsed, too long): self (1931, 2, 2), text (1931, 0, 0)

## Paired differences per set [95% CI]

- MER2025-FG: U0 - GREEDY = +13.26 [+11.69, +14.78]
- MER2025-FG: U0 - MBR = +1.89 [+1.25, +2.54]
- MER2025-FG: U0 - USC-self = +11.57 [+9.98, +13.14]
- MER2025-FG: U0 - USC-text = +11.90 [+10.35, +13.41]
- MER2025-FG: U0 - TOPK = +7.74 [+6.62, +8.87]
- MER2025-FG: U0 - VOTE = +18.28 [+16.85, +19.70]
- MER2025-FG: U2m3 - U0 = +3.88 [+2.93, +4.84]
- MER2025-FG: U0 - MBR on novel clips = +3.40 [+1.94, +4.81]
- MER2025-FG: U0 - MBR on other clips = -0.02 [-0.11, +0.09]
- OV-MERD+: U0 - GREEDY = +5.49 [+3.50, +7.51]
- OV-MERD+: U0 - MBR = +1.08 [+0.31, +1.87]
- OV-MERD+: U0 - USC-self = +9.32 [+7.20, +11.53]
- OV-MERD+: U0 - USC-text = +8.71 [+6.61, +10.86]
- OV-MERD+: U0 - TOPK = +4.08 [+2.79, +5.29]
- OV-MERD+: U0 - VOTE = +10.00 [+8.11, +11.89]
- OV-MERD+: U2m3 - U0 = +0.53 [-0.80, +1.89]
- OV-MERD+: U0 - MBR on novel clips = +2.83 [+0.30, +5.46]
- OV-MERD+: U0 - MBR on other clips = +0.01 [-0.07, +0.08]
- EmoS-MELD: U0 - GREEDY = +5.15 [+4.03, +6.24]
- EmoS-MELD: U0 - MBR = +0.98 [+0.52, +1.45]
- EmoS-MELD: U0 - USC-self = +7.11 [+5.91, +8.31]
- EmoS-MELD: U0 - USC-text = +6.75 [+5.55, +7.93]
- EmoS-MELD: U0 - TOPK = +2.76 [+2.02, +3.50]
- EmoS-MELD: U0 - VOTE = +7.20 [+6.13, +8.30]
- EmoS-MELD: U2m3 - U0 = -4.03 [-4.85, -3.19]
- EmoS-MELD: U0 - MBR on novel clips = +1.85 [+0.47, +3.30]
- EmoS-MELD: U0 - MBR on other clips = -0.00 [-0.08, +0.06]

## Pre-registered decisions

- **D2 (3B, USC-self, pooled): U0 - USC-self HOLDS** (+8.21 [+6.98, +9.47])
- **D2 (3B, USC-text, pooled): U0 - USC-text HOLDS** (+7.73 [+6.54, +8.98])
```
### 7B
```
# Prereg 2, backbone 7B

## MER2025-FG (1000 clips; novel 31.2%)

| row | EW-F L1 | P | R | labels per set | S - S_perm |
|---|---|---|---|---|---|
| U0 | 64.67 | 73.87 | 57.51 | 2.36 | 23.77 |
| GREEDY | 54.62 | 68.38 | 45.48 | 2.42 | 20.89 |
| TOPK | 58.14 | 72.77 | 48.42 | 2.28 | 23.00 |
| VOTE | 47.28 | 68.33 | 36.19 | 1.23 | 20.78 |
| MBR | 63.03 | 74.58 | 54.58 | 2.69 | 24.02 |
| USC-text | 54.57 | 66.93 | 46.07 | 2.55 | 19.80 |
| U2m3 | 68.76 | 67.24 | 70.37 | 3.46 | 22.24 |
USC coverage (records, unparsed, too long): self (1000, 0, 0), text (1000, 0, 0)

## OV-MERD+ (532 clips; novel 25.8%)

| row | EW-F L1 | P | R | labels per set | S - S_perm |
|---|---|---|---|---|---|
| U0 | 68.52 | 69.84 | 67.28 | 2.25 | 35.94 |
| GREEDY | 61.89 | 66.98 | 57.52 | 2.30 | 33.44 |
| TOPK | 64.62 | 69.17 | 60.66 | 2.22 | 34.91 |
| VOTE | 57.20 | 67.42 | 49.70 | 1.30 | 33.28 |
| MBR | 68.21 | 70.88 | 65.76 | 2.54 | 36.50 |
| USC-text | 59.59 | 61.84 | 57.52 | 2.52 | 29.77 |
| U2m3 | 69.71 | 63.09 | 77.95 | 3.16 | 32.72 |
USC coverage (records, unparsed, too long): self (532, 0, 0), text (532, 0, 0)

## EmoS-MELD (1931 clips; novel 32.4%)

| row | EW-F L1 | P | R | labels per set | S - S_perm |
|---|---|---|---|---|---|
| U0 | 59.99 | 51.48 | 71.95 | 2.54 | 33.37 |
| GREEDY | 54.38 | 49.00 | 61.13 | 2.45 | 30.65 |
| TOPK | 57.07 | 51.39 | 64.25 | 2.39 | 32.37 |
| VOTE | 52.41 | 52.62 | 52.22 | 1.28 | 32.13 |
| MBR | 59.07 | 51.62 | 69.12 | 2.73 | 33.16 |
| USC-text | 54.02 | 47.89 | 62.03 | 2.66 | 29.81 |
| U2m3 | 56.14 | 42.90 | 81.35 | 3.69 | 27.49 |
USC coverage (records, unparsed, too long): self (864, 0, 0), text (1931, 0, 0)

## Paired differences per set [95% CI]

- MER2025-FG: U0 - GREEDY = +10.05 [+8.61, +11.49]
- MER2025-FG: U0 - MBR = +1.64 [+0.98, +2.27]
- MER2025-FG: U0 - USC-text = +10.10 [+8.66, +11.61]
- MER2025-FG: U0 - TOPK = +6.53 [+5.50, +7.57]
- MER2025-FG: U0 - VOTE = +17.39 [+15.92, +18.87]
- MER2025-FG: U2m3 - U0 = +4.09 [+3.12, +5.01]
- MER2025-FG: U0 - MBR on novel clips = +4.56 [+2.62, +6.40]
- MER2025-FG: U0 - MBR on other clips = -0.23 [-0.56, -0.02]
- OV-MERD+: U0 - GREEDY = +6.63 [+4.65, +8.78]
- OV-MERD+: U0 - MBR = +0.30 [-0.36, +1.08]
- OV-MERD+: U0 - USC-text = +8.93 [+6.98, +10.91]
- OV-MERD+: U0 - TOPK = +3.89 [+2.65, +5.26]
- OV-MERD+: U0 - VOTE = +11.32 [+9.25, +13.50]
- OV-MERD+: U2m3 - U0 = +1.20 [-0.14, +2.58]
- OV-MERD+: U0 - MBR on novel clips = +0.41 [-2.23, +3.51]
- OV-MERD+: U0 - MBR on other clips = -0.01 [-0.06, +0.03]
- EmoS-MELD: U0 - GREEDY = +5.60 [+4.47, +6.80]
- EmoS-MELD: U0 - MBR = +0.91 [+0.48, +1.36]
- EmoS-MELD: U0 - USC-text = +5.96 [+4.78, +7.13]
- EmoS-MELD: U0 - TOPK = +2.92 [+2.14, +3.70]
- EmoS-MELD: U0 - VOTE = +7.58 [+6.48, +8.73]
- EmoS-MELD: U2m3 - U0 = -3.85 [-4.66, -3.04]
- EmoS-MELD: U0 - MBR on novel clips = +2.01 [+0.63, +3.39]
- EmoS-MELD: U0 - MBR on other clips = -0.00 [-0.09, +0.09]

## Pre-registered decisions

- **D1 (OV-MERD+): U0 - GREEDY HOLDS** (+6.63 [+4.65, +8.78])
- **D1 (EmoS-MELD): U0 - GREEDY HOLDS** (+5.60 [+4.47, +6.80])
- **D2 (7B, USC-text, pooled): U0 - USC-text HOLDS** (+7.45 [+6.34, +8.67])
- **D3 (7B, RQ2 pooled): DOES NOT HOLD** (novel +1.21 [-0.31, +2.80]; other -0.01 [-0.06, +0.04], must lie in [-0.5, +0.5])
- **D4 (7B, EmoS-MELD-2): U2m3 - U0 < 0 HOLDS** (-3.85 [-4.66, -3.04])
```


## Bổ sung 2026-12-08: USC-self 7B trên EmoS-MELD (đủ 1.931 clip, chấm một lần theo amendment A5)
- USC-self 7B EW-F: MER2025-FG 53,38; OV-MERD+ 59,74; EmoS-MELD 53,73. U0 − USC-self: +11,29 [+9,83; +12,81] / +8,77 [+6,63; +10,95] / +6,26 [+5,09; +7,44]; gộp hai tập test +7,51 [+6,34; +8,79] → **D2 (7B, USC-self) ĐẠT**. Các dòng khác giữ nguyên (tất định). USC-self 7B chọn Response 1 ở 1.268/1.931 clip (65,7%).
