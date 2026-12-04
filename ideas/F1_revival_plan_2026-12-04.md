# F1 "Wisdom of the Inner Crowd": kế hoạch hoàn thiện để nộp (2026-12-04, user quyết quay lại F1)

## 1. Trạng thái hiện tại [Sự thật, theo repo]
- Bản thảo `paper/inner_crowd/main.tex` (8 trang, style ACL, review mode).
- Kết quả chính, pipeline đã sửa lỗi EOS, Omni-3B, OV-MERD+: CONSTRUCT (cấu hình chính) 68,40, GREEDY 59,84, chênh +8,56 [+6,32; +10,75] (`explore/ovmer/t7_report_3b_ovmerd_2026-12-01.md`).
- Bảng so các bộ giải mã và đường cong theo N dùng **lượt chạy 7B P17**, tức **pipeline cũ còn lỗi EOS** (chạy trước 28/11).
- Đánh giá trên tập thứ hai (EmoS-MELD) cũng chỉ có ở pipeline cũ; bản thảo đã tự ghi điều này trong Limitations ("Breadth").
- Chưa chạy: đo thời gian suy luận (notebook 17, `t8_timing.py`) và sinh trực tiếp danh sách nhãn (notebook 18, `t9_score.py`, đã đăng ký trước).
- Phát hiện mới (đợt 9, `ideas/round9_v5_directions_2026-12-04.md`): khoảng một nửa lợi ích thô của CONSTRUCT so với GREEDY là độ phủ không phụ thuộc input. Phần còn lại vẫn dương: S − S_perm là 36,06 so với 32,02 (7B, pipeline cũ) và 34,91 so với 31,51 (3B).

## 2. Năm điểm reviewer sẽ đánh vào [Đánh giá] và cách xử lý
| # | Phản biện | Xử lý |
|---|---|---|
| R1 | Chỉ một tập test và một họ backbone trên pipeline đã sửa | Chạy lại 7B trên OV-MERD+ bằng pipeline đã sửa; thêm EmoS-MELD (tập thứ hai, tiếng Anh, 1,34 nhãn/clip) cho 3B và 7B; thêm một backbone khác họ (ứng viên: HumanOmni-7B, `StarJiaxing/HumanOmni-7B`, HF 200) |
| R2 | "Chỉ là self-consistency/MBR mang sang" | Bảng so trực tiếp trên cùng mẫu với USC (2512.20938), luật vote của Agent-MER, luật của MultiMER, MBR, TOPK. Đã có cho 7B pipeline cũ; làm lại trên CPU từ output mới |
| R3 | Lợi ích đến từ việc làm dày tập nhãn, metric thưởng độ phủ | Thêm cột S − S_perm (xáo dự đoán giữa clip) và baseline hằng số; nêu thẳng rằng metric cho khoảng 28–33 điểm không phụ thuộc input. Phần này biến điểm yếu thành đóng góp phụ |
| R4 | Chi phí: 16 mẫu là khoảng 17 lần chi phí suy luận | Chạy notebook 17 (60 clip, khoảng 1 giờ T4) để có bảng chi phí; so với chi phí huấn luyện RL theo bài gốc (MER-R1 khoảng 18 giờ × 16 H100); đường cong theo N cho thấy N = 4–8 đã giữ phần lớn lợi ích |
| R5 | Không vượt SOTA (MER-R1 70,68) | Đóng khung là phương pháp không huấn luyện, bổ sung cho RL. Nếu tải được checkpoint AffectGPT (Baidu Pan) thì áp CONSTRUCT lên output của nó (P15) để kiểm tra tính bổ sung |

## 3. Kế hoạch thực nghiệm (mọi lượt chấm đều đăng ký trước, chấm một lần)
| Bước | Việc | Compute | Ai chạy |
|---|---|---|---|
| A | Đăng ký trước "tầng 7b": cấu hình đã khóa (S2/X0/O0/W0/U2m3 + VF và các dòng bắt buộc), chạy trên tập mới và backbone mới | CPU | Claude |
| B | 7B, pipeline đã sửa, OV-MERD+: sinh 16 mẫu + greedy, rồi trích nhãn | Khoảng 7 giờ A100 trên vast.ai (P17 đo 44–49 giây/clip), hoặc chạy chia shard trên 2×T4 | user |
| C | EmoS-MELD (400 clip), 3B và 7B | 3B: khoảng 12 giờ T4; 7B: khoảng 5 giờ A100 | user |
| D | Backbone thứ hai (HumanOmni-7B), OV-MERD+ và EmoS-MELD | Khoảng 1 session Kaggle cho smoke, rồi 1–2 session | user |
| E | Đo chi phí (notebook 17) | Khoảng 1 giờ T4 | user |
| F | Chấm (một lần) + bảng so bộ giải mã + cột S − S_perm | CPU | Claude |
| G | Novelty đầy đủ §4.2 (snowballing USC, Agent-MER, MultiMER, MER-R1, HyDRA; OpenAlex) và kiểm tra lại trước khi nộp | CPU | Claude |
| H | Viết lại bài theo kết quả; kiểm tra số liệu và trích dẫn | — | Claude |

Thứ tự ưu tiên nếu thiếu thời gian: B → C (3B) → F → E → G → H; D và P15 là phần cộng thêm.

## 4. Venue (chờ user chốt)
- **ACL 2027 qua ARR**, hạn 04/01/2027 AoE (còn 31 ngày), bài long 8 trang. Đủ thời gian cho B, C, E, F, G, H nếu GPU chạy đều. Hợp area Multimodality hoặc Sentiment Analysis.
- **ICME 2027**, hạn 30/12/2026 (còn 26 ngày), 6 trang kể cả references. Phải cắt mạnh; reviewer ICME thiên về phương pháp và có thể ít đánh giá cao phần kết quả âm.
- Một đợt ARR sau (lịch 2027 chưa công bố): ít áp lực hơn, nhưng rủi ro bị đi trước tăng theo thời gian (vùng OV-MER ra bài liên tục).
- [Đánh giá] Khuyến nghị: ACL 2027 (ARR 04/01). Bản thảo đã ở dạng 8 trang ACL; phần kết quả âm và phân tích hợp ACL hơn ICME.
