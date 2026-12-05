# F1 "Wisdom of the Inner Crowd": tổng hợp kết quả và vấn đề cần giải quyết (2026-12-05)

Mọi số lấy từ report trong repo (đường dẫn ở từng dòng). Từ đây, "pipeline cũ" là mọi lượt sinh trước 28/11/2026. Các lượt này có lỗi thiếu `eos_token_id`: mẫu chạy tới 512 token rồi bịa lượt hội thoại, có lúc kèm extractor 4-bit hoặc phụ đề tiếng Trung. "Pipeline đã sửa" là các lượt từ tầng 1 trở đi: Omni fp16, sửa EOS, extractor chính thức Qwen2.5-7B-Instruct trên vLLM, phụ đề tiếng Anh.

## 1. Phương pháp (một đoạn)
CONSTRUCT xem 16 mẫu ngẫu nhiên của một MLLM đông cứng là một "đám đông bên trong" (inner crowd), rồi dựng tập nhãn có EW-F kỳ vọng cao nhất dưới phân phối của các mẫu đó:
- dựng tập mới bằng tìm kiếm tham lam, thay vì bỏ phiếu hay chọn một mẫu;
- đo mức đồng thuận ở cấp nhóm của bánh xe cảm xúc, đúng cấp mà metric chấm.

Cấu hình chính đăng ký trước cho test: S2 / X0 / O0 / W0 / U2m3 + VF(0,1), N = 16. O1 được đổi thành O0 theo quyết định của user sau tầng 3; đây là một lệch khỏi quy tắc và phải nêu trong bài.

## 2. Kết quả hợp lệ (pipeline đã sửa, Omni-3B)

| # | Kết quả | Số | Nguồn |
|---|---|---|---|
| V1 | **Test OV-MERD+ (532 clip), chấm một lần** | Cấu hình chính M: 68,40; U2m3: 68,26; U2m2 ± VF: 68,86 / 68,68; U0 ± VF (CONSTRUCT gốc): 68,02 / 67,94; GREEDY: 59,84. **M − GREEDY = +8,56 [+6,32; +10,75]** | `explore/ovmer/t7_report_3b_ovmerd_2026-12-01.md` |
| V2 | Nút tune trên dev không chuyển sang test | U2m3 − U0: test +0,32 [−1,12; +1,72], dev +3,47 [+2,52; +4,45]. VF: test +0,14 [−0,15; +0,45], dev +0,21. Cơ chế: U2 đổi precision lấy recall; dev thiếu recall (P 72,6 / R 58,9), test đã cân bằng (69,1 / 66,9). Độ dày nhãn: dev 6,23, test 3,84 nhãn/clip | t7, `t3_final_report_2026-11-30.md`, `t4_report_2026-11-30.md` |
| V3 | Dev MER2025-FG (1.000 clip), so bộ giải mã (S0, N = 16) | GREEDY 50,77; TOPK 57,81; MBR 62,50; CONSTRUCT 64,65. Các luật dùng nhãn dev (cross-fit): Agent-MER 67,06; MultiMER 67,18; CONSTRUCT-D 68,36. Cấu hình chốt 68,90 (điểm này phồng do chính là cấu hình được chọn) | t3 |
| V4 | Headroom | Chọn tập con oracle: 87,0 (dev) / 88,9 (test). Mẫu tốt nhất: 80,7 / 85,3. Các mẫu phủ 83,7–91,2% nhóm của GT. Biết trước số nhãn đúng cũng không giúp (dev 67,26; test 65,51) | `t10_headroom_report_2026-12-01.md` |
| V5 | Tín hiệu không dùng nhãn (dev) | AUROC tần suất nhóm 0,837; tần suất từ 0,615; P(yes) tự kiểm chứng 0,587–0,641; 6 đặc trưng từ lời mô tả chỉ thêm +0,005 (ngưỡng đặt trước +0,02) | `t11_signals.py`, `t12_desc_signals.py`, t4, CLAUDE §10 |
| V6 | Phần điểm không phụ thuộc input (thăm dò, OV-MERD+) | Điểm khi xáo dự đoán giữa các clip (S_perm): GREEDY 28,33 → S − S_perm = 31,51; CONSTRUCT-U0 33,03 → 34,91. Câu trả lời hằng số đạt 48,93 EW, cao hơn 15/19 dòng MLLM ở Bảng 2 của AffectGPT. Metric level-1 chỉ có 6–7 nhóm mỗi wheel | `ideas/round9_v5_directions_2026-12-04.md`, `explore/eval_audit/` |
| V7 | Chi phí (số từ lượt chạy thật, chưa đo có kiểm soát) | 16 mẫu + greedy: 107,5 giây/clip trên 1 T4; tự kiểm chứng: 40,4 giây/clip; trích nhãn: 11,5 prompt/giây trên 2 T4 | CLAUDE §10 (01/12) |

