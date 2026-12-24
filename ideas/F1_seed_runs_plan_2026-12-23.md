# Kế hoạch chạy bù SD cho Bảng 1 và Bảng 2 (notebook 42; ghi trước khi có output, 23/12/2026)

## Mục đích
| Ô | Vị trí | Hiện tại |
|---|---|---|
| 65 | Bảng 1, MiniCPM-o-2.6: 13 decoder × (4 benchmark + Avg.) | một lượt, chưa có SD |
| 5 | Bảng 1, Omni-7B, LLM fusion | một lượt, chưa có SD |
| 2 | Bảng 2, Omni-7B + BALANCE, A+T và V+T trên OV-MERD+ | một lượt, chưa có SD |
| 5 (kèm) | Bảng 1, MiniCPM-o-2.6, LLM fusion | chưa có số ("--") |

## Cấu hình (giữ nguyên như lượt 1)
- Prompt mô tả chính thức, lấy mẫu S2 (temperature 1,0; min_p 0,05), 16 câu trả lời và một câu greedy, tối đa 512 token; vLLM 0.34, fp16, tensor parallel 2 × T4.
- Extractor Qwen2.5-7B-Instruct (seed 0), USC-text, USC-self, LLM fusion: cùng script và tham số như lượt 1.
- **Chỉ đổi seed lấy mẫu:** lượt 2 dùng 2000, lượt 3 dùng 3000, như hai lượt bù của Omni-7B (notebook 40).
- Thư viện cố định theo ngày chạy lượt 1 (12/12/2026); repo AffectGPT và EmoS cố định commit.

## Cách báo cáo
- Mỗi ô: trung bình ± SD qua 3 lượt (SD mẫu, ddof = 1), trên các clip có mặt ở cả ba lượt, như phần Omni-7B hiện có.
- Dòng dùng nhãn (Agent-MER k, MultiMER τ, BALANCE λ): chọn tham số riêng cho từng lượt trên chính lượt đó, như Omni-7B.
- Không bỏ lượt nào và không chạy thêm lượt sau khi xem điểm. Clip nào vẫn lỗi sau một lần thử lại ở 24.576 token thì loại (lượt 1 không có clip nào bị loại vì lý do này ở các điều kiện này).
- Không có phép kiểm định quyết định. Nếu số trung bình làm đổi một phát biểu trong bài thì sửa bài theo số mới.

## Chia notebook (mỗi cái chạy độc lập, một session)
Thời gian ước lượng từ tốc độ đo ở lượt 1 (sinh, trích, USC) và một phép đo riêng cho fusion (2,4–2,7 s/clip), đã cộng thời gian cài đặt.

| Notebook | Phần | Việc | Clip | Ước lượng |
|---|---|---|---|---|
| 42_01 | MCr2_AB | MiniCPM-o lượt 2: MER2025-FG + OV-MERD+ | 1.532 | 9,2 h |
| 42_02 | MCr2_D | MiniCPM-o lượt 2: MER2026-FG | 998 | 6,2 h |
| 42_03 | MCr2_C1 | MiniCPM-o lượt 2: EmoS-MELD, nửa 1 | 966 | 7,4 h |
| 42_04 | MCr2_C2 | MiniCPM-o lượt 2: EmoS-MELD, nửa 2 | 966 | 7,4 h |
| 42_05 – 42_08 | MCr3_* | như trên, lượt 3 | | như trên |
| 42_09 | T2 | Omni-7B A+T và V+T, lượt 2 và 3, OV-MERD+ | 532 × 4 | 7,9 h |
| 42_10 | F1 | LLM fusion, Omni-7B lượt 2 và 3 (chỉ văn bản), ba benchmark của bài | 5.060 | 3,7 h |
| 42_11 | F2 | LLM fusion, MiniCPM-o lượt 1 (chỉ văn bản), ba benchmark của bài | 2.530 | 2,0 h |

Trong một notebook, thứ tự là: sinh → trích nhãn → USC-text → USC-self → fusion. Hết giờ thì phần sau dừng trước và chạy tiếp theo clip ở session sau.

## Cổng QA (tự động, trước khi chạy đủ)
1. Số clip và dấu vết (SHA-256 của khóa clip và phụ đề) trùng lượt 1.
2. Frame và audio của 6 clip đầu: frame khác nhau, audio giải mã được, không NaN.
3. Smoke 6 clip: đủ 16 mẫu, ≥ 95% tự kết thúc, độ dài và tỉ lệ ký tự CJK trong ngưỡng, nhãn trích được.
4. Số token đầu vào của 6 clip này so với lượt 1: lệch quá 2% ở bất kỳ clip nào thì dừng.
5. Với fusion: dấu vết của file mô tả trùng bản đã chấm; 3 clip smoke ra danh sách nhãn.

Notebook không chấm điểm và không đọc nhãn tham chiếu.

## Trạng thái 24/12/2026
- Đã nhận và đã vào bài: 42_01, 42_02, 42_05, 42_06. Không cần chạy: 42_03, 42_04, 42_07, 42_08.
- Còn lại: 42_09, 42_10, 42_11. Hai notebook fusion rút còn ba benchmark; file input `fusion_input_42_10.zip` và `fusion_input_42_11.zip` đóng gói lại (chỉ gửi user). Chạy thử trên CPU với engine giả: cả ba tới ALL DONE.
