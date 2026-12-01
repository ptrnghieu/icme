# Giai đoạn 2: bản đồ claim và giả định — vùng con "độ trung thực về phân phối của phán đoán cảm xúc từ (M)LLM" (2026-12-01)

## Trạng thái đọc

- Tổng số bài: 27, tải từ arXiv và ACL Anthology ngày 2026-12-01. PDF và text nằm trong scratchpad của phiên, không commit.
- **Mức đọc (§4.6, nguyên tắc 2):**
  - Với cả 27 bài: đã đọc abstract, conclusion và limitations.
  - Với SHALA-LLM, DSPO và "Too Categorical": đọc thêm method, setup, bảng kết quả chính, và (riêng "Too Categorical") phụ lục A.1–A.2.
  - Mọi bài khác ở mức **thu hoạch**, chưa phải "đã kiểm tra". Trước khi trình một ứng viên, phải đọc full text các bài gần nhất (§4.2).
- **Novelty nhanh:** 8 query arXiv (API, sắp theo ngày nộp, chỉ tìm trong abstract; liệt kê ở cuối file). Chưa quét OpenAlex hay Semantic Scholar, chưa làm snowballing.

## 1. Bản đồ claim

Ký hiệu: T = text, S = speech, V = video, I = ảnh. "Phân phối" là phân phối nhãn của nhiều người gán.

