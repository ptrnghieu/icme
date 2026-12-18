# Bảng tổng hợp kết quả thực nghiệm theo guideline (checklist 14/12), bản 17/12/2026

Tài liệu này dành cho việc viết bài. Mỗi mục gồm: thiết kế (ngắn), kết quả, ý nghĩa và diễn giải, ảnh hưởng tới bài, cách viết (câu tiếng Anh gợi ý) và vị trí trong bài.

Quy ước:
- Số chính là Qwen2.5-Omni-7B. Omni-3B và MiniCPM-o-2.6 chỉ dùng để kiểm tra chiều kết quả có lặp lại không.
- Bốn tập theo thứ tự MER25 / MER26 / OV / EmoS, tức MER2025-FG (1.000 clip), MER2026-FG (997), OV-MERD+ (532), EmoS-MELD (1.931).
- "Gộp" là trung bình không trọng số của hiệu từng tập. CI là bootstrap ghép cặp 2.000 lượt, seed 7.
- Ký hiệu trạng thái: **ĐẠT / KHÔNG ĐẠT** là quyết định đăng ký trước; **mô tả** là không có cổng quyết định;
- **Mọi thống kê nhóm dùng cả 5 bánh xe** (cập nhật 17/12): số nhóm là trung bình trên 5 bánh; đơn vị AUROC/ECE gộp (clip, bánh xe, nhóm); "một cảm xúc" khi làm thưa hoặc bỏ phiếu là một cụm từ có cùng chữ ký nhóm trên cả 5 bánh.

---

## A. Bảng tổng hợp nhanh

| Mục | Câu hỏi | Kết quả chính (7B) | Trạng thái | Tác động lên bài | Vị trí |
|---|---|---|---|---|---|
| 01 | Bỏ quyết định F kỳ vọng, chỉ bỏ phiếu theo nhóm? | CONSTRUCT hơn Group-TopK +8,81, Group-Majority +4,62 | ĐẠT (Q1) | Củng cố: quyết định số nhãn là thành phần chính | Bảng ablation (main) |
| 02 | Dùng cả tập mẫu so với chỉ tần suất nhóm (độc lập)? | −0,05 [−0,25; +0,16], tương đương | **KHÔNG ĐẠT** (Q1) | **Bỏ claim "đồng xuất hiện"**; định nghĩa lại cơ chế | Bảng ablation + §3 |
| 03 | LLM tự viết tập tổng hợp (fusion)? | CONSTRUCT hơn +1,49 [+0,99; +2,01] | ĐẠT (Q2) | Thêm baseline mạnh, trả lời phản biện hiển nhiên | Bảng A (main) |
| 04 | Đếm theo từ thay vì nhóm? | CONSTRUCT hơn +0,90 [+0,51; +1,32] | ĐẠT (Q1) | Củng cố vai trò bánh xe cảm xúc | Bảng ablation |
| 05 | Luật Agent-MER / MultiMER không dùng nhãn tập chấm | Agent-MER công bố +10,95; **MultiMER τ = 0,29 hơn CONSTRUCT 0,68** | mô tả | Phải xử lý trung thực; đề xuất đưa vào Bảng B | Bảng B + phụ lục |
| 06a | Kết quả có ổn định qua các lượt lấy mẫu? | SD khoảng 0,5; CONSTRUCT cao nhất ở 6/6 lượt; OV: C − MBR trung bình +0,84 | mô tả (2/4 tập) | Báo mean ± SD; OV mạnh hơn số hiện tại | Bảng A |
| 06b | EW-F khi dùng cùng prompt với AffectGPT-RL? | 68,08 | mô tả (prereg 5) | Phải nêu trong phụ lục chi phí | Phụ lục |
| 07 | Tần suất nhóm có phân biệt nhãn đúng? | AUROC nhóm duy nhất 0,75–0,81 so với từ 0,58–0,62; hiệu chỉnh phụ thuộc tập | mô tả | Đổi số AUROC; nối RQ1 với RQ3 | §4.3 RQ1 + hình |
| 08 | Độ phủ, bất định | Phủ nhóm 86–91%, từ 20–44%; entropy giảm AURC | mô tả | Thêm lý do khoa học cho gộp theo nhóm | §4.3 + hình |
| 09 | Đa dạng đến từ MLLM hay bộ trích? | 1 mô tả × 16 lần trích: 83–89% trùng hệt, CONSTRUCT −5,5 đến −9,8 | mô tả | Xác nhận "inner crowd" là của MLLM | §4.3 một câu + phụ lục |
| 10 | Regret chọn / regret tối ưu | Chọn 0,007–0,010; tối ưu 0,0006–0,0010 | mô tả | Tìm kiếm không phải nút thắt | §4.3 RQ2 |
| 11 | Oracle theo nhãn người | Ráp 88,7–93,3 so với chọn 80,5–88,6; CONSTRUCT lấy 6–25% | mô tả | Giới hạn thật; dùng phân rã để biến thành phát hiện | §4.3 RQ2 + phụ lục |
| 12–13 | Model đã huấn luyện (SFT, RL) | SFT: đám đông đa dạng, C − một câu +6,17; RL: đám đông sụp, C − MBR +0,07 | mô tả | Đặt phạm vi áp dụng; không claim "RL gây sụp" | Phụ lục H + một câu main |
| 14 | Số nhóm của tham chiếu so với đám đông | Tham chiếu 2,19 → 0,98 nhóm; đám đông 1,31–1,54 (ngược chiều) | mô tả | Cơ sở của RQ3 ở mức nhóm | §4.4 + hình |
| 15 | Làm thưa tham chiếu có kiểm soát | β\* 2,25 → khoảng 1,5 ở độ dày của EmoS; EmoS 1,0; độ dày giải thích khoảng 60% | mô tả | Không claim độ dày là nguyên nhân duy nhất | §4.4 + hình |
| 16 | Giới hạn 4 nhãn của bộ trích | Không ràng buộc (±0,5 EW-F) | mô tả | Loại một phản biện | Phụ lục |
| 17 | Đường β, chuyển tham số | Tham số chọn trên tập dày mất 1,8–4,9 trên EmoS | mô tả | Lý do giữ β = 1 | §4.4 + heatmap phụ lục |
| 18 | Đám đông có đoán được độ dày? | Trong tập ρ 0,04–0,31; giữa các tập R² âm ở cả 4 tập | mô tả | Lý do không thêm module tự chỉnh | §4.4 |
| 19–20 | Mục tiêu corpus (B) và chỉnh mật độ (C) | B − A +1,02 [+0,70; +1,35]; C − A +0,49 (dương ở tập dày, âm ở EmoS) | ĐẠT (Q3) | Đóng góp mới; cần user quyết A hay B làm chính | §4.4 hoặc §5 |

