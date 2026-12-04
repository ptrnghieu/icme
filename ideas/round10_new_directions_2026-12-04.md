# Đợt 10: tìm hướng mới hoàn toàn (quy trình v5, 2026-12-04)

User yêu cầu hướng **mới hoàn toàn**, không dựa trên OV-MER, F1, P19, JEPA.

Trạng thái: **thẻ hướng**. Novelty mới ở mức nhanh. Các số trong file đều là thăm dò (§4.6 bước 5), **không dùng làm kết quả trong bài**.

Script: `explore/r10/` (`ge_stage_probe.py`, `ge_stage_analyze.py`, `expo_multi.py`, `memo_probe.py`). Data đầu vào:
- full text 408 bài affect của ACL/EMNLP/NAACL/EACL main và Findings 2025–2026 (ACL Anthology);
- GoEmotions raw (Apache-2.0);
- MELD test, EmoryNLP test, DailyDialog test (data mở);
- API công khai infini-gram (`api.infini-gram.io`).

## 1. Nguồn hạt giống

- **(c) Limitations:** trích được mục Limitations của 375/408 bài.
  - Đếm theo chủ đề: ngữ cảnh / đa lượt 44%, real-world 35%, văn hóa 32%, một dataset 32%, chỉ text 25%, chỉ tiếng Anh 23%, bất đồng annotator 16%, LLM-as-judge 6%, **nhiễm bẩn dữ liệu (contamination) 1,5% (6/408)**.
  - Phần lớn là giới hạn chung chung; chỉ có 23 câu dạng "open question" cụ thể.
- **(b) Mâu thuẫn và giả định đang gãy** trong tiêu đề và abstract: decodability ≠ steerability; lexical dominance của audio LLM; positivity của mô hình sau alignment; v.v.
- **(a) Đo trên hệ thống của mình:** infini-gram, probe OLMo.

## 2. Các hạt giống đã xét

| # | Hạt giống | Quyết định | Lý do (đã kiểm) |
|---|---|---|---|
| N1 | Cảm xúc trong giọng nói làm thay đổi hành vi (sycophancy, an toàn) của speech LLM | ĐÃ LOẠI (C4) | Đã có: 2510.16893 (safety theo cảm xúc người nói), 2607.26541 (jailbreak bằng prosody), StyleBreak 2511.10692, VoxSafeBench 2604.14548, MedVoiceBias 2511.06592, 2610.14124 (sycophancy qua giọng nói), ParaBridge 2606.10581, 2610.13550 |
| N2 | LLM "đánh bóng" văn bản xóa tín hiệu cảm xúc của người viết | ĐÃ LOẠI (C4) | 2611.38526 ("LLM Polishing as Dynamic Range Compression of Social Signals"); trong đó trích Sourati et al. 2026 (làm cùn classifier đặc điểm tác giả) và Abdulhai et al. 2026 (dịch từ vựng cảm xúc); 2608.15338; 2604.22142 |
| N3 | Audio LLM nhầm thanh điệu từ vựng (Trung, Thái, Việt) thành ngữ điệu cảm xúc | ĐÃ LOẠI (C8) | Mật độ bài thấp (arXiv: 1 kết quả), nhưng LISTEN (EACL 2026, abstract) cho thấy LALM đoán "neutral" khi chữ trung tính và gần mức ngẫu nhiên khi chỉ có cue phi ngôn ngữ, nên premise "ngữ điệu kích hoạt nhầm cảm xúc" có prior < 30%; dạng yếu chỉ lặp lại LISTEN |
| **N4** | **Benchmark cảm xúc dựng từ kịch bản TV đã nằm trong dữ liệu pretraining của LLM** | **Thẻ R10-C (chính)** | Mục 3 |
| N5 | Post-training dịch chuyển phân phối cảm nhận cảm xúc của LLM (dương tính hơn, hẹp hơn) | Thẻ phụ R10-D | Trùng một phần với Narrative Flattening (EMNLP 2026) và 2604.27345; mục 4 |
| N6 | Benchmark cảm xúc đa modality tiếng Việt | Cần user quyết | Chưa thấy benchmark speech hay video nào (arXiv: 7 kết quả, đều là text hoặc ABSA ảnh-text 2405.00543; HF: chỉ có text, và data TTS cảm xúc không có license). Cần công gán nhãn vượt giới hạn C5(d); mục 5 |