| Bài | Claim cốt lõi | Giả định ngầm | Data, modality, metric | Chưa kiểm hoặc tự nhận là hạn chế |
|---|---|---|---|---|
| **SHALA-LLM** (2606.05376) | GRPO với reward là độ khớp phân phối của người, nhân trọng số theo entropy của bất đồng, cải thiện cả JSD lẫn F1 so với SFT trên nhãn đa số | Bất đồng được biểu diễn đủ bằng phân phối nhãn thực nghiệm | ChaosNLI (T), GoEmotions (T), MSP-Podcast (S+T); JSD, BC, Acc, F1; **chạy 1 lần** | Chưa xét task sinh mở, hội thoại nhiều lượt; phân phối không phản ánh đặc điểm của từng người gán (§Limitations) |
| **AmbER²** (2601.18010, chỉ abstract) | Mô hình hóa đồng thời bất đồng giữa người gán và bất đồng giữa các modality | | IEMOCAP, MSP-Podcast (S+T); BC, R², Acc, F1 | |
| **Scaling Ambiguity** (2601.14620, chỉ abstract) | ALM sinh nhãn tổng hợp để bổ sung cho phân phối người thưa | Phân phối từ vài người gán là ước lượng không tin cậy | IEMOCAP, MSP-Podcast (S) | |
| **2602.03873** | Test-time scaling (best-of-N, gộp có trọng số, verifier) cho cảm xúc mơ hồ trong ALM | | IEMOCAP, MSP-Podcast, CREMA-D (S); JS, BC | |
| **ASOM** (2610.22401) | Một mô hình xác suất có kiểu cho nhiều câu hỏi về cùng một giọng nói, học từ phân phối phiếu của người nghe | | MSP-Podcast cùng các corpus chưa thấy (S) | |
| **DSPO** (2609.36775) | Reward đa dạng có căn chỉnh theo phân phối (prior VAD dựng từ nhãn đơn cộng ngữ cảnh ảnh) giúp RL cảm xúc tránh mode collapse | Prior VAD từ từ vựng cộng ngữ cảnh thay được phân phối người thật | EmoSet, Emotion6, WebEmo (I); accuracy trong và ngoài miền | **Không dùng phân phối người gán thật**; chỉ báo accuracy |
| **Video2Reaction** (2607.06875, 2609.01816) | Dự đoán phân phối phản ứng của khán giả (rút từ bình luận) cho clip phim | Bình luận là đại diện cho phản ứng của khán giả | Clip phim (V+A+T); KL | Phân phối lấy từ bình luận, không phải từ người gán có kiểm soát |
| **Beyond the Mean** (2604.07198, chỉ abstract) | Dự đoán mean và std của phân phối rating liên tục, đổi sang Beta | | SEWA, RECOLA (đa modality, model không phải LLM) | |
| **LLM-MC-Affect** (ACL 2026) | Lấy mẫu LLM nhiều lần ở nhiệt độ > 0, coi phương sai là "mơ hồ tiềm ẩn" của quỹ đạo cảm xúc | **Độ phân tán của mẫu phản ánh mơ hồ mà người cảm nhận** | Hội thoại thầy–trò (T) | Grep các cụm "human disagreement", "inter-annotator" trong full text không có kết quả; chưa đọc hết bài để khẳng định là không có bước kiểm chứng |
| **Too Categorical** (2508.05880) | LLM nắm được hình học appraisal của khái niệm cảm xúc, nhưng tổ chức chúng rời rạc, xác định và đồng nhất giữa các model hơn người | So sánh trên rating đã **lấy trung bình** qua người tham gia | Kịch bản (T), 17 chiều appraisal | Tính rời rạc xuất hiện từ giai đoạn mid-training, **không đổi theo post-training**; post-training chỉ làm câu trả lời quyết đoán hơn (§3, Hình 5b). **A.1:** chưa phân tích biến thiên giữa các cá nhân dù data cho phép |
| **LLMs Highly Aligned** (2508.14214, chỉ abstract) | GPT-4o và các LLM khác khớp rating cảm xúc trung bình của người với từ và ảnh | Khớp trung bình là đủ để gọi là "aligned" | Từ, ảnh; tương quan | Không đo độ phân tán |
| **Narrative Flattening** (EMNLP 2026) | Post-training nén biến thiên chủ đề, cảm xúc, văn phong trong truyện do LLM viết; giai đoạn sau nén mạnh hơn | | Sinh truyện (T) | Chỉ xét **sinh**, không xét **nhận dạng** |
| **Alignment Tax** (2603.24124), **Price of Format**, **GAPO** | Alignment (DPO), template chat và RL làm đồng nhất hóa output; GAPO tăng đa dạng bằng RL theo nhóm | | Sinh mở (T) | Không về affect |
| **Intensity Undershoot** (2609.07808) | Model sau DPO sinh cảm xúc yếu hơn mức yêu cầu vì không lấy mẫu được vùng cường độ cao | | Sinh văn bản (T) | Sinh, không phải nhận dạng |
| **Miscalibration position** (2611.35167) | Hallucination và đồng nhất hóa là hai mặt của miscalibration | | Position | |
| **LeWiDi-2025** | Đánh giá soft label và đánh giá theo từng người gán | | Paraphrase, irony, sarcasm, NLI (**chỉ T**) | Chưa có vision, speech, multimodal; chưa đánh giá trên **người gán chưa thấy** |
| **Evaluating with Disagreement** (PANDORA 2026) | Mở rộng tính chất mong muốn của metric soft và perspectivist sang dữ liệu thứ bậc và đánh giá theo từng người | | Các bài nộp LeWiDi-2025 | Kết luận giới hạn trong các dataset của LeWiDi |
| **BoN Appetit** (LeWiDi-2025) | Best-of-N không chuyển sang task có bất đồng; lấy trung bình model và bỏ phiếu đa số thì giúp | | LeWiDi (T) | |
| **Beyond Consensus** (survey EMNLP 2026), **Selbstzweck** (position, Findings ACL 2026) | HLV là mục tiêu tự thân; mô hình hóa phân phối còn hạn chế; dữ liệu preference đang gộp mất HLV | | Survey và position | Không đề xuất phương pháp |
| **Whose Assessment of Distress?** (2608.29446) | Đánh giá mức đau khổ phụ thuộc cộng đồng; LLM có xu hướng đánh giá quá mức một cách có hệ thống | | Bài đăng về sức khỏe tinh thần (T) | |
| **Tears or Cheers** (ACL 2026), **Working Emotion Vocab** (ACL 2026) | Phản ứng cảm xúc khác nhau giữa các nền văn hóa, LLM chưa tái tạo được; vốn từ cảm xúc của LLM khác nhau theo ngôn ngữ | | Đa văn hóa, đa ngôn ngữ (T, có một phần multimodal) | |
| **Persona-E²** (ACL 2026, chỉ abstract) | Tính cách (Big Five) giúp LLM đoán phản ứng cảm xúc của từng người đọc | | Tin tức, mạng xã hội (T) | |
| **iNews** (2503.03335, chỉ abstract) | Data phản ứng cảm xúc cá nhân với bài tin đa modality; persona giải thích 15,2% phương sai | | Bài đăng Facebook (I+T); 291 người | |
| **E³mo-Bench** (2608.10796, chỉ abstract) | Benchmark cảm xúc biểu lộ và cảm xúc gợi ra trên video; VAD gộp từ so sánh cặp | | 2.524 video | Nhãn đã gộp |
| **LISTEN** (EACL 2026), **EmoMM** (Findings ACL 2026) | Audio-LLM dựa vào từ ngữ, mặc định trả lời neutral; MLLM gần như bỏ đóng góp của video | | S, V | |
| **UEmo-D1**, **Model Calibration for ED** (Findings EMNLP 2025) | Calibration cho nhận dạng cảm xúc | So độ tin cậy với nhãn gộp | | Calibration so với nhãn đơn, không so với phân phối người |

