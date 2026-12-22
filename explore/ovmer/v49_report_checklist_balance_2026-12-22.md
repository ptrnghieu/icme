# Bổ sung các mục còn thiếu của checklist 14/12 bằng BALANCE (2026-12-22)

Script: `v49_checklist_balance.py`, `v49_trained.py`, `v49_merge.py`. Số tổng hợp: `paper/inner_crowd/data/analyses_v49.json`. Toàn bộ tính trên 5 bánh xe, chỉ đọc output đã có, không chạy GPU. Thứ tự tập: MER2025-FG / MER2026-FG / OV-MERD+ / EmoS-MELD. Kiểm tra: BALANCE, MBR, Clip-F ở lượt 1 khớp Bảng 1; ma trận chuyển tham số khớp `app_lobo.tex`. Đây là phân tích mô tả, không đăng ký trước.

| Mục | Kết quả (Omni-7B, trừ khi ghi khác) | Ở đâu trong bài |
|---|---|---|
| 01 Đếm theo nhóm | Group Top-k 52,04 / 61,93 / 60,73 / 54,98; Group majority 60,31 / 66,15 / 65,18 / 55,11; BALANCE hơn 4,9–15,3 (MiniCPM-o 3,0–19,0), mọi CI loại 0 | Bảng 2, §4.2, Bảng 12 |
| 02 Nhóm độc lập | lệch −0,30 đến +0,24 (MiniCPM-o −0,05 đến +0,18) → chỉ cần tần suất từng nhóm | Bảng 4, §5.2 |
| 03 LLM fusion | 64,20 / 69,34 / 67,71 / 58,09; BALANCE hơn 2,71 / 4,17 / 2,25 / 1,99 (CI loại 0); chỉ có Omni-7B | Bảng 2, §4.2 |
| 04 Utility theo từ | −0,64 / +0,37 / −1,63 / −1,75 (hai tập đầu CI chứa 0); MiniCPM-o −2,42 / −3,85 / −1,59 / −3,23 | Bảng 4, §5.2 |
| 07 AUROC mỗi nhóm đếm một lần | 0,749 / 0,809 / 0,783 / 0,777; ECE 0,149 / 0,096 / 0,086 / 0,138 | Hình 4, Bảng 17 |
| 08 Risk–coverage | giữ nửa số clip ít bất đồng nhất: F 60,7→63,7; 67,1→71,5; 64,4→74,3; 51,2→61,4 | Hình 4d, Bảng 17 |
| 09 Nguồn đa dạng | 1 mô tả × 16 lần trích: 83–89% clip có 16 câu trả lời giống nhau, EW-F 54,5–62,9; trích greedy 16 mô tả lệch ≤ 0,25 → đa dạng đến từ MLLM | §5.1, Bảng 18 |
| 10 Regret | regret chọn (N = 16) 1,96 / 1,21 / 1,39 / 1,69; nhóm clip đa dạng nhất 4,8–6,8; regret tìm kiếm < 0,04 | Hình 5b, Bảng 19 |
| 11 Lợi ích từng clip | clip mà BALANCE khác MBR: gần tham chiếu hơn 36–55%, xa hơn 41–47%; Spearman lợi ích kỳ vọng và thật 0,04–0,15 | §5.2, Bảng 19 |
| 12–13 Mô hình đã huấn luyện, 532 clip | AffectGPT-RL: câu đơn 67,86 → BALANCE 68,69 (+0,83 [0,43; 1,24]); 36,1% clip có 16 câu trả lời cùng nhóm; oracle kết hợp 80,1 so với 90,5 của Omni-7B. AffectGPT (SFT): Clip-F 66,03, chưa có BALANCE | Bảng 5, Hình 5d, Phụ lục G |
| 15 Làm thưa theo nhóm | λ tốt nhất 1,12 → 2,00 khi số nhóm/tham chiếu 0,72 → 2,17; ở mật độ của EmoS-MELD nội suy λ ≈ 1,3, trong khi EmoS-MELD chọn 0,8 → mật độ chỉ giải thích một phần | Hình 7c, Bảng 24 |
| 16 Giới hạn 4 nhãn | bỏ giới hạn hoặc nâng lên 8: EW-F lệch ≤ 0,4; độ dài câu trả lời lệch ≤ 0,12 từ | §5.3, Bảng 18 |
| 17 P/R theo λ, heatmap | bảng P, R, số từ theo λ; heatmap chuyển λ và τ | Hình 7b, 7d, Bảng 23 |
| 18 Câu trả lời có báo được mật độ? | Spearman −0,19 đến +0,34; hồi quy từ 3 tập kia dự đoán 2,0 nhóm cho EmoS-MELD (thật 0,98) và 1,3 cho MER2025-FG (thật 2,19); R² âm ở cả 4 tập | §5.4, Bảng 22 |
| 05–06 Chi phí công bằng | từ video gốc, cùng prompt ngắn: AffectGPT-RL 7,75 s; BALANCE N = 8 / 16: 7,87 / 8,93 s; GPU-giây 4,07 so với 14,60 / 16,71 | Hình 3c, Bảng 10 |

Kết quả bất lợi, ghi thẳng trong bài: (1) utility theo từ không kém có ý nghĩa trên hai tập dày với Omni-7B; (2) lợi ích của BALANCE là trung bình trên cả tập, không ổn định theo từng clip; (3) mật độ nhãn không giải thích hết việc λ tốt nhất đổi giữa các tập; (4) BALANCE tốn GPU gấp khoảng 4 lần AffectGPT-RL.

Đính chính: Phụ lục G bản trước ghi chỉ mô hình SFT được đánh giá tiếp; thực tế AffectGPT-RL đã có đủ 532 clip. Bảng độ trễ bản trước (2,29 s so với 7,45 / 8,44 s) không tính bước cắt mặt của AffectGPT-RL.
