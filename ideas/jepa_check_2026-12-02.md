# JEPA / world model cho affect: kiểm tra nhanh (2026-12-02, user hỏi)

**Mức đọc:** thu hoạch (tiêu đề + abstract qua OpenAlex). arXiv API trả 403 trong phiên này. Chưa đọc full text bài nào.

## Độ đông
OpenAlex `title.search:JEPA`: 533 bài, trong đó 456 bài năm 2026, 37 năm 2025, 15 năm 2024.
Bài JEPA có LeCun đứng tên, 2025–2026: V-JEPA 2 (2506.09985), V-JEPA 2.1, VL-JEPA (2512.10942), LLM-JEPA (2509.14252), Causal-JEPA (2602.11389), Gaussian Embeddings: How JEPAs Secretly Learn Your Data Density (2510.05949), Semantic Tube Prediction (2602.22617), Value-guided planning (2601.00844), …

## Tiền lệ trong affect (abstract)
| Bài | Làm gì |
|---|---|
| Emotion-JEPA (IEEE Access 2026, doi 10.1109/access.2026.3753538) | Thích nghi encoder kiểu V-JEPA2 trên video cảm xúc không nhãn bằng masked latent prediction, rồi fusion audio–text (AMHF) cho MER |
| AffectVerse (arXiv 2605.19950) | Qwen2.5-Omni + Emotion World Module: dự đoán representation video/audio tương lai (rollout nhiều bước), nén thành belief token, đưa vào LLM |
| EmWorld (ICML 2026) | Emotion world model cho DFER, suy luận Bayes trên trạng thái tiềm ẩn với hai thang thời gian |
| WETR (ICML 2026) | Góc nhìn world model, tinh chỉnh token cảm xúc không huấn luyện cho MER bằng MLLM |
| Large Emotional World Model (arXiv 2512.24149) | Dataset EWH 10.850 bộ chuyển trạng thái cảm xúc; dự báo cảm xúc tương lai rồi trạng thái thế giới |
| M³WME-Bench (arXiv 2611.02988) | Dự báo trạng thái tinh thần tương lai trong tương tác nhiều người, nhiều lượt |
| AV-JEPA (arXiv 2607.15295) | LeJEPA mở rộng sang audio-visual (không phải affect, nhưng là backbone sẵn có) |

## Đánh giá
- "Áp JEPA / world model vào MER" đã có ít nhất 4 tiền lệ trực tiếp trong 2026 (Emotion-JEPA, AffectVerse, EmWorld, WETR) → trượt C4 nếu đi theo hướng cơ chế.
- World model cảm xúc thường là dự báo trạng thái tương lai → chạm lõi của bài COLING 2027 (forecasting) → loại theo §9.
- Pretrain JEPA cần compute lớn; trên 2×T4 chỉ làm được với feature V-JEPA 2 đông cứng.
- Chỗ dùng hợp lệ duy nhất thấy được: V-JEPA 2 đông cứng làm một nhánh so sánh *biểu diễn* trong P19 (VEATIC là video câm, liên tục theo thời gian), chỉ khi P19 cho thấy MLLM không tái tạo được bất đồng của người. Đây là công cụ, không phải hướng mới.

## Vòng 2 (user đề xuất 3 gap: decoder-free fusion, missing modalities, temporal affective dynamics), OpenAlex, abstract

