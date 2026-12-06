# F1: kế hoạch thực nghiệm đầy đủ tới bản nộp ARR (04/01/2027), lập 2026-12-06

Config: `ideas/F1_config_frozen_2026-12-06.md` (U0 là phương pháp chính; amendment A1 cho USC). Khung bài: RQ1–RQ3 theo tài liệu "Set-Valued Decision Making" của user.

## 1. Claim của bài và bằng chứng cần có
| # | Claim | Bằng chứng | Trạng thái |
|---|---|---|---|
| K1 | Dựng tập không tham số (U0) từ inner crowd hơn greedy và hơn mọi bộ **chọn** một câu trả lời (MBR, USC), không cần huấn luyện | U0 − GREEDY, U0 − MBR, U0 − USC trên 3 tập × 2 backbone | 3B: có GREEDY, MBR; thiếu USC. 7B: chưa có |
| K2 (RQ2) | Lợi ích của dựng tập so với chọn nằm trọn ở các clip có tập dựng ra nằm ngoài không gian mẫu | A5 − MBR theo nhóm "mới" / còn lại | 3B: có ở cả 3 tập. 7B: chưa có. Phần hình thức hóa: chưa viết |
| K3 (RQ3) | Độ dày nhãn của benchmark điều khiển cấu hình tối ưu; tham số tune trên benchmark này hỏng trên benchmark khác; bản không tham số ổn định | H3; β oracle theo độ dày; M so với U0; độ dày kiểm soát trên dev | 3B: H3 đạt, β oracle có. Thiếu độ dày kiểm soát (E5) |
| K4 | Một phần lớn điểm EW-F không phụ thuộc input; nên báo S − S_perm | S − S_perm cho mọi dòng | 3B: có. 7B: chưa |
| K5 (RQ1) | Inner crowd mang tín hiệu dự đoán ở cấp nhóm cảm xúc, không ở cấp từ | AUROC, đường calibration | Có AUROC trên dev (pipeline transformers); thiếu calibration trên dữ liệu vLLM |
| K6 | Chi phí: không huấn luyện; khoảng 2 lần chi phí suy luận của greedy | Bảng chi phí đo được | 3B: có (mục 4). 7B: chưa |

## 2. Danh sách thực nghiệm
| Mã | Thực nghiệm | Dữ liệu | Loại | Compute | Ai | Trạng thái |
|---|---|---|---|---|---|---|
| E1 | Omni-3B vLLM, 3 tập: sinh + trích nhãn + bảng dòng chính | có | quyết định (đã chấm) | — | — | XONG |
| E2 | **USC-self và USC-text trên output Omni-3B** (16 mô tả có sẵn) | 3 tập | quyết định (prereg 2) | USC-self khoảng 5 T4-giây/clip → khoảng 5 T4-giờ cho 3.463 clip; USC-text dưới 1 giờ trên 2 T4 | user (GPU) | chưa |
| E3 | **Smoke Omni-7B, tensor parallel 2 × T4**: 20 clip dev; kiểm số prompt token, tỉ lệ tự kết thúc, bộ nhớ, giây/clip | dev | thăm dò | dưới 1 giờ | user | chưa |
| E4 | **Omni-7B đầy đủ**: sinh (16 mẫu + greedy) + trích nhãn + USC-self/USC-text, 3 tập | 3 tập | quyết định (prereg 2) | ước lượng sau E3 | user | chưa |
| E5 | Độ dày kiểm soát (RQ3): bớt nhãn tham chiếu của dev xuống 1–6 nhãn/clip (lấy ngẫu nhiên, 20 lượt); đường β tối ưu và U2m3 − U0 theo độ dày; đặt cạnh 3 điểm dịch chuyển tự nhiên | dev | mô tả, phân tích tự do | CPU | Claude | chưa |
| E6 | Ablation utility: Jaccard theo từ, F1 theo từ, F1 theo nhóm (U0), chỉ-P, chỉ-R | dev tự do; test qua addendum 2 | mô tả | CPU | Claude | chưa |
| E7 | Đường cong theo N (N = 1, 2, 4, 8, 16; lấy con các mẫu, 20 lượt): U0, MBR, VOTE, TOPK; chi phí theo N | dev tự do; test qua addendum 2 | mô tả | CPU | Claude | chưa |
| E8 | RQ1: calibration và reliability của tần suất nhóm và tần suất từ (AUROC, ECE, reliability diagram) | dev tự do; test qua addendum 2 | mô tả | CPU | Claude | chưa |
| E9 | Bảng chi phí: T4-giây/clip cho GREEDY, U0, MBR, USC (3B, 7B), từ bản ghi lượt chạy; chi phí huấn luyện của baseline theo bài gốc | bản ghi | mô tả | CPU | Claude | 3B xong (mục 4) |
| E10 | Novelty đầy đủ §4.2 (snowballing USC, Agent-MER, MultiMER, MER-R1, AffectGPT-R1, HyDRA, QE-fusion, F-measure decision theory); kiểm lại khoảng 20/12 | — | — | — | Claude | chưa |

