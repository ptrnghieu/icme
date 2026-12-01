# Phương pháp zero-shot, tốn compute ở test time: có được nhận ở venue lớn không? (kiểm tra 2026-12-01)

Câu hỏi của user: CONSTRUCT không huấn luyện nhưng sinh 16 mẫu mỗi clip. Liệu bài có bị đánh giá thấp vì "chỉ chuyển chi phí từ training sang test time" không?

Cách tìm:
- arXiv API, lọc theo trường comment ghi venue. Các query: `co:ICME` × training-free / test-time / self-consistency / MBR; ACL/EMNLP/NAACL × "minimum Bayes risk"; emotion × training-free / test-time / adaptive sampling.
- Đọc các đoạn liên quan đến chi phí (intro, kết quả hiệu năng, limitations) của các bài dưới đây. **Đây là đọc từng phần, không phải đọc full text.**
- **Không đọc được review:** OpenReview `api2.openreview.net/notes?forum=Mfgq0aPP6V` (EmoRouter) trả 403 ChallengeRequiredError. Vì vậy không có bằng chứng trực tiếp về cách reviewer phản ứng với chi phí.

## 1. Bằng chứng [Sự thật, nguồn đã mở]

**Nhánh ACL: giải mã MBR là dòng nghiên cứu đang được nhận đều, và chi phí là điểm yếu được thừa nhận công khai**
- Các bài ghi venue trong comment arXiv:
  - Linear-time MBR (2402.04251, ACL 2024);
  - Centroid-based efficient MBR (2402.11197, Findings ACL 2024);
  - Faster MBR with confidence-based pruning (2311.14919, EMNLP 2023);
  - Diversity explains inference scaling laws, MBR (2410.15021, ACL 2025 Main);
  - Structure-Conditional MBR (2510.20700, EMNLP 2025);
  - MBR + optimal transport (2505.23078, ACL 2025);
  - MBR for factuality (2605.29336, Findings ACL 2026);
  - SVD for MBR (2609.01135, EMNLP 2026 Main).
- 2402.04251, mục 5: "Reference aggregation is thus a successful strategy to overcome the quadratic complexity of MBR. However, it is still slower than beam search, as the cost of sampling is now the dominant factor. Future work could focus on sampling efficiency, e.g., by using fewer hypotheses…"
- Lấy mẫu thích ứng ở miền khác: Adaptive-Consistency (2305.11860, EMNLP 2023); Early-stopping Self-Consistency (2401.10480, ICLR 2024); "Quit While You're Ahead" (2609.00588, preprint, MT reranking).

**ICME: các phương pháp không huấn luyện được nhận, và bài nào cũng báo hiệu năng**
- OpenAVS, training-free (2505.01448, ICME 2026): có Bảng IV "Efficiency analysis with varying ALMs and VLMs".
- VidCtx (2412.17415, ICME 2025): có đoạn "Computational Complexity", so độ phức tạp với LLoVi và Q-ViD.
- ProVCA, MLLM agent (2604.02891, ICME 2026): bài đóng khung theo "accuracy–efficiency trade-off".
- Zero-shot emotion bằng LLM và học tương phản (2503.21806, ICME 2025).

**Mảng cảm xúc**
- EmoRouter (2611.28960, TMLR 12/2026): MER không huấn luyện trên Omni-LLM. **Đóng góp chính là giảm chi phí suy luận**: abstract ghi "Processing all modalities for every utterance is also computationally expensive … reducing inference latency by 67.9–94.5%". Phương pháp là cascade theo modality, dừng sớm khi tập dự đoán conformal đủ nhỏ.
- EmoGist (2505.14660, Findings EMNLP 2025): đặt "Efficient" ngay trong tiêu đề.
- EMO-TTA (2509.25495, ICASSP 2026): thích nghi lúc test cho SER.
- Test-time scaling cho cảm xúc mơ hồ (2602.03873): comment arXiv không ghi venue.
- **Ban tổ chức MER (cùng nhóm làm OV-MER và AffectGPT):** MER2024 (2404.17113, mục challenge) bắt đội thi dự đoán 115.595 mẫu không nhãn, ghi "develop systems that do not require a lot of inference time".
- Agent-MER (MM'25) và MultiMER (MM'26) gộp N lần chạy. Cả hai báo thứ hạng challenge MER2025 và MER2026; bài không ghi rõ thuộc track nào.
  - MultiMER ghi "We did not meter costs: … roughly 200 GPU-hours on A100-80GB … several hundred US dollars, both order-of-magnitude estimates". Bài có Bảng 5 về các tập con giảm chi phí.

## 2. Phép đo nhanh trên dữ liệu của mình (sau khi tìm; dev được phép dùng nhãn, test không dùng nhãn)

**Độ ổn định của tập CONSTRUCT theo N** (không dùng nhãn): tỉ lệ clip có tập nhãn ở N bằng tập ở N = 16.

| Tập | U | N = 4 | N = 8 | N = 12 | Luật "dừng khi tập không đổi sau 4 mẫu": N trung bình / tỉ lệ cùng tập với N = 16 |
|---|---|---|---|---|---|
| dev MER2025-FG | U0 | 0,163 | 0,319 | 0,468 | 13,04 / 0,790 |
| dev MER2025-FG | U2m3 | 0,061 | 0,184 | 0,279 | 14,35 / 0,839 |
| OV-MERD+ | U0 | 0,248 | 0,425 | 0,583 | 12,45 / 0,812 |
| OV-MERD+ | U2m3 | 0,130 | 0,271 | 0,404 | 13,75 / 0,848 |

→ Dừng sớm theo tiêu chí tập nhãn không đổi chỉ tiết kiệm khoảng 10–22% số mẫu.

**EW-F theo N trên dev** (chỉ dev; vote k chọn bằng nhãn dev, tức là lợi thế cho vote):

| N | CONSTRUCT U0 | CONSTRUCT U2m3 | Agent-MER vote (k tốt nhất) | MultiMER τ = 0,29 |
|---|---|---|---|---|
| 2 | 60,18 | – | 62,18 | 62,86 |
| 4 | 61,88 | 65,54 | 65,54 | 64,86 |
| 8 | 63,38 | 67,20 | 65,91 | 65,45 |
| 16 | 65,05 | 68,90 | 68,02 | 66,59 |

→ Trên dev (GT dày), CONSTRUCT U0 kém các luật gộp ở mọi N. U2m3 bằng vote ở N = 4 và hơn từ N = 8. Bảng chưa có CI, và chưa kiểm tra trên tập test.

## 3. Đánh giá [Đánh giá chuyên môn]

- Phương pháp tốn compute lúc test **không** bị loại chỉ vì lý do đó. Có bằng chứng các bài như vậy được nhận ở ACL, EMNLP, ICME, TMLR và MM. Nhưng tất cả các bài được nhận mà em kiểm tra đều báo hiệu năng một cách tường minh, và ở nhánh ACL chi phí là điểm yếu được thừa nhận, với hẳn một dòng bài để giảm nó.
- Rủi ro thật của bài mình là lợi ích nhỏ so với các luật gộp rẻ hơn khi dùng cùng số mẫu. Trên dev, U2m3 chỉ hơn từ N = 8 trở lên. Trên OV-MERD+ (P17), ở N = 16 kết quả là hòa.
- Dừng sớm theo tập nhãn ổn định không đủ để trả lời phản biện chi phí (chỉ tiết kiệm 10–22%).