## 3. Kết quả từ pipeline cũ: chỉ tham khảo, không được dùng làm kết quả bài

| # | Kết quả | Số | Nguồn |
|---|---|---|---|
| O1 | P13 (3B, extractor 4-bit, phụ đề tiếng Trung) | MBR − GREEDY: +5,34 (EmoS-MELD), +5,26 (OV-MERD) | `p13_report_2026-11-23.md` |
| O2 | P14′ amendment 1 (3B) | CONSTRUCT 69,27 trên OV-MERD+ (cao hơn số hợp lệ 67,94 ở V1); C − TOPK: +7,61 (MER2025-FG), +1,89 (EmoS-MELD), +3,00 (OV-MERD+) | `p14_report_2026-11-24.md` |
| O3 | So với luật của Agent-MER và MultiMER (3B) | CONSTRUCT hơn trên OV-MERD+ (+1,1 đến +1,2) và EmoS-MELD (+1,6 đến +2,1), **thua trên MER2025-FG** (−1,73 so với MultiMER τ = 0,29) | `p14_prior_aggregators_report_2026-11-24.md` |
| O4 | P16 (CONSTRUCT-D) | DOES NOT HOLD (0/3 tập có CI > 0) | `p16_report_2026-11-24.md` |
| O5 | **P17 (7B, extractor chính thức), OV-MERD+** | CONSTRUCT 68,91; GREEDY 60,46; C − TOPK +3,99; C − MBR +0,87 [+0,16; +1,61]; CONSTRUCT-D − MultiMER (cross-fit) +0,35 ns; đường cong theo N (CONSTRUCT-D dẫn ở N = 4–8) | `p17_ovmerd_report_2026-11-24.md` |
| O6 | Chẩn đoán P17 | Extractor gây 20,6% độ bất đồng giữa các mẫu; tìm kiếm tham lam đạt tối ưu vét cạn ở 97% clip; giới hạn kho 12 ứng viên gần như không ảnh hưởng | `p17_diag_2026-11-27.md` |

**Hệ quả cho bản thảo:** Bảng "Decoders on the same samples" (cột test) và Hình đường cong N trong `paper/inner_crowd/main.tex` dùng O5, tức pipeline cũ. Phải thay bằng số từ pipeline đã sửa.

## 4. Vị trí so với các bài đã công bố (OV-MERD+, EW-F level 1)
| Hệ thống | Điểm | Ghi chú |
|---|---|---|
| AffectGPT (SFT, LLM 7B) | 62,52 | 2501.16566 |
| AffectGPT-R1 / RL | 68,39 | Lấy max qua các checkpoint chấm trên test (`AffectGPT-RL/statistic.py`); MER-R1 tái lập chỉ được 64,08 |
| MER-R1 (SFT + GRPO, 16 × H100) | 70,68 | Checkpoint cuối; không có code hay checkpoint |
| **Của mình, Omni-3B zero-shot + CONSTRUCT (M)** | **68,40** | Không huấn luyện; kém MER-R1 2,28 điểm |

## 5. Vấn đề cần giải quyết (ưu tiên giảm dần)

