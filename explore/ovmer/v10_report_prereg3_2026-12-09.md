# Prereg 3: chấm một lần (2026-12-09)

Đăng ký trước: `ideas/F1_prereg3_2026-12-08.md` (commit edc34a9; amendment A1 commit 8e645f1, trước khi chấm). Bộ chấm `explore/ovmer/v10_score.py` ở đúng commit edc34a9, chạy một lần mỗi backbone. Output model chỉ ở scratchpad (điều khoản MER); file này chỉ có số tổng hợp.

## Độ đầy đủ
- MER2026-FG: 998/998 clip có 16 mẫu với cả 7B và 3B; clip dài (18.065 token) chạy được ở lần thử lại 24.576 token (A1), **không clip nào bị loại**; 997 clip có tham chiếu được chấm. USC-text / USC-self đủ 998 cho cả hai backbone (USC-self 3B: 1 bản ghi quá dài → choice 0, luật A1 của prereg 2).
- E³mo expressed (MELD + CAER): 531/531 clip, mọi bước đủ. Không clip nào phải thêm track im lặng; 14 clip phụ đề rỗng (giữ rỗng).
- Cổng QA (D và E): PASS (input 6/6; smoke 3B và 7B 6/6; 100% mẫu kết thúc; số prompt token trùng 6/6). Claude đọc mẫu smoke: mô tả và nhãn hợp lý.

## Quyết định
| Mã | 7B | 3B |
|---|---|---|
| D9 MER2026-FG: CONSTRUCT − GREEDY > 0 | **ĐẠT** +9,67 [+7,99; +11,40] | **ĐẠT** +11,44 [+9,68; +13,15] |
| D10 MER2026-FG: CONSTRUCT − MBR > 0 | **ĐẠT** +1,15 [+0,59; +1,71] | **ĐẠT** +1,82 [+1,10; +2,55] |
| D11 MER2026-FG: CONSTRUCT − USC-text > 0 | **ĐẠT** +11,01 [+9,35; +12,70] | **ĐẠT** +10,50 [+8,92; +12,08] |
| D11 MER2026-FG: CONSTRUCT − USC-self > 0 | **ĐẠT** +9,89 [+8,13; +11,51] | **ĐẠT** +13,52 [+11,76; +15,22] |
| D12 MER2026-FG: U2m3 − CONSTRUCT > 0 (dự đoán +2,7 / +2,3) | **ĐẠT** +2,11 [+1,07; +3,15] | **KHÔNG ĐẠT** +0,59 [−0,41; +1,64] |
| H7 CONSTRUCT − KOFN nằm giữa dev và OV | **ĐẠT** −1,09 ∈ (−3,27; +0,50) | **ĐẠT** +0,37 ∈ (−2,77; +1,22) |
| H7 CONSTRUCT − THR nằm giữa dev và OV | **ĐẠT** −1,29 ∈ (−3,17; +0,76) | **ĐẠT** −0,85 ∈ (−3,31; +0,63) |
| D13 E³mo: CONSTRUCT − GREEDY > 0 | **ĐẠT** +8,35 [+6,57; +10,23] | **ĐẠT** +7,53 [+5,88; +9,18] |

## EW-F (mô tả)
| Decoder | MER2026-FG 7B | E³mo 7B | MER2026-FG 3B | E³mo 3B |
|---|---|---|---|---|
| Greedy | 62,46 | 53,90 | 60,93 | 55,28 |
| MBR | 70,98 | 60,68 | 70,54 | 60,50 |
| USC-text | 61,12 | 54,00 | 61,86 | 54,44 |
| USC-self | 62,24 | 52,80 | 58,85 | 54,16 |
| Top-k | 68,19 | 55,94 | 66,80 | 57,37 |
| Majority | 58,95 | 47,26 | 58,52 | 48,88 |
| k-of-N (k = 2, dev) | 73,22 | 65,23 | 72,00 | 65,96 |
| Threshold (τ dev) | **73,42** | **65,96** | **73,22** | **66,08** |
| CONSTRUCT | 72,13 | 62,25 | 72,37 | 62,81 |
| U2m3 (mô tả) | 74,24 | 65,54 | 72,96 | 66,65 |

- Tham chiếu: 5,07 từ/clip (MER2026-FG), 4,47 (E³mo; đệm tối thiểu 4 theo thiết kế). Số từ dự đoán: CONSTRUCT 2,08–2,51; MBR 2,55–2,64; k-of-N 6,79–7,03; Threshold 4,93–5,26.
- **Trên hai tập dày, các luật ngưỡng chỉnh trên dev hơn CONSTRUCT:** MER2026-FG −1,09 / −1,29 (7B, CI chạm 0), E³mo −2,98 [−4,18; −1,75] / −3,71 [−5,07; −2,44] (7B); 3B tương tự. CONSTRUCT − MBR trên E³mo (mô tả): +1,57 [+0,91; +2,26] (7B), +2,31 [+1,61; +3,07] (3B).
- E³mo theo nhóm (mô tả; CONSTRUCT / MBR / GREEDY, 7B): golden (89) 48,91 / 46,45 / 40,16; non-anchor (442) 64,92 / 63,51 / 56,62; CAER 60,15 / 58,22 / 52,72; MELD 63,57 / 62,23 / 54,62.

## Phân tích thêm, không đăng ký trước (mô tả): khoảng cách tới decoder tốt nhất trên 4 tập test
Khoảng cách = EW-F của decoder tốt nhất trên tập đó trừ EW-F của decoder đang xét (OV-MERD+, EmoS-MELD, MER2026-FG, E³mo).
| Decoder | 7B: từng tập | 7B max / mean | 3B: từng tập | 3B max / mean |
|---|---|---|---|---|
| CONSTRUCT | 0,00 / 0,00 / 1,29 / 3,71 | **3,71 / 1,25** | 0,00 / 0,00 / 0,85 / 3,27 | **3,27 / 1,03** |
| Threshold | 0,77 / 4,94 / 0,00 / 0,00 | 4,94 / 1,43 | 0,63 / 3,90 / 0,00 / 0,00 | 3,90 / 1,13 |
| k-of-N | 0,51 / 4,81 / 0,20 / 0,73 | 4,81 / 1,56 | 1,22 / 5,20 / 1,22 / 0,12 | 5,20 / 1,94 |
| MBR | 0,31 / 0,92 / 2,44 / 5,28 | 5,28 / 2,24 | 1,08 / 0,98 / 2,68 / 5,58 | 5,58 / 2,58 |