---

## B. Chi tiết từng mục

### Khối 1: tính hợp lệ của phương pháp

#### Mục 01: Group Top-k và Group Majority

**Thiết kế.** Giữ phần đếm theo nhóm cảm xúc của CONSTRUCT, bỏ phần quyết định số nhãn bằng F kỳ vọng.
- Một "cảm xúc" là một cụm từ có cùng nhóm trên cả 5 bánh xe (đồng nghĩa với metric); mỗi cụm đổi lại thành từ được nêu nhiều nhất.
- Điểm của một cảm xúc: tỉ lệ câu trả lời nêu nhóm của nó, trung bình trên 5 bánh.
- Group-TopK: giữ k cảm xúc điểm cao nhất, k = trung vị số cảm xúc mỗi câu trả lời.
- Group-Majority: giữ cảm xúc có điểm ≥ 0,5.

**Kết quả.**

| CONSTRUCT − baseline | MER25 | MER26 | OV | EmoS | Gộp 7B | Gộp 3B | Gộp MiniCPM-o |
|---|---|---|---|---|---|---|---|
| Group-TopK | +13,00 | +9,65 | +7,53 | +5,06 | +8,81 [8,18; 9,50] | +9,64 | +13,16 |
| Group-Majority | +4,19 | +5,79 | +3,53 | +4,96 | +4,62 [4,06; 5,18] | +5,80 | +5,67 |

**Ý nghĩa.**
- Đếm theo nhóm tự nó chưa đủ. Nếu không có quy tắc quyết định giữ bao nhiêu cảm xúc thì mất 4–13 điểm.
- Group-TopK ra quá ít nhãn (1,8–2,1 từ), vì mỗi câu trả lời chỉ nêu khoảng 1–2 cảm xúc. Group-Majority ra nhiều từ hơn (3,4–5,1 từ) nhưng ngưỡng 50% cố định không thích nghi được với từng clip.
- Quyết định F kỳ vọng làm đúng việc mà ngưỡng cố định không làm được: nó thêm nhóm khi bằng chứng đủ mạnh so với cái giá precision.

**Ảnh hưởng tới bài.** Củng cố claim phương pháp. Đây là ablation cho thành phần "decision rule".

**Cách viết.**
> "Counting agreement at the group level is not sufficient on its own: voting over wheel groups with a fixed top-k or majority cutoff loses 4.6–8.8 EW-F points on average, because a fixed cutoff cannot adapt the number of groups to the strength of the evidence in each clip."

**Vị trí.** Bảng ablation (§5), hai dòng "group vote, top-k" và "group vote, majority".

#### Mục 02: Marginal expected-F (giả định các nhóm độc lập)

**Thiết kế.** Vẫn tối đa F kỳ vọng, cùng pool ứng viên, cùng utility, cùng giới hạn số từ. Điểm khác duy nhất: tính kỳ vọng từ tần suất từng nhóm, coi các nhóm độc lập (quy hoạch động Poisson-binomial chính xác), thay vì so với từng câu trả lời.

**Kết quả.** CONSTRUCT − Marginal-EF, gộp: 7B −0,05 [−0,25; +0,16]; 3B −0,14 [−0,33; +0,05]; MiniCPM-o −0,28 [−0,50; −0,07]. Từng tập nằm trong khoảng ±0,5. **Q1 KHÔNG ĐẠT.**

**Ý nghĩa.**
- Toàn bộ thông tin CONSTRUCT dùng được nằm trong **tần suất biên của từng nhóm**.
- Việc so với từng câu trả lời (giữ cấu trúc "nhãn nào đi với nhãn nào", "mỗi câu có mấy nhãn") không thêm gì đo được.
- Điều này không làm hỏng phương pháp: hai dạng tính là hai cách ước lượng cùng một quyết định F kỳ vọng. Nhưng nó **bác bỏ một cơ chế** mà bản thảo đang ngầm hoặc trực tiếp nhắc.

**Ảnh hưởng tới bài.**
- Bỏ mọi câu nói CONSTRUCT khai thác đồng xuất hiện hoặc cấu trúc chung của tập.
- §3 nên trình bày CONSTRUCT là quy tắc plug-in tối đa F kỳ vọng; dạng "so với 16 câu trả lời" là cách tính tiện. Có thể ghi Marginal-EF như một biến thể tương đương.
- [Đánh giá] Đây là kết quả âm nhưng có lợi cho bài. Nó làm phương pháp đơn giản và dễ hiểu hơn, và nối thẳng với lý thuyết tối ưu F (Jansche 2007; Ye et al. 2012).

**Cách viết.**
> "Replacing the sample-based expectation with an independence approximation over group marginals yields the same EW-F (−0.05, 95% CI [−0.25, 0.16]), so the benefit of construction comes from deciding on group-level support, not from co-occurrence structure among the answers."

**Vị trí.** Bảng ablation (dòng "independent groups"), một câu trong §3 hoặc §5.

#### Mục 03: LLM fusion (LLM tự viết tập từ 16 mô tả)

**Thiết kế.**
- Đưa 16 mô tả của MLLM cho LLM trích nhãn (Qwen2.5-7B-Instruct) và yêu cầu viết ra một tập nhãn tổng hợp. Giải mã greedy, 128 token.
- Khác với USC: USC yêu cầu LLM *chọn* một câu, fusion yêu cầu *viết* một tập mới.

**Kết quả.**

| | MER25 | MER26 | OV | EmoS | Gộp |
|---|---|---|---|---|---|
| Fusion EW-F | 64,20 | 69,34 | 67,71 | 58,09 | |
| CONSTRUCT − fusion | +0,47 [−0,43; +1,38] | +2,80 [+1,68; +3,96] | +0,80 [−0,44; +2,07] | +1,90 [+1,20; +2,61] | **+1,49 [+0,99; +2,01]** |