## 3. Đăng ký trước sẽ viết
**Prereg 2** (trước khi có output E2 và E4): mọi quyết định dưới đây, mỗi tập chấm một lần.
- D1 (7B): U0 − GREEDY > 0 (cận dưới CI) trên OV-MERD+ và EmoS-MELD-2.
- D2 (3B, 7B): U0 − USC-self > 0 và U0 − USC-text > 0 trên mỗi tập test.
- D3 (7B): RQ2. A5 − MBR ở nhóm "mới" > 0, và |A5 − MBR| ở nhóm còn lại < 0,5.
- D4 (7B): RQ3. U2m3 − U0 < 0 trên EmoS-MELD-2.
- Kèm: power ước lượng từ SE của 3B; cổng QA của smoke 7B.

**Addendum 2** (trước khi E6, E7, E8 đọc nhãn test): bảng, đại lượng, CI. Chỉ mô tả.

## 4. Chi phí suy luận đã đo (Omni-3B, vLLM, 1 T4; trung bình mỗi clip)
| Bước | dev | OV-MERD+ | EmoS-MELD-2 |
|---|---|---|---|
| Đọc media | 0,67 | 0,52 | 0,94 |
| Greedy (1 câu trả lời) | 5,00 | 4,64 | 7,83 |
| 16 mẫu (một request, chung prefill) | 7,36 | 6,74 | 9,82 |
| Trích nhãn (extractor 7B, 11,5 prompt/giây trên 2 T4 ⇒ 0,17 T4-giây mỗi câu trả lời) | | | |
| **GREEDY** = media + greedy + 1 lần trích | 5,8 | 5,3 | 8,9 |
| **U0** = media + 16 mẫu + 16 lần trích (bộ giải mã chạy trên CPU, dưới 0,01 giây) | 10,8 | 10,0 | 13,5 |

- U0 tốn khoảng 1,5–1,9 lần GREEDY.
- Prompt trung bình 2.026–3.303 token; mỗi mô tả khoảng 126–135 token mới.
- Trước khi chuyển sang vLLM (transformers): khoảng 107 giây/clip cho 16 mẫu + greedy.
- Chi phí huấn luyện của baseline (chép từ bài, không đo):
  - MER-R1: giai đoạn RL khoảng 18 giờ trên 16 H100 (2606.27652, Phụ lục C).
  - AffectGPT-R1: 1 A100, tối đa 60 epoch, không ghi thời gian (2508.01318, §4.2).
  - Cả hai bài không báo thời gian suy luận; MER-R1 không có code hay checkpoint để đo.

## 5. Lịch
| Thời gian | Claude (CPU) | User (GPU) |
|---|---|---|
| 06–08/12 | Prereg 2; notebook 25 (E2 + E3 + E4); E5, E6, E7, E8 trên dev | E2 (USC trên 3B) và E3 (smoke 7B) |
| 09–13/12 | Addendum 2; novelty E10; hình thức hóa RQ2 | E4 (7B đầy đủ, 2–3 session) |
| 14–17/12 | Chấm prereg 2 và addendum 2 một lần; bảng và hình | — |
| 18–28/12 | Viết lại bài (8 trang ACL); kiểm lại novelty khoảng 20/12 | Đọc bản thảo |
| 29/12–04/01 | Dự phòng; checklist ARR; supplementary | Nộp |

## 6. Rủi ro và phương án
| Rủi ro | Phương án |
|---|---|
| Omni-7B không chạy được tensor parallel trên T4 (bộ nhớ, kernel) | AWQ 4-bit trên một T4 (đổi số học, phải ghi), hoặc thuê A100 (vast.ai) |
| USC-self: prompt video + 16 mô tả vượt độ dài ngữ cảnh | max_model_len 24.576; clip vượt thì dùng Response 0 và báo tỉ lệ (đã ghi trong config A1) |
| 7B không lặp lại kết quả 3B | Báo thẳng; K1–K3 giới hạn ở 3B, và bài nêu rõ giới hạn backbone |
| Không đủ thời gian cho 7B | Bài đứng trên 3B, 3 tập; 7B ghi là giới hạn |

## 7. Bố cục bài (8 trang)
1. Introduction.
2. Related work.
3. Bài toán và metric, gồm phần không phụ thuộc input.
4. Quyết định dạng tập từ inner crowd (U0; RQ2 hình thức hóa).
5. Setup.
6. Kết quả:
   - Bảng chính: 3 tập × 2 backbone × {GREEDY, TOPK, VOTE, MBR, USC-self, USC-text, U0}, có S − S_perm và chi phí;
   - RQ2 theo nhóm clip;
   - RQ3: độ dày tự nhiên cộng độ dày kiểm soát; M so với U0; H4;
   - RQ1: calibration.
7. Phân tích: headroom, đường cong theo N.
8. Limitations.
