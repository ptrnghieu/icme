# Giai đoạn 1: nhận định lĩnh vực cho bài ACL (2026-12-01)

**Trạng thái:** thu hoạch (§4.6: đọc abstract và tiêu đề). Chưa có bài nào được đọc full text ở giai đoạn này. Mọi số đếm dựa trên tiêu đề, lọc bằng regex.

**Nguồn:**
- Trang sự kiện ACL Anthology: `acl-2025`, `emnlp-2025`, `naacl-2025`, `acl-2026`, `emnlp-2026`, `eacl-2026`, `findings-2025`, `findings-2026` (HTTP 200, tải ngày 2026-12-01). Chỉ tính các volume main (long/short) và Findings.
- Abstract trên trang từng bài của Anthology.
- arXiv API.
- Script: `explore/acl/anth_parse.py`, `explore/acl/anth_aff.py`.

## 1. Số liệu

| | 2025 | 2026 |
|---|---|---|
| Bài main + Findings (ACL, EMNLP, NAACL, EACL) | 7.501 | 10.448 |
| Tiêu đề về affect (emotion, sentiment, empathy, mental health, humor, …) | 174 | 234 |

Tỉ lệ bài affect giữ ổn định ở khoảng 2,2–2,3%.

**Phân cụm các bài affect** (theo từ khóa trong tiêu đề; một bài có thể thuộc nhiều cụm):

| Cụm | 2025 | 2026 | Xu hướng |
|---|---|---|---|
| Hỗ trợ cảm xúc, empathy, sức khỏe tâm thần | 51 | 78 | lớn nhất, tăng |
| Dùng LLM/MLLM | 55 | 74 | tăng |
| Multimodal | 39 | 58 | tăng |
| Sinh văn bản / steering / persona | 32 | 42 | |
| Benchmark / đánh giá | 27 | 40 | |
| Hội thoại (ERC) | 29 | 37 | |
| Suy luận, nguyên nhân, appraisal | 20 | 31 | |
| **Interpretability, neuron, circuit** | **7** | **22** | **×3, tăng nhanh nhất** |
| **Đa ngôn ngữ, văn hóa** | **11** | **22** | **×2** |
| ABSA, opinion | 21 | 12 | giảm |
| **Bất đồng, chủ quan, perspectivism** | **5** | **5** | **nhỏ, đứng yên** |

## 2. Năm chuyển động chính

1. **Từ "nhận dạng" sang "LLM như một tác nhân có cảm xúc".** Ví dụ: hỗ trợ cảm xúc, thương lượng, sinh humor, persona (Psyche-R1, PRISMA, ChatAnime, EmoDistill, HumorGen, …).
2. **Cơ chế bên trong.** Neuron cảm xúc trong audio-LLM, circuit sentiment, sparse autoencoder giải thích vì sao có cảm xúc khó, steering empathy. Có 22 bài năm 2026.
3. **Văn hóa và đa dạng.** "Tears or Cheers? Benchmarking LLMs via Culturally Elicited Distinct Affective Responses" (ACL 2026), EMBRACE, "Working Emotion Vocabularies in Multilingual LLMs", "Feeling Rules in Language Models".
4. **Biến thiên nhãn của con người (HLV) và perspectivism đã thành dòng chính trong NLP, nhưng chủ yếu cho văn bản:**
   - LeWiDi-2025 (lần 3): paraphrase, irony, sarcasm, NLI; có cả đánh giá soft label và đánh giá theo từng người gán.
   - Survey "Beyond Consensus" (EMNLP 2026); position paper "From Noise to Signal to Selbstzweck" (Findings ACL 2026); PersEval (EMNLP 2025).
   - **Cảm xúc chỉ xuất hiện như một ví dụ:** SHALA-LLM (arXiv 2606.05376) dùng RL học từ phân phối của annotator cho NLI và emotion recognition.
   - "BoN Appetit at LeWiDi-2025": best-of-N không chuyển được sang các task có bất đồng, trong khi lấy trung bình model và majority vote thì giúp. Điều này gần với kết quả "inner crowd" của mình.
5. **Đồng nhất hóa (theme track 2027):**
   - Response homogenization do alignment, cụ thể do DPO ("The Alignment Tax", 2603.24124).
   - Diversity collapse do template ("The Price of Format", Findings EMNLP 2025).
   - GAPO tăng đa dạng bằng RL (EMNLP 2025).
   - Generative monoculture ("Narrowing the Horizon", Findings EMNLP 2026).
   - **Liên quan trực tiếp tới affect:** "Narrative Flattening: How Post-Training Compresses Thematic, Affective, and Stylistic Variation in LLM Fiction" (EMNLP 2026). Bài này nói về **sinh** văn bản, không phải **nhận dạng**.