Thêm:
- Fusion ra 3,3–3,6 từ.
- 2–3% từ nằm ngoài 16 câu trả lời; 4–5% nằm ngoài từ vựng bánh xe cảm xúc.
- Tốn thêm 2,72 giây/clip.

**Ý nghĩa.**
- Ráp tập theo quy tắc tốt hơn để LLM tự ráp.
- LLM gần như không đưa thêm thông tin mới (2–3% từ mới). Nó chủ yếu gộp lại nhưng kém hơn quy tắc F kỳ vọng: ra nhiều từ hơn mà không chính xác hơn.

**Ảnh hưởng tới bài.** Thêm một baseline "ráp tập bằng LLM" mà reviewer chắc chắn sẽ đòi. Q2 ĐẠT nên claim "construction by an explicit decision rule" được bảo vệ.

**Cách viết.**
> "Asking an LLM to write a consolidated label set from the 16 descriptions is 1.49 points below CONSTRUCT on average (95% CI [0.99, 2.01]); the LLM rarely introduces words absent from the answers (2–3%) and adds a further LLM call per clip."

**Vị trí.** Bảng A, nhóm "construct", dòng "LLM fusion". Chi phí đưa vào phụ lục chi phí.

#### Mục 04: CONSTRUCT theo từ

**Thiết kế.** Giữ nguyên thuật toán, chỉ thay utility theo nhóm bằng F theo từ chính xác.

**Kết quả.** CONSTRUCT − Word-CONSTRUCT, gộp:
- 7B +0,90 [+0,51; +1,32]. Từng tập: +2,00 / +0,08 / +0,50 / +1,02; MER26 và OV không có ý nghĩa.
- 3B +1,69.
- MiniCPM-o +3,95.
- Bản theo từ ra 3,0–3,9 từ, so với 2,1–3,1.

**Ý nghĩa.**
- Ánh xạ sang bánh xe cảm xúc có đóng góp thật, và đóng góp lớn hơn khi model dùng từ phong phú hơn (MiniCPM-o).
- Đếm theo từ để các từ đồng nghĩa chia phiếu, nên phải giữ nhiều từ hơn mới đạt cùng độ phủ.

**Ảnh hưởng tới bài.** Thay cho bằng chứng cũ về "words versus groups". Nên nói "đóng góp vừa phải, nhất quán, tăng theo độ đa dạng từ vựng", không nói "lớn".

**Cách viết.**
> "Measuring agreement on exact words instead of wheel groups costs 0.90 points with the main backbone and 3.95 points with a backbone whose answers use a more varied vocabulary."

**Vị trí.** Bảng ablation (dòng "word-level utility").

#### Mục 05: luật của Agent-MER và MultiMER

**Thiết kế.** Chạy luật tổng hợp của hai bài trên cùng 16 câu trả lời, với ba kiểu cấu hình:
- cấu hình công bố: Agent-MER k = 4/10 đổi thành 7/16; MultiMER τ = 0,29;
- chỉnh trên MER2025-FG (các dòng -DEV);
- chỉnh trên chính tập chấm (Bảng B, làm ngày 10/12).

**Kết quả (7B).**

| | MER25 | MER26 | OV | EmoS | Gộp |
|---|---|---|---|---|---|
| CONSTRUCT − Agent-MER công bố | +15,78 | +11,80 | +9,50 | +6,72 | +10,95 |
| CONSTRUCT − MultiMER công bố (τ = 0,29) | −2,06 | −2,99 | +0,03 | +2,30 | **−0,68 [−1,19; −0,15]** |
| CONSTRUCT-β\* − Agent-MER k\* (Bảng B) | +1,17 | +0,82 | +2,06 | +2,59 | |
| CONSTRUCT-β\* − MultiMER τ\* (Bảng B) | +1,27 | **−0,97** | +1,57 | +2,24 | |

Gộp của CONSTRUCT − MultiMER công bố trên các backbone khác: 3B −0,42 [−0,91; +0,07]; MiniCPM-o +0,49 [−0,05; +0,99].

**Ý nghĩa.**
- Cấu hình công bố của Agent-MER không chuyển được sang N = 16 (quá chặt, khoảng 1,5 từ).
- τ = 0,29 của MultiMER mạnh trên hai tập MER vì nó được chọn qua leaderboard test MER2025 (đọc từ bài MultiMER §3.3), tức đã mang thông tin nhãn kiểu tham chiếu dày. Trên tập thưa (EmoS), nó thua 2,3 điểm.
- Trên cả 4 tập, τ\* của Bảng B luôn ≥ τ = 0,29 (67,84 ≥ 66,73; 75,21 ≥ 75,12; 68,70 ≥ 68,49; 57,74 ≥ 57,68). Dòng cấu hình công bố không thêm thông tin so với Bảng B.
- Khi mọi phương pháp được chỉnh một tham số trên chính tập chấm, CONSTRUCT-β cao nhất ở 3/4 tập. Nó chỉ thua MultiMER trên MER2026-FG (7B −0,97; 3B −1,16; MiniCPM-o hòa −0,12).

**Ảnh hưởng tới bài.** [Đánh giá] Đề xuất, chờ user duyệt:
- Bảng A chỉ chứa decoder thật sự không nhãn.
- Agent-MER và MultiMER đặt ở Bảng B (chỉnh trên tập chấm, đúng tinh thần hai bài gốc).
- Cấu hình công bố là một câu trong phụ lục.
- Bỏ các dòng -DEV.
- Không viết "CONSTRUCT tốt nhất mọi nơi". Ghi thẳng kết quả thua trên MER2026-FG.

**Cách viết.**
> "When every method may tune its single parameter on the evaluated set, CONSTRUCT-β is best on three of four benchmarks; MultiMER's threshold is 0.97 points higher on MER2026-FG, the benchmark whose references most resemble the leaderboard on which that threshold was selected."

Câu cho phụ lục:
> "With their published settings, the Agent-MER rule (k = 7 of 16) is 6.7–15.8 points below CONSTRUCT, and the MultiMER threshold (τ = 0.29, selected on the MER2025 test leaderboard) is dominated on every benchmark by the same rule with τ selected on that benchmark (Table B)."

**Vị trí.** Bảng B (main), một câu ở phụ lục.