| Gap | Tìm thấy | Đánh giá |
|---|---|---|
| Decoder-free multimodal fusion | `abstract.search: JEPA + multimodal fusion` → 15 kết quả: AV-JEPA (2607.15295, LeJEPA audio-visual, không decoder/EMA/negative), Le MuMo JEPA (2603.24327, fusion token), Emotion-JEPA (fusion AMHF), TI-JEPA | Fusion trong MER vốn đã hầu hết không có decoder (contrastive, cross-attention). Phần JEPA thật sự thêm là mục tiêu pretrain SSL → cần pretrain (vượt 2×T4); bản "AV-JEPA trên data cảm xúc" có novelty thấp |
| Missing modalities | MMIN (ACL 2021, 2021.acl-long.203) đã dự đoán biểu diễn modality thiếu từ modality còn lại = dự đoán trong không gian ẩn; `title: missing modality + abstract: emotion`, từ 2025: 45 bài (MissBench 2603.09874, review EAAI 2026, TAFFC 2026, AAAI 2026, ACM MM 2025/2026, ICASSP 2026); MacJEPA (2610.08192) = JEPA cho modality thiếu theo thời gian (egocentric) | Đông nhất. "JEPA cho missing modality trong MER" gần như MMIN đổi tên |
| Temporal affective dynamics | AffectVerse (2605.19950, dự đoán biểu diễn tương lai trong Omni), EmWorld (ICML 2026), Video JEPA for FER (2025-10), LEWM (2512.24149), M³WME (2611.02988); continuous emotion: 86 tiêu đề từ 06/2025 (có cả bài về độ trễ của người chấm, Kalman từ review thưa) | Phần dự báo tương lai chạm bài COLING. Phần còn trống: quỹ đạo liên tục trong clip (VEATIC) với latent dự đoán, nhưng continuous VA là mảng cũ (AVEC/ABAW) |

**Đề xuất (nếu theo JEPA):** một premise test rẻ gắn với P19 — feature V-JEPA 2 đông cứng so với CLIP / Omni trên VEATIC_Psych: dự đoán trung bình và độ phân tán của người chấm theo đoạn. Chỉ khi V-JEPA 2 giữ được độ phân tán mà MLLM làm mất thì mới có câu chuyện theme track dựa trên bằng chứng.

## Vòng 3 (user đề xuất 5 gap cụ thể), OpenAlex, abstract

| # | Gap | Bằng chứng tìm được | Kết luận |
|---|---|---|---|
| 1 | Sụp đổ biểu diễn của lớp thiểu số khi pretrain JEPA trên data cảm xúc nhỏ, lệch | Không thấy bài JEPA + imbalance trong affect (17 kết quả JEPA + imbalanced/long-tailed, không bài nào về cảm xúc). Nhưng: Liu et al., ICLR 2022 (2110.05025) "off-the-shelf self-supervised representations are already more robust to class imbalance than supervised representations"; FocalGate (2026, doi 10.1145/3849493.3849515) xử lý "feature collapse in minority classes" cho MER (có giám sát) | Premise chưa được kiểm, và bằng chứng trực tiếp duy nhất đi ngược. Pretrain JEPA vượt 2×T4. Ưu tiên thấp |
| 2 | Conflict-aware JEPA (z_shared, z_conflict) | MISA (ACM MM 2020): không gian modality-invariant và modality-specific; G8 đã loại (C4) ngày 2026-11-21 (DiffEmo, UMC, DCR, MiD-ERC). Không thấy JEPA + sarcasm/conflict | Lõi (tách phần chung/riêng, phát hiện xung đột) đã có trong affect; khung JEPA không đổi cặp (nguyên nhân, cách sửa) → trượt C4 |
| 3 | Distributional JEPA khớp phân phối nhãn của người | JEPA xác suất ngoài affect: Var-JEPA (ICML 2026), "Multimodal Futures and Calibrated Uncertainty in JEPA Predictors" (Zenodo 2026), 2611.34830 (epistemic uncertainty JEPA vs RSSM). Phân phối nhãn cảm xúc: SHALA-LLM, AmbER², … (acl_claim_map.md) | Câu hỏi lõi trùng G-a/G-b (P19). Lưu ý khái niệm: bất định của predictor JEPA là về embedding bị che/tương lai, không phải bất đồng giữa người quan sát. Giữ có điều kiện: kiểm bằng P19 + nhánh V-JEPA 2 (P19b) |
| 4 | Affective cost module / conversational affective world model | Dự báo cảm xúc người dùng ở lượt t+1, t+2 = lõi bài COLING (forecasting, Hi-EF); LEWM (2512.24149), M³WME (2611.02988) | Loại theo §9 (trùng bài COLING) |
| 5 | Concept-bottleneck JEPA cho giải thích | CBM cho SER (2609.39453), CBM chẩn đoán đóng góp modality trong affective computing (CCIS 2026) | Lõi đã có trong affect; "embedding trừu tượng khó giải thích" đúng với mọi encoder, không riêng JEPA → trượt C4 |

