# Đợt 12, thẻ hướng R12-H: đồng nhất hóa biểu đạt cảm xúc trong TTS dựa trên LLM (2026-12-04)

Trạng thái: **thẻ hướng** (§4.6 bước 3); novelty nhanh qua arXiv và OpenAlex; chưa chạy thăm dò.

## Ý tưởng
- **C6 (insight):** emotional TTS hiện đại (dựa trên LLM: CosyVoice2, IndexTTS2, …) được đánh giá bằng độ nhận ra cảm xúc (SER accuracy, emotion similarity, MOS). Chúng tôi kiểm tra giả thuyết: các model này biểu đạt mỗi cảm xúc bằng **một khuôn hẹp** (prototype), hẹp hơn hẳn sự đa dạng của người thật (ví dụ giận lạnh và giận nóng). Các metric hiện tại không đo được điều này, thậm chí còn thưởng cho nó.
- **Theme track ACL 2027:** "Homogenization and knowledge collapse in LLMs", áp dụng cho kênh biểu đạt cảm xúc bằng giọng nói.
- **Hệ quả cần đo thêm (dạng mạnh):** giọng tổng hợp đang được dùng để tăng cường data cho SER (2301.03751; 2309.10294). Nếu giọng tổng hợp bị đồng nhất hóa, SER học từ nó sẽ kém trên các cách biểu đạt không điển hình của người.

## Bằng chứng gap (C1) và novelty nhanh (C4)
- **arXiv:** query `emotional/expressive TTS × diversity|variability|homogen*|stereotyp*|prototyp*|one-to-many` (40 kết quả) và `generat*|synthes* × emotion × homogeniz*|stereotyp*|prototypical|less diverse` (22, nhiễu). Chỉ có các bài phương pháp tăng khả năng điều khiển hay đa dạng prosody (2305.16749, 2409.16681, EmoSphere, …). **Không thấy bài nào đo độ đa dạng trong cùng một cảm xúc của TTS so với người thật.**
- **OpenAlex (từ 2023), 4 query:** trang đầu không có bài nào như vậy. Có "Position: Towards Responsible Evaluation for Text-to-Speech" (2026), chưa đọc.
- **Gần nhất về đánh giá cảm xúc TTS:** 2026.acl-long.372 (SER không tổng quát hóa sang giọng tổng hợp); VoiceMOS 2026 Track 2 / UTMOST (MOS cảm xúc). Cả hai đo *độ đúng* cảm xúc, không đo *độ đa dạng*.
- **Miền khác:** Narrative Flattening (EMNLP 2026) đo việc post-training nén biến thiên cảm xúc trong văn bản; metric precision/recall cho model sinh (Kynkäänniemi et al. 2019).
- **Chưa làm:** đọc full text các bài trên, snowballing, kiểm Interspeech và ICASSP 2025–2026.

## Data và model (C5)
- **Người thật (L3 cục bộ):** CREMA-D có 7.442 file wav, 91 diễn viên, 12 câu, 6 cảm xúc (ANG, DIS, FEA, HAP, NEU, SAD), mỗi cảm xúc 1.271 câu, NEU 1.087 (đã đếm). Cùng câu nói, cùng cảm xúc, nhiều người, nên là chuẩn đối chứng tự nhiên cho độ đa dạng.
- **Thêm (chưa kiểm L2):** RAVDESS audio (24 diễn viên, 2 câu, 8 cảm xúc, 2 cường độ); ESD (tiếng Anh và tiếng Trung, có form license).
- **TTS mở** (HF API trả 200, 2026-12-04): `FunAudioLLM/CosyVoice2-0.5B` (instruct có cảm xúc), `IndexTeam/IndexTTS-2` (vector cảm xúc), `parler-tts/parler-tts-mini-v1` / `-large-v1` (điều khiển bằng mô tả). Bộ chấm: `emotion2vec/emotion2vec_plus_base`.

## Thiết kế thăm dò (≤ 2 GPU-giờ Kaggle, chưa đăng ký trước)
- **Sinh giọng:** với mỗi TTS, sinh 12 câu CREMA-D × 6 cảm xúc × 8 giọng. Giọng lấy từ câu NEU của 8 diễn viên CREMA-D, được giữ ra ngoài phép so sánh. Tổng khoảng 576 câu mỗi model.
- **Đo:**
  1. Cảm xúc có nhận ra được không (emotion2vec), để loại trường hợp "đa dạng thấp vì không biểu đạt gì".
  2. Độ phân tán trong cùng một cảm xúc, sau khi chuẩn hóa theo người nói: trong không gian prosody (F0 trung bình và khoảng, năng lượng, tốc độ nói, spectral tilt) và trong không gian emotion2vec. So với người thật, bootstrap trên các tập 8 diễn viên.
  3. Độ phủ: tỉ lệ câu người thật có hàng xóm tổng hợp gần (recall kiểu Kynkäänniemi).
- **Go nếu:** ở ≥ 1 TTS có cảm xúc nhận ra được (accuracy gần mức của người), độ phân tán trong cùng cảm xúc thấp hơn người, với CI không chứa 0, ở cả hai không gian.

## Cược hai chiều (C8)
| | Nội dung |
|---|---|
| Premise | TTS dựa trên LLM có độ đa dạng trong cùng cảm xúc thấp hơn người thật. [Đánh giá] khoảng 60–70%: sinh có điều kiện theo nhãn thường dồn về mode; nhưng lấy mẫu có nhiệt độ và clone từ nhiều giọng sẽ thêm đa dạng |
| Dạng mạnh | Đo được đồng nhất hóa ở ≥ 2 TTS × ≥ 2 corpus. Metric độ phủ đề xuất cho thấy các metric hiện tại thưởng cho khuôn hẹp. SER học từ giọng tổng hợp kém trên câu người không điển hình. Bài theme track ACL |
| Dạng yếu | TTS đã đủ đa dạng: kết quả âm, giá trị thấp. Không mở tiếp |
| Phản biện mạnh nhất | "Độ đa dạng thấp do số giọng ít hoặc do cấu hình lấy mẫu" → đối chứng: cùng số người nói ở cả hai phía, quét nhiệt độ, chuẩn hóa theo người nói |