#### Mục 06a: nhiều lượt lấy mẫu độc lập (mới có 2/4 tập)

**Thiết kế.** Ba lượt (seed 1000 / 2000 / 3000), cùng prompt và cấu hình, Omni-7B.

**Kết quả.**

| Mean ± SD | Greedy | Top-k | Majority | MBR | CONSTRUCT | C − MBR từng lượt |
|---|---|---|---|---|---|---|
| MER25 | 54,64 ± 0,05 | 57,97 ± 0,25 | 47,26 ± 0,18 | 62,71 ± 0,31 | 64,78 ± 0,50 | +1,64 / +1,94 / +2,62 (mọi CI loại 0) |
| OV | 61,75 ± 0,17 | 65,09 ± 0,65 | 57,68 ± 0,58 | 68,10 ± 0,13 | 68,94 ± 0,47 | +0,30 [−0,36; +1,08] / +1,48 [+0,52; +2,49] / +0,74 [+0,07; +1,38] |

**Ý nghĩa.**
- Thứ hạng ổn định: CONSTRUCT cao nhất ở cả 6 lượt.
- Trên OV, lượt gốc đang dùng trong bài lại là lượt kém nhất. Trung bình CONSTRUCT − MBR là +0,84, không phải +0,30.
- SD giữa các lượt (khoảng 0,5) cùng cỡ với hiệu so với MBR, nên hiệu với MBR cần báo kèm biến thiên giữa các lượt.

**Ảnh hưởng tới bài.**
- Bảng A đổi sang mean ± SD qua 3 lượt khi đủ 4 tập.
- Câu "CONSTRUCT − MBR không có ý nghĩa trên OV-MERD+" sẽ được thay bằng số trung bình.
- Phần Reproducibility ghi 3 seed.

**Cách viết.**
> "Across three independent sampling runs, CONSTRUCT varies by at most 0.5 points (SD) and ranks first in every run; its margin over MBR is 1.64–2.62 on MER2025-FG and 0.30–1.48 on OV-MERD+."

(Viết lại khi đủ 4 tập.)

**Vị trí.** Bảng A (mean ± SD), một câu ở §4.2, phụ lục Protocol.

#### Mục 06b: cùng prompt với AffectGPT-RL (prereg 5)

**Kết quả (OV-MERD+).**

| | CONSTRUCT N = 16 | N = 8 | Greedy | MBR | So với prompt chính thức | Độ trễ N = 8 / 16 |
|---|---|---|---|---|---|---|
| Omni-7B | 68,08 [64,00; 69,05] | 67,03 | 62,46 | 67,11 | −0.44 [−0,64; 0,20] | 7,45 / 8,44 s |
| MiniCPM-o | 65,44 | 64,59 | 57,37 | 64,21 | +3,31 [+1,34; +5,28] | 3,03 / 3,45 s |
| AffectGPT-RL | 68,05 (công bố) / 67,96 (tái lập) | | | | | 2,29 s |

**Ý nghĩa.**
- Ở prompt trả lời ngắn, CONSTRUCT vẫn hơn Greedy và MBR, nhưng 7B <= AffectGPT-RL.
- Phép so latency là so cùng điều kiện đầu vào và đầu ra, nhưng không phải cùng mức độ chính xác.

**Ảnh hưởng tới bài.** Bảng latency (không có EW-F) vẫn đúng, chỉ cần bổ sung cột EW-F

### Khối 2: RQ1, đám đông chứa thông tin gì

#### Mục 07: phân biệt (AUROC) và hiệu chỉnh (ECE)

**Thiết kế.**
- Đơn vị phân tích là (clip, bánh xe, từ ứng viên) hoặc (clip, bánh xe, nhóm duy nhất), gộp trên cả 5 bánh.
- Nhãn "đúng" là nhóm có trong tham chiếu trên bánh xe đó.
- Điểm là tỉ lệ trong 16 câu trả lời nêu nhóm đó (hoặc nêu đúng từ đó).

**Kết quả.**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| AUROC trên mọi từ ứng viên, nhóm / từ | 0,761 / 0,578 | 0,831 / 0,616 | 0,774 / 0,589 | 0,772 / 0,584 |
| AUROC trên nhóm duy nhất | 0,749 | 0,809 | 0,783 | 0,777 |
| ECE trên nhóm duy nhất | 0,149 | 0,096 | 0,086 | 0,138 |
| Tần suất ≈ 6% → tỉ lệ đúng | 23% | 16% | 15% | 8% |
| Tần suất ≈ 53% → tỉ lệ đúng | 64% | 63% | 50% | 28% |
| Tần suất ≈ 97% → tỉ lệ đúng | 88% | 93% | 88% | 71% |

3B và MiniCPM-o: AUROC nhóm duy nhất 0,75–0,81 và 0,71–0,79.

**Ý nghĩa.**
- Tần suất nhóm là tín hiệu tốt. Tần suất từ gần như vô dụng (0,58–0,62) vì từ đồng nghĩa chia phiếu.
- Số chính là AUROC trên nhóm duy nhất, 0,75–0,81: mỗi nhóm chỉ tính một lần mỗi clip và mỗi bánh xe.
- Hiệu chỉnh phụ thuộc tập: trên tập dày, model thiếu tự tin ở nhóm hiếm; trên EmoS, model quá tự tin ở mọi mức. Cùng một tần suất mà mức đúng khác nhau, vì nó phụ thuộc người gán ghi nhiều hay ít nhãn.

**Ảnh hưởng tới bài.**
- Đổi số AUROC chính sang nhóm duy nhất, 5 bánh.
- Thêm câu về hiệu chỉnh làm cầu nối sang RQ3.
- Giới hạn: tín hiệu khá chứ không mạnh, và đó là trần của mọi bộ giải mã không nhãn.

**Cách viết.**
> "Group-level support separates correct from incorrect emotion groups (AUROC 0.75–0.81 on unique groups pooled over the five wheels, against 0.58–0.62 for exact-word support). Its calibration, however, depends on the benchmark: the crowd is under-confident on densely annotated references and over-confident on sparse ones (ECE 0.09–0.15), which anticipates the density effect in §4.4."

**Vị trí.** §4.3 đoạn RQ1. Hình RQ1: panel reliability theo tập và panel AUROC nhóm duy nhất so với từ.