## 3. Thẻ R10-C: "Benchmark cảm xúc dựng từ TV đã nằm trong pretraining"

**Bằng chứng thăm dò [Sự thật, `explore/r10/expo_multi.py`]**

Mẫu ngẫu nhiên 150 câu test dài ≥ 12 từ mỗi bộ; tỉ lệ có số đếm nguyên văn > 0 trong corpus pretraining:

| Bộ (nguồn) | olmo-mix-1124 (OLMo-2) | dolma-v1.7 (OLMo) |
|---|---|---|
| MELD test (Friends) | **61%** (trung vị 5 lần) | **69%** |
| EmoryNLP test (Friends) | **77%** (trung vị 7) | **81%** |
| DailyDialog test (web luyện tiếng Anh) | 1% | 15% |
| GoEmotions (Reddit; tên người bị che bằng `[NAME]`) | 0% | 0% |

Thêm:
- Ngưỡng ≥ 8 từ, MELD: 60% (36/60).
- Đọc tài liệu chứa câu thoại MELD (`search_docs`, 4 tài liệu): đó là kịch bản Friends từ trang fan. Có tên nhân vật, các câu thoại trước **và sau**, cùng chú thích hành động trong ngoặc ("[Phone rings; Monica gets it]", "(Points at Chandler.)").
- Số đếm nguyên văn là cận dưới: câu MELD lấy từ phụ đề nên khác chính tả với kịch bản.

**C6 (insight):** cộng đồng đánh giá LLM và MLLM nhận dạng cảm xúc trên MELD, EmoryNLP, MUStARD như thể đó là dữ liệu chưa thấy. Chúng tôi cho thấy:
- 60–80% câu test đã có nguyên văn trong pretraining, kèm cả ngữ cảnh tương lai và chú thích sân khấu;
- [chưa đo] một phần thành tích ERC của LLM đến từ phơi nhiễm này.

**C1:**
- [Sự thật] 50/408 bài ACL-affect 2025–2026 dùng MELD, EmoryNLP hoặc MUStARD cùng LLM (đếm theo từ khóa trong full text).
- Chỉ 6/408 mục Limitations nhắc contamination.
- CSDL contamination công khai `hitz-zentroa/lm-contamination` (375 mục) không có bộ ERC nào; trong mảng cảm xúc chỉ có IMDB và SemEval-2014.
- Bài gần nhất trong affect, "Hard Emotion Test Evaluation Sets" (Findings NAACL 2025), xử lý cue từ vựng chứ không phải contamination.

**C2:**
- Task: ERC (MELD, EmoryNLP), sarcasm (MUStARD / MUStARD++: Friends, Big Bang Theory, …), có thể thêm MER đa modality trên MELD video.
- Model: open-data (OLMo-2; đếm phơi nhiễm chính xác) và closed-data (Llama, Qwen; dùng probe thuộc lòng).
- **Rủi ro C2:** MELD và EmoryNLP cùng nguồn Friends. Cần MUStARD và một bộ TV khác để đạt "≥ 2 nguồn".

**C3′:** đánh giá, kèm tài nguyên: nhãn mức phơi nhiễm cho từng câu, tập con "sạch", giao thức báo cáo. ACL area "Dialogue and Interactive Systems" hoặc "Sentiment Analysis…".

