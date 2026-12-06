# F1: config đóng băng cho mọi kết quả trong bài (user duyệt 2026-12-06)

Mọi lượt chạy và mọi bảng của bài dùng config này. Muốn đổi thì phải ghi thành amendment trong file này, kèm ngày và lý do, trước khi chạy.
Nguồn kết quả: `ideas/F1_vllm_prereg_2026-12-05.md` (đăng ký trước, amendment 1, addendum 1); `explore/ovmer/v2_report_2026-12-06.md`; `explore/ovmer/v3_report_2026-12-06.md`.

## 1. Pipeline
| Thành phần | Giá trị | Code |
|---|---|---|
| Backbone chính | Qwen2.5-Omni-3B (thinker), fp16 | `v1_vllm_omni.py --model Qwen/Qwen2.5-Omni-3B` |
| Backbone thứ hai | Qwen2.5-Omni-7B, cùng pipeline (tensor parallel 2 × T4; chưa smoke) | như trên |
| Engine | vLLM 0.34.0, enforce_eager, max_model_len 16.384, max_num_seqs 64, gpu_memory_utilization 0,90 | `v1_vllm_omni.py` |
| Input | Frame mặc định của qwen-omni-utils 0.0.9 (bộ đọc torchcodec, lùi về decord nếu không chạy được); audio của video (ffmpeg → 16 kHz); system prompt chính thức; phụ đề tiếng Anh | `v1_vllm_omni.build` |
| Prompt | Mô tả chính thức `PROMPT_OFFICIAL` (`p13_mbr.py`), tối đa 512 token mới | |
| Lấy mẫu | S2: temperature 1,0, min_p 0,05, không top-p, không top-k; N = 16 trong một request (seed 1000); thêm 1 request greedy; dừng ở `<\|im_end\|>` / `<\|endoftext\|>` | |
| Trích nhãn | Extractor chính thức Qwen2.5-7B-Instruct fp16, chế độ X0 (temperature 0,7, top_p 0,8, repetition_penalty 1,05, seed 0), luật cắt "turn", vLLM tensor parallel 2 | `t1_extract.py --mode official` |
| Parse | `p13_mbr.parse` | |

## 2. Phương pháp chính: U0
CONSTRUCT với utility EW-F theo nhóm, tính trung bình trên 16 mẫu:
- ứng viên là 12 nhãn trong từ vựng wheel có tần suất cao nhất;
- tối đa 6 nhãn, chọn tham lam theo utility;
- không map OOV (O0), không trọng số (W0), không VF.

Code: `t4_score.decode_all(..., "U0", {})`, tương đương `t3_score.construct_cell` với tham số mặc định. Đây là dòng A5 trong `v2_score.py` và `v3_analysis.py`.

## 3. Các dòng báo cáo
| Vai trò | Dòng | Ghi chú |
|---|---|---|
| Phương pháp | **U0** | |
| Baseline bắt buộc | GREEDY (mô tả greedy → extractor), TOPK, VOTE (đa số 16 mẫu), MBR (chọn mẫu hoặc greedy có utility kỳ vọng cao nhất), USC (cấu hình chốt sau khi đọc 2512.20938), vote đã hiệu chỉnh (k chọn trên k_cal clip có nhãn) | `p13_mbr.decode`, `v3_analysis.py` |
| Ablation, chỉ dùng dữ liệu 3B đã có | M = U2m3 + VF(0,1) (tune trên dev); U0 + VF; U2m2; F_β (β 0,5–3,0); sinh trực tiếp (D-U0, D-U2m3, D-GREEDY) | `v2_score.py`, `v3_analysis.py` |

## 4. Metric và thống kê
- EW-F level-1, metric corpus chính thức (`ew_metric.EW.corpus`, mapping `AffectGPT-RL/emotion_wheel/wheel_mapping.npz`).
- Báo kèm P, R, số nhãn trung bình mỗi tập, và S − S_perm (20 hoán vị dự đoán giữa các clip, seed 11).
- So sánh: bootstrap ghép cặp theo clip, 2.000 lượt, seed 7, CI 95% theo phân vị.
- Một clip chỉ được chấm khi có đủ 16 mẫu. Báo số clip được chấm trên tổng số.

## 5. Tập dữ liệu
| Tập | Clip | Vai trò | Nhãn GT / clip |
|---|---|---|---|
| MER2025-FG | 1.000 | dev | 6,23 |
| OV-MERD+ | 532 | test | 3,84 |
| EmoS-MELD-2 | 1.931 / 1.932 | test | 1,31 |

- EmoS-MELD-2 thiếu clip `meld:344_15`: prompt 16.527 token > 16.384.
- EmoS-MELD-2 được lập bằng `v2_emos_split.py`, repo EmoS ghim ở commit 4fd2d8c.

## 6. Những gì KHÔNG chạy nữa ở các lượt mới
- **Kiểm chứng P(yes) (VF):** tác dụng gần 0 (U0 + VF − U0: −0,07 / −0,09 / 0,00). Giữ làm ablation từ dữ liệu 3B đã có.
- **Sinh trực tiếp danh sách nhãn:** T9v không đạt trên dev (−2,85 [−3,89; −1,83]). Giữ làm ablation từ dữ liệu 3B đã có.