#### Mục 08: độ phủ và bất định

**Kết quả.**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Phủ nhóm N = 1 / 4 / 16 (trung bình 5 bánh) | 45 / 70 / 86% | 55 / 77 / 91% | 56 / 78 / 89% | 55 / 78 / 91% |
| Phủ từ N = 16 | 34% | 20% | 44% | 30% |
| AURC: entropy / ngẫu nhiên / oracle | 0,368 / 0,401 / 0,210 | 0,278 / 0,328 / 0,132 | 0,268 / 0,360 / 0,147 | 0,375 / 0,480 / 0,209 |
| Spearman(entropy, rủi ro) | +0,15 | +0,22 | +0,44 | +0,39 |

**Ý nghĩa.**
- Đám đông gần như luôn chứa đúng họ cảm xúc nhưng hiếm khi chứa đúng từ. Vì vậy phải gộp theo nhóm.
- Từ N = 8 trở đi, độ phủ tăng chậm.
- Độ bất đồng của đám đông là tín hiệu "nên tin kết quả không" dùng được, mạnh trên OV và EmoS, yếu trên MER25. Có ích cho ứng dụng (từ chối trả lời, chuyển cho người).

**Ảnh hưởng tới bài.** Củng cố RQ1. Thêm một giá trị thực dụng: ước lượng độ tin cậy miễn phí.

**Cách viết.**
> "Sixteen answers cover 86–91% of the reference groups but only 20–44% of the reference words. Crowd entropy also orders clips by risk: abstaining on the most uncertain clips lowers the area under the risk–coverage curve from 0.33–0.48 (random order) to 0.27–0.37."

**Vị trí.** §4.3 RQ1. Hình RQ1: panel độ phủ theo N và panel risk–coverage.

#### Mục 09: đa dạng đến từ MLLM hay bộ trích nhãn

**Kết quả.**

| | 16 mô tả + trích hiện tại | 16 mô tả + trích greedy | 1 mô tả × 16 lần trích |
|---|---|---|---|
| Chữ ký trùng hệt | 0,1–0,2% | 0,1–0,2% | 83–89% |
| Phủ nhóm (trung bình 5 bánh) | 86–91% | 86–91% | 47–58% |
| CONSTRUCT (MER25 / MER26 / OV / EmoS) | 64,67 / 72,13 / 68,52 / 59,99 | 64,46 / 72,16 / 68,78 / 60,06 | 54,86 / 62,88 / 62,13 / 54,51 |

**Ý nghĩa.**
- Bộ trích gần như tất định. Toàn bộ sự đa dạng và toàn bộ lợi ích của CONSTRUCT đến từ MLLM.
- Trích greedy cho kết quả như hiện tại, nên có thể đơn giản hóa pipeline.

**Ảnh hưởng tới bài.** Chặn phản biện "đám đông chỉ là nhiễu của bộ trích". Biện minh cho tên "inner crowd".

**Cách viết.**
> "The diversity is the MLLM's: re-extracting one fixed description sixteen times yields identical label sets on 83–89% of clips and lowers CONSTRUCT by 5.5–9.8 points, whereas greedy extraction from the sixteen descriptions changes it by at most 0.3."

**Vị trí.** §4.3 một câu. Bảng đầy đủ ở phụ lục.

### Khối 3: RQ2, ráp tập được lợi bao nhiêu

#### Mục 10: regret trên mục tiêu của chính model

**Thiết kế.**
- Vét cạn tập tối ưu của R̂ (F kỳ vọng trên 16 câu trả lời).
- *Regret chọn* = tối ưu − câu trả lời tốt nhất.
- *Regret tối ưu* = tối ưu − CONSTRUCT.

**Kết quả.**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Regret chọn N = 4 / 16 | 0,021 / 0,010 | 0,018 / 0,007 | 0,014 / 0,007 | 0,016 / 0,008 |
| Tỉ lệ clip có regret chọn > 0 (N = 16) | 32% | 25% | 27% | 33% |
| Regret chọn, 20% clip đa dạng nhất | 0,035 | 0,027 | 0,025 | 0,027 |
| Regret tối ưu (N = 16) | 0,0010 | 0,0010 | 0,0006 | 0,0008 |

MiniCPM-o: regret chọn 0,012–0,016, lớn hơn 7B, khớp với C − MBR lớn hơn (+1,74 so với +1,00).

**Ý nghĩa.**
- "Chỉ được chọn một câu" có giá thật nhưng nhỏ, và tập trung ở các clip đám đông bất đồng.
- Thuật toán tham lam gần tối ưu (regret nhỏ hơn khoảng 10 lần).
- Backbone nào có đám đông đa dạng hơn thì lợi của việc ráp lớn hơn.

**Ảnh hưởng tới bài.** RQ2 có số định lượng thay cho lập luận. Câu "tìm kiếm không phải nút thắt" được củng cố trên cả 4 tập.

**Cách viết.**
> "Restricting the decision to one of the answers costs 0.007–0.010 in expected F per clip, concentrated in the most diverse fifth of clips (0.025–0.035), whereas greedy construction is within 0.001 of exhaustive search."

**Vị trí.** §4.3 RQ2. Hình RQ2: regret theo ngũ phân vị độ đa dạng.

#### Mục 11: oracle theo nhãn người và phân rã khoảng trống

**Kết quả.**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Oracle chọn / oracle ráp | 80,45 / 88,74 | 88,57 / 93,27 | 85,53 / 90,66 | 84,34 / 91,56 |
| MBR / CONSTRUCT | 63,03 / 64,67 | 70,98 / 72,13 | 68,21 / 68,52 | 59,07 / 59,99 |
| Phần khoảng trống lấy được: CONSTRUCT | 19,8% | 24,5% | 6,0% | 12,7% |
| … B (mục tiêu corpus, không nhãn)\* | 34,1% | 49,1% | 28,5% | 20,8% |
| … CONSTRUCT-β\* (một β dùng nhãn cả tập)\* | 73,3% | 69,4% | 40,0% | 12,7% |
| … CC-full, β = 1 (mục tiêu corpus, không nhãn; 18/12) | 33,9% | 50,0% | 26,5% | 18,4% |
| … CC-full, β\* chọn bằng nhãn của tập (18/12) | 74,4% | 71,7% | 44,1% | 18,4% |
| Clip có headroom nhưng CONSTRUCT ≤ MBR | 56% | 37% | 40% | 43% |