**C4 (novelty nhanh):**
- arXiv: `contaminat*|memoriz*|leakage × emotion|sentiment|ERC|MELD|GoEmotions` (40 kết quả, không có bài liên quan); `MELD|Friends × LLM × memoriz*|contaminat*|pretraining` (8, không có); `sitcom|TV show|Friends|Big Bang Theory × LLM × memoriz*|contaminat*` (0); `sarcasm|humor|ERC × contaminat*|memoriz*` (1, không liên quan).
- OpenAlex (từ 2023): 4 query, trang đầu không có bài nào về contamination của benchmark cảm xúc.
- *Miền khác, phải trích dẫn và so sánh:* Sainz et al. 2023; Golchin & Surdeanu 2023 (guided instruction); "Leak, Cheat, Repeat" 2024; Shi et al. 2024 (Min-K%); survey 2024–2025; Carlini et al. (trích xuất dữ liệu huấn luyện).
- Chưa làm: snowballing; đọc full text các bài ERC dùng LLM (InstructERC, …) xem có tự kiểm contamination không.

**C5:** MELD, EmoryNLP, DailyDialog mở (MELD L3 ở `datasets/access_log.md`; EmoryNLP và DailyDialog: test split đã tải). MUStARD: chưa kiểm L2. infini-gram: API công khai, HTTP 200.

**C7 (lợi thế riêng):** hạ tầng đo protocol và kiểm định có đăng ký trước; kinh nghiệm MELD và MER; GPU Kaggle đủ cho inference 7B. infini-gram cho đếm phơi nhiễm chính xác với OLMo, vì dữ liệu pretraining của OLMo là mở.

**C8 (cược hai chiều):**

| | Nội dung |
|---|---|
| P1: phơi nhiễm tồn tại | **Đã đo** (61–81% ở 2 bộ Friends, 2 corpus) |
| P2: phơi nhiễm làm tăng thành tích ERC của LLM | Chưa đo. Căn cứ ủng hộ: kịch bản gốc chứa ngữ cảnh tương lai và chú thích hành động. Căn cứ ngược: nhãn cảm xúc MELD không nằm trong kịch bản; **probe thuộc lòng (`memo_probe.py`, 60 cảnh MELD test, OLMo-2-1B Base, greedy 24 token): model không đọc tiếp được câu kế tiếp** (prefix chung trung bình 0,17 từ; 0/60 cảnh trùng ≥ 4 từ; token-F1 0,094), tức phơi nhiễm khoảng 5 lần chưa đủ để model 1B thuộc nguyên văn. Mức thuộc lòng của model 7–8B chưa đo. [Đánh giá] khoảng 35–45% |
| Dạng mạnh | Phơi nhiễm và mức thuộc lòng giải thích một phần đáng kể thành tích ERC của LLM; gán nhãn phơi nhiễm cho từng câu, đề xuất tập con sạch và giao thức; xếp hạng lại các LLM-ERC |
| Dạng yếu (P2 sai) | "Phơi nhiễm 60–80% nhưng không làm phồng thành tích cảm xúc, vì nhãn không học thuộc được" kèm tài nguyên đo phơi nhiễm. [Đánh giá] Mức short paper hoặc Findings; giá trị thấp hơn rõ rệt |

**Abstract nháp:**
1. Large language models are now routinely evaluated on conversational emotion benchmarks built from television scripts, such as MELD and EmoryNLP.
2. Using exact n-gram search over open pretraining corpora, we find that 61–81% of their test utterances occur verbatim in the pretraining data of OLMo-2, embedded in fan transcripts that also contain the future turns and bracketed stage directions.
3. We measure how this exposure relates to zero-shot and fine-tuned LLM performance with exposure-stratified evaluation, memorization probes and meaning-preserving perturbations that break verbatim recall.
4. [Result.]
5. We release per-utterance exposure annotations and clean subsets, and recommend exposure-aware reporting for affective benchmarks.

**Pilot quyết định (đề xuất, chưa đăng ký trước):**
- Model: OLMo-2-7B-Instruct (dữ liệu mở), Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct; zero-shot ERC với ngữ cảnh hội thoại chuẩn trên MELD test (2.610 câu) và EmoryNLP test.
- Biến phơi nhiễm: số đếm infini-gram (với OLMo) và điểm thuộc lòng câu kế tiếp (mọi model).
- Kiểm soát độ khó: lỗi của một encoder fine-tune trên MELD train, độ dài câu, nhãn.
- Can thiệp: đổi tên nhân vật và paraphrase giữ nghĩa (kiểm tay một mẫu). Đo hiệu chênh lệch kép: độ sụt accuracy trên câu bị phơi nhiễm so với câu sạch.
- Power: khoảng 60% câu MELD bị phơi nhiễm, nên mỗi nhóm có hàng nghìn câu; MDE của hiệu accuracy giữa hai nhóm khoảng 3–4 điểm (tính chính xác khi đăng ký trước).

