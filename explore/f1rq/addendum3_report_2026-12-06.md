# Addendum 3 (chạy một lần trên test, chỉ mô tả), 2026-12-06

Đăng ký trước: `ideas/F1_prereg2_2026-12-06.md` mục 7 (commit be8c608). Dữ liệu: Omni-3B vLLM.

## Bảng 4: phân rã khoảng cách (EW-F)
| | dev | OV-MERD+ | EmoS-MELD-2 |
|---|---|---|---|
| CONSTRUCT tham lam, top 12 (U0) | 65,25 | 67,65 | 59,50 |
| Tối ưu chính xác, top 12 | 65,18 | 67,63 | 59,47 |
| Tối ưu chính xác, toàn bộ ứng viên | 65,17 | 67,69 | 59,44 |
| Oracle tập con, top 12 | 87,17 | 88,46 | 88,45 |
| Oracle tập con, toàn bộ ứng viên | 90,20 | 91,01 | 91,67 |
| Clip có tối ưu chính xác > tham lam (hàm mục tiêu; top 12 / toàn bộ) | 4,3% / 12,9% | 2,8% / 8,3% | 3,6% / 12,3% |

- Quy tắc khóa trước: |tối ưu chính xác − tham lam| ≤ 0,5 trên cả hai tập test. Thực tế: −0,02 / +0,04 (OV-MERD+), −0,03 / −0,06 (EmoS-MELD-2). Vì vậy **câu "tìm kiếm không phải nút thắt" được dùng trong bài.**
- Bỏ bước lọc top 12 không giúp bộ chọn ở cả ba tập; oracle tăng 2,5–3,2 điểm.

## Bảng 5: cần bằng chứng tốt cỡ nào (tầng 2 giả định các nhãn độc lập)
| a | dev: AUROC / EW-F | OV-MERD+: AUROC / EW-F | EmoS-MELD-2: AUROC / EW-F |
|---|---|---|---|
| U0 (16 mẫu thật làm tham chiếu) | — / 65,25 | — / 67,65 | — / 59,50 |
| 0 | 0,862 / 66,75 (3,07 nhãn) | 0,872 / 66,48 (2,98) | 0,830 / 55,30 (3,50) |
| 0,10 | 0,902 / 69,09 | 0,910 / 68,05 | 0,883 / 56,88 |
| 0,25 | 0,963 / 72,26 | 0,964 / 70,47 | 0,954 / 60,15 |
| 0,50 | 1,000 / 76,62 | 1,000 / 75,52 | 1,000 / 65,60 |
| 1 | 1,000 / 79,38 | 1,000 / 81,22 (2,36) | 1,000 / 77,17 (2,01) |

**Phát hiện (mô tả):**
- Ở a = 0, tầng 2 giả định độc lập **kém U0** trên cả hai tập test: −1,17 trên OV-MERD+, −4,20 trên EmoS-MELD-2. Lý do là nó thêm nhãn (2,98 và 3,50 nhãn/tập so với 2,30 và 2,60 của U0), và trên tập thưa thêm nhãn bị phạt.
- Trên dev (tham chiếu dày) nó lại hơn U0 (+1,50). Đây đúng là chiều đảo dấu theo độ dày nhãn.
- Trên EmoS-MELD-2, cần AUROC khoảng 0,95 (a = 0,25) thì tầng 2 kiểu độc lập mới bằng U0.

**Hệ quả:**
- Dùng chính 16 mẫu thật làm tham chiếu (như U0) giữ được cấu trúc đồng xuất hiện và số nhãn của đám đông. Tầng 2 giả định độc lập làm mất phần đó.
- Thiết kế hai tầng (bài sau) cần một tầng 2 có mô hình số nhãn tham chiếu. Nếu không, bằng chứng tốt hơn bị "ăn mất" bởi việc thêm nhãn.

## Output đầy đủ

### a3_sel_B
```
clips 532 | 9s | distinct signatures in the full pool: mean 9.8, max 20; capped at 20: 1
exact objective > greedy objective: top-12 pool 2.8% of clips; full pool 8.3%
greedy   EW-F 67.65  P 68.51  R 66.90  labels/set 2.30
ex12     EW-F 67.63  P 68.54  R 66.82  labels/set 2.27
ex12c6   EW-F 67.63  P 68.54  R 66.82  labels/set 2.27
or12     EW-F 88.46  P 92.58  R 84.70  labels/set 2.02
exall    EW-F 67.69  P 68.55  R 66.94  labels/set 2.30
exallc6  EW-F 67.69  P 68.55  R 66.94  labels/set 2.30
orall    EW-F 91.01  P 94.01  R 88.21  labels/set 2.13
```

### a3_sel_C
```
clips 1931 | 123s | distinct signatures in the full pool: mean 11.5, max 20; capped at 20: 48
exact objective > greedy objective: top-12 pool 3.6% of clips; full pool 12.3%
greedy   EW-F 59.50  P 50.69  R 72.23  labels/set 2.60
ex12     EW-F 59.47  P 50.69  R 72.14  labels/set 2.54
ex12c6   EW-F 59.47  P 50.69  R 72.14  labels/set 2.54
or12     EW-F 88.45  P 88.73  R 88.19  labels/set 1.25
exall    EW-F 59.44  P 50.73  R 72.00  labels/set 2.58
exallc6  EW-F 59.44  P 50.73  R 72.00  labels/set 2.58
orall    EW-F 91.67  P 91.79  R 91.55  labels/set 1.26
```

### a3_ev_B
```
clips 532 | U0 (real samples as references): EW-F 67.65
a = 0.00: evidence AUROC 0.872 | stage-2 EW-F 66.48 (P 61.55, R 72.33) | labels/set 2.98
a = 0.10: evidence AUROC 0.910 | stage-2 EW-F 68.05 (P 62.57, R 74.62) | labels/set 2.98
a = 0.25: evidence AUROC 0.964 | stage-2 EW-F 70.47 (P 65.02, R 76.95) | labels/set 2.96
a = 0.50: evidence AUROC 1.000 | stage-2 EW-F 75.52 (P 70.30, R 81.62) | labels/set 2.92
a = 0.75: evidence AUROC 1.000 | stage-2 EW-F 78.42 (P 75.89, R 81.20) | labels/set 2.61
a = 1.00: evidence AUROC 1.000 | stage-2 EW-F 81.22 (P 81.63, R 80.94) | labels/set 2.36
```

### a3_ev_C
```
clips 1931 | U0 (real samples as references): EW-F 59.50
a = 0.00: evidence AUROC 0.830 | stage-2 EW-F 55.30 (P 42.73, R 78.49) | labels/set 3.50
a = 0.10: evidence AUROC 0.883 | stage-2 EW-F 56.88 (P 44.11, R 80.22) | labels/set 3.46
a = 0.25: evidence AUROC 0.954 | stage-2 EW-F 60.15 (P 47.04, R 83.59) | labels/set 3.37
a = 0.50: evidence AUROC 1.000 | stage-2 EW-F 65.60 (P 52.85, R 86.69) | labels/set 3.05
a = 0.75: evidence AUROC 1.000 | stage-2 EW-F 72.44 (P 62.68, R 86.29) | labels/set 2.53
a = 1.00: evidence AUROC 1.000 | stage-2 EW-F 77.17 (P 70.89, R 85.58) | labels/set 2.01
```
