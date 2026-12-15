# Addendum 7: các phân tích của checklist 14/12/2026 (đăng ký trước, 15/12/2026)

Ghi và commit **trước** khi chấm bất kỳ phân tích mới nào trên nhãn tham chiếu. Thiết kế theo đúng checklist của user (`ideas/F1_checklist_explained_2026-12-15.md`); ở đây chỉ chốt chi tiết vận hành và cách đọc.

## Chung
- Output dùng chung: nhãn đã trích (16 mẫu + greedy) của Qwen2.5-Omni-7B (chính), Qwen2.5-Omni-3B, MiniCPM-o-2.6 trên MER2025-FG, MER2026-FG, OV-MERD+, EmoS-MELD (cùng tập clip như Bảng 1). Bộ chấm EW-F chính thức (`ew_metric.py`).
- CI: bootstrap theo cặp trên clip, 2.000 lượt, seed 7. "Gộp 4 tập" = trung bình EW-F của 4 tập, bootstrap từng tập độc lập.
- Ba chế độ báo riêng: (i) cố định, không nhãn; (ii) chỉnh trên MER2025-FG (dev cũ) rồi áp cho 3 tập còn lại; (iii) chỉnh oracle trên chính tập chấm. Ghi rằng MER2025-FG từng là dev.
- Phân biệt "greedy" (câu trả lời greedy) với "single stochastic answer" (một mẫu; báo trung bình qua 16 vị trí mẫu).

## Định nghĩa vận hành
- **01 Group Top-k / Group Majority.** Với mỗi wheel w, support s_w(g) = tỉ lệ câu trả lời không rỗng có nhóm g. Điểm của từ x = trung bình của s_w(g_w(x)) trên các wheel mà x có ánh xạ. Đổi về tập từ hợp lệ: trong mỗi nhóm wheel-1, chỉ giữ từ đại diện = từ được nhiều câu trả lời nêu nhất trong nhóm (hòa thì theo thứ tự chữ cái); từ không có nhóm wheel-1 tự làm một nhóm. Group Majority giữ đại diện có điểm ≥ 0,5; Group Top-k giữ k đại diện điểm cao nhất, k = trung vị số nhóm wheel-1 khác nhau của các câu trả lời không rỗng. Rỗng thì giữ đại diện điểm cao nhất.
- **02 Marginal expected-F.** Cùng pool (12 từ được nêu nhiều nhất), cùng tìm kiếm tham lam, M = 6, β = 1. Thay R̂ bằng F kỳ vọng dưới giả định các nhóm độc lập: trên wheel w, tham chiếu ngẫu nhiên L_w gồm mỗi nhóm g độc lập với xác suất s_w(g); E[F_w | L_w ≠ ∅] tính chính xác bằng quy hoạch động trên |L_w ∩ Q| và |L_w \ Q| (hai phân phối Poisson-binomial); utility = Σ_w P(L_w ≠ ∅) E[F_w | L_w ≠ ∅] / Σ_w P(L_w ≠ ∅).
- **03 LLM generative fusion (GPU).** Qwen2.5-7B-Instruct (extractor chính thức) đọc 16 mô tả (đánh số) và viết một danh sách nhãn cảm xúc tổng hợp; được phép dùng từ ngoài pool. Hậu xử lý giống trích chính thức. Báo EW-F, số từ, tỉ lệ từ ngoài pool, độ trễ thêm.
- **04 Word-level CONSTRUCT.** Cùng thuật toán; utility = F giữa tập từ (chữ thường, trong từ vựng V) của ứng viên và của mẫu, không ánh xạ wheel.
- **05 Agent-MER / MultiMER.** (i) cấu hình công bố: MultiMER τ = 0,29; Agent-MER k theo bài gốc (đọc lại §4.4 trước khi chấm, ghi số k vào report); (ii) k, τ chỉnh trên MER2025-FG; (iii) oracle (Bảng 2 hiện có).
- **06 (GPU).** Thêm 2 lượt lấy mẫu độc lập (seed khác) cho Omni-7B trên cả 4 tập, cùng prompt và cấu hình. Báo mean ± SD qua 3 lượt của EW-F từng decoder và CI theo cặp CONSTRUCT − MBR từng lượt. EW-F dưới prompt khớp AffectGPT-RL (prereg 5) báo cạnh độ trễ.
- **07–08, 10–11, 13–15, 17–18:** mô tả, như checklist. Làm thưa nhóm (15): bỏ ngẫu nhiên nhóm wheel-1 của tham chiếu (bỏ mọi từ của nhóm đó) tới tối đa k nhóm, k = 1…6, 20 seed. Regret (10): pool = 12 từ + từ của greedy được đưa vào cả hai không gian; vét cạn mọi tập ≤ 6 từ.
- **09, 12 (532 clip), 16 (GPU):** như checklist; 16 dùng prompt trích chính thức có câu "at most four labels" (max 4), bản bỏ câu đó (không giới hạn), và bản sửa thành "at most eight labels" (max 8), trên cùng mô tả đã lưu.
- **19–20:** A, B, C, D như checklist. B: coordinate ascent tối đa EW-F corpus kỳ vọng, P̄_w và R̄_w ước lượng với các mẫu làm tham chiếu (pool test không nhãn). C: mẫu được lấy lại sao cho số nhóm wheel-1 của mẫu khớp phân phối số nhóm của tham chiếu tập đích (oracle, chỉ chẩn đoán).

## Luật quyết định (đọc một lần)
- **Q1 (mục 01, 02, 04):** "CONSTRUCT − baseline > 0" trên gộp 4 tập với Omni-7B, cận dưới CI > 0. Đạt: thành phần tương ứng có đóng góp. Không đạt: claim tương ứng bị bỏ hoặc thu hẹp.
- **Q2 (mục 03):** như Q1 với generative fusion. Không đạt thì bài phải nói rõ fusion bằng LLM ngang hoặc tốt hơn.
- **Q3 (mục 20):** đổi phương pháp chỉ khi B − A > 0 có cận dưới CI > 0 trên gộp 4 tập **và** không kém A quá 0,5 điểm trên tập nào. C, D chỉ để chẩn đoán.
- Mọi thứ khác: mô tả.

## Amendment 7-1 (15/12, sau lượt chạy đầu của mục 15; sửa lỗi cài đặt, không đổi thiết kế)
Lượt đầu của làm thưa theo nhóm bỏ luôn các từ tham chiếu không có nhóm wheel-1. Vì vậy ngay cả khi giữ đủ mọi nhóm (k ≥ số nhóm), tham chiếu vẫn mất khoảng 2,6 từ (MER2025-FG: 3,61 so với 6,23 từ), trái với định nghĩa "chỉ bỏ nhóm wheel-1". Sửa: các từ không có nhóm wheel-1 luôn được giữ (chúng vẫn được tính ở wheel 2–5); ở k ≥ số nhóm, tham chiếu giữ nguyên. Chỉ chạy lại phần làm thưa (mục 15); lượt đầu được giữ trong log, không dùng.
