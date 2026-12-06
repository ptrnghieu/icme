# Khâu chọn của CONSTRUCT: tối ưu chính xác và bỏ bước lọc top 12 (dev MER2025-FG; thăm dò, phân tích tự do), 2026-12-06

Ý tưởng 1 và 2 do user đề xuất. Script: `explore/f1rq/sel_exact.py`. Dữ liệu: Omni-3B vLLM, 1.000 clip.
- Hàm mục tiêu giống U0: EW-F theo nhóm, trung bình trên 16 mẫu.
- Vét cạn mọi tập con của kho ứng viên. Các nhãn có cùng chữ ký nhóm trên cả 5 wheel được gộp làm một, vì chúng hoán đổi được cho cả hàm mục tiêu lẫn metric.
- Kho đầy đủ có trung bình 11,0 chữ ký, tối đa 20. Có 7 clip vượt 20 chữ ký, chỉ giữ 20 chữ ký phổ biến nhất.

```
clips 1000 | 29s | distinct signatures in the full pool: mean 11.0, max 20; capped at 20: 7
exact objective > greedy objective: top-12 pool 4.3% of clips; full pool 12.9%
greedy   EW-F 65.25  P 73.15  R 58.90  labels/set 2.49
ex12     EW-F 65.18  P 73.29  R 58.69  labels/set 2.47
ex12c6   EW-F 65.18  P 73.29  R 58.69  labels/set 2.47
or12     EW-F 87.17  P 92.97  R 82.07  labels/set 2.63
exall    EW-F 65.17  P 73.21  R 58.72  labels/set 2.53
exallc6  EW-F 65.17  P 73.22  R 58.72  labels/set 2.53
orall    EW-F 90.20  P 94.30  R 86.45  labels/set 2.84
```

## Đọc
| Câu hỏi | Kết quả | Kết luận |
|---|---|---|
| 1. Tìm tham lam có kẹt ở cực đại cục bộ? | Tối ưu chính xác chỉ cho hàm mục tiêu cao hơn tham lam ở 4,3% clip (kho top 12); EW-F 65,18 so với 65,25 | **Không.** Thuật toán tìm không phải nút thắt |
| 2. Lọc top 12 có bỏ mất nhãn hữu ích? | Bộ chọn: 65,17 (kho đầy đủ) so với 65,18 (top 12). Oracle: 90,20 so với 87,17 (+3,0) | Kho rộng hơn có thêm nhãn đúng mà oracle dùng được, nhưng hàm mục tiêu hiện tại không khai thác được. **Lọc không phải nút thắt của bộ chọn** |
| Kết luận chung | Khoảng cách 65 → 87–90 nằm ở **hàm mục tiêu và thông tin đầu vào** (tần suất nhóm trong đám đông) | Muốn tiến thêm phải có tín hiệu mới (ý tưởng 3), không phải tìm kiếm tốt hơn |

- Trần 6 nhãn không đổi kết quả của tối ưu chính xác (65,18 / 65,17 có và không có trần).
- Kết quả trên tập test cần addendum 3 trước khi chạy.
