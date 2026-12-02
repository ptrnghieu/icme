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
