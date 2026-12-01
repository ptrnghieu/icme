# Novelty: MBR / giải mã theo kỳ vọng utility trong MER và OV-MER (kiểm tra 2026-12-01)

**Claim cốt lõi của F1:** lấy N danh sách nhãn từ MLLM, rồi dựng tập nhãn tối đa hóa EW-F kỳ vọng (CONSTRUCT). Không huấn luyện.

**Các kịch bản bị scoop:**
1. Một bài trong affect dùng MBR, tức chọn trong N mẫu theo utility của metric.
2. Một bài OV-MER gộp nhiều mẫu hoặc nhiều lần chạy thành tập nhãn.
3. Một bài tối ưu F kỳ vọng trên tập nhãn trong MER.
4. Một bài dùng utility theo bánh xe cảm xúc lúc suy luận.

## Truy vấn đã chạy (2026-12-01)

**arXiv API:**
- `abs:"Bayes risk"` × (emotion | emotional | affective | sentiment | affect): 8 kết quả, không bài nào về nhận dạng cảm xúc.
- OV-MER và fine-grained emotion (mọi bài): 22 kết quả. Đã grep vote, self-consistency, ensemble, aggregat và Bayes trong 6 bài chưa đọc.
- (ti:F-measure) × maximization: 11 kết quả.
- `abs:"Bayes risk"` × (multi-label | set-valued | set prediction): 2 kết quả.

**OpenAlex:** 5 query (MBR × emotion / sentiment / emotion recognition; OV emotion recognition decoding; self-consistency × MER), từ 2023, xem 15 kết quả đầu mỗi query. Không có bài MBR nào cho nhận dạng cảm xúc.

**WebSearch:** 2 query. Không thấy bài nào kết hợp MBR hoặc F kỳ vọng với nhận dạng cảm xúc.

## Tiền lệ trong affective computing (dùng để quyết định đạt hay trượt)

| Bài | Làm gì | Kết luận |
|---|---|---|
| Agent-MER (MM'25, đã đọc full text 24/11) | N lần suy luận, giữ nhãn xuất hiện ≥ k lần (k-of-N) | Trùng một phần: đã gộp nhiều lần chạy trong OV-MER, nhưng không dùng utility EW và không dựng tập theo kỳ vọng |
| MultiMER (MM'26, đã đọc full text 24/11) | 26 voter, NORM_MAP, bỏ phiếu có trọng số, ngưỡng τ·max | Trùng một phần (như trên) |
| **2512.20938** (arXiv 12/2025, Han, …, Schuller; chưa ghi venue) | Benchmark OV-MER trên OV-MERD với 19 MLLM. Ở Stage 2 (LLM văn bản trên manh mối đa modality) có thử **Universal Self-Consistency**: LLM tự chọn câu trả lời nhất quán nhất trong các ứng viên, và đây là chiến lược tốt nhất của họ | **Trùng một phần, mới phát hiện.** Lấy mẫu rồi chọn trong OV-MER đã có, nhưng việc chọn do LLM phán đoán (không phải utility theo metric), chỉ chọn trong các mẫu (không dựng tập mới), và chạy trên pipeline manh mối văn bản. **Phải trích dẫn và có dòng so sánh** (USC hoặc bản tương đương) |
| 2602.03873 (arXiv; chưa ghi venue) | Test-time scaling cho SER mơ hồ: best-of-N, gộp có trọng số, verifier | Trùng một phần: tập lớp đóng, phân phối cảm xúc, không có EW |
| AffectGPT-R1 / AffectGPT-RL, MER-R1 | Tối ưu EW-F bằng RL lúc huấn luyện. AffectGPT-R1 ghi: "this objective does not align with the emotion wheel-based evaluation metrics" | Không trùng: huấn luyện, không phải giải mã. Đây là căn cứ cho gap |

→ **Chưa có bài nào trong affect dùng MBR hoặc tối ưu EW-F kỳ vọng lúc suy luận** (theo các nguồn trên). Nhưng "lấy mẫu rồi gộp hay chọn" trong OV-MER **đã có ít nhất 3 bài**.

## Tiền lệ ở miền khác (chỉ trích dẫn và so sánh)

- **MBR với utility là metric của task:** Freitag et al. 2022 (2111.09388, TACL); cả dòng MBR ở ACL (xem `ideas/F1_venue_cost_check_2026-12-01.md`).
- **Dựng output mới thay vì chọn trong các mẫu:** QE-fusion, "Don't Rank, Combine!" (2401.06688, ACL 2024), ghép span từ nhiều ứng viên và thắng MBR. Về tinh thần, đây là tiền lệ gần CONSTRUCT nhất.
- **Tối ưu F kỳ vọng cho multi-label** (lý thuyết quyết định): Ye et al. "Optimizing F-measure: A Tale of Two Approaches" (1206.4625, ICML 2012), tách hai cách tiếp cận EUM (kỳ vọng F theo từng mẫu) và DTA (F tính trên cả corpus); "On the Bayes-optimality of F-measure maximizers" (1310.4849). CONSTRUCT-U0 là một EUM dùng mẫu từ MLLM làm phân phối hậu nghiệm. U1 (tuyến tính hóa theo corpus) gần với hướng DTA.
- Structure-Conditional MBR (2510.20700, EMNLP 2025) dùng cảm xúc làm một cấu trúc ẩn của **phản hồi hội thoại được sinh ra**. Đây là sinh văn bản, không phải nhận dạng, nên không trùng.

## Đánh giá [Đánh giá chuyên môn]

- **C4 vẫn đạt theo định nghĩa đã nới** (cơ chế đã có ở miền khác thì vẫn đạt nếu trích dẫn và so sánh). Phải thêm 2512.20938 vào phần trích dẫn và có một dòng so sánh kiểu USC.
- **Nếu chỉ "bê MBR sang OV-MER", reviewer sẽ đánh giá novelty thấp:** "MBR với utility là metric" là công thức đã biết từ 2022, và OV-MER đã có các bài lấy mẫu rồi gộp. Phần khác biệt thật của mình:
  1. Dựng tập mới, không chọn trong các mẫu. Bằng chứng: CONSTRUCT − MBR = +0,87 [+0,16; +1,61] (P17, 7B) và +1,27 (P14′).
  2. Utility theo cấu trúc phân cấp của bánh xe cảm xúc. Bỏ cấu trúc wheel thì mất gần hết lợi ích (P13).
  3. Metric tính trên cả corpus làm phát sinh cân bằng P/R toàn cục, nên độ dày nhãn tối ưu phụ thuộc vào tập (U2 thắng trên dev nhưng không chuyển sang test).
- Cả ba điểm đều chỉ ở mức vừa. Vì vậy bài phải dựa vào kết quả thực nghiệm mạnh (số OV-MERD+ hoặc hiệu năng), điều hiện chưa có.
