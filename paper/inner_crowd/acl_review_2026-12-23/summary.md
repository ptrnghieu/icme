# Ba reviewer ACL (mô phỏng) chấm bài F1, 23/12/2026

Bản được chấm: PDF dựng từ `submission/main.tex` ngày 23/12 (33 trang, chưa cắt trang). Ba agent độc lập, chỉ nhận PDF, phiếu chấm và hướng dẫn reviewer hiện hành của ARR; không thấy repo, CLAUDE.md hay nhận xét của nhau. Bản đầy đủ: `R1.md`, `R2.md`, `R3.md` (hai nhận xét về clip ví dụ ở Hình 2 đã bỏ khỏi bản trong repo vì điều khoản MER).

**Giới hạn của phép thử.** Ba agent dùng cùng một model nên có thể cùng sai một kiểu. Số lượng "3/3 nêu ra" không tương đương ba người thật.

## 0. Trạng thái (cùng ngày): đã ghép vào bài, theo yêu cầu "Ghép tất cả" của user

- **Phần đã chốt:** chỉ đổi bốn câu ở mục 5.
- **§3.4, Phụ lục A.2:** Mệnh đề 2 mới. Dạng trong bài: với 1/d ≤ s ≤ d và 1/c ≤ κ ≤ c, λ = 1 giữ ít nhất c(1+√d)²/((1+c)(1+cd)), và không λ cố định nào khác bảo đảm được bằng. Ví dụ đạt dấu bằng chỉ dùng tập con của các từ lấy mẫu, nên trả lời luôn nhận xét của R1 về họ mọi tập con. Nhận xét (ii) đã sửa.
- **Bảng 1:** thêm Clip-F với β chọn trên benchmark. BALANCE (λ chọn tương tự) hơn ở 8/8 ô, 0,1–1,2 điểm, CI loại 0 ở 6/8 ô.
- **§4–§5:** các mục 2.2–2.6 và bảng ở mục 3, cộng EW-F mức 2.
- **Số mới phát sinh khi ghép:** (a) so ở cùng số *nhóm* thay vì cùng số từ, Agent-MER và Top-k chỉ kém 0,1–4,2 điểm (cùng số từ: 2,8–12,7), nên câu cũ "reflects which words are kept, not how many" đã bỏ; (b) 16 câu trả lời của một clip khác cũng phủ 64–69% số nhóm của nhãn (Omni-7B); (c) làm thưa nhãn MER2025-FG còn 0,7 nhóm thì λ = 2 chuyển từ +2,4 thành −0,5 điểm và ngưỡng 0,10 của MultiMER mất 1,8 điểm; (d) Bảng chuyển tham số dùng MiniCPM-o-2.6 thay cho Omni-3B.
- **Chưa làm:** mục 4; câu khai báo hai model cùng dựng trên Qwen2.5-7B (quyết định cũ của user); một câu trong Related Work (phần đã chốt) mà R1 cho là chưa chính xác: "BALANCE determines this size by scoring whole sets under EW-F" (đúng ra là theo mục tiêu suy ra từ EW-F).

## 1. Điểm

| | R1: decoding, lý thuyết quyết định | R2: affective computing | R3: phương pháp thực nghiệm |
|---|---|---|---|
| Soundness | 3,5 | 3,5 | 3 |
| Excitement | 3 | 3 | 3 |
| **Overall** | **3 (Findings)** | **3 (Findings)** | **3 (Findings)** |
| Reproducibility | 4 | 4 | 4 |
| Confidence | 4 | 4 | 4 |

Cả ba ghi sẽ nâng Overall lên 3,5 nếu sửa các điểm dưới đây; không điểm nào cần chạy lại model. Để lên 4, họ đòi bằng chứng ngoài OV-MER hoặc so sánh với người chấm.

Phần đứng vững: cả ba tự kiểm lại chứng minh của hai mệnh đề và thử bằng số, không thấy sai; cả ba tính lại các bảng kết quả và khớp.