## 7. Trạng thái dữ liệu
- Omni-3B, cả ba tập: đã đủ theo config này. Không chạy lại.
- Omni-7B: chưa có. Cần smoke tensor parallel rồi chạy sinh mô tả + trích nhãn.
- USC: chưa có. Cấu hình chốt sau khi đọc full text 2512.20938.

## Amendment
**A1 (2026-12-06, trước mọi lượt chạy USC): cấu hình USC.**
- Căn cứ: 2512.20938 (đọc full text) không ghi số ứng viên, prompt hay nhiệt độ của USC, và không có code. Vì vậy USC làm theo bài gốc 2311.17311 (đọc full text; prompt ở Hình 6–7).
- Ứng viên: 16 mô tả đã lấy mẫu (S2), đánh số Response 0..15 theo thứ tự lưu, không gồm greedy. Bài gốc chọn trong tập mẫu; 16 nằm trong dải bài gốc đã thử.
- Đầu ra của USC = danh sách nhãn đã trích (X0) của mô tả được chọn. Không cần trích nhãn thêm.
- Prompt nguyên văn bài gốc: "I have generated the following responses to the question: {Q}" rồi "Response i: {mô tả}" (mỗi mô tả một đoạn), rồi "Evaluate these responses. Select the most consistent response based on majority consensus. Start your answer with "The most consistent response is Response X" (without quotes)."
- Hai biến thể, cả hai đều là dòng bắt buộc:
  - **USC-self:** chính backbone sinh mẫu (Omni-3B; Omni-7B ở lượt 7B) chọn, với cùng video, audio, system prompt như lúc sinh. {Q} = prompt mô tả chính thức đã điền phụ đề. Giống bài gốc: cùng một model sinh và chọn.
  - **USC-text:** Qwen2.5-7B-Instruct (model extractor) chọn, chỉ có văn bản. {Q} như trên. Giống 2512.20938: USC đặt ở LLM văn bản.
- Giải mã greedy, tối đa 32 token mới. Lấy X đầu tiên khớp `Response (\d+)` trong 0..15. Không parse được thì dùng Response 0, và báo tỉ lệ này.
- max_model_len 24.576 cho USC-self (prompt video cộng 16 mô tả). Clip vượt quá thì dùng Response 0 và báo số clip.

**A2 (2026-12-06, trước khi chấm USC): chi tiết chạy USC và một quan sát mô tả.**
- **Lỗi:** USC-self Omni-3B trên một T4 không khởi động được ở `max_model_len` 24.576. vLLM báo KV cache cần 0,84 GiB nhưng chỉ còn 0,56 GiB với `gpu_memory_utilization` 0,90.
- **Sửa:** mặc định `--gpu_util` của `v4_usc.py` đổi thành 0,95. `max_model_len`, prompt và luật chọn giữ nguyên như A1.
- **Quan sát trước khi chấm (chỉ đếm lựa chọn, không đọc nhãn):** USC-text (Qwen2.5-7B-Instruct) chọn Response 0 ở 78,4% clip dev và 74,8% clip OV-MERD+. Đây là thiên lệch vị trí của LLM chọn. Vì 16 mẫu được lấy độc lập, chọn Response 0 tương đương chọn ngẫu nhiên một mẫu.
- USC-text vẫn là dòng đăng ký trước, không đổi. Báo cáo sẽ ghi kèm phân bố lựa chọn.

**A3 (2026-12-06, trước khi chấm USC): USC-self Omni-3B chạy ở độ dài lùi.**
- **Lỗi lặp lại sau A2:** cả ba lượt notebook 25 (A, B, C) vẫn không khởi động được USC-self 3B. Log vLLM: model chiếm 8,8 GiB, kích hoạt lúc khởi động chiếm 2,8 GiB, nên KV cache chỉ còn 0,56 GiB, trong khi 24.576 token cần 0,84 GiB. Độ dài lớn nhất vừa một T4 là 16.320 token.
- **Sửa (`v4_usc.py`):** ở chế độ self, nếu engine không khởi động được ở `--max_model_len`, script thử lại ở 16.320 token và ghi độ dài đã dùng vào từng record (`max_model_len`). Prompt dài hơn dùng Response 0 và được đánh dấu `too_long`, đúng luật của A1. Prompt, luật chọn, model và giải mã không đổi. Kiểm thử bằng vLLM giả lập: lần khởi động đầu thất bại, lần thứ hai chạy ở 16.320, prompt quá dài được đánh dấu đúng.
- **Số clip bị ảnh hưởng (ước lượng trước khi chạy, không dùng nhãn):** độ dài prompt USC-self đo trên bản 7B (cùng tokenizer và cách xử lý video): dev 1/1.000 clip vượt 16.320 token (dài nhất 17.851), OV-MERD+ 0/532. EmoS-MELD-2 ước lượng từ prompt mô tả 3B cộng độ dài 16 mô tả: 2/1.931. Báo cáo sẽ ghi số clip `too_long` thực tế.
- USC-self 7B chạy tensor parallel trên 2 T4 ở 24.576 token như A1 (không đổi).