## 2. Mâu thuẫn và căng thẳng giữa các bài

1. **Khớp trung bình nhưng không khớp độ phân tán.** Theo 2508.14214, LLM khớp rating trung bình của người. "Too Categorical" thì cho thấy biểu diễn khái niệm cảm xúc của LLM đồng nhất hơn của người. Hai kết quả không mâu thuẫn, nhưng cho thấy "aligned" hiện chỉ được đo ở moment bậc một.
2. **Post-training có làm đồng nhất phán đoán cảm xúc không?**
   - "Too Categorical": cấu trúc khái niệm không đổi theo post-training, nhưng phân phối ở vị trí câu trả lời sắc hơn.
   - Narrative Flattening và Alignment Tax: post-training nén biến thiên của output sinh.
   - SHALA-LLM: SFT trên nhãn đa số làm JSD trên ChaosNLI tệ đi so với zero-shot (0,375 → 0,477, Bảng 1).
   - **Chưa bài nào trong tập đọc đo việc này cho *nhận dạng* cảm xúc multimodal**, ví dụ trên các checkpoint RL chuyên cảm xúc (R1-Omni, AffectGPT-R1, HumanOmni).
3. **Độ phân tán của mẫu có phải là mơ hồ mà người cảm nhận không?**
   - LLM-MC-Affect dùng phương sai Monte Carlo làm thước đo mơ hồ. Bài 2602.03873 dùng lấy mẫu ở test time cho cảm xúc mơ hồ.
   - **Bằng chứng của mình đi ngược:** trên EmoS-MELD, độ đa dạng giữa 16 mẫu của Omni-3B không tương quan với mức bất đồng giữa người gán (ρ = −0,09, n = 400; P13, `explore/ovmer/p13_report_2026-11-23.md`).
   - Đây là bằng chứng từ data, đúng loại §4.7 yêu cầu, nhưng mới có một dataset và một model.
4. **Gộp mẫu.** BoN Appetit thấy best-of-N không giúp task có bất đồng, nhưng lấy trung bình thì giúp. Kết quả CONSTRUCT của mình cũng cho thấy gộp có lợi. Hai bên nhất quán.

## 3. Độ phủ theo modality và cấu trúc nhãn

| | Phân phối nhãn rời rạc | Rating liên tục theo từng người | Từng người cụ thể (perspectivist) | Cảm nhận so với trải nghiệm |
|---|---|---|---|---|
| Text | **Đông:** LeWiDi, SHALA, GoEmotions | | LeWiDi, Persona-E² | Persona-E² (người đọc) |
| Speech | **Đông:** SHALA, AmbER², Scaling Ambiguity, 2602.03873, ASOM. Đều dùng IEMOCAP/MSP, **mình không có** | | | |
| Ảnh | DSPO (prior, không phải người thật) | | iNews (I+T) | EmoGenie |
| **Video** | Video2Reaction (bình luận) | Beyond the Mean (SEWA, RECOLA; **không phải LLM**) | **Chưa thấy** | E³mo-Bench (nhãn đã gộp) |

→ Ô trống rõ nhất: **video, rating liên tục của từng người, với MLLM**, và **perspectivist trên video**. Đây cũng là chỗ tài sản của mình mạnh nhất:
- VEATIC_Psych (L3): rating V/A liên tục theo frame của từng người, 61–74 người mỗi video, 83 video; PID giữ nguyên qua các video.
- AFFEC (L3): cùng một người chấm cả cảm xúc cảm nhận lẫn cảm xúc trải nghiệm, 72 người, 84 clip CREMA-D.

## 4. Các góc ứng viên (novelty nhanh, chưa phải kết luận)

