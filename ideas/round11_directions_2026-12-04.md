# Đợt 11: tìm hướng ở vùng speech/multimodal mới nổi (2026-12-04)

Bối cảnh: R10-C đã đóng (thăm dò âm tính). User yêu cầu "tìm hướng khác". Đợt này đổi nguồn hạt giống sang các vùng con 6–18 tháng tuổi về speech/multimodal, nơi cách đánh giá chưa ổn định. Novelty ở mức nhanh: query arXiv/OpenAlex và đọc abstract.

| # | Vùng | Mật độ / tiền lệ đã kiểm | Quyết định |
|---|---|---|---|
| S1 | Đánh giá speech emotion captioning | Khoảng 8 bài (SECap 2312.10381, AlignCap 2410.19134, AffectSpeech 2604.04160, EmoTransCap 2604.26417, …). Phần đánh giá đã có người sửa: EmoSURA (2603.09820, abstract) tách caption thành "Atomic Perceptual Units" và xác minh dựa trên audio, kèm benchmark SURABench; Style over Substance (2607.18508) kiểm toán EmoPrefer | ĐÃ LOẠI (C4) |
| S2 | Đánh giá cảm xúc của TTS bằng SER | "On the Emotion Understanding of Synthesized Speech" (2026.acl-long.372, abstract): SER không tổng quát hóa sang giọng tổng hợp, speech LLM suy cảm xúc từ chữ. VoiceMOS Challenge 2026 Track 2 có emotion-similarity MOS; UTMOST (2612.00824) | ĐÃ LOẠI (C4) |
| S3 | Cảm xúc theo thời gian, video dài, streaming với MLLM | Valence/arousal liên tục bằng MLLM: 2 kết quả arXiv. Nhưng streaming và video dài đã đông trong năm 2026: EmoS (2605.08847, ACL 2026), LongEmo (2609.40079), 2607.10238, 2611.01943, "Emotion Understanding in Streaming Video" (EMNLP 2026). Riêng VEATIC chưa ai dùng với MLLM, nhưng câu hỏi trùng P19 (G-a) | ĐÃ LOẠI (C4 cho phần streaming; phần VEATIC thuộc P19) |
| S4 | Cảm xúc cảm nhận so với cảm xúc trải nghiệm (perceived vs felt) với MLLM | E³mo-Bench (2608.10796) đã làm cảm xúc biểu đạt so với cảm xúc gợi lên cho MLLM; EmoGenie (2610.18455) làm cho T2I | ĐÃ LOẠI (C4) |
| — | **Đính chính N6 (đợt 10)** | OpenAlex: VESC corpus (LNCS 2026), VNEMOS (ICDV 2024), ViMER-Tri trimodal (RIVF 2025), hệ multimodal tiếng Việt (ATiGB 2026), "Human-Guided Reasoning with LLMs for Vietnamese SER" (arXiv 2026), EmoFedProto (EAI 2026), đánh giá SER tiếng Việt với silver label (LNCS 2026). Kết luận "chưa có benchmark speech/video tiếng Việt" ở đợt 10 **sai**: khi đó chỉ tra arXiv và HF. Chưa kiểm data nào trong số này có công khai không | N6 không còn là ô trống rõ ràng |

## Đánh giá của PI
- Qua đợt 10 và 11, 9/9 vùng "LLM/MLLM × một task cảm xúc" kiểm nhanh đều đã có bài 2026 (trừ R10-C, có ô trống nhưng thăm dò âm tính). Nhịp công bố năm 2026 lấp các vùng này trong vài tháng.
- Hướng sống được cần một thứ người khác không dễ có: (i) bằng chứng đo được trên hệ thống của mình (R9-1 có tín hiệu mạnh nhất: output hằng số vượt 15/19 MLLM); (ii) data hay tài nguyên riêng; (iii) công cụ đo ít người dùng (infini-gram, checkpoint theo giai đoạn: R10-D).
- Đề xuất thay vì tiếp tục quét rộng: chọn một trong ba chiến lược ở báo cáo gửi user.