Chiều ngược lại: R3 sẽ hạ Soundness xuống 2,5 nếu hai câu về bảo đảm và về mật độ nhãn trong abstract giữ nguyên. R1 sẽ hạ Overall xuống 2,5 nếu ở cùng số từ, phần lớn CI so với Clip-F chứa 0; kết quả đo là 4/8 ô loại 0 (mục 2.4). R3 cũng ghi sẽ nâng điểm kể cả khi số theo từng clip bất lợi, miễn là claim viết đúng theo số đó.

## 2. Các điểm cả ba cùng nêu

### 2.1. Bảo đảm của λ = 1 chỉ đúng với J (đúng; có cách sửa mạnh hơn là thêm điều kiện)

Abstract, đóng góp 2 và kết luận nói "best worst-case guarantee" mà không nói bảo đảm đó tính trên câu trả lời của model. Nghiệm tối ưu của J có EW-F thấp hơn λ = 1 ở 6/8 ô, nên "gần J tối ưu" không giải thích vì sao λ = 1 tốt.

R1 gợi ý một bảo đảm chịu được mật độ nhãn chưa biết. Mình tổng quát cho mọi λ và chứng minh:

> Giả sử nhãn nêu mỗi nhóm nhiều gấp s lần câu trả lời, tức precision kỳ vọng là s·p_i và recall kỳ vọng giữ nguyên. Với κ = p̄/r̄ của các dự đoán cực đại p_i + λ r_i, các dự đoán đó đạt ít nhất
> g_λ(s, κ) = κ(1 + √(sλ))² / ((λ + κ)(1 + sκ)) của điểm cao nhất có thể.
> Nếu chỉ biết s ∈ [1/d, d] và κ ∈ [1/c, c], λ = 1 có phần bảo đảm lớn nhất trong mọi λ cố định.

- *Chứng minh.* Theo Bổ đề 1 với a = s·x, b = y, t² = sλ: F(sx, y) ≤ 2s(x + λy)/(1 + √(sλ))² ≤ 2sC/(1 + √(sλ))², với C = p̄ + λr̄ = (κ + λ)r̄. Chia F(s p̄, r̄) = 2sκ r̄/(1 + sκ) cho cận này được g_λ. Dấu bằng xảy ra với hai tập ứng viên: A có tỉ số κ, B có tỉ số √(λ/s), cùng giá trị p + λr.
- *λ = 1.* g_λ(s, κ) = g_{1/λ}(1/s, 1/κ), và theo log λ thì g_λ tăng tới λ = sκ² rồi giảm. Với λ ≠ 1, số 1 nằm giữa λ và 1/λ, nên g_1(s, κ) > min(g_λ(s, κ), g_λ(1/s, 1/κ)) tại mọi điểm của miền; do đó bảo đảm của λ = 1 lớn hơn.
- *Năm bánh xe.* Khi số clip được tính trên các bánh xe bằng nhau và s chung, phần đạt được không thấp hơn giá trị nhỏ nhất của g_λ(s, κ_w) (tỉ số của hai tổng không nhỏ hơn tỉ số nhỏ nhất); 6.000 bài toán, 0 vi phạm.
- *Khi nào giả thiết đúng.* Bỏ ngẫu nhiên từng nhóm khỏi câu trả lời cho đúng tính chất này với s < 1. Giả thiết vẫn coi nhãn và câu trả lời giống nhau ở mọi mặt trừ mật độ; điều này phải ghi trong bài.
- *Kiểm số* (`explore/ovmer/v66_density_guarantee.py`): 30.000 bài toán ngẫu nhiên, 0 vi phạm; 20.000 ví dụ hai tập đạt đúng dấu bằng; 300 miền đối xứng, không λ nào hơn λ = 1. Với s đo được trên bốn benchmark (0,64–1,62), λ = 1 giữ ít nhất 92% điểm cao nhất có thể (lấy bánh xe thấp nhất; bản đầu của báo cáo ghi 93% vì dùng trung bình năm bánh xe).

Mệnh đề 2 hiện tại là trường hợp s = 1. Bản mới trả lời thẳng câu "vì sao λ = 1 khi không biết nhãn dày hay thưa", và nối phần lý thuyết với §5.4.

### 2.2. "Explains why" ở câu cuối abstract quá mạnh (đúng một phần; đã có thí nghiệm mới ủng hộ)

