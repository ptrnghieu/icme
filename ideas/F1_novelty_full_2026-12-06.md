# E10: kiểm tra novelty đầy đủ theo §4.2 cho F1 (khung v2), 2026-12-06

Tiếp nối `ideas/F1_mbr_novelty_2026-12-01.md`.

## 1. Claim cốt lõi (khung v2)
Với OV-MER, **dựng** một tập nhãn mới từ các câu trả lời lấy mẫu của một MLLM đông cứng (tối đa EW-F kỳ vọng, gộp ở cấp nhóm cảm xúc, không tham số):
- hơn việc **chọn** một câu trả lời (MBR, USC), và lợi ích nằm trọn ở các clip có tập dựng ra là tập mới;
- các nút giải mã tune trên một benchmark đảo dấu theo độ dày nhãn tham chiếu.

## 2. Kịch bản bị scoop
| # | Kịch bản |
|---|---|
| S1 | Một bài MER hoặc OV-MER dựng tập nhãn từ nhiều câu trả lời của MLLM bằng cách tối đa metric kỳ vọng ở cấp nhóm hoặc wheel |
| S2 | Một bài so sánh dựng tập với chọn câu trả lời cho nhận dạng cảm xúc nhiều nhãn, có phân tích theo nhóm clip |
| S3 | Một bài chỉ ra độ dày hoặc số nhãn của tham chiếu làm đảo cấu hình giải mã hay đánh giá giữa các benchmark cảm xúc |
| S4 | Một bài dùng phân nhóm theo bánh xe cảm xúc để gộp nhiều mẫu lúc suy luận |
| S5 (miền khác, chỉ cần trích dẫn và so sánh) | Dựng output mới thay vì chọn trong các ứng viên; MBR hoặc tối ưu F kỳ vọng cho dự đoán dạng tập |

## 3. Truy vấn (2026-12-06)
**arXiv API** (sắp theo ngày nộp, tối đa 60 kết quả mỗi truy vấn; đã xem tiêu đề, abstract các bài liên quan):

| Truy vấn | Số kết quả |
|---|---|
| open-vocabulary × (emotion \| affective) | 41 |
| self-consistency × (emotion \| affective \| sentiment) | 60 (gần như toàn vật lý; 2 bài LLM liên quan) |
| "Bayes risk" × (multi-label \| set prediction \| label set \| classification) | 57 |
| "emotion wheel" | 6 |
| (label set \| set-valued \| set decoding) × (emotion \| affect) | 58 |
| (multiple samples \| sampled outputs \| test-time scaling) × emotion recognition | 1 |
| fine-grained emotion × MLLM | 15 |
| (label cardinality \| annotation density \| number of labels) × emotion | 10 |

**OpenAlex**, từ 2024, 25 kết quả đầu mỗi truy vấn: open-vocabulary emotion recognition; emotion recognition self-consistency sampling; emotion recognition minimum Bayes risk; MLLM emotion label set aggregation; emotion wheel evaluation LLM; set-valued decoding multi-label LLM; test-time scaling emotion recognition; fine-grained emotion recognition training-free MLLM.

**Snowballing tiến** (OpenAlex `cites:`):

| Bài gốc | Số bài trích dẫn |
|---|---|
| OV-MER (2410.01495) | 72 |
| AffectGPT (2501.16566) | 166 |
| AffectGPT-R1 (2508.01318) | 29 |
| Agent-MER | 10 |
| USC (2311.17311) | 323 |
| QE-fusion (2401.06688) | 29 |
| 2512.20938 | 1 |
| 2602.03873 | 5 |
| ZeroES | 3 |

Tiêu đề lọc theo từ khóa phương pháp (gộp, bỏ phiếu, đồng thuận, lấy mẫu, giải mã, dạng tập, training-free).