## Vòng 4 (user đề xuất 3 góc "động lực học" để trả lời câu hỏi "vì sao phải JEPA")

| Góc | Bằng chứng | Kết luận |
|---|---|---|
| 1. Quỹ đạo trạng thái cảm xúc trong latent | AffectVerse (2605.19950), EmWorld (ICML 2026) đã làm; theo lượt lời = forecasting (bài COLING). Phần còn lại: quỹ đạo liên tục trong clip | Góc duy nhất có claim riêng của JEPA kiểm được: so V-JEPA 2 với VideoMAE (tái tạo, cùng cỡ ViT-L) và CLIP theo frame, cùng head thời gian, trên VEATIC. **Rủi ro C2:** VEATIC là bộ video VA liên tục duy nhất ta có (Aff-Wild2, SEWA, RECOLA không có) |
| 2. Counterfactual / what-if trong latent | Trong MSA: "Counterfactual Reasoning for Out-of-distribution Multimodal Sentiment Analysis" (ACM MM 2022, 98 trích dẫn), 18 tiêu đề counterfactual + MSA/MER. JEPA counterfactual ngoài affect: 2611.24778 (có LeCun) | Nhận dạng cảm xúc không có "action"; can thiệp = sửa một modality, làm được với mọi model bằng nhiễu input (P9 đã làm). Ưu thế riêng của JEPA chưa có cơ sở |
| 3. Ablation / negative test vào giả thuyết JEPA | — | Là yêu cầu thiết kế bắt buộc, không phải đóng góp. Bài dựng trên nó = bài phân tích → trượt C3 |

## Vòng 5 (4 ý tiếp theo của user), OpenAlex + repo vjepa2

| Ý | Bằng chứng | Kết luận |
|---|---|---|
| 1. Quán tính và chuyển pha (sai số dự đoán latent tăng vọt = điểm đổi cảm xúc) | Quán tính cảm xúc là khái niệm vững trong tâm lý học (Kuppens et al., Psychological Science 2010, 867 trích dẫn); đã vào affective computing: EII-SCL (Interspeech 2026, ERC), MF-EDM (Interspeech 2026), InertiaMPDD (arXiv 2026-11). Sai số dự đoán làm ranh giới sự kiện là cơ chế đã có ở video (CoSeg, TNNLS 2023; "Predictive event segmentation", 2023). Chưa thấy bài dùng sai số dự đoán latent kiểu JEPA để định vị điểm đổi cảm xúc trên rating liên tục | Kiểm được trên VEATIC. Phải đóng khung là **phát hiện đồng thời**, không phải đoán trước (đoán trước = forecasting, gần bài COLING). Đối chứng bắt buộc: cắt cảnh và chuyển động camera (VEATIC có clip phim), VideoMAE, sai khác feature CLIP. Rủi ro C2: chỉ VEATIC có rating liên tục |
| 2. Giới hạn nén của JEPA với vi tín hiệu cảm xúc | Cần data vi biểu cảm (CASME II, SAMM: cần EULA, không có trong danh sách của user) | Bài phân tích → trượt C3; data → trượt C5. Chỉ dùng làm một mục phân tích |
| 3. Dyadic affective world model (s_t, a_t) → s_{t+1} | Đúng bài toán của Hi-EF (dự báo cảm xúc trong tương tác hai người), dataset của bài COLING | Loại theo §9 |
| 4. Độ phân tán quỹ đạo latent ↔ bất đồng của người | Cùng câu hỏi với G-b; khác ở thước đo (latent thay vì xác suất token). V-JEPA 2 công bố cả encoder và predictor: `torch.hub` trả về `(encoder, predictor)` (`src/hub/backbones.py`), license MIT, `vitl.pt` 5,13 GB (HTTP 200) | Kiểm được trên VEATIC và CREMA-D/AFFEC (đủ 2 dataset). Predictor là tất định → độ phân tán lấy qua nhiều mask/cửa sổ ngữ cảnh |

**Đề xuất:** gộp ý 1 và 4 thành một premise test (P20) dùng V-JEPA 2 ViT-L (encoder + predictor) đông cứng, chung bước trích feature với P19b.