R1 và R2 đề xuất cùng một phép thử: EmoS có ba người gán mỗi clip, nên đổi số phiếu tối thiểu sẽ đổi mật độ nhãn mà giữ nguyên clip, ngôn ngữ và câu trả lời. Mình đã chạy (`v62_votes.py`):

| Nhãn giữ khi được chọn bởi | Từ/nhãn | λ tốt nhất | EW-F của λ = 1,5 trừ λ = 1 | BALANCE trừ Clip-F |
|---|---|---|---|---|
| Omni-7B, ≥ 1 người | 2,59 | 1,25 | −0,15 [−0,63; +0,28] | +1,04 [+0,62; +1,47] |
| Omni-7B, ≥ 2 người (bản trong bài) | 1,31 | 0,8 | −1,39 [−1,92; −0,86] | +0,09 [−0,40; +0,60] |
| Omni-7B, cả 3 người | 1,08 | 0,8 | −2,35 [−3,11; −1,60] | −0,15 [−0,81; +0,48] |
| MiniCPM-o, ≥ 1 người | 2,59 | 1,1 | −0,42 [−0,85; +0,00] | +1,21 [+0,76; +1,70] |
| MiniCPM-o, ≥ 2 người (bản trong bài) | 1,31 | 0,8 | −1,22 [−1,71; −0,70] | +0,31 [−0,21; +0,87] |
| MiniCPM-o, cả 3 người | 1,08 | 0,7 | −1,72 [−2,48; −0,97] | −0,16 [−0,93; +0,58] |

Tác hại của λ = 1,5 gần như biến mất khi nhãn dày hơn và tăng khi nhãn thưa hơn. Mật độ nhãn vì thế giải thích phần lớn tác hại trên EmoS-MELD, nhưng không phải tất cả: với ≥ 1 phiếu, nhãn có 1,57 nhóm mỗi bánh xe, gần bằng OV-MERD+ (1,66), mà λ tốt nhất là 1,25 và 1,1 thay vì 1,5. Nên thêm phép thử này vào §5.4 và đổi "explains" thành "helps explain".

### 2.3. Mức tăng tính theo từng clip nhỏ hơn EW-F (đúng)

Trung bình F của từng clip, lượt chạy 1 (`v61_per_clip.py`):

| BALANCE trừ | MBR, EW-F | MBR, F từng clip | Clip-F, EW-F | Clip-F, F từng clip |
|---|---|---|---|---|
| Omni-7B, MER2025-FG | +3,88 | +1,90 [+1,09; +2,73] | +2,25 | +0,79 [+0,17; +1,42] |
| Omni-7B, MER2026-FG | +2,52 | +0,48 [−0,33; +1,31] | +1,37 | −0,11 [−0,79; +0,61] |
| Omni-7B, OV-MERD+ | +1,75 | +0,46 [−0,65; +1,62] | +1,45 | +0,40 [−0,50; +1,31] |
| Omni-7B, EmoS-MELD | +1,01 | −0,33 [−0,95; +0,28] | +0,09 | −0,85 [−1,33; −0,35] |
| MiniCPM-o, MER2025-FG | +4,77 | +3,06 [+2,23; +3,91] | +2,84 | +1,57 [+0,82; +2,28] |
| MiniCPM-o, MER2026-FG | +3,67 | +1,98 [+1,16; +2,78] | +1,32 | +0,11 [−0,52; +0,75] |
| MiniCPM-o, OV-MERD+ | +2,72 | +1,38 [+0,40; +2,43] | +0,94 | −0,19 [−1,00; +0,63] |
| MiniCPM-o, EmoS-MELD | +1,22 | +0,06 [−0,59; +0,67] | +0,31 | −0,47 [−0,94; +0,01] |

So với greedy, F từng clip tăng 3,4–12,7 điểm và mọi CI loại 0. So với MBR, CI loại 0 ở 4/8 ô. So với Clip-F, BALANCE hơn trên MER2025-FG, ngang trên MER2026-FG và OV-MERD+, và kém trên EmoS-MELD (với MiniCPM-o, CI chạm 0). Nên đưa bảng này vào phụ lục, nêu số ở §5.2 và nêu giới hạn ở Limitations. Bảng EW-F mức 2 (phần B của `fixes_2026-12-23.md`, đang chờ quyết) trả lời đúng yêu cầu "một thước đo mà BALANCE không tối ưu" của R2: BALANCE cao nhất ở 6/8 ô, và 7/8 ô khi lấy trung bình hai mức.

