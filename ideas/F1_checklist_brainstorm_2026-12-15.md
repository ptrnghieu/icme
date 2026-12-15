# Brainstorm cho checklist CONSTRUCT (user, 14/12/2026)

**Cập nhật 15/12 (user): làm hết 30 mục, đúng thiết kế trong checklist, không sửa thí nghiệm. Các đề xuất thay thế ở mục 2–4 dưới đây (ví dụ thay mục 06 bằng chia đôi 16 mẫu, chia tầng) KHÔNG áp dụng; chỉ giữ phần sự thật đã kiểm. Giải thích từng mục: `ideas/F1_checklist_explained_2026-12-15.md`.**

Đầu vào: `CONSTRUCT_Checklist_Guidelines_14-12-2026.docx` (30 mục, 3 RQ, phương pháp mở rộng, hình và viết).
Mốc: ARR 04/01/2027 (AoE), còn khoảng 20 ngày. Kiểm novelty khoảng 20/12.

## 1. Đánh giá chung [Đánh giá]
- Khung "decision-theoretic study" với 3 RQ đúng với dữ liệu và với khuyến nghị đóng khung đã trao đổi (MBR là trường hợp riêng).
- 30 mục cộng 6 hình không vừa 20 ngày và 8 trang. Đề xuất chia 3 tầng (mục 4).
- Phần lớn mục chạy được trên CPU từ output đã lưu (Omni-7B, Omni-3B, MiniCPM-o: nhãn trích của 16 mẫu và greedy trên 4 tập; AffectGPT SFT 532 clip; AffectGPT-RL 48 clip).
- Mục cần GPU: 03, 09, 12 (phần 532 clip), 16, và tùy chọn 06, 13 (checkpoint Stage-1).

## 2. Đính chính và bổ sung sự thật cho checklist
| Mục | Checklist ghi | Đã kiểm |
|---|---|---|
| Phạm vi | "3 backbones thuộc 2 model families" | MiniCPM-o-2.6 dùng LLM Qwen2.5-7B (HF model card). Hai họ MLLM khác encoder nhưng cùng họ LLM. Viết "two MLLM families" kèm một câu nói rõ điều này. |
| 09 | so sánh với "16 descriptions + greedy extractor" | Pipeline hiện tại **không** dùng extractor greedy: `t1_extract.py --mode official` lấy mẫu temperature 0.7, top-p 0.8, repetition penalty 1.05 (thiết lập chính thức của AffectGPT-RL). Ba cấu hình cần so: (a) hiện tại, 16 mô tả × 1 lần trích ngẫu nhiên; (b) 16 mô tả × trích greedy (`--mode greedy`); (c) 1 mô tả greedy × 16 lần trích (`--mode k --k 16`). Công cụ đã có. |
| 16 | "prompt giới hạn 4 labels" | Đúng. Prompt trích của AffectGPT-RL (`PROMPT_RL` trong `p17_extract_vllm.py`) có câu "you can only ouput at most four labels"; prompt cũ của AffectGPT (`PROMPT_OLD`) không có câu này. Ablation có sẵn biến thể "không giới hạn"; "max 8" cần sửa một câu prompt. |
| 13 | "kiểm tra lineage" | AffectGPT-RL khởi tạo từ checkpoint Stage-1 riêng (`mercaptionplus_..._face_r1stage1`, run 20250715180, README AffectGPT-RL dòng 163–193), phát hành trên Baidu Netdisk. Checkpoint SFT mình đã chạy là `..._face_lz` epoch 35 (HF), **khác run**. So sánh SFT và RL hiện tại không cùng dòng. Muốn so cùng dòng cần tải checkpoint r1stage1 (giống cách đã mirror AffectGPT-RL lên Kaggle). |
| 06 | "independent sampling runs" | Một lượt 16 mẫu mới cho Omni-7B trên 4 tập khoảng 20 GPU-giờ. Thay thế rẻ: chia 16 câu trả lời thành 2 nửa 8 câu rời nhau, coi là 2 lượt độc lập ở N = 8 (App. C đã có SD qua tập con 0,2–1,3). |
| 29 | "Task-Aware Calibration" | Chưa đọc. Phải tìm và đọc toàn văn trước khi đưa vào related work. |
| 27 | đưa kết quả trained-model vào main | Khác quyết định ngày 14/12 (chỉ phụ lục). Cần user xác nhận lại. |

## 3. Thiết kế từng mục
Ký hiệu: CPU = chạy từ output đã lưu; GPU = cần Kaggle.