## 4. Thẻ phụ R10-D: post-training dịch chuyển cảm nhận cảm xúc

**Thăm dò [Sự thật, `ge_stage_probe.py` + `ge_stage_analyze.py`]:**
- Setup: 300 comment GoEmotions có ≥ 3 người gán; OLMo-2-0425-1B ở 4 giai đoạn (Base, SFT, DPO, Instruct); cùng một prompt dạng completion; xác suất token đầu của 28 nhãn, chuẩn hóa lại.

| | Khối nhãn tích cực | Khối nhãn tiêu cực | Entropy (bit) | JSD với người | Top-1 = nhãn đa số | Số nhãn argmax hiệu dụng | Nhãn argmax nhiều nhất |
|---|---|---|---|---|---|---|---|
| Người | 0,38 | 0,23 | 1,25 | — | — | 14,3 | — |
| Base | 0,32 | 0,56 | 3,03 | 0,749 | 0,11 | 3,6 | disgust 196/300 |
| SFT | 0,48 | 0,28 | 2,98 | 0,696 | 0,22 | 4,7 | admiration 152 |
| DPO | 0,58 | 0,21 | 2,61 | 0,684 | 0,20 | 4,4 | admiration 183 |
| Instruct (RLVR) | 0,62 | 0,18 | 2,63 | 0,697 | 0,19 | 3,6 | admiration 208 |

- Đọc: qua các giai đoạn post-training, khối xác suất nhãn tích cực tăng đơn điệu và vượt mức của người (0,38).
- **Giới hạn của phép thăm dò:** model 1B quá yếu (top-1 khớp 11–22%); Base bị prior token chi phối ("disgust" 196/300); "neutral" gần như không được chọn ở mọi giai đoạn (người: 0,27), tức prompt hoặc cách tính token đầu có lệch. Chưa hiệu chỉnh prior kiểu content-free. → Chỉ là tín hiệu gợi ý.

**Tiền lệ (novelty nhanh):**
- Narrative Flattening (2026.emnlp-main.2433; đã đọc abstract): dùng đúng 4 checkpoint OLMo (Base, SFT, DPO, RLVR) và classifier GoEmotions, cho thấy post-training nén biến thiên cảm xúc trong văn bản *sinh ra*. Thiết kế trùng; đối tượng khác (sinh văn bản, không phải cảm nhận).
- 2604.27345 (đọc abstract và phần related work): LLM zero-shot nắm được nhãn nhưng không nắm được độ bất định cảm xúc của người trên GoEmotions; không so theo giai đoạn huấn luyện.
- 2611.08683: cảm xúc trong biểu diễn của model instruction-tuned bị nén về mức thô; không so theo giai đoạn huấn luyện.
- Query "positivity bias × LLM × emotion perception" trả về nhiều kết quả nhiễu; chưa kiểm xong.

**C8:** dạng mạnh: "alignment tạo thiên lệch dương tính trong *cảm nhận* cảm xúc, vượt mức của người, theo từng giai đoạn" (theme track). Dạng yếu: phần mở rộng nhỏ của Narrative Flattening. [Đánh giá] Novelty ở mức vừa, nên xếp sau R10-C. Bước kế tiếp nếu chọn: OLMo-2-7B (4 giai đoạn) trên Kaggle, hiệu chỉnh content-free, thêm một bộ data có nhãn từng người gán.

## 5. N6: benchmark cảm xúc đa modality tiếng Việt