\* Phân rã tính ngày 16/12 bằng số học trên các kết quả đã chấm: mô tả, không đăng ký trước. Phần lấy được = (phương pháp − MBR) / (oracle ráp − oracle chọn).

**Ý nghĩa.**
- Không gian ráp chứa đáp án tốt hơn không gian chọn 4,7–8,3 điểm: về nguyên tắc, ráp đúng hướng.
- CONSTRUCT chỉ lấy được 6–25% vì ba lý do:
  1. **Sai số lượng nhãn.** Trên tập dày, chỉ một tham số chung cho cả tập đã lấy lại được khoảng 70% khoảng trống.
  2. **Bằng chứng yếu về nhóm nào đúng.** Phần còn lại, gần như toàn bộ trên EmoS: tần suất chỉ đạt AUROC 0,75–0,81.
  3. **Oracle dùng nhãn người**, nên 100% không phải mục tiêu thực tế cho phương pháp không nhãn.
- Không phải do tìm kiếm (mục 10).

**Ảnh hưởng tới bài.**
- Biến "chỉ lấy 6–25%" thành một phát hiện có cấu trúc: ở tập dày, khoảng trống chủ yếu là chuyện *bao nhiêu nhãn*; ở tập thưa, là chuyện *nhãn nào*.
- Nối RQ1 (bằng chứng), RQ2 (khoảng trống) và RQ3 (độ dày).
- Ghi rõ phân rã là mô tả.

**Cách viết.**
> "Construction headroom is large (oracle construction exceeds oracle selection by 4.7–8.3 points) but CONSTRUCT realises only 6–25% of it. On densely annotated benchmarks most of the shortfall is cardinality: a single label-informed β recovers about 70% of the headroom. On sparse references the shortfall is identification, bounded by the discriminative power of crowd support."

**Vị trí.** §4.3 RQ2 (hai câu). Bảng đầy đủ ở phụ lục `tab:rq2`, thêm hai dòng phân rã.

#### Mục 12–13: model đã huấn luyện

**Kết quả (OV-MERD+, 532 clip; ★ = tái lập từ checkpoint công khai).**

| | Một câu | MBR | CONSTRUCT | C − MBR | Trùng hệt | Clip mới | Nhóm/đám đông | Headroom |
|---|---|---|---|---|---|---|---|---|
| Omni-7B, đông cứng | 59,60 | 68,21 | 68,52 | +0,31 | 0,2% | 25,8% | 3,53 | +5,26 |
| AffectGPT (SFT)★ | 60,63 | 65,60 | 66,03 | +0,43 [−0,13; +0,92] | 0,8% | 23,3% | 3,49 | +7,31 |
| AffectGPT-RL★ | 67,86 | 68,29 | 68,35 | +0,07 [−0,09; +0,26] | 36,1% | 2,8% | 2,06 | +6,99 |

**Ý nghĩa.**
- CONSTRUCT cần một đám đông đa dạng. Với model SFT, nó vẫn hơn một câu trả lời +6,2 điểm.
- Với model RL đã công bố, đám đông sụp nên không còn gì để ráp. Headroom vẫn khoảng 7 điểm nhưng nằm ngoài đám đông.
- Không suy ra được "RL gây sụp", vì AffectGPT-RL không huấn luyện tiếp từ checkpoint AffectGPT đang dùng (khác dòng dõi).

**Ảnh hưởng tới bài.**
- Đặt phạm vi áp dụng rõ ràng: phương pháp dành cho model sinh đa dạng, gồm MLLM đông cứng và model SFT.
- Trả lời câu hỏi "sao không gắn CONSTRUCT lên AffectGPT-RL cho cao hơn".
- Thêm một điểm cho câu chuyện: MLLM đông cứng + CONSTRUCT đạt mức tương đương AffectGPT-RL tái lập (68,52 so với 67,86–68,35).

**Cách viết.**
> "Construction requires a diverse crowd. On a supervised fine-tuned model it still improves over a single answer by 6.2 points, but the released RL-trained model returns the same label set in all sixteen samples for 36% of clips, and construction adds nothing (+0.07 over MBR). Because the two checkpoints do not share a training lineage, we do not attribute the collapse to RL itself."

**Vị trí.** Phụ lục H (đã có hai bảng), một câu ở §4.2 "Comparison with trained systems" hoặc Limitations.

### Khối 4: RQ3, độ dày tham chiếu

#### Mục 14: số nhóm theo từng phía

| Số nhóm (trung bình 5 bánh) | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Tham chiếu | 2,19 | 1,74 | 1,66 | 0,98 |
| Mỗi câu trả lời | 1,39 | 1,31 | 1,42 | 1,54 |
| CONSTRUCT | 1,71 | 1,50 | 1,65 | 1,83 |
| Tỉ lệ (clip, bánh) có đúng 1 nhóm: tham chiếu / CONSTRUCT | 23% / 46% | 41% / 60% | 45% / 48% | 74% / 39% |

**Ý nghĩa.**
- Tham chiếu dao động hơn gấp đôi giữa các benchmark. Đám đông gần như hằng số, và còn ngược chiều.
- CONSTRUCT thiếu nhãn trên tập dày và thừa nhãn trên EmoS; OV-MERD+ là tập duy nhất mà hai phân bố khớp nhau.

**Ảnh hưởng tới bài.** RQ3 được đặt ở mức nhóm, đúng với cách metric chấm. Thay số từ/tham chiếu bằng số nhóm/tham chiếu (trung bình 5 bánh) trong hình độ dày.

**Cách viết.**
> "References differ more than twofold in the number of wheel groups per clip (2.19 on MER2025-FG to 0.98 on EmoS-MELD, averaged over the five wheels), while the crowd names 1.3–1.5 groups per answer on every benchmark, and the most on the sparsest one."

**Vị trí.** §4.4, panel đầu của hình độ dày.

#### Mục 15: làm thưa tham chiếu có kiểm soát (MER2025-FG, 20 seed)