### Khối 1: baseline và tính hợp lệ
- **01 Group Top-k / Group Majority (CPU).** Phiếu theo nhóm: mỗi câu trả lời bỏ một phiếu cho mỗi nhóm wheel-w mà nó có. Điểm của một từ = trung bình qua 5 wheel của tỉ lệ câu trả lời có nhóm của từ đó (đúng là phần "support" của R̂). Group Majority giữ các từ có điểm ≥ 0,5; Group Top-k giữ k từ điểm cao nhất (k = độ dài trung vị). Khử trùng: trong mỗi nhóm wheel-1 chỉ giữ từ được nêu nhiều nhất, để không đếm từ đồng nghĩa hai lần. **Rủi ro:** baseline này có thể bám sát CONSTRUCT ở tập dày. Nếu vậy, claim "tối ưu kỳ vọng thêm được gì so với gộp nhóm" phải dựa vào tập thưa và vào số từ dự đoán.
- **02 Marginal expected-F (CPU).** Cùng pool K = 12, M = 6, cùng utility; thay R̂ bằng F kỳ vọng giả định nhóm độc lập (quy tắc GFM/Jansche dùng p_g biên duyệt theo tiền tố đã sắp). Đã có bản 3B (addendum 3): độc lập kém CONSTRUCT trên test (66,48 so với 67,65 OV-MERD+; 55,30 so với 59,50 EmoS-MELD), hơn trên dev (+1,50). Dự đoán: kết quả đổi chiều theo độ dày, nối thẳng sang RQ3.
- **03 LLM generative fusion (GPU, khoảng 1–2 GPU-giờ mỗi tập).** Dựa trên `v4_usc.py` (USC-text): Qwen2.5-7B-Instruct đọc 16 mô tả và **viết** danh sách nhãn mới (cho phép từ ngoài pool, ghi lại tỉ lệ từ ngoài pool). Báo chi phí thêm (một lượt gọi LLM dài). Đây là baseline reviewer sẽ đòi nhất, vì là cách "dựng tập" hiển nhiên bằng LLM.
- **04 Word-level CONSTRUCT (CPU).** Cùng greedy, utility là F theo từ (không ánh xạ wheel). Đã có bản 3B (W-F1, addendum 2: CONSTRUCT − W-F1 +1,36 / +1,01). Làm lại cho 7B và 4 tập.
- **05 Agent-MER / MultiMER cố định hoặc chỉnh trên MER25 (CPU).** Có sẵn: App. D (chuyển tham số giữa các tập) và cấu hình công bố (k = 3–5; τ = 0,29). Bảng chính có thể có ba khối: cố định, chỉnh trên MER25, oracle trên chính tập chấm.
- **06 Độ tin cậy và chi phí.** Xem mục 2. Latency đã có (Bảng 4); chi phí cắt mặt OpenFace đã ghi ở phụ lục.

### Khối 2: RQ1
- **07 (CPU).** Thêm số clip mỗi bin và reliability theo **nhóm duy nhất** (mỗi nhóm wheel-1 một ứng viên mỗi clip) để tránh đếm lặp từ đồng nghĩa.
- **08 (CPU).** Độ phủ từ và nhóm theo N (đã có 3B, làm lại 7B và MiniCPM-o). Thêm đường risk–coverage: xếp clip theo entropy, so với xếp ngẫu nhiên (AURC).
- **09 (GPU nhẹ, chỉ chạy LLM văn bản).** Xem mục 2. Trả lời câu hỏi đám đông đa dạng do MLLM hay do extractor. Có thể chỉ cần OV-MERD+ và EmoS-MELD.

### Khối 3: RQ2
- **10 Empirical regret (CPU).** Trong cùng pool top-K (L₀ greedy được thêm vào pool cho cả hai phía, hoặc loại khỏi cả hai): U_exact (vét cạn ≤ C(12, ≤ 6) = 2.510 tập), U_selection (MBR trong cùng pool), U_CONSTRUCT. Đã có 3B (addendum 3: exact − greedy ≤ 0,06 điểm). Làm lại cho 7B, chia theo N và độ đa dạng.
- **11 Human-reference oracle (CPU).** Đã có 7B (oracle tập con 88–92; câu trả lời tốt nhất 80–86). Thêm tỉ lệ khai thác = (CONSTRUCT − MBR) / (oracle dựng − oracle chọn) và vài nhóm lỗi (chỉ số tổng hợp, theo điều khoản MER).
- **12 AffectGPT-RL (CPU + GPU).** Chấm ngay MBR và CONSTRUCT trên 48 clip đã có. Đủ 532 clip: khoảng 3 GPU-giờ (notebook 37 đổi checkpoint).
- **13 Frozen / SFT / SFT+RL.** Cùng bảng chỉ số cho ba model. Muốn kết luận nhân quả "RL làm đám đông hẹp lại" thì phải chạy checkpoint Stage-1 r1stage1 (cha thật của AffectGPT-RL). Không có thì chỉ viết là quan sát.