### 2.4. So với Clip-F ở cùng số từ, mức hơn nhỏ hơn Bảng 1 (đúng)

| | Cùng số từ trung bình, BALANCE trừ Clip-F(β) | Cùng tìm kiếm vét cạn, cấu hình mặc định |
|---|---|---|
| Omni-7B, MER2025-FG | −0,31 [−0,83; +0,20] | +2,32 |
| Omni-7B, MER2026-FG | +0,17 [−0,35; +0,72] | +1,31 |
| Omni-7B, OV-MERD+ | +0,55 [−0,21; +1,33] | +1,47 |
| Omni-7B, EmoS-MELD | +0,86 [+0,44; +1,28] | +0,04 |
| MiniCPM-o, MER2025-FG | +0,82 [+0,24; +1,41] | +3,07 |
| MiniCPM-o, MER2026-FG | +0,66 [+0,14; +1,19] | +1,92 |
| MiniCPM-o, OV-MERD+ | +0,10 [−0,54; +0,74] | +1,04 |
| MiniCPM-o, EmoS-MELD | +0,75 [+0,33; +1,16] | +0,32 |

- Ở cùng số từ, BALANCE hơn trung bình 0,45 điểm; CI loại 0 ở 4/8 ô, cả bốn đều nghiêng về BALANCE. Bài đang viết "differs by less than 0.9 points", thiếu dấu và CI.
- R1 nghi Clip-F thua vì tìm kiếm tham lam. **Không đúng:** khi cả hai cùng vét cạn, BALANCE vẫn hơn ở 8/8 ô.
- Nên thêm: dòng Clip-F(β) chọn bằng nhãn vào khối dưới của Bảng 1 (69,09 / 74,24 / 70,26 / 59,99 và 66,20 / 70,68 / 63,15 / 48,54; BALANCE có λ chọn bằng nhãn hơn ở 8/8 ô), và câu "nghiệm tối ưu của J hơn Clip-F 0,2–1,5 điểm ở cả 8 ô, hai bên đều không có tham số". R1 coi câu này là bằng chứng sạch nhất cho Mệnh đề 1.

### 2.5. Chi phí ghi lệch cấu hình (đúng)

Cấu hình đạt 70,07 tốn 43,1 GPU-giây và 22,1 giây mỗi clip, gấp 10,6 và 2,9 lần AffectGPT-RL. Limitations chỉ ghi "about four times", là số của prompt ngắn.

### 2.6. Mức đồng thuận thiếu mốc ngẫu nhiên (đúng; kết luận không đổi)

Hai câu trả lời của **cùng** một clip chung 10–21% số từ và 38–53% số nhóm; của **hai clip khác nhau** là 3–7% và 19–25%. AUROC của số phiếu nhóm là 0,71–0,81; của một mốc không nhìn clip (độ phổ biến của nhóm) là 0,52–0,65.

### 2.7. Thiếu đoạn về tác động xã hội

ARR cho thêm mục "Ethical considerations" sau kết luận mà không tính trang (`cfp.md`, đọc 23/12).

## 3. Các điểm một hoặc hai reviewer nêu, đã kiểm