### A. Bằng chứng (chặn việc nộp)
| # | Vấn đề | Cách giải quyết | Ai / compute |
|---|---|---|---|
| A1 | Chỉ 1 tập test và 1 backbone chạy pipeline đã sửa (C2 chưa đạt) | Chạy EmoS-MELD (400 clip; độ dày 1,28–1,34 nhãn/clip) bằng pipeline đã sửa, với 3B; chạy lại 7B trên OV-MERD+ và EmoS-MELD | user: 3B EmoS khoảng 12 giờ T4; 7B khoảng 7 + 5 giờ A100 (hoặc 2×T4 chia shard) |
| A2 | Bảng so bộ giải mã và đường cong N trong bài đang dùng pipeline cũ | Tính lại từ output đã sửa: MBR, TOPK, Agent-MER, MultiMER, CONSTRUCT, CONSTRUCT-D; đường cong N bằng lấy mẫu con. **Phải đăng ký trước**, vì OV-MERD+ là tập test | Claude, CPU |
| A3 | Chưa có baseline USC (2512.20938), là chiến lược tốt nhất của họ | Cài USC: một LLM chọn câu trả lời nhất quán nhất trong 16 mẫu (Qwen2.5-7B-Instruct) | Claude viết, user chạy khoảng 1–2 giờ GPU |
| A4 | Thuận lợi do metric (phần điểm không phụ thuộc input) | Báo cột S − S_perm và baseline hằng số cho mọi dòng; nêu trong bài như một phát hiện về đánh giá | Claude, CPU |
| A5 | Chi phí chưa đo có kiểm soát | Chạy notebook 17 (`t8_timing.py`, 60 clip); kết hợp với đường cong N (N = 4–8) | user, khoảng 1 giờ T4 |

### B. Novelty
| # | Vấn đề | Cách giải quyết |
|---|---|---|
| B1 | Quy trình §4.2 chưa đầy đủ | Snowballing (trước và sau) từ 2512.20938, Agent-MER, MultiMER, MER-R1, HyDRA, 2602.03873; OpenAlex; đọc full text các bài gần nhất; kiểm tra lại khoảng 20/12 |
| B2 | Tiền lệ ở miền khác phải trích dẫn và phân biệt | MBR trong MT (gồm QE-fusion), Universal Self-Consistency, tối ưu F kỳ vọng / quyết định Bayes cho multi-label (Ye et al. 2012). Claim novelty giới hạn trong affect: dựng tập theo utility trên bánh xe cảm xúc |

### C. Protocol và tuân thủ
| # | Vấn đề | Cách giải quyết |
|---|---|---|
| C1 | Lệch khỏi quy tắc: O1 → O0 sau tầng 3 | Nêu rõ trong bài kèm lý do (bảng e5 có lỗi ngữ nghĩa đã ghi trước khi chấm; O1 − O0 không có ý nghĩa) |
| C2 | Hạ độ phân giải ở các clip bị OOM (13–23 clip) | Nêu trong phần setup |
| C3 | Điều khoản MER và license EmoS | Chỉ công bố số tổng hợp; kiểm tra license EmoS-MELD trước khi dùng làm tập test |
| C4 | Cấu hình chính M không hơn U0 trên test | Giữ M làm dòng chính đúng như đã đăng ký; trong bài nói rõ phần cốt lõi là CONSTRUCT-U0, các nút thêm vào không chuyển sang test |

### D. Viết bài
| # | Vấn đề | Cách giải quyết |
|---|---|---|
| D1 | Đóng khung đóng góp | (1) Bộ giải mã tập nhãn không huấn luyện ở cấp nhóm, gần bằng RL; (2) phát hiện về đánh giá: metric cho nhiều điểm không phụ thuộc input, và tune theo độ dày nhãn không chuyển giao; (3) phân tích headroom: điểm nghẽn là chất lượng lời mô tả của model |
| D2 | Yêu cầu của ACL/ARR | Service contributor (user đã xác nhận có); tài khoản OpenReview kèm ORCID cho mọi tác giả; ẩn danh; Limitations; Responsible NLP checklist |

## 6. Quyết định cần user
1. Venue và đợt nộp. Đề xuất: ACL 2027 qua ARR, hạn 04/01/2027.
2. Phạm vi: tối thiểu (A1 phần 3B EmoS-MELD + 7B OV-MERD+, A2–A5, B, C, D) hay đầy đủ (thêm backbone thứ hai, thêm P15 với checkpoint AffectGPT).
3. GPU cho 7B: vast.ai A100 hay Kaggle 2×T4.
4. Có đưa phân tích "phần điểm không phụ thuộc input" (A4) vào bài như một đóng góp phụ không. Đề xuất: có.