| # | Góc | Bằng chứng gap | Bài gần nhất | Novelty nhanh | Tài sản | Rủi ro chính |
|---|---|---|---|---|---|---|
| G-a | MLLM có tái tạo được **độ phân tán giữa người** của rating V/A liên tục trên video, theo thời gian không; và một phương pháp khôi phục độ phân tán | Ô trống ở §3; "Too Categorical" A.1 | Beyond the Mean (không phải LLM); Video2Reaction | arXiv: query `abs:VEATIC` chỉ ra chính bài VEATIC; không thấy bài MLLM nào dự đoán phân phối rating liên tục | VEATIC_Psych L3 | MLLM có thể dự đoán V/A theo frame rất kém, khi đó độ phân tán không phải là nút thắt. Phải đo trước. |
| G-b | **Độ đa dạng của mẫu ≠ bất đồng của người**: hiệu chỉnh để độ phân tán của mẫu khớp với bất đồng của người | ρ = −0,09 (P13); LLM-MC-Affect và 2602.03873 dựa vào giả định ngược lại | 2602.03873, LLM-MC-Affect, Scaling Ambiguity | Chưa thấy bài kiểm chứng giả định này trên data multimodal | M3ED (3 người gán), VEATIC_Psych, AFFEC, EmoS | Mới có 1 dataset; phải tái hiện trên ≥ 2 dataset trước khi coi là gap |
| G-c | **Perspectivist trên video:** dự đoán rating của **từng người**, kể cả người chưa thấy, từ một ít rating trước của người đó | LeWiDi-2025 nêu người gán chưa thấy là vấn đề mở, nhưng mới cho text | LeWiDi, iNews, Persona-E² | Chưa thấy trên video liên tục | VEATIC_Psych (PID qua các video) | Có thể chỉ là "few-shot personalization", dễ bị coi là cơ chế cũ |
| G-d | **Cảm nhận so với trải nghiệm:** MLLM đoán cảm xúc của người xem trải nghiệm (felt) kém hơn cảm xúc được cảm nhận (perceived), và đồng nhất hóa phần felt | AFFEC: felt gần trung tính hơn, tương quan felt–perceived 0,58–0,64 | 2503.16532, MuMTAffect (dùng sinh lý, không phải LLM); E³mo-Bench | Chưa thấy MLLM trên AFFEC | AFFEC L3 (84 stimulus, mỗi stimulus 60–72 lượt chấm) | Chỉ 84 stimulus, power thấp; stimulus là clip CREMA-D (diễn xuất) |
| G-e | **Post-training đồng nhất hóa phân phối nhận dạng cảm xúc multimodal** (base, instruct, checkpoint RL cảm xúc) | Mâu thuẫn 2 ở §2 | Too Categorical, SHALA, DSPO, Narrative Flattening | Chưa thấy cho nhận dạng multimodal | Mọi tập trên | Thuần phân tích → **trượt C3** nếu không đi kèm phương pháp; checkpoint base của Omni không công khai thì so sánh không sạch |

**Đánh giá (PI) [Đánh giá chuyên môn]:**
- G-a và G-b có cơ sở tốt nhất. G-a nằm ở ô trống trùng với tài sản hiếm của nhóm. G-b xuất phát từ một phát hiện trên data của chính mình (bài học 2 của F1).
- G-e chỉ nên là phần phân tích động cơ trong bài, không đứng riêng thành bài.
- G-c và G-d để dự phòng.
- Theo bài học 2 và §4.7, trước phiên sinh ý tưởng (giai đoạn 3) nên có **một phép đo chẩn đoán rẻ**: MLLM zero-shot lấy mẫu N lần trên VEATIC_Psych và AFFEC (cộng M3ED để tái hiện ρ của P13), đo
  - (i) độ khớp trung bình;
  - (ii) độ khớp độ phân tán;
  - (iii) tương quan giữa độ đa dạng của mẫu và bất đồng của người.

  Phép đo này quyết định G-a và G-b có headroom thật không.

## 5. Nhật ký query novelty nhanh (arXiv API, 2026-12-01, tìm trong abstract, sắp theo ngày nộp)

| Query (rút gọn) | Số kết quả | Bài liên quan |
|---|---|---|
| annotator ∧ emotion ∧ (video ∨ multimodal ∨ audio-visual) ∧ (disagreement ∨ distribution ∨ perspectiv) | 28 | Video2Reaction, Beyond the Mean, Scaling Ambiguity |
| (LLM ∨ MLLM) ∧ emotion ∧ (individual differences ∨ inter-rater ∨ rater/annotator variability) | 16 | iNews |
| emotion ∧ (homogeniz ∨ mode collapse ∨ diversity collapse ∨ pluralistic) ∧ LLM | 2 | không có |
| (perceived ∨ felt ∨ induced emotion) ∧ (LLM ∨ MLLM) | 19 | Video2Reaction |
| emotion ∧ (annotator ∨ rater) ∧ (persona ∨ simulat ∨ synthetic annotator) ∧ LLM | 12 | Persona-E², Scaling Ambiguity, iNews |
| VEATIC | 1 | chỉ bài gốc |
| AFFEC ∨ (felt ∧ perceived ∧ emotion ∧ (personaliz ∨ individual)) | 10 | AFFEC, 2503.16532, MuMTAffect |
| (MLLM ∨ video LLM ∨ audio LM) ∧ (valence ∨ arousal) ∧ (continuous ∨ per-frame ∨ temporal) | 4 | E³mo-Bench, EmoGenie |

Còn thiếu: OpenAlex, Semantic Scholar, ACL Anthology full text, snowballing từ SHALA-LLM, Beyond the Mean và VEATIC. Làm ở tầng 5 (§4.6) cho góc được chọn.