### Khối 4: RQ3
- **14 (CPU).** Phân phối số từ và số nhóm (5 wheel) của tham chiếu và của dự đoán, mỗi tập.
- **15 (CPU).** Làm thưa ở mức nhóm: bỏ ngẫu nhiên nhóm wheel-1 (kèm mọi từ của nhóm đó) cho tới k nhóm; 20 seed. So với làm thưa theo từ hiện có để tách "giảm mật độ" khỏi "bỏ từ đồng nghĩa".
- **16 (GPU, khoảng 2 GPU-giờ mỗi biến thể cho 4 tập).** Trích lại từ mô tả đã lưu với prompt không giới hạn và max 8. Đo số từ mỗi câu trả lời, độ phủ, MBR/CONSTRUCT, β tốt nhất. Nếu bỏ giới hạn 4 làm đám đông dày hơn và β* bớt phụ thuộc mật độ, đây là phát hiện đáng giá cho RQ3.
- **17 (CPU).** Toàn bộ đường β và τ theo tập (không chỉ giá trị tốt nhất), P/R và số từ dự đoán; Bảng 8 thành heatmap chuyển giao.
- **18 (CPU).** Dự đoán mật độ tham chiếu theo clip từ thống kê đám đông (số nhóm, entropy, số từ): tương quan Spearman trong từng tập và giữa các tập. Kết quả mong đợi: tương quan yếu. Không suy ra "không xác định được" chỉ từ kích thước trung bình.

### Khối 5: mở rộng phương pháp (19–20, CPU)
- **A** CONSTRUCT; **B** cùng đám đông, mục tiêu EW-F cấp corpus (coordinate ascent trên tập ứng viên từng clip, P̄_w, R̄_w ước lượng với đám đông làm tham chiếu, chỉ dùng pool test **không nhãn**: transductive nhưng label-free); **C** đám đông chỉnh theo mật độ thật của tập đích (oracle, chỉ chẩn đoán); **D** = B + C.
- Chứng cứ trước đây: quyết định cho metric tỉ số trên corpus (H2) chỉ +1,10 trên dev. Dự đoán [Đánh giá]: B − A nhỏ, C − A lớn. Nghĩa là lệch nằm ở phân phối tham chiếu, không ở mục tiêu. Kết quả này vẫn có ích: nó tách hai nguồn lệch cho RQ3. Go/no-go như checklist; mặc định giữ CONSTRUCT.

### Khối 6: hình, bảng, viết
- 6 hình cộng 2–3 bảng trong 8 trang là quá chật. Đề xuất phần chính: Hình 1 động cơ (1 cột); Hình 2 phương pháp gộp wheel (rộng); Bảng 1 có các khối baseline và cột trung bình; Hình 3 RQ1 (1 cột, overlay 4 tập); Hình 4 RQ2 (rộng: độ đa dạng, regret, headroom oracle, ranh giới trained-model); Hình 5 RQ3 (rộng: mật độ, đường β, làm thưa, heatmap). Hiệu năng (scaling, frontier, latency) xuống phụ lục, phần chính giữ một câu và một số.
- Bảng 2 (label-informed) gộp thành khối cuối của Bảng 1 nếu đủ chỗ.

## 4. Đề xuất chia tầng cho ARR tháng 1
- **Tầng A (bắt buộc):** 01, 02, 03, 04, 05 (khối baseline); 10, 11, 12 (RQ2); 14, 15, 17 (RQ3); 28, 29, 30 (viết, sửa claim); 27 (bảng chính); 21, 22 (hình 1–2).
- **Tầng B (nên có nếu kịp):** 07, 08, 09, 16, 18, 19–20, 24–26, 13 với checkpoint Stage-1.
- **Tầng C (để đợt sau):** 06 lượt lấy mẫu mới, 23 hình hiệu năng riêng, P2 (N = 32/64, adaptive N, task thứ hai).

## 5. Lịch đề xuất
- 15–19/12: CPU 01, 02, 04, 05, 10, 11, 12 (48 clip), 14, 15, 17. Viết notebook GPU 03 + 12 (532 clip) + 16 + 09 chạy song song.
- 20/12: kiểm novelty (arXiv, OpenAlex), tìm và đọc "Task-Aware Calibration".
- 21–26/12: chấm các notebook GPU; 19–20 go/no-go; 13 nếu có checkpoint Stage-1; vẽ hình.
- 27/12–03/01: viết lại abstract, intro, related work; Responsible NLP checklist; build và đóng gói.

## 6. Quy trình đánh giá (quy trình v5)
Các so sánh mới đọc nhãn test (01–04, 10–12, 15, 19) nên có một addendum đăng ký trước (addendum 7) ghi mục tiêu và cách đọc trước khi chấm. Phần lớn là phân tích mô tả, nên addendum ngắn là đủ. Riêng 01 và 03 là baseline mới có thể đổi claim chính: ghi luật quyết định rõ (ví dụ "CONSTRUCT > baseline trên trung bình 4 tập, CI bootstrap gộp").
