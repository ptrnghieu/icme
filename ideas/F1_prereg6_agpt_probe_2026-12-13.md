# Thăm dò 6 (2026-12-13): CONSTRUCT trên AffectGPT và AffectGPT-RL, bước 1 (không đọc nhãn)

Ghi trước khi có output của notebook 36. Thăm dò, không phải kết quả của bài; quyết định bước 2 dựa trên ngưỡng ghi ở đây.

- **Model:** AffectGPT (checkpoint `emercoarse_highlevelfilter4_outputhybird_bestsetup_bestfusion_lz`, epoch 60 = mặc định của code suy luận
  chính thức khi không chỉ định epoch; Hugging Face `MERChallenge/AffectGPT`) và AffectGPT-RL (Stage-2 epoch 60, như notebook 31). Cả hai
  chạy bằng code suy luận của bản phát hành AffectGPT-RL; AffectGPT dùng config Stage-1 (`arch: affectgpt`; checkpoint 412 tensor, 392 LoRA,
  cùng cấu trúc với checkpoint RL đã khớp 412/412).
- **Prompt và lấy mẫu:** prompt `ovlabel` chính thức của hai model; cách lấy mẫu chính thức (top-p 0,9, temperature 1); 16 câu trả lời mỗi clip,
  mỗi câu một lần gọi chính thức, seed = 1000 × chỉ số clip + chỉ số câu. Câu số 0 là câu trả lời đơn chính thức.
- **Thăm dò:** 48 clip OV-MERD+ (seed 0, như notebook 30–35); extractor chính thức; `v21_probe_stats.py` (không đọc nhãn tham chiếu).
  Giá trị tham chiếu Omni-7B (prompt mô tả, cùng script): 48 clip 18,8% clip mới, 3,25 nhóm wheel-1 khác nhau; đủ 532 clip 25,8%.
- **Ngưỡng cho bước 2 (cố định trước):** model nào có **tỉ lệ clip mới ≥ 10%** trên 48 clip thì được đăng ký trước và chạy đủ 532 clip
  (quyết định: CONSTRUCT − câu trả lời đơn của cùng model > 0, CI bootstrap theo clip). Dưới 10% thì dừng, ghi một câu vào Limitations.
- **Tái lập AffectGPT** (một câu trả lời, 532 clip): chỉ để kiểm cấu hình chạy đúng, đối chiếu 62,52 đã công bố; không chọn epoch theo điểm.