**C3′:** loại đóng góp đánh giá/phân tích, kèm một metric. Venue: ACL theme track; phương án thay thế là Interspeech hoặc ICASSP.

**C7 (lợi thế riêng):** CREMA-D đã ở L3 cục bộ; hạ tầng đo và kiểm định đã có; GPU Kaggle. **Điểm yếu:** nhóm không phải nhóm làm TTS, nên phần đề xuất cải thiện TTS sẽ mỏng; đóng góp chính là đo lường.

## Thăm dò CPU (user đồng ý 2026-12-04): thiết lập và quy tắc go/no-go, ghi TRƯỚC khi có kết quả

- **Sinh giọng:** CosyVoice2-0.5B (repo `FunAudioLLM/CosyVoice` commit 074ca6d; weights HF), chế độ `inference_instruct2`, chỉ dẫn cảm xúc tiếng Trung ("请用{开心/伤心/生气/害怕/厌恶/平静}的语气说这句话").
  - Giọng mẫu (prompt) là câu NEU của **một câu khác** câu đích, lấy từ 8 diễn viên CREMA-D (4 nam: 1001, 1005, 1011, 1014; 4 nữ: 1002, 1003, 1004, 1006). 8 diễn viên này bị loại khỏi phía người.
  - 12 câu × 6 cảm xúc × 8 giọng = 576 câu. Script: `explore/r12/r12_gen_cosyvoice.py`.
- **Smoke (QA):** 6/6 câu được Whisper base.en đọc lại đúng ("It's 11 o'clock"); F0 và năng lượng khác nhau theo cảm xúc; giọng tổng hợp to hơn người khoảng 10 dB, nên chuẩn hóa peak và chuẩn hóa theo người nói.
- **Audio người:** 7.442 wav CREMA-D tải qua Git LFS của GitHub, khớp kích thước con trỏ 7.442/7.442. Bản clone cục bộ trước đó chỉ có con trỏ LFS.
- **Đặc trưng** (`r12_features.py`):
  - prosody 8 chiều: F0 trung vị và IQR theo semitone, tỉ lệ khung có tiếng, RMS dB trung bình và độ lệch, tốc độ nói, HNR, spectral centroid;
  - embedding WavLM-base-plus lớp 6 và lớp 12 (mean-pool).
- **Phân tích** (`r12_analyze.py`):
  - 11 câu (bỏ IEO vì có nhiều mức cường độ);
  - z-score theo người nói; với WavLM, PCA 32 chiều fit trên data người, không whitening;
  - D(e) = trung bình khoảng cách từng cặp giữa 8 người nói cùng câu và cùng cảm xúc;
  - phía người: 500 tập ngẫu nhiên gồm 4 nam và 4 nữ từ 83 diễn viên còn lại;
  - độ nhận ra cảm xúc: logistic regression huấn luyện trên người (CV 5 fold theo diễn viên), áp sang giọng tổng hợp.
- **Kiểm thử:** data giả có độ phân tán của phía tổng hợp bằng 0,4 lần phía người cho tỉ lệ đo được 0,70 ở cả 3 không gian; data giả không có hiệu ứng cho tỉ lệ 0,99.
- **Quy tắc go/no-go:**
  - **GO** (viết đăng ký trước cho pilot quyết định với ≥ 2 TTS và ≥ 2 corpus) khi đạt đồng thời:
    - (i) độ nhận ra cảm xúc của giọng tổng hợp ≥ độ nhận ra của người (CV) trừ 10 điểm, để loại trường hợp "không biểu đạt";
    - (ii) tỉ lệ D tổng hợp / D người, trung bình 5 cảm xúc không trung tính, ≤ 0,85 ở prosody **và** ở ít nhất một không gian WavLM;
    - (iii) ở prosody, D tổng hợp thấp hơn phân vị 2,5% của phía người ở ≥ 3/5 cảm xúc không trung tính.
  - Thiếu bất kỳ điều nào thì **đóng R12-H**.

## Kết quả thăm dò (2026-12-04) → R12-H ĐÃ LOẠI
Report: `explore/r12/r12_report_2026-12-04.md`.

- (i) Độ nhận ra cảm xúc của giọng tổng hợp là 37,9, trong khi người đạt 77,9 → không đạt (ngưỡng ≥ 67,9).
- (ii) Tỉ lệ độ phân tán tổng hợp/người ở prosody là 1,03 → không đạt (WavLM: 0,64 và 0,69).
- (iii) Ở prosody, 0/5 cảm xúc có độ phân tán tổng hợp thấp hơn phân vị 2,5% của người → không đạt.
- **Ghi chú mô tả:**
  - Phân tán WavLM của giọng tổng hợp thấp cả ở NEU (0,75), nên đó là độ biến thiên âm học thấp nói chung của giọng tổng hợp, không phải hẹp riêng theo cảm xúc.
  - Ở prosody, giọng tổng hợp đa dạng bằng hoặc hơn người.
  - CosyVoice2 với chỉ dẫn cảm xúc tiếng Trung trên câu tiếng Anh biểu đạt cảm xúc yếu theo classifier học trên người. Một phần có thể do classifier không chuyển được sang giọng tổng hợp (2026.acl-long.372).
- Theo quy tắc đã ghi trước: đóng, không thử biến thể (IndexTTS2, chỉ dẫn tiếng Anh).
