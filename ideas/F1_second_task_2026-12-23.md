# F1: vì sao λ = 1, và bài toán dự đoán tập thứ hai (23/12/2026)

## 1. λ = 1 so với nghiệm tối ưu của J
Script `explore/ovmer/v54_joptimal_ewf.py` (Omni-7B, trung bình 3 lượt, bootstrap clip chung); MiniCPM-o-2.6 một lượt. Nghiệm tối ưu của J tìm bằng cách lặp Mệnh đề 1 trên câu trả lời của cả tập, không dùng nhãn. Chỉ số tổng hợp.

| EW-F của λ = 1 trừ EW-F của nghiệm tối ưu J | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| Omni-7B | +1,09 [+0,81; +1,37] | +0,22 [+0,04; +0,43] | +0,19 [−0,11; +0,52] | −0,22 [−0,47; +0,03] |
| MiniCPM-o-2.6 | +1,36 [+0,95; +1,81] | +0,39 [+0,01; +0,80] | +0,72 [+0,09; +1,34] | −0,37 [−0,89; +0,09] |
| λ tại nghiệm tối ưu J (Omni-7B / MiniCPM-o) | 0,77 / 0,76 | 0,87 / 0,83 | 0,82 / 0,80 | 0,80 / 0,68 |
| λ cho EW-F cao nhất, chọn bằng nhãn (Bảng 5) | 2,0 / 2,0 | 1,5 / 1,25 | 1,5 / 1,5 | 0,8 / 0,8 |

**Đính chính:** số +1,25 / +0,28 / +0,30 / −0,14 trong các ghi chú trước lấy từ bản tìm nghiệm gần đúng (CC-full, `v45`), không phải nghiệm tối ưu đã chứng nhận.

Đọc: nghiệm tối ưu của J coi câu trả lời của model là nhãn, nên λ của nó gần như không đổi (0,68–0,87) dù mật độ nhãn thay đổi. Nó cũng chỉ là một hằng số khác, lại cần câu trả lời của cả tập. λ = 1 có lợi khi nhãn dày hơn câu trả lời, hơi thiệt khi nhãn thưa.

## 2. Bài toán dự đoán tập ngoài OV-MER
**Trạng thái (23/12/2026): không làm cho bản nộp ARR tháng 1.** User hỏi có cần không khi bài đang đóng khung quanh OV-MER; kiểm tra lại thì không: không câu nào từ tiêu đề đến phụ lục claim vượt OV-MER (chỉ có một câu ở Limitations, ghi rõ "this was not tested"), và hướng dẫn reviewer ARR (H13, H9) coi thí nghiệm ngoài phạm vi claim là gợi ý, không phải lý do từ chối. Phần dưới giữ làm phương án dự phòng nếu reviewer hỏi.

Điều kiện: (a) đầu ra là tập có cỡ thay đổi; (b) metric chính thức là F của precision và recall trung bình trên các mẫu, đúng dạng EW-F; (c) data mở, chỉ văn bản; (d) có nhiều benchmark khác mật độ nhãn.

| Bài toán | Metric | Khớp | Data đã kiểm |
|---|---|---|---|
| **Keyphrase generation** | F1@M macro; code của Chan et al. (P19-1208) và One2Set (2021.acl-long.354) tính 2P̄R̄/(P̄+R̄) | Có | HF `midas/*`, tải được: Krapivin 5,3 cụm/bài (2.304 bài trong file), DUC2001 8,1 (308), Inspec 9,8 (500), NUS 11,1 (211), SemEval-2010 15,2 (100); KP20k test 20.000 |
| **Ultra-fine entity typing (UFET)** | Macro P, R, F1; code chính thức `uwnlp/open_type/eval_metric.py` trả f1(P̄, R̄) | Có | nlp.cs.washington.edu, tải được: test 1.998 mẫu, 5,37 type/mẫu (1–19), từ vựng 10.331 |
| QUEST (2305.11694) | Trung bình F1 từng mẫu | Không: Clip-F mới đúng mục tiêu | — |
| QAMPARI (2205.12665) | Trung bình điểm từng câu hỏi | Không | — |
| SemEval-2018 E-c (S18-1001) | Jaccard từng tweet | Không | — |
| GoEmotions, BRIGHTER | macro-F1 theo nhãn | Không (đính chính gợi ý GoEmotions trước đây) | — |

**Công trình gần nhất:** Mohan et al., Findings NAACL 2025 (2025.findings-naacl.439; đọc §2.4, §3.5, §7): lấy nhiều mẫu từ Llama-3-8B, Phi-3, GPT-4o rồi gộp bằng union, nối, xen kẽ, tần suất. Số cụm giữ lại = số cụm trung bình mỗi mẫu; bài nêu gộp nhiều mẫu gây sinh thừa và làm giảm F1. §3.5: model sinh nhiều cụm, hợp với Inspec nhưng thừa ở bộ có ít nhãn. Đây là baseline trực tiếp. Chưa thấy bài dùng MBR hay F kỳ vọng cho keyphrase (OpenAlex, 1 truy vấn; arXiv API không trả kết quả).

**Dự đoán theo mật độ nhãn [Đánh giá]:** λ = 1 có lợi ở SemEval-2010, NUS, Inspec; bất lợi ở Krapivin, KP20k. Vì vậy bài toán thứ hai kiểm chứng phần phân tích mật độ, không nhằm cho thấy BALANCE luôn thắng.

**Đề xuất thăm dò (dưới 2 giờ trên 2 T4, ước lượng):** Qwen2.5-7B-Instruct, 16 mẫu + greedy, 5 bộ keyphrase + UFET; so greedy, tần suất với M trung bình (Mohan et al.), majority, ngưỡng Kotte, MBR, Clip-F, BALANCE. Ghi tiêu chí trước khi chạy và báo kết quả dù thắng hay thua. License: Inspec trên HF (`taln-ls2n/inspec`) ghi "unknown", SemEval-2010 CC-BY-4.0; chỉ dùng cho nghiên cứu, không phân phối lại.
