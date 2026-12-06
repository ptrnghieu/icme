# Cần bằng chứng tốt cỡ nào: cận trên cho thiết kế hai tầng (dev MER2025-FG; thăm dò), 2026-12-06

Script `explore/f1rq/evidence_bound.py`; 1.000 clip dev, Omni-3B vLLM.
- **Tầng 1:** bằng chứng cho mỗi nhãn ứng viên p = (1 − a) · tần suất nhóm wheel-1 trong 16 mẫu + a · 1[nhóm có trong GT]. Với a = 0 chỉ dùng đám đông; với a = 1 là oracle.
- **Tầng 2:** rút 64 tham chiếu giả, mỗi nhãn được giữ độc lập với xác suất p, rồi chạy CONSTRUCT trên các tham chiếu giả đó.

```
dev clips 1000 | U0 (real samples as references): EW-F 65.25
a = 0.00: evidence AUROC 0.862 | stage-2 EW-F 66.75 (P 68.55, R 65.18) | labels/set 3.07
a = 0.10: evidence AUROC 0.902 | stage-2 EW-F 69.09 (P 70.28, R 68.09) | labels/set 3.12
a = 0.25: evidence AUROC 0.963 | stage-2 EW-F 72.26 (P 72.42, R 72.24) | labels/set 3.22
a = 0.50: evidence AUROC 1.000 | stage-2 EW-F 76.62 (P 75.75, R 77.64) | labels/set 3.25
a = 0.75: evidence AUROC 1.000 | stage-2 EW-F 78.64 (P 80.23, R 77.26) | labels/set 3.02
a = 1.00: evidence AUROC 1.000 | stage-2 EW-F 79.38 (P 82.54, R 76.66) | labels/set 2.84
```

## Đọc
- Mỗi lần AUROC của bằng chứng tăng khoảng 0,04 (0,862 → 0,902), EW-F tăng khoảng +2,3. Lên 0,963 thì được +5,5 so với a = 0.
- Các đặc trưng không dùng nhãn đã thử trước đây (P(yes), đặc trưng lời mô tả, vị trí trong danh sách) chỉ nâng AUROC +0,005. Muốn thu hẹp khoảng cách thì tín hiệu mới phải mạnh gấp khoảng 8 lần.
- Bằng chứng hoàn hảo, nhưng chỉ ở wheel 1 và giả định độc lập, dừng ở 79,4. Thấp hơn oracle tập con 87,2 vì tầng 2 chỉ biết xác suất biên.
- Với a = 0, tầng 2 kiểu "độc lập" cho 66,75 so với U0 65,25, nhưng với nhiều nhãn hơn (3,07 so với 2,49). Trên dev (tham chiếu dày), thêm nhãn có lợi, nên cách dựng tầng 2 tự nó đã kéo theo độ dày. Đây là điều phải khóa trước nếu làm thật.