Một "cảm xúc" là cụm từ có cùng nhóm trên cả 5 bánh; làm thưa là xóa ngẫu nhiên cả cụm cho tới khi còn tối đa k cụm (20 seed). Độ dày đo bằng số nhóm trung bình trên 5 bánh.

| Giữ tối đa k cảm xúc | Nhóm/tham chiếu (5 bánh) | β\* | τ\* | Lợi β\* so với β = 1 |
|---|---|---|---|---|
| Gốc | 2,19 | 2,25 | 0,10 | +4,43 |
| 3 | 1,73 | 2,17 | 0,19 | +2,59 |
| 2 | 1,30 | 1,62 | 0,31 | +1,32 |
| 1 | 0,72 | 1,43 | 0,44 | +0,63 |
| EmoS tự nhiên | 0,98 | 1,0 | | 0 |

3B và MiniCPM-o ở mức 1 cảm xúc (0,72 nhóm): β\* 1,11 và 1,24, so với EmoS tự nhiên 0,75 và 1,0.

**Ý nghĩa.**
- Làm thưa đẩy β\* và τ\* theo đúng chiều dự đoán, nên có quan hệ nhân quả.
- Nội suy ở đúng độ dày của EmoS (0,98 nhóm) cho β\* khoảng 1,5: độ dày giải thích khoảng 60% sự dịch chuyển từ 2,25 về 1,0 trên 7B, và gần như toàn bộ trên 3B và MiniCPM-o.
- Phần còn lại trên 7B do thành phần tham chiếu (từ vựng đóng GoEmotions, nguồn sitcom): ngay cả khi thưa hơn EmoS (0,72 nhóm), bản làm thưa vẫn chọn β\* 1,43.

**Ảnh hưởng tới bài.** Claim RQ3: "độ dày là nguyên nhân chính, có kiểm soát; thành phần tham chiếu là nguyên nhân phụ".

**Cách viết.**
> "Thinning MER2025-FG references by removing whole emotions, with clips and predictions fixed, moves the best β from 2.25 to about 1.5 at the density of EmoS-MELD (0.98 groups per clip) and the best threshold from 0.10 to about 0.4. Density thus accounts for most of the shift between benchmarks with the main backbone, and nearly all of it with the other two; the remainder reflects reference composition."

**Vị trí.** §4.4 Controlled thinning + panel hình.

#### Mục 16: giới hạn 4 nhãn của bộ trích

**Kết quả.**
- Bỏ giới hạn hoặc nâng lên 8 chỉ thêm 0,01–0,12 từ mỗi câu.
- CONSTRUCT đổi ≤ 0,5 điểm (ví dụ OV 68,52 / 68,62 / 68,52).
- β\* đổi ≤ 0,25.

**Ý nghĩa.** Đám đông thưa là tính chất của MLLM, không phải do bị cắt nhãn.

**Ảnh hưởng tới bài.** Chặn một phản biện. Một câu là đủ.

**Cách viết.**
> "The extractor's four-label cap does not bind: removing it adds at most 0.1 words per answer and changes EW-F by at most 0.5."

**Vị trí.** Phụ lục Protocol, hoặc chú thích ở §4.4.

#### Mục 17: đường β và chuyển tham số

**Kết quả.**
- Tập dày: EW-F tăng theo β tới khoảng 2 (MER25 từ 64,68 lên 69,11).
- EmoS: đỉnh ở β 0,75–1,0, giảm còn 54,32 ở β = 3.
- β chọn trên tập dày mất 1,77–3,49 trên EmoS; τ mất 2,3–4,9; k mất 2,7–4,8.
- β chọn trên EmoS bằng 1, tức chính CONSTRUCT.

**Ý nghĩa.**
- Không có một cấu hình nào tốt cho mọi benchmark.
- β = 1 là lựa chọn có tổn thất tệ nhất thấp nhất khi không biết độ dày. Đây là lý do nguyên tắc để giữ CONSTRUCT không tham số.

**Ảnh hưởng tới bài.** Thông điệp thực dụng cho cộng đồng: không chuyển tham số decoder giữa các benchmark OV-MER; báo độ dày tham chiếu khi công bố.

**Cách viết.**
> "Any β, τ or k selected on a densely annotated benchmark loses 1.8–4.9 points on EmoS-MELD, whereas the value selected on EmoS-MELD coincides with the parameter-free rule. We therefore recommend reporting reference density alongside OV-MER results and not transferring decoder settings across benchmarks."

**Vị trí.** §4.4 Transfer + heatmap ở phụ lục (`app_lobo`).

#### Mục 18: đám đông có đoán được độ dày?

**Kết quả.**
- Trong một tập: Spearman giữa số nhóm/câu trả lời và số nhóm tham chiếu (5 bánh) là +0,23 / +0,31 / +0,18 / +0,04.
- Giữa các tập (leave-one-set-out): đoán EmoS 2,03 so với thật 0,98; R² theo clip âm ở cả 4 tập (−1,45 / −0,18 / −0,11 / −6,58).

**Ý nghĩa.** Độ dày là thuộc tính của quy trình gán nhãn, không nhìn thấy từ đám đông. Không có cơ sở cho module tự điều chỉnh số nhãn khi không có nhãn.

**Ảnh hưởng tới bài.** Biện minh cho quyết định không thêm module adaptive. Trả lời trước câu hỏi "sao không học số nhãn từ đám đông".

**Cách viết.**
> "Crowd statistics track reference density only weakly within a benchmark (Spearman at most 0.31) and not across benchmarks: a predictor fitted on the other three sets expects 2.03 groups per clip on EmoS-MELD, which has 0.98. Density is a property of the annotation protocol that the model cannot observe."

**Vị trí.** §4.4, hai câu.

### Khối 5: mở rộng phương pháp

#### Mục 19–20: mục tiêu corpus (B) và chỉnh mật độ (C)

**Thiết kế.**
- A: CONSTRUCT.
- B: tối ưu EW-F kỳ vọng trên cả corpus bằng coordinate ascent trên các tập ứng viên của từng clip. Không dùng nhãn, nhưng cần cả tập test (transductive).
- C: đánh trọng số mẫu cho khớp phân phối số nhóm của tham chiếu (oracle, chẩn đoán).
- D: B kết hợp trọng số của C.

**Kết quả.**

