# E5: độ dày nhãn tham chiếu kiểm soát (dev MER2025-FG, phân tích tự do), 2026-12-06

Script `explore/f1rq/e5_density.py`; output Omni-3B vLLM.
- Bớt tập nhãn tham chiếu của dev xuống tối đa k nhãn/clip: chọn ngẫu nhiên đều, 20 lượt rút (seed 0–19). Clip có ≤ k nhãn giữ nguyên.
- Dự đoán giữ nguyên, chỉ chấm lại với tham chiếu đã bớt. "best beta" là trung vị qua 20 lượt của β tốt nhất (oracle).

| max GT labels k | mean GT labels/clip | GREEDY | U0 | U2m3 | M | U2m3 - U0 | best beta | CD(best) | CD(1.0) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.00 | 40.89 | 48.87 | 47.55 | 47.67 | -1.31 | 1.25 | 48.96 | 48.88 |
| 2 | 2.00 | 46.06 | 55.56 | 54.95 | 55.14 | -0.61 | 1.25 | 55.89 | 55.57 |
| 3 | 2.99 | 48.81 | 59.55 | 60.03 | 60.18 | +0.47 | 1.75 | 60.28 | 59.56 |
| 4 | 3.94 | 50.37 | 62.32 | 64.00 | 64.14 | +1.68 | 2.0 | 64.14 | 62.33 |
| 5 | 4.78 | 51.56 | 64.04 | 66.64 | 66.75 | +2.60 | 2.0 | 66.65 | 64.05 |
| 6 | 5.41 | 51.94 | 64.91 | 68.13 | 68.22 | +3.22 | 2.0 | 68.06 | 64.92 |
| all | 6.23 | 52.00 | 65.25 | 69.14 | 69.22 | +3.88 | 2.5 | 69.16 | 65.26 |

## Đặt cạnh dịch chuyển tự nhiên (số từ `v2_report_2026-12-06.md`, `v3_report_2026-12-06.md`)
| Độ dày (nhãn/clip) | Kiểm soát (dev bớt nhãn): U2m3 − U0 | Tự nhiên: U2m3 − U0 | β tốt nhất (kiểm soát / tự nhiên) |
|---|---|---|---|
| 6,23 | +3,88 (dev gốc) | +3,88 (dev) | 2,5 / 2,5 |
| khoảng 3,9 | +1,68 (k = 4) | +0,53 (OV-MERD+, 3,84) | 2,0 / 1,5 |
| khoảng 1,0–1,3 | −1,31 (k = 1) | −4,03 (EmoS-MELD-2, 1,31) | 1,25 / 0,9 |

## Đọc
- **Chiều:** U2m3 − U0 tăng đơn điệu theo độ dày (−1,31 → +3,88), β tốt nhất cũng tăng (1,25 → 2,5). Chỉ riêng độ dày đã đủ đảo dấu nút U.
- **Độ lớn:** trên các tập tự nhiên, hiệu ứng mạnh hơn mức độ dày giải thích. EmoS −4,03 so với −1,31 khi bớt nhãn dev xuống 1. OV-MERD+ +0,53 so với +1,68. Ngoài số nhãn, tham chiếu của từng tập còn khác ở **loại** nhãn (EmoS dùng 28 nhãn GoEmotions; dev dùng từ vựng mở), nên một phần dịch chuyển không phải do độ dày.
- **Khi viết bài:** độ dày là nguyên nhân đủ để đảo dấu (thí nghiệm kiểm soát chứng minh được). Không claim độ dày giải thích toàn bộ độ lớn.
- Lợi ích của U0 so với GREEDY tăng theo độ dày: +7,98 ở k = 1, +13,25 ở dev gốc.