| Nhận xét | Ai | Kết quả kiểm |
|---|---|---|
| Phụ lục A.2, nhận xét (ii): "J is an upper bound on the expected EW-F" sai khi có clip bị loại ở một bánh xe | R1 | **Đúng, lỗi toán.** Phản ví dụ: J = 0,667 nhưng EW-F kỳ vọng = 0,75. Cần thêm điều kiện "mọi clip đều được tính". Không ảnh hưởng mệnh đề nào. |
| Phần "không λ nào khác tốt bằng" chứng minh cho họ tập ứng viên bất kỳ, chưa cho họ mọi tập con | R1 | Đúng; thêm một câu nói rõ. |
| BALANCE thêm cảm xúc khi model phân vân, chưa chắc vì người trong clip có nhiều cảm xúc | R1, R2 | **Đúng, và chạm vào title.** Trong các cặp nhóm BALANCE cùng dự đoán, 52–63% được ít nhất hai câu trả lời nêu cùng nhau (MBR: 89–94%). Nhãn chứa cả hai ở 16–28% số cặp trên ba benchmark MER (MBR: 20–42%) và 2–3% trên EmoS-MELD. Số nhóm dự đoán gần như không tương quan với số nhóm của nhãn trong cùng benchmark (ρ −0,10 đến +0,08). Khung "decision under uncertainty" vẫn đúng; cần nói rõ trong Limitations. |
| Chê LLM fusion viết cùng số từ trên mọi benchmark, trong khi BALANCE cũng vậy (2,9 / 2,4 / 2,6 / 3,0) | cả ba | Đúng; bỏ câu đó ở §4.2. |
| Với hai câu trả lời, majority voting (lấy hợp) hơn BALANCE trên các benchmark MER | R1, R2 | Đúng (Omni-7B: 62,01 / 67,65 / 64,97 so với 60,31 / 66,75 / 64,90); §4.4 nên nêu. |
| MBR đã đạt 68,10, tức 6,4 trong 8,3 điểm tăng ở abstract | R2 | Đúng. Bảng 1 đã có số này; abstract chưa nói dùng 16 câu trả lời. |
| Group Top-k thấp hơn Top-k ở 8/8 ô mà bài không nhắc | R3 | Đúng. |
| Bảng 18 thiếu dòng "một câu trả lời làm output" | R3 | Đúng. |
| 5/8 mức hơn Clip-F còn ý nghĩa sau hiệu chỉnh Holm | R3 | Đúng (tính xấp xỉ từ các CI trong bài). |
| Thiếu lý do chọn N, K, M và vai trò của 800 clip EmoS-MELD thử nghiệm | R2, R3 | Đúng; thêm một câu ở phụ lục B. |
| 2.268/5.000 clip EmoS bị loại vì nhãn neutral hoặc unsure | R1, R3 | Đúng; thêm vào Limitations. |
| Hai họ model cùng dựng trên Qwen2.5-7B | R2 (lỗi nhỏ) | Đúng (model card của MiniCPM-o-2.6). Bạn đã chọn không khai báo; giữ nguyên nếu bạn không đổi ý. |
| Nên trích Parambath et al. (NeurIPS 2014) cạnh Mệnh đề 2 | R1, R3 | Chưa mở bài gốc; phải đọc trước khi trích. |

## 4. Không làm

- EW-F của BALANCE khi xáo câu trả lời giữa các clip (R2): trái quyết định ngày 07/12 (không đưa đối chứng hoán vị vào bài). Chỉ báo mốc ngẫu nhiên cho mức đồng thuận.
- Bài toán thứ hai ngoài OV-MER (R1): trái quyết định ngày 23/12.
- So sánh với người chấm trên khoảng 100 clip (R2, R3): điều kiện để lên 4, không cần cho bản nộp này.

## 5. Sửa ở phần đã chốt (cần bạn đồng ý)

1. Abstract: "…and that weighing the two equally has the best worst-case guarantee among fixed trade-offs." → "…and that, **when annotation density is unknown**, weighing the two equally has the best worst-case guarantee among fixed trade-offs."
2. Abstract, câu cuối: "which explains why" → "which **helps explain** why".
3. Abstract: "On OV-MERD+, it raises the score of a frozen 7B model from 61.75 to 70.07, …" → "**With 16 sampled answers per clip**, it raises the score of a frozen 7B model on OV-MERD+ from 61.75 to 70.07, …"
4. Intro, đóng góp 2: "whose fixed trade-off has the best worst-case guarantee" → thêm "**when annotation density is unknown**".

Câu 1 và 4 chỉ đúng khi Mệnh đề 2 đổi sang bản mới ở mục 2.1.

## 6. Dự kiến điểm [Đánh giá]

Bản hiện tại: Overall 3, mức Findings, trùng với lần mình tự chấm. Sau khi sửa: 3–3,5. Hai chỗ khó nâng hơn là Excitement (một bài toán, một metric) và mức hơn Clip-F ở cùng số từ (0,45 điểm). Phân bố thật của ARR tháng 1/2026: 42% bài có trung bình Overall ≥ 3, 11% bài ≥ 3,5.