## 3. Các giả định đang gãy

| Giả định cũ | Bằng chứng đang gãy | Chỗ còn trống mình thấy (chưa kiểm tra novelty) |
|---|---|---|
| Mỗi mẫu cảm xúc có **một** nhãn đúng | Dòng HLV và LeWiDi; GT của OV-MER gộp hai nhánh chỉ tương đồng 0,82 | Benchmark **MER đa modality** vẫn chỉ có một GT đã gộp. HLV hầu như chưa vào MER video |
| LLM "khớp" con người về cảm xúc | GPT-4o khớp rating trung bình của người với r ≥ 0,9 (2508.14214). Nhưng "Too Categorical to be Human" (2508.05880) cho thấy khái niệm cảm xúc của LLM "categorical" hơn của người | Khớp ở **trung bình** chưa có nghĩa là khớp ở **độ phân tán**. Mình đã có một bằng chứng: độ đa dạng giữa các mẫu của model **không tương quan** với mức bất đồng của người (EmoS, ρ = −0,09, P13) |
| Cảm xúc là tín hiệu đọc ra từ input | "Whose Assessment of Distress?" (2608.29446): đánh giá phụ thuộc cộng đồng; LLM mở đánh giá quá mức có hệ thống | Cảm xúc **cảm nhận** khác cảm xúc **trải nghiệm** (AFFEC, mình có ở mức L3) |
| Audio/Omni-LLM nghe được giọng nói | "Do Audio LLMs Really LISTEN, or Just Transcribe?" (EACL 2026); "Beyond Modality Collapse" (Findings ACL 2026) | Phụ thuộc vào modality khi nhận dạng cảm xúc. Vùng này đang đông dần |

## 4. Lợi thế riêng của nhóm

- **Data nhiều người gán ở mức L3, loại hiếm:**
  - VEATIC_Psych: rating liên tục theo frame của từng người chấm, 61–74 người mỗi video;
  - AFFEC: 72 người, nhãn cảm nhận và trải nghiệm, kèm sinh lý;
  - M3ED: 3 annotator mỗi câu, có audio;
  - CH-SIMS / v2: nhãn riêng từng modality;
  - MER2024–2026, OV-MERD+ / MER2025-FG (GT đã gộp).
- **Hạ tầng "inner crowd" đã có:** lấy mẫu từ MLLM trên Kaggle, metric, các công cụ kiểm định có đăng ký trước.
- **Giới hạn:** compute vừa phải (T4 cộng GPU thuê), nên ưu tiên LoRA, phương pháp không huấn luyện, hoặc RL nhỏ.

## 5. Đề xuất vùng con cho giai đoạn 2 [Đánh giá]

1. **(Chính) Độ trung thực về phân phối của phán đoán cảm xúc từ (M)LLM**, ứng với theme track.
   - Câu hỏi: (M)LLM có tái tạo được **độ phân tán** của cách người diễn giải cảm xúc (đa modality, liên tục theo thời gian, cảm nhận so với trải nghiệm) không? Có phải chính alignment hay quá trình post-training làm đồng nhất hóa điều này không? Và có cách nào để khôi phục?
   - Lý do chọn:
     - khớp đúng theme track;
     - mình có data nhiều người gán hiếm;
     - mảng HLV trong affect gần như đứng yên (5 → 5 tiêu đề);
     - đã có một bằng chứng sơ bộ (ρ = −0,09).
   - Rủi ro:
     - SHALA-LLM đã dùng phân phối annotator cho emotion recognition;
     - dòng LeWiDi đã có nhiều phương pháp soft-label;
     - phải tìm góc chưa ai làm, có thể là đa modality, rating liên tục, hoặc cảm nhận so với trải nghiệm.
2. **(Phụ) Cơ chế cảm xúc bên trong (M)LLM, nối với HLV.** Ví dụ: biểu diễn bên trong có mã hóa mức bất đồng của con người không, và steering có khôi phục được độ phân tán không. Vùng con này tăng nhanh nhất (7 → 22), nhưng sẽ đông nhanh.

**Bước tiếp theo:** giai đoạn 2 cho vùng con (1). Đọc full text 20–30 bài (HLV/LeWiDi, SHALA-LLM, đồng nhất hóa, LLM và rating cảm xúc của người, Narrative Flattening, Tears or Cheers, …), lập bản đồ claim và giả định, đồng thời làm novelty nhanh cho các góc có thể còn trống.