## 4. Tiền lệ trong affective computing (quyết định đạt hay trượt)
| Bài | Mức đọc | Làm gì | Verdict |
|---|---|---|---|
| 2512.20938 (Han et al., 12/2025) | Full text (06/12) | Benchmark OV-MER; USC ở LLM văn bản giai đoạn 2 là chiến lược tổng hợp tốt nhất; không ghi chi tiết USC | Trùng một phần (chọn, không dựng). Có dòng USC trong bài (prereg 2) |
| Agent-MER (MM'25) | Full text (24/11) | k-of-N trên nhiều lần chạy | Trùng một phần (vote; có dòng VOTE / vote đã hiệu chỉnh) |
| MultiMER (MM'26) | Full text (24/11) | Ensemble 26 voter, NORM_MAP, ngưỡng τ·max | Trùng một phần (vote nhiều model) |
| **MAGIC-MER** (ACM MM 2026, 10.1145/3767308.3835186) | Abstract + **code công khai** (github.com/AKAThoka/Magic-MER: `OpenSpielGame/MERgame.py`). **Full text: BỊ CHẶN** (ACM) | Trò chơi nhiều LMM khác nhau; chính sách CFR được **huấn luyện**; trọng tài chọn người thắng, đầu ra là nhãn của người thắng (đọc từ code) | Trùng một phần: đồng thuận nhiều model, chọn câu trả lời, có huấn luyện. Không dựng tập, không dùng utility metric. Chốt sau khi đọc full text |
| **ZeroES** (MRAC @ MM 2025, 10.1145/3746270.3760218) | Chỉ abstract. **Full text: BỊ CHẶN** (ACM) | Ensemble zero-shot Gemini 2.5 Flash + InternVL3-78B, neo 6 lớp, "commonsense-driven calibration"; MER2025-FG, hạng 2 | Trùng một phần: ensemble nhiều model không huấn luyện. Luật gộp chưa biết. Chốt sau khi đọc full text |
| 2602.03873 (Jia et al., test-time scaling cho SER mơ hồ) | Full text (06/12) | Lớp đóng K lớp, đầu ra là phân phối; beam search + chọn theo log-likelihood hoặc trung bình có trọng số (Dirichlet mixture); verifier ALM; IEMOCAP, MSP-Podcast, CREMA-D; metric JS divergence | Trùng một phần: gộp nhiều output cho cảm xúc, nhưng lớp đóng, mục tiêu phân phối, không có metric dạng tập, không so dựng với chọn |
| ADEPT (2602.12714, ICML 2026) | Phần phương pháp (§1–4) | Agent SLLM giữ tập cảm xúc ứng viên, gọi công cụ, xét xử; GRPO; MSP-Podcast 8 lớp | Không trùng cơ chế (agent + RL, lớp đóng) |
| CASE (2610.32481), agent bằng chứng (2610.31685), WETR (ICML 2026), Clue2Emo (ICASSP 2026), APCF (2609.16962), HyperEmo-RAG (2605.18884) | Abstract | Cải tiến MER bằng skill, agent, tinh chỉnh token, manh mối, RAG | Không trùng |

**Kết luận C4 (trong affect):**
- Không thấy bài nào **dựng** tập nhãn tối đa EW-F kỳ vọng từ các câu trả lời của một MLLM (S1).
- Không thấy bài nào so dựng với chọn theo nhóm clip (S2), hay về độ dày tham chiếu làm đảo cấu hình (S3).
- Phân nhóm theo wheel lúc suy luận (S4) chỉ có trong metric chính thức, không dùng để gộp mẫu.
- **Còn mở:** MAGIC-MER và ZeroES chưa được tính là đã kiểm tra vì chưa đọc full text. User cần tải hai PDF (ACM DL, cả hai có trạng thái OA hybrid theo OpenAlex).

## 5. Tiền lệ ở miền khác (trích dẫn và so sánh; full text chưa đọc hết)
- Đã đọc full text: USC (2311.17311), có dòng so sánh trong bài.
- Đã ghi trong log 01/12: QE-fusion (2401.06688), tinh thần "dựng thay vì chọn" gần nhất, ở MT; Ye et al. 2012 (F-measure, EUM và DTA); MBR với metric (Freitag et al. 2022).
- Mới thấy qua snowball (chỉ tiêu đề, cần đọc trước khi trích dẫn):
  - "Ensembling Prompting Strategies for Zero-Shot Hierarchical Text Classification with LLMs" (EMNLP 2025);
  - "Self-Consistency Vote Share as a Selective-Classification Signal for Zero-Shot LLM Text Classifiers" (2026);
  - "Beyond Answer Voting: … Graph Alignment across Sampled Traces" (2610.18606);
  - "Using Set Learning to Improve Set-Valued Classifiers on Long-tailed Data" (2610.27443).

## 6. Việc còn lại
1. User tải PDF của MAGIC-MER và ZeroES. Tôi đọc full text và chốt verdict.
2. Đọc full text 4 bài miền khác ở mục 5 trước khi viết related work.
3. Kiểm tra lại novelty khoảng 20/12 (arXiv và OpenAlex, cùng ma trận truy vấn).