| | MER25 | MER26 | OV | EmoS | Gộp 7B | Gộp 3B | Gộp MiniCPM-o |
|---|---|---|---|---|---|---|---|
| A | 64,67 | 72,13 | 68,52 | 59,99 | | | |
| B | 65,86 | 73,29 | 69,67 | 60,57 | | | |
| B − A | +1,20 | +1,16 | +1,15 | +0,58 | **+1,02 [+0,70; +1,35]** | +0,91 | +0,70 |
| C − A | +1,84 | +0,65 | +0,85 | −1,39 | +0,49 [+0,08; +0,90] | −0,00 | +0,37 |
| D − C | −0,25 | +0,80 | +0,68 | +1,21 | +0,61 | +0,84 | +0,46 |

C đánh trọng số theo số nhóm trung bình 5 bánh (làm tròn). Q3 ĐẠT ở cả ba backbone.

**Ý nghĩa.**
- CONSTRUCT tối ưu F của từng clip, còn metric tính F trên corpus (trung bình P và R trước rồi mới tính F). Lệch mục tiêu này làm mất khoảng 1 điểm, và sửa được mà không cần nhãn.
- B ra thêm 0,25–0,37 từ mỗi clip, đặt vào những clip đám đông có bằng chứng.
- Sửa mật độ bằng đánh trọng số (C, dùng oracle độ dày của tập đích) giúp ở tập dày (MER25 +1,84) nhưng làm hại EmoS (−1,39). Kết quả gộp không ổn định giữa các backbone (+0,49 / −0,00 / +0,37), và C cần nhãn nên không dùng được.
- Lợi của B cộng được vào đám đông đã chỉnh (D − C dương ở 3/4 tập).

**Ảnh hưởng tới bài.**
- Một đóng góp phương pháp mới, cỡ bằng CONSTRUCT − MBR.
- Làm rõ RQ3: trong hai nguồn lệch, lệch mục tiêu sửa được, lệch độ dày thì không.
- Rủi ro: B là transductive. Reviewer sẽ hỏi, và nó không dùng được cho một clip lẻ.
- [Đánh giá] Đề xuất giữ A làm phương pháp chính, trình bày B như "corpus-aware CONSTRUCT" ở §4.4 kèm một dòng ở Bảng A có ghi chú "transductive". Cần user quyết.

**Cách viết.**
> "CONSTRUCT optimises a per-clip F, whereas EW-F pools precision and recall over the corpus. Optimising the corpus objective directly (by coordinate ascent over each clip's candidate sets, using no labels but the whole test pool) adds 1.02 points (95% CI [0.70, 1.35]) and improves every benchmark and backbone. Re-weighting the crowd toward the true reference density, even with oracle knowledge, helps on dense references but hurts on the sparse one, and is unstable across backbones."

**Vị trí.** §4.4 đoạn "Objective mismatch", một dòng Bảng A (nếu user đồng ý), phụ lục cho thuật toán.

---

## C. Claim cũ → claim mới

| Claim / câu trong bản thảo hiện tại | Sửa thành | Căn cứ |
|---|---|---|
| CONSTRUCT tận dụng đồng xuất hiện / cấu trúc chung của các câu trả lời | Lợi ích đến từ quyết định F kỳ vọng trên tần suất nhóm | 02 |
| AUROC nhóm 0,84–0,91 (chỉ bánh 1) | AUROC nhóm duy nhất trên 5 bánh, 0,75–0,81 | 07 |
| CONSTRUCT tốt nhất trong các decoder không nhãn | Cao nhất trong các decoder không nhãn; khi chỉnh tham số trên chính tập chấm, cao nhất 3/4 tập, thua luật ngưỡng trên MER2026-FG | 05, Bảng B |
| CONSTRUCT − MBR không có ý nghĩa trên OV-MERD+ | Trung bình 3 lượt +0,84 (2/3 lượt CI loại 0) | 06a |
| Độ dày tham chiếu giải thích sự đảo cấu hình | Độ dày là nguyên nhân chính (làm thưa giải thích khoảng 60% trên 7B, gần toàn bộ trên 3B và MiniCPM-o); thành phần tham chiếu là phụ | 15 |
| (chưa có) | Đám đông không quan sát được độ dày giữa các benchmark | 18 |
| (chưa có) | Lệch mục tiêu per-clip / corpus là nguồn mất điểm sửa được không cần nhãn (+1,02) | 19–20 |
| (chưa có) | Khoảng trống ráp: ở tập dày là số lượng nhãn, ở tập thưa là xác định nhãn | 11 (phân rã) |
| (chưa có) | CONSTRUCT cần đám đông đa dạng; model RL đã công bố cho đám đông sụp | 12–13 |
| (chưa có) | Đa dạng là của MLLM, bộ trích gần như tất định; giới hạn 4 nhãn không ràng buộc | 09, 16 |

## D. Bố cục đề xuất cho phần thực nghiệm

| Vị trí | Nội dung | Mục |
|---|---|---|
| §4.2 Bảng A (không nhãn) | Greedy, MBR, USC, USC†, Top-k, Majority, LLM fusion, CONSTRUCT (+ B, transductive, nếu user đồng ý); mean ± SD qua 3 lượt | 03, 06a, 19–20 |
| §4.2 Bảng B (một tham số chọn trên tập chấm) | Agent-MER k\*, MultiMER τ\*, CONSTRUCT-β\* | 05 |
| §4.3 RQ1 + hình | AUROC nhóm duy nhất, reliability, độ phủ theo N, risk–coverage; một câu về bộ trích | 07, 08, 09 |
| §4.3 RQ2 + hình | Regret theo độ đa dạng, oracle và phân rã khoảng trống | 10, 11 |
| §4.4 RQ3 + hình | Số nhóm tham chiếu so với đám đông, làm thưa, chuyển tham số, không đoán được độ dày, lệch mục tiêu (B) | 14, 15, 17, 18, 19–20 |
| §5 Bảng ablation | Group top-k, group majority, independent groups, word-level utility | 01, 02, 04 |
| Phụ lục | Cấu hình công bố Agent-MER/MultiMER; bộ trích (09, 16); heatmap chuyển giao; model đã huấn luyện; prompt AffectGPT-RL (06b); bảng oracle đầy đủ; 3B và MiniCPM-o | 05, 06b, 09, 12–13, 16, 17 |
