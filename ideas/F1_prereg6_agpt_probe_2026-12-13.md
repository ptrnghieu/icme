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

## Kết quả lượt 1 (notebook 36, commit d9fbeba) và amendment A1
- **AffectGPT-RL:** 2,1% clip mới (Omni-7B cùng 48 clip: 18,8%), 33,3% clip có 16 câu trả lời giống hệt nhau ở cấp nhóm, 2,12 nhóm wheel-1
  khác nhau (Omni-7B 3,25) → **dưới ngưỡng 10%: dừng**, không chạy bước 2. GRPO làm đám đông gần như sụp về một câu trả lời.
- **AffectGPT lượt 1 KHÔNG HỢP LỆ:** checkpoint `emercoarse…` epoch 60 chỉ khớp 410/412 tensor với config Stage-1 (thừa `video_llama_proj`,
  nên một phép chiếu của model giữ trọng số khởi tạo); tái lập một câu trả lời 53,74 [51,04; 56,58] so với 62,52 công bố. Không dùng các số
  thăm dò của lượt này.
- **Amendment A1 (trước lượt 2):** AffectGPT dùng checkpoint `mercaptionplus_outputhybird_bestsetup_bestfusion_face_lz` (MER-Caption+, ảnh mặt;
  cùng họ config với Stage-1 của AffectGPT-RL). Repo chỉ phát hành epoch 35 cho config này, nên không có bước chọn epoch. Kiểm cục bộ: 20/20
  tensor ngoài LLM khớp model Stage-1. Script giờ đòi khớp đủ mọi tensor (`len(hit) == len(sd)`). Ngưỡng 10% và quy tắc bước 2 không đổi;
  bước 2 chỉ mở nếu tái lập một câu trả lời nằm gần 62,52 (CI chứa 62,52).

## Kết quả lượt 2 (amendment A1; `explore/ovmer/v21_report_probe_run2_2026-12-14.md`)
AffectGPT MER-Caption+ face epoch 35, khớp 412/412: 33,3% clip mới (đạt ngưỡng 10%), nhưng tái lập một câu trả lời 59,86 [57,22; 62,46]
không chứa 62,52 (thiếu 0,06) → theo điều kiện A1, **không mở bước 2**. Không nới điều kiện sau khi thấy kết quả.

## Amendment A2 (2026-12-14, user chọn; ghi trước output của notebook 37) — mô tả, sau khi đã thấy dữ liệu
User chọn chạy bước 2 cho AffectGPT dù điều kiện tái lập của A1 không đạt (59,86 [57,22; 62,46] so với 62,52). Vì quyết định này được đưa ra
**sau khi** thấy kết quả lượt 2, phần này chỉ là **mô tả**, đặt ở phụ lục, không có cổng quyết định và không dùng làm claim chính.
- Notebook 37: AffectGPT MER-Caption+ face epoch 35, 16 câu trả lời trên đủ 532 clip OV-MERD+, cùng code, prompt và cách lấy mẫu như lượt 2;
  seed = 1000 × chỉ số clip + chỉ số câu (câu số 0 cùng cấu hình với lượt tái lập).
- Báo cáo (chấm một lần): EW-F của câu trả lời đơn (câu số 0), MBR trên 16 câu, CONSTRUCT (N = 16, K = 12, M = 6, β = 1); hiệu CONSTRUCT −
  câu đơn và CONSTRUCT − MBR với CI bootstrap cặp theo clip (2.000 lần, seed 7); số từ mỗi dự đoán.
- Cách viết trong bài: so sánh trong cùng pipeline của mình, ghi rõ câu trả lời đơn tái lập được 59,86 (thấp hơn 62,52 công bố) và lý do có thể
  (float16, chia 2 GPU, lấy mẫu ngẫu nhiên); không so CONSTRUCT với 62,52.

## Kết quả A2 (2026-12-14; `explore/ovmer/v22_report_agpt_construct_2026-12-14.md`), mô tả
Câu đơn 59,86; MBR 65,60; CONSTRUCT 66,03 [63,59; 68,33]. CONSTRUCT − câu đơn +6,17 [+4,33; +8,03]; CONSTRUCT − MBR +0,43 [−0,13; +0,92].
16 lần chạy một câu trả lời: trung bình 60,63, SD 0,74, cao nhất 61,88 (< 62,52) → nhiễu lấy mẫu cộng chọn lần tốt nhất không giải thích hết khoảng lệch.