- **[Sự thật]** arXiv `abs:Vietnamese AND abs:(emotion OR sentiment) AND abs:(speech OR audio OR multimodal OR video OR acoustic)`: 7 kết quả, không có benchmark cảm xúc speech hay video (gần nhất: 2405.00543, ABSA đa modality ảnh-text).
- HF:
  - `huyleit/vietnamese-social-emotion` (text, MIT);
  - `quangdung/emotion-tts-vietnamese` (gated auto, không ghi license);
  - `slexisvn/emotion-tts-vietnamese-sample` (1.200 câu TTS, không ghi license).
- Đây là khoảng trống tài nguyên thật (C3′: tài nguyên; ACL area "Language Diversity and NLP for Low-resourced Languages" hoặc "Multimodality"). Tiếng Việt có thanh điệu, nên tài nguyên này cũng là chỗ thử câu hỏi N3 trên dữ liệu thật.
- **Vướng C5:** cần thu clip (bản quyền: chỉ phát hành link và timestamp, hoặc tự ghi âm) và gán nhãn nhiều người (vài nghìn clip × ≥ 3 người), vượt giới hạn "≤ 2 ngày công" của C5(d). Chỉ mở khi user xác nhận có nhóm gán nhãn và chấp nhận công sức này.


## 6. Khuyến nghị của PI [Đánh giá]

1. **R10-C (contamination của benchmark cảm xúc dựng từ TV)** là hướng mới có bằng chứng tốt nhất. P1 đã đo (61–81%); mật độ bài trước gần như bằng 0 trong affect.
   - Điểm yếu: P2 chưa đo, và model 1B không thuộc nguyên văn câu thoại.
   - Bước tiếp theo (thăm dò, ≤ 2 GPU-giờ, chưa đăng ký trước): probe thuộc lòng và ERC zero-shot với OLMo-2-7B-Instruct trên MELD test, tách theo phơi nhiễm.
   - Nếu không thấy dấu hiệu thì dừng nhánh trước khi đầu tư thêm. Nếu thấy thì viết đăng ký trước cho pilot quyết định (mục 3).
2. **R10-D** để dự phòng: novelty ở mức vừa vì thiết kế OLMo theo giai đoạn đã có trong Narrative Flattening.
3. **N6 (tài nguyên tiếng Việt)** chỉ mở khi user có nhóm gán nhãn.
4. Đã loại 3 hạt giống (N1, N2 vì C4; N3 vì C8). Cả ba đều thuộc các vùng affect × LLM đã đông trong năm 2026. Bài học: ở mảng affect × LLM của ACL, mọi ý tưởng "hiển nhiên" đều đã có người làm. Hướng sống được nằm ở chỗ cần một công cụ đo mà ít người dùng (infini-gram, checkpoint theo giai đoạn) hoặc ở tài nguyên ít người có.

## 7. Thăm dò R10-C trên GPU (user đồng ý 2026-12-04; thăm dò theo §4.6 bước 5, ≤ 2 GPU-giờ, không đăng ký trước)

- Notebook `explore/r10/22_r10c_probe.ipynb`, script `explore/r10/r10c_probe.py`, phân tích `explore/r10/r10c_analyze.py`.
- **ERC zero-shot:** OLMo-2-1124-7B-Instruct, prefill, P(token đầu) của 7 nhãn MELD; tối đa 8 lượt ngữ cảnh trước câu đích. Ba điều kiện:
  - `orig`: tên nhân vật như trong MELD;
  - `anon`: mọi tên người nói và tên riêng nhắc trong câu đổi thành "Person A/B/…";
  - `cue`: `orig` thêm câu "This scene is from the TV show Friends, season S, episode E."
- **Thuộc lòng:** OLMo-2-1124-7B (base), đọc tiếp câu kế tiếp bằng greedy (1.004 câu đích ≥ 6 từ); thêm chỉ số trùng với ngữ cảnh để loại trường hợp chép lại câu trước.
- **Phơi nhiễm:** đếm nguyên văn bằng infini-gram trên olmo-mix-1124 cho cả 2.610 câu (`meld_exposure.py`). Nhóm *exposed* là câu ≥ 8 từ có số đếm ≥ 1; nhóm *clean* là câu ≥ 8 từ có số đếm 0.
- **Tương phản:**
  - exposed − clean, với nhóm clean chuẩn hóa theo phân bố (nhãn × độ dài) của nhóm exposed;
  - hiệu chênh lệch kép (orig − anon) và (cue − orig) giữa exposed và clean;
  - đo trên cả accuracy và P(nhãn đúng); CI bootstrap theo hội thoại.
- **Kiểm thử:**
  - test nội dung input (số câu, phân bố nhãn, thứ tự lượt, bản ẩn danh không còn tên 6 nhân vật chính, gợi ý chỉ có ở `cue`);
  - smoke trên CPU với OLMo-2-1B;
  - data giả cài hiệu ứng +15: đo được +16,2;
  - giả thuyết không: CI loại trừ 0 ở 2/32 lần; độ chệch +0,29 ± 0,17 (300 lần mô phỏng).
- **Power (từ mô phỏng):** SD của tương phản exposed − clean về accuracy khoảng 2,9 điểm, nên MDE khoảng 8 điểm. Thăm dò này chỉ bắt được hiệu ứng lớn; P(nhãn đúng) và hiệu chênh lệch kép ghép cặp trong cùng câu có phương sai thấp hơn.
- **Quy tắc go/no-go cho thăm dò (ghi trước khi có kết quả):** đi tiếp sang đăng ký trước một pilot quyết định khi có ít nhất một trong hai: (a) exposed − clean (orig, P(nhãn đúng)) > 0 với CI không chứa 0 và hiệu này giảm ở `anon`; (b) model 7B thuộc lòng rõ ở nhóm exposed (LCP ≥ 4 ở ≥ 10% câu exposed, so với clean). Nếu không có cả hai thì đóng R10-C.

## 8. Kết quả thăm dò R10-C (Kaggle, 2026-12-04) → R10-C ĐÃ LOẠI

Report: `explore/r10/r10c_report_2026-12-04.md`. Output theo từng câu: `explore/r10/r10c_out/`.

- **Phơi nhiễm:** 741/1.178 câu MELD test dài ≥ 8 từ (62,9%) có nguyên văn trong olmo-mix-1124.
- **(a) Phơi nhiễm không làm tăng điểm:**
  - exposed − clean, P(nhãn đúng): −1,43 [−5,30; +2,72];
  - exposed − clean, accuracy: −0,60 [−5,91; +4,76];
  - hiệu chênh lệch kép khi đổi tên nhân vật: +0,09 [−1,37; +1,38] (P(nhãn đúng));
  - hiệu chênh lệch kép khi thêm gợi ý Friends: +0,51 [−0,59; +1,47].
- **(b) Model 7B không thuộc kịch bản:** đọc tiếp câu kế tiếp trùng ≥ 4 từ ở 0,6% câu exposed so với 0,3% câu clean; prefix chung trung bình 0,21 so với 0,24 từ.
- **Theo quy tắc ghi trước (mục 7): cả (a) và (b) đều không đạt, nên đóng R10-C.**
- **Ghi chú mô tả (sau khi chạy):**
  - Model zero-shot yếu: accuracy 29,9, weighted F1 24,1; gần như không bao giờ đoán "neutral" (70/2.610, trong khi gold có 1.256).
  - (b) không phụ thuộc prompt: với khoảng 5 lần xuất hiện mỗi câu, model 7B không giữ được nguyên văn, nên kênh chính để phơi nhiễm giúp ích không có.
  - Model 13B/32B chưa thử; theo quy tắc dừng thì không theo tiếp.


## 9. Đính chính N6 (2026-12-04, đợt 11)
Kết luận "chưa thấy benchmark cảm xúc speech/video tiếng Việt" ở mục 2 và mục 5 **sai**, vì khi đó chỉ tra arXiv và HF. OpenAlex có: VESC corpus (LNCS 2026), VNEMOS (ICDV 2024), ViMER-Tri trimodal (RIVF 2025), hệ multimodal tiếng Việt (ATiGB 2026), arXiv 2026 về LLM cho SER tiếng Việt, EmoFedProto (EAI 2026). Chưa kiểm data nào trong số này có công khai không. Chi tiết ở `ideas/round11_directions_2026-12-04.md`.
