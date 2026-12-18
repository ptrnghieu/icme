# Báo cáo kết quả thực nghiệm F1 (CONSTRUCT), bản chi tiết, 17/12/2026

Báo cáo này viết lại toàn bộ kết quả thực nghiệm theo cách đã giải thích trong các buổi trao đổi. Với mỗi thí nghiệm có:
- **câu hỏi** nó trả lời;
- **cách làm**, viết dễ hiểu, có ví dụ khi cần;
- **kết quả** đầy đủ;
- **đọc kết quả**;
- **ý nghĩa** cho claim hoặc giả thuyết của bài;
- **câu tiếng Anh gợi ý** khi viết bài.

Toàn bộ số liệu là số đã chấm, lấy từ report trong `explore/ovmer/` (danh sách ở phụ lục). Mọi thống kê theo nhóm cảm xúc đều tính trên **cả 5 bánh xe**.

---

## Phần 0. Nền tảng cần nắm trước

### 0.1 Bài toán và phương pháp

**OV-MER.** Mỗi clip có frame video, audio và phụ đề. Hệ thống phải trả về một **tập từ cảm xúc tự do**, ví dụ {sad, worried}. Người gán nhãn cũng ghi một tập từ tự do.

**Pipeline của CONSTRUCT cho một clip:**
1. **Sinh đám đông.** Hỏi một MLLM đông cứng (Qwen2.5-Omni-7B) 16 lần bằng prompt mô tả chính thức của OV-MER (lấy mẫu với temperature 1,0, min-p 0,05), cộng thêm một mô tả greedy.
2. **Trích nhãn.** Extractor chính thức (Qwen2.5-7B-Instruct, tối đa 4 nhãn) biến mỗi mô tả thành một tập nhãn. Ta có 16 tập, gọi là **"đám đông bên trong"** (inner crowd).
3. **Chấm một tập ứng viên Y bằng R̂(Y).** Coi mỗi tập trong đám đông là một "đáp án giả". R̂(Y) là trung bình F giữa Y và từng đáp án giả, trong đó F được tính **theo nhóm cảm xúc** và lấy trung bình trên 5 bánh xe. Không dùng nhãn người.
4. **Quyết định.**
   - **MBR** chọn tập có R̂ cao nhất trong 17 tập có sẵn (16 tập lấy mẫu + tập greedy).
   - **CONSTRUCT** bắt đầu từ tập rỗng. Mỗi vòng, nó thử thêm từng từ trong 12 từ được nhiều câu trả lời nêu nhất và giữ từ làm R̂ tăng nhiều nhất. Nó dừng khi không từ nào làm R̂ tăng thật sự, hoặc khi tập đã có 6 từ.
   - Hai cách tối đa **cùng một R̂**. MBR chỉ được chọn tập có sẵn; CONSTRUCT được ráp tập mới, kể cả tập mà không câu trả lời nào nói nguyên vẹn.

**Ví dụ.** Đám đông gồm {sad}×6, {worried}×5, {sad, angry}×3, {nervous, surprised}×2. Tính trên một bánh xe:

| Tập | R̂ |
|---|---|
| {sad} (tập tốt nhất MBR chọn được) | 0,50 |
| {worried} | 0,40 |
| {sad, angry} | 0,44 |
| **{sad, worried}** (CONSTRUCT ráp ra; không câu nào có) | **0,61** |
| {sad, worried, angry} | 0,54 |

CONSTRUCT đi qua các bước: thêm *sad* (0,50) → thêm *worried* (0,61) → thêm *angry* làm giảm (0,54) nên dừng. Nếu người gán ghi {sad, anxious}, CONSTRUCT đúng cả hai nhóm (F = 1), còn MBR chỉ đúng một nửa (F = 0,67).

### 0.2 Năm bánh xe cảm xúc

- Metric đổi mỗi từ sang **nhóm cấp 1** trên 5 bánh xe. Đây là **5 cách phân nhóm khác nhau**, mỗi bánh có 6–7 nhóm, không phải 5 mức chi tiết.
  - Bánh 1: disgusted, happy, mad, sad, scared, surprised.
  - Bánh 4: anger, disgust, fear, genius, joy, sad.
- Cùng một từ có thể vào nhóm khác nhau tùy bánh. Ví dụ *disappointed* là Buồn ở bánh 1, 2, 4 nhưng là Sợ ở bánh 3, 5.
- Các từ đồng nghĩa như *worried*, *anxious*, *nervous* rơi vào cùng một nhóm ở mọi bánh.
- **"Một cảm xúc"** trong báo cáo này là một cụm từ có cùng nhóm trên cả 5 bánh, tức đồng nghĩa hoàn toàn theo metric.

### 0.3 Ba đại lượng điểm số, không được nhầm

| | So với | Lấy trung bình | Cần nhãn? | Dùng ở đâu |
|---|---|---|---|---|
| **R̂** (empirical utility) | 16 câu trả lời của đám đông | trong một clip | không | mục tiêu của MBR và CONSTRUCT; regret |
| **Per-clip F** | nhãn người | trong một clip | có | oracle theo clip, mức sai theo clip |
| **EW-F** (metric chính thức) | nhãn người | P và R trên cả tập trước, rồi mới tính F | có | mọi bảng kết quả |

EW-F với mỗi bánh: lấy trung bình precision và recall của mọi clip, rồi mới tính F = 2P̄R̄/(P̄+R̄); sau đó lấy trung bình 5 bánh.

Vì gộp P và R trước, EW-F **không bằng** trung bình per-clip F. Ví dụ hai clip:
- Clip 1: người gán ghi {a, b, c}, dự đoán {a}. Per-clip F = 0,50.
- Clip 2: người gán ghi {d}, dự đoán {d}. Per-clip F = 1.
- Trung bình per-clip F = 0,75. Còn EW-F: P̄ = 1, R̄ = 0,67, nên F = **0,80**.

Một phép tính đạo hàm cho thấy: trong EW-F, tăng recall có giá trị gấp **(P̄ / R̄)²** lần tăng precision. Hệ quả này dùng lại ở mục 17 và 19–20.

### 0.4 Quy ước thống kê và trạng thái

- **Bốn tập:** MER25 = MER2025-FG (1.000 clip), MER26 = MER2026-FG (997 clip), OV = OV-MERD+ (532 clip), EmoS = EmoS-MELD (1.931 clip).
- **Backbone chính:** Omni-7B. Omni-3B và MiniCPM-o-2.6 dùng để kiểm tra chiều kết quả có lặp lại không.
- **CI:** bootstrap ghép cặp trên clip, 2.000 lượt. **"Gộp"** = trung bình không trọng số của hiệu từng tập.
- **Trạng thái kết quả:**
  - **ĐẠT / KHÔNG ĐẠT:** quyết định đăng ký trước. Quy tắc và ngưỡng được commit trước khi có kết quả.
  - **Mô tả:** đo và báo cáo, không có ngưỡng đạt/trượt.
  - **Làm thêm (post hoc):** phân tích nghĩ ra sau khi đã thấy số. Đây là mức bằng chứng yếu nhất.

---

## Phần 1. Tóm tắt theo claim và giả thuyết

| Claim / giả thuyết | Kết luận | Bằng chứng chính |
|---|---|---|
| **K1.** CONSTRUCT là bộ giải mã không nhãn tốt nhất | **Ủng hộ có điều kiện** | Hơn MBR gộp +1,00; hơn USC, fusion và mọi luật bỏ phiếu. Luật ngưỡng MultiMER với τ công bố hơn trên 2 tập dày |
| **K2.** Cơ chế: quyết định F kỳ vọng trên đồng thuận theo nhóm | **Ủng hộ; bác phần "đồng xuất hiện"** | Mục 01, 04 (có đóng góp); mục 02 (tương đương giả định độc lập) |
| **RQ1.** Đám đông chứa thông tin hữu ích ở mức nhóm | **Ủng hộ**, kèm giới hạn calibration | AUROC 0,75–0,81; phủ 86–91% nhóm đúng; đa dạng đến từ MLLM |
| **RQ2.** Ráp tốt hơn chọn ở clip mơ hồ | **Ủng hộ về hướng; lợi ích thực hiện được nhỏ** | Regret dồn vào clip bất đồng; khoảng trống oracle 4,7–8,3 điểm, CONSTRUCT lấy 6–25% |
| **RQ2b.** Ráp cần một đám đông đa dạng | **Ủng hộ** (mô tả) | Model SFT có ích, model RL không |
| **RQ3.** Độ dày tham chiếu quyết định cấu hình tối ưu | **Ủng hộ mạnh** | Làm thưa giải thích khoảng 60% đến gần toàn bộ; đổi cách gộp nhãn cho thấy cả chiều ngược lại; đám đông không đoán được độ dày |
| **Mở rộng.** Lệch giữa mục tiêu theo clip và metric theo corpus | **Ủng hộ** (Q3 ĐẠT) | +1,02 không cần nhãn, ở mọi tập và mọi backbone |
| **Chi phí** | **Đổi kết luận** | Độ trễ ngang AffectGPT-RL khi tính từ video thô; tốn GPU khoảng 3,6 lần |

---

## Phần 2. Kết quả chính

### 2.1 Bộ giải mã không nhãn (Omni-7B, một lượt)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Một câu trả lời (trung bình 16 vị trí) | 53,33 | 60,58 | 59,60 | 51,69 |
| MBR | 63,03 | 70,98 | 68,21 | 59,07 |
| **CONSTRUCT** | **64,67** | **72,13** | **68,52** | **59,99** |
| CONSTRUCT − MBR | +1,64 [+0,98; +2,27] | +1,15 [+0,59; +1,71] | +0,30 [−0,36; +1,08] | +0,91 [+0,48; +1,36] |

- **Gộp CONSTRUCT − MBR:** +1,00 [+0,71; +1,31] (7B); +1,44 (3B); +1,74 (MiniCPM-o).
- **Các quyết định đăng ký trước đã chấm (08–13/12):**
  - CONSTRUCT hơn Greedy và USC trên mọi tập và mọi backbone (D1, D2, D9, D11, D14, D16).
  - CONSTRUCT hơn MBR trên MiniCPM-o ở cả 4 tập (D15).
  - Trên Omni-7B tại OV-MERD+, CONSTRUCT − MBR không có ý nghĩa ở lượt gốc (D8 KHÔNG ĐẠT); xem mục 06a.

**Đọc kết quả.**
- So với một câu trả lời đơn lẻ, tổng hợp 16 câu thêm 9–11 điểm. Phần lớn là lợi của việc tổng hợp nói chung.
- Ráp so với chọn thêm khoảng 1 điểm nữa, nhỏ nhưng nhất quán trên 3 backbone.

### 2.2 Mỗi phương pháp chọn một tham số trên chính tập chấm (Bảng B)

Mỗi phương pháp được chỉnh tham số của mình bằng nhãn của chính tập đang chấm, nên đây là mức trần cho cả ba:
- Agent-MER chỉnh k (giữ từ có ít nhất k câu nêu);
- MultiMER chỉnh ngưỡng τ;
- CONSTRUCT chỉnh β (β > 1 ưu tiên recall, β < 1 ưu tiên precision).

| CONSTRUCT-β\* trừ… | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Agent-MER k\* (7B) | +1,17 [+0,61; +1,80] | +0,82 [−0,03; +1,70] | +2,06 [+1,10; +3,12] | +2,59 [+1,87; +3,32] |
| MultiMER τ\* (7B) | +1,27 [+0,59; +2,03] | **−0,97 [−1,75; −0,14]** | +1,57 [+0,66; +2,50] | +2,24 [+1,57; +2,94] |
| MultiMER τ\* (3B) | +0,62 | **−1,16** | +1,58 | +2,01 |

MiniCPM-o trên MER26: hòa (−0,12).

**Đọc kết quả.** Khi chỉnh công bằng cho cả ba, CONSTRUCT-β cao nhất ở 3/4 tập. Nó chỉ thua luật ngưỡng trên MER2026-FG, tập có tham chiếu dày.

**Ý nghĩa cho K1:** không được viết "tốt nhất mọi nơi". Viết đúng: tốt nhất 3/4 tập khi chỉnh công bằng; trên tập dày, luật ngưỡng ngang hoặc hơn.

---

## Phần 3. Khối 1: phương pháp có hoạt động đúng như claim không (K1, K2)

### Mục 01. Bỏ quy tắc F kỳ vọng, chỉ bỏ phiếu theo nhóm — Q1 ĐẠT

**Câu hỏi.** CONSTRUCT có hai thành phần: (a) đếm đồng thuận theo nhóm cảm xúc, (b) dùng F kỳ vọng để quyết định giữ bao nhiêu nhãn. Nếu giữ (a), bỏ (b), thì mất bao nhiêu?

**Cách làm.** Coi 16 câu trả lời như 16 lá phiếu.
1. **Kiểm phiếu theo cảm xúc:** tỉ lệ lá phiếu nhắc tới mỗi cảm xúc, trung bình trên 5 bánh.
2. **Mỗi cảm xúc cử một từ đại diện:** từ được nhiều phiếu ghi nhất trong cụm. Bước này cần vì metric nhận đầu vào là từ, nó tự đổi từ sang nhóm khi chấm, nên phương pháp phải nộp từ chứ không nộp tên nhóm.
3. **Quyết định giữ bao nhiêu, bằng ngưỡng cố định:**
   - **Group-TopK:** giữ k cảm xúc nhiều phiếu nhất, với k = trung vị số cảm xúc trong một lá phiếu.
   - **Group-Majority:** giữ mọi cảm xúc được ít nhất một nửa số lá phiếu nhắc tới.

**Ví dụ** (đám đông ở 0.1): Buồn 9/16 = 56%, Sợ 7/16 = 44%.
- Majority giữ Buồn, bỏ Sợ (dưới 50%), ra {sad}.
- TopK: 11/16 lá chỉ có 1 cảm xúc, nên k = 1, ra {sad}.
- CONSTRUCT ra {sad, worried}, vì thêm Sợ làm F kỳ vọng tăng.

**Kết quả.**

| CONSTRUCT − baseline | MER25 | MER26 | OV | EmoS | Gộp 7B | Gộp 3B | Gộp MiniCPM-o |
|---|---|---|---|---|---|---|---|
| Group-TopK | +13,00 | +9,65 | +7,53 | +5,06 | **+8,81 [8,18; 9,50]** | +9,64 | +13,16 |
| Group-Majority | +4,19 | +5,79 | +3,53 | +4,96 | **+4,62 [4,06; 5,18]** | +5,80 | +5,67 |

Số từ trung bình mỗi clip: TopK 1,8–2,1; Majority 3,4–5,1; CONSTRUCT 2,1–2,5.

**Đọc kết quả.**
- Đếm theo nhóm thôi chưa đủ.
- TopK ra quá ít nhãn, vì mỗi câu trả lời chỉ nêu 1–2 cảm xúc nên k gần như luôn nhỏ.
- Ngưỡng 50% không thích nghi được với từng clip: 44% ủng hộ có thể đã đủ mạnh để giữ, như nhóm Sợ trong ví dụ.
- CONSTRUCT thêm một nhóm khi lợi về recall lớn hơn thiệt về precision, **tính riêng cho từng clip**.

**Ý nghĩa cho K2:** quy tắc quyết định số nhãn là **thành phần quan trọng nhất**.

> "Counting agreement at the group level is not sufficient on its own: voting over emotions with a fixed top-k or majority cutoff loses 4.6–8.8 EW-F points on average, because a fixed cutoff cannot adapt the number of groups to the strength of the evidence in each clip."

### Mục 02. Giả định các nhóm độc lập (Marginal expected-F) — Q1 KHÔNG ĐẠT

**Câu hỏi.** Việc so tập ứng viên với **từng câu trả lời thật** có giúp gì không? So với từng câu thì giữ được thông tin "nhóm nào đi cùng nhóm nào trong một câu" và "mỗi câu nêu mấy nhóm".

**Cách làm.**
- Bỏ 16 lá phiếu thật, chỉ giữ **bảng tổng**: tỉ lệ ủng hộ từng nhóm.
- Tưởng tượng một "cử tri ảo" đánh dấu từng nhóm **độc lập** theo đúng các tỉ lệ đó, rồi tính F kỳ vọng so với cử tri ảo này. Phép tính chính xác bằng quy hoạch động.
- Mọi thứ khác giữ nguyên CONSTRUCT: cùng 12 ứng viên, cùng cách thêm từ, cùng tối đa 6 từ.

**Ví dụ** (đám đông ở 0.1). Trong 16 phiếu thật, **không phiếu nào có cả Buồn lẫn Sợ**. Cử tri ảo thì ghi cả hai với xác suất 0,56 × 0,44 ≈ 25%. Dù vậy, hai cách cho **cùng thứ hạng**:

| Tập | So với phiếu thật (CONSTRUCT) | So với cử tri ảo (Marginal-EF) |
|---|---|---|
| {sad} | 0,50 | 0,53 |
| {sad, worried} | **0,61** | **0,66** |
| {sad, worried, angry} | 0,54 | 0,61 |

**Kết quả.** CONSTRUCT − Marginal-EF, gộp:
- 7B −0,05 [−0,25; +0,16]
- 3B −0,14 [−0,33; +0,05]
- MiniCPM-o −0,28 [−0,50; −0,07]

Mọi tập nằm trong ±0,5.

**Đọc kết quả.** Toàn bộ thông tin CONSTRUCT dùng được nằm trong **mức ủng hộ của từng nhóm**. Cấu trúc đồng xuất hiện không thêm gì.

**Ý nghĩa cho K2:**
- Bác một cơ chế bản thảo đang nêu. **Bỏ câu "preserves the co-occurrence of groups … instead of assuming independent labels"** trong `sec_method.tex`.
- CONSTRUCT nên được mô tả là quy tắc tối đa F kỳ vọng trên mức ủng hộ theo nhóm. Cách mô tả này nối thẳng với lý thuyết tối ưu F (Jansche 2007; Ye et al. 2012).
- Gọi là "mức ủng hộ", không gọi là "xác suất": mục 07 cho thấy nó chưa được hiệu chỉnh.

> "Computing the expectation from per-group support under an independence assumption gives the same result as using the full answers (−0.05 [−0.25, 0.16]), so co-occurrence structure among the answers is not what drives the gain."

### Mục 03. Để LLM tự viết tập tổng hợp (fusion) — Q2 ĐẠT

**Câu hỏi.** Thay vì quy tắc, nếu đưa 16 mô tả cho một LLM và bảo nó **tự viết** một tập nhãn tổng hợp thì sao? USC thì bảo LLM *chọn* một câu; fusion bảo LLM *viết* tập mới.

**Cách làm.** Extractor (Qwen2.5-7B-Instruct) đọc 16 mô tả và viết ra một tập nhãn (greedy, tối đa 128 token).

**Kết quả.**

| | MER25 | MER26 | OV | EmoS | Gộp |
|---|---|---|---|---|---|
| Fusion | 64,20 | 69,34 | 67,71 | 58,09 | |
| CONSTRUCT − fusion | +0,47 [−0,43; +1,38] | +2,80 [+1,68; +3,96] | +0,80 [−0,44; +2,07] | +1,90 [+1,20; +2,61] | **+1,49 [+0,99; +2,01]** |

Thêm:
- Fusion ra 3,3–3,6 từ.
- Chỉ 2–3% từ không có trong 16 câu trả lời.
- Tốn thêm 2,72 giây/clip.

**Đọc kết quả.** LLM gần như không mang thêm thông tin mới. Nó chỉ gộp lại, ra nhiều từ hơn mà kém chính xác hơn quy tắc F kỳ vọng.

**Ý nghĩa cho K1:** trả lời trước phản biện hiển nhiên "sao không để LLM tự gộp".

> "Asking an LLM to write a consolidated label set from the 16 descriptions is 1.49 points below CONSTRUCT on average (95% CI [0.99, 2.01]); the LLM rarely introduces words absent from the answers (2–3%) and adds a further LLM call per clip."

### Mục 04. Đếm theo từ thay vì theo nhóm (Word-CONSTRUCT) — Q1 ĐẠT

**Câu hỏi.** Giữ quy tắc F kỳ vọng, bỏ bước đổi sang nhóm cảm xúc. Mất bao nhiêu?

**Cách làm.** Giữ nguyên thuật toán, chỉ thay F theo nhóm bằng F trên **từ nguyên văn**. Khi đó *worried* và *anxious* bị coi là khác nhau.

**Ví dụ.** Đám đông gồm *sad*×5, *anxious*×4, *worried*×4, *nervous*×3 (theo nhóm: Sợ 11/16, Buồn 5/16).
- CONSTRUCT theo nhóm ra {anxious}: chọn nhóm Sợ trước; thêm *sad* làm điểm giảm; thêm *worried* không thêm gì.
- Word-CONSTRUCT ra {sad, anxious, worried}: theo từ, *sad* có 5 phiếu, nhiều nhất, nên được chọn trước; sau đó nó thêm các từ đồng nghĩa vì mỗi từ đều "khớp" thêm vài câu.
- Nếu người gán ghi {worried}: CONSTRUCT đạt F = 1, Word-CONSTRUCT đạt 0,67.

**Kết quả.** CONSTRUCT − Word-CONSTRUCT, gộp:
- 7B **+0,90 [+0,51; +1,32]**. Từng tập: +2,00 / +0,08 / +0,50 / +1,02; MER26 và OV không có ý nghĩa.
- 3B +1,69; MiniCPM-o +3,95.
- Bản theo từ ra 3,0–3,9 từ, so với 2,1–3,1.

**Đọc kết quả.**
- Đếm theo từ thì từ đồng nghĩa **chia phiếu**, nên đồng thuận thật bị đánh giá thấp.
- Bản theo từ còn **thêm thừa** từ đồng nghĩa, vốn vô ích với metric.
- Đóng góp lớn hơn khi model dùng từ đa dạng (MiniCPM-o).

**Ý nghĩa cho K2:** thành phần thứ hai có đóng góp **vừa phải và nhất quán**.

**Tổng hợp mục 01, 02, 04:**

| | Quyết định bằng F kỳ vọng | Ngưỡng cố định |
|---|---|---|
| Đếm theo nhóm | **CONSTRUCT** | Majority −4,62; TopK −8,81 |
| Đếm theo từ | −0,90 | — |
| Theo nhóm, giả định độc lập | −0,05 (tương đương) | — |

> "Both components matter, in this order: replacing the expected-F decision with a fixed cutoff costs 4.6–8.8 EW-F points, and measuring agreement on exact words instead of emotion groups costs 0.9–4.0 points."

### Mục 05. Luật của Agent-MER và MultiMER với cấu hình công bố — mô tả

**Câu hỏi.** Hai bài trước dùng luật đếm phiếu đơn giản: Agent-MER giữ từ có ít nhất k phiếu; MultiMER giữ từ có điểm vượt ngưỡng τ. Với cấu hình như bài gốc công bố, các luật này so với CONSTRUCT thế nào?

**Kết quả (7B).**
- **Agent-MER**, k = 7/16 (đổi từ 4/10 của bài gốc): CONSTRUCT hơn **+10,95** gộp. Luật này quá chặt, chỉ ra khoảng 1,5 từ.
- **MultiMER**, τ = 0,29: CONSTRUCT − MultiMER = **−0,68 [−1,19; −0,15]** gộp.
  - Từng tập: −2,06 / −2,99 / +0,03 / +2,30.
  - Gộp trên backbone khác: 3B −0,42; MiniCPM-o +0,49.

**Đọc kết quả.**
- τ = 0,29 được MultiMER chọn qua các lần nộp lên leaderboard test MER2025 (§3.3 bài gốc). Nó vì thế đã "biết" tham chiếu kiểu dày, nên mạnh trên hai tập MER và thua 2,3 điểm trên EmoS (thưa).
- Trên cả 4 tập, τ\* chọn trong Bảng B đều ≥ τ = 0,29. Dòng cấu hình công bố không thêm thông tin so với Bảng B.

**Ý nghĩa cho K1:** claim phải có điều kiện.
- Đặt Agent-MER và MultiMER ở Bảng B; cấu hình công bố là một câu ở phụ lục.
- Bỏ các dòng chỉnh trên MER2025-FG.

### Mục 06a. Ba lượt lấy mẫu độc lập — mô tả (mới có 2/4 tập)

**Câu hỏi.** Lấy mẫu lại 16 câu trả lời mới (seed khác) thì kết quả có ổn định không?

**Kết quả (seed 1000 / 2000 / 3000).**

| Mean ± SD | Greedy | Top-k | Majority | MBR | CONSTRUCT | CONSTRUCT − MBR từng lượt |
|---|---|---|---|---|---|---|
| MER25 | 54,64 ± 0,05 | 57,97 ± 0,25 | 47,26 ± 0,18 | 62,71 ± 0,31 | **64,78 ± 0,50** | +1,64 / +1,94 / +2,62 (mọi CI loại 0) |
| OV | 61,75 ± 0,17 | 65,09 ± 0,65 | 57,68 ± 0,58 | 68,10 ± 0,13 | **68,94 ± 0,47** | +0,30 [−0,36; +1,08] / +1,48 [+0,52; +2,49] / +0,74 [+0,07; +1,38] |

**Đọc kết quả.**
- CONSTRUCT cao nhất ở 6/6 lượt.
- Trên OV, lượt gốc đang dùng trong bài lại là **lượt kém nhất**; trung bình 3 lượt CONSTRUCT − MBR là **+0,84**.
- Độ dao động giữa các lượt (SD khoảng 0,5) cùng cỡ với hiệu so với MBR, nên phải báo theo nhiều lượt.

**Ý nghĩa:**
- Củng cố K1. Bảng A nên báo mean ± SD.
- Câu "không có ý nghĩa trên OV-MERD+" sẽ được thay bằng số trung bình.
- Còn thiếu MER26 và EmoS (notebook 40).

### Mục 06b. Cùng prompt trả lời ngắn với AffectGPT-RL — mô tả (prereg 5)

**Câu hỏi.** Bảng độ trễ so với AffectGPT-RL dùng prompt trả lời ngắn của AffectGPT-RL. Ở prompt đó, độ chính xác của CONSTRUCT là bao nhiêu?

**Kết quả đã chấm (OV-MERD+)**, theo `v20_report_prereg5_agrl_2026-12-16.md`:

| | CONSTRUCT N = 16 | N = 8 | N = 4 | Greedy | MBR | So với prompt chính thức |
|---|---|---|---|---|---|---|
| Omni-7B | 66,58 [64,00; 69,05] | 66,03 | 65,01 | 62,46 | 66,11 | −1,94 [−3,64; −0,20] |
| MiniCPM-o | 65,44 [62,81; 67,71] | 64,59 | 62,98 | 57,37 | 64,21 | +3,31 [+1,34; +5,28] |
| AffectGPT-RL | 68,05 (công bố) / 67,96 (tái lập) | | | | | |

> **Lưu ý:** bảng tổng hợp đã sửa trên GitHub (commit ec07d92) ghi 68,08 / 67,03 / 67,11 / −0,44 cho Omni-7B. Các số đó không khớp kết quả đã chấm. Báo cáo này dùng số đã chấm.

**Đọc kết quả.** Ở prompt ngắn, CONSTRUCT vẫn hơn Greedy và MBR. Với Omni-7B, nó kém prompt chính thức 1,94 điểm và thấp hơn AffectGPT-RL khoảng 1,5 điểm.

**Ý nghĩa:** số chính của bài dùng prompt chính thức của OV-MER; phụ lục chi phí nêu EW-F ở prompt ngắn để minh bạch.

### Bổ sung. Độ trễ đầu-cuối từ video thô — mô tả (notebook 41)

**Câu hỏi.** Bảng độ trễ cũ không công bằng: AffectGPT-RL đọc ảnh mặt đã cắt sẵn bằng OpenFace và **không tính** thời gian cắt mặt. Nếu đưa vào một **video hoàn toàn mới** thì sao?

**Cách làm.**
- Cùng một phiên Kaggle (2 × T4, 4 vCPU), cùng 48 clip OV-MERD+, mỗi lần một clip, chỉ có mp4 và phụ đề.
- AffectGPT-RL chạy **đúng tiền xử lý của MERTools**: ffmpeg tách audio 16 kHz, OpenFace 2.2 cắt mặt.
- Kiểm tra độ trung thực: 47/47 clip có đúng số frame mặt như dữ liệu phát hành; độ lệch pixel trung vị 0,05.

**Điều kiện so sánh: giống và khác nhau.**

| | AffectGPT-RL | CONSTRUCT (Omni-7B) |
|---|---|---|
| Máy | cùng phiên Kaggle: 2 × T4, 4 vCPU Intel Xeon 2,0 GHz | như bên trái |
| Clip | cùng 48 clip OV-MERD+ (seed 0); bỏ 1 clip warm-up | như bên trái |
| Đầu vào | chỉ file mp4 và phụ đề | như bên trái |
| Cách gọi | mỗi lần một clip; không dùng lại cache giữa các clip | như bên trái (prefix cache xóa trước mỗi lần gọi) |
| Prompt | prompt trả lời ngắn chính thức của AffectGPT-RL | **cùng prompt** (prereg 5) |
| Tiền xử lý | ffmpeg 16 kHz + OpenFace 2.2 (đúng lệnh MERTools) | đọc frame và audio trực tiếp từ mp4 |
| Engine | code phát hành (transformers, fp16, chia 2 GPU) | vLLM 0.34, tensor parallel 2 |
| CUDA graphs | không | không (eager) |
| Trích nhãn | extractor chính thức, 1 mô tả | extractor chính thức, N mô tả |

**Kết quả: tách theo khâu (giây/clip, trung bình 47–48 clip).**

| Khâu | Chạy trên | AffectGPT-RL | Greedy | CONSTRUCT N = 8 | CONSTRUCT N = 16 |
|---|---|---|---|---|---|
| Tách audio (ffmpeg) | CPU | 0,14 | — | — | — |
| Cắt mặt (OpenFace + đóng gói `.npy`) | CPU | **5,48** | — | — | — |
| Đọc media | CPU | 0,09 | 0,56 | 0,56 | 0,56 |
| Encoder + Q-Former | GPU | 0,26 | — | — | — |
| Prefill (đọc toàn bộ đầu vào) | GPU | 0,18 | 3,56 | 3,56 | 3,56 |
| Sinh câu trả lời (sau prefill) | GPU | 1,08 (1 câu, khoảng 12 token) | 1,76 (1 câu) | 2,91 (8 câu) | 3,68 (16 câu) |
| Trích nhãn | GPU | 0,52 | 0,46 | 0,84 | 1,13 |
| Ráp tập (CONSTRUCT) | CPU | — | — | 0,004 | 0,004 |
| **Độ trễ đầu-cuối** | | **7,75** | **6,34** | **7,87** | **8,93** |
| trong đó trên CPU | | 5,71 | 0,56 | 0,56 | 0,56 |
| trong đó trên GPU | | 2,04 | 5,78 | 7,31 | 8,37 |
| **GPU-giây** (2 GPU × thời gian GPU) | | **4,07** | 11,55 | 14,60 | 16,71 |
| So với AffectGPT-RL: độ trễ / GPU-giây | | 1,00 / 1,00 | 0,82 / 2,84 | **1,02 / 3,59** | 1,15 / 4,11 |
| *EW-F trên OV-MERD+ ở cùng prompt (tham khảo)* | | *67,96 (tái lập)* | *62,46* | *66,03* | *66,58* |

Ghi chú:
- Phân phối thời gian OpenFace: trung vị 4,10 giây, cao nhất 16,84 giây; tăng theo độ dài clip.
- Kiểm tra độ trung thực: 47/47 clip có đúng số frame mặt như dữ liệu phát hành; độ lệch pixel trung vị 0,05; không clip nào phải dùng lại file phát hành.
- CONSTRUCT ra 230 token cho 8 câu và 458 token cho 16 câu mỗi clip; gần 100% câu tự kết thúc.
- Dòng "sinh câu trả lời" của CONSTRUCT là thời gian một lần gọi sinh trừ đi prefill. Dòng trích nhãn suy ra từ tổng độ trễ trừ đọc media và lần gọi sinh.
- Bảng chi phí trong bài không cần dòng EW-F. Dòng này ở đây chỉ để thấy hai hệ được so ở cùng điều kiện.

**Đọc kết quả.**
- **Độ trễ:** với một video mới, CONSTRUCT N = 8 **nhanh ngang** AffectGPT-RL (7,87 so với 7,75 giây, chênh 2%). N = 16 chậm hơn 15%.
- **Mỗi hệ tốn thời gian ở chỗ khác nhau:**
  - Khoảng 74% thời gian của AffectGPT-RL nằm ở **CPU** (OpenFace).
  - Khoảng 93% thời gian của CONSTRUCT nằm ở **GPU**, chủ yếu là prefill đọc frame thô (khoảng 1.600 token đầu vào, so với vài token đa phương thức của Q-Former) và sinh nhiều câu trả lời.
- **Tài nguyên GPU:** CONSTRUCT tốn khoảng **3,6 lần** (N = 8) và **4,1 lần** (N = 16).
- **Phần do CONSTRUCT gây ra so với Greedy trên cùng backbone:** +1,53 giây (×1,24) ở N = 8, +2,59 giây (×1,41) ở N = 16. Phần còn lại là chi phí của backbone.
- **Những điểm còn khác giữa hai hệ:**
  - Mỗi hệ chạy bằng engine phát hành của nó (transformers so với vLLM); khâu sinh của AffectGPT-RL có thể nhanh hơn nếu có engine tối ưu.
  - OpenFace có thể nhanh hơn trên CPU mạnh hơn, hoặc chạy song song với GPU khi xử lý hàng loạt.
  - Vì vậy kết luận đúng là "ngang nhau khi xử lý từng video trên máy này", không phải "CONSTRUCT rẻ hơn".

**Ý nghĩa:** **đổi kết luận về chi phí.** Bỏ cách nói "CONSTRUCT chậm gấp 3,3 lần"; bảng chi phí báo cả độ trễ đầu-cuối lẫn GPU-giây.

> "From a raw video, CONSTRUCT with eight answers has the same end-to-end latency as AffectGPT-RL (7.9 vs. 7.8 s per clip on two T4 GPUs), because AffectGPT-RL's face extraction (OpenFace, 5.5 s on CPU) dominates its pipeline; CONSTRUCT uses 3.6 times more GPU time."

---

## Phần 4. Khối 2 (RQ1): đám đông chứa thông tin gì

### Mục 07. Tần suất có phân biệt nhãn đúng/sai không (AUROC), và có đọc như xác suất được không (ECE) — mô tả

**Câu hỏi.** Nếu nhiều câu trả lời cùng nhắc một nhóm, nhóm đó có hay đúng không? Con số tần suất có đáng tin như một xác suất không?

**Cách làm.**
- **Ứng viên:** mỗi nhóm cảm xúc xuất hiện trong ít nhất một câu trả lời. Tính trên từng bánh xe rồi gộp cả 5 bánh.
- Mỗi ứng viên có **điểm** (tỉ lệ trong 16 câu nhắc tới nó) và **nhãn đúng/sai** (có trong tham chiếu người gán trên bánh đó không).

**AUROC là gì.** Rút ngẫu nhiên một ứng viên đúng và một ứng viên sai. AUROC là xác suất ứng viên đúng có điểm cao hơn. 0,5 là tung đồng xu; 1 là tách hoàn hảo.

Ví dụ một clip có 4 ứng viên:

| Ứng viên | Điểm | Đúng? |
|---|---|---|
| Buồn | 0,75 | đúng |
| Sợ | 0,40 | đúng |
| Giận | 0,50 | sai |
| Vui | 0,06 | sai |

Có 4 cặp (đúng, sai): Buồn > Giận ✓, Buồn > Vui ✓, Sợ > Vui ✓, Sợ < Giận ✗. AUROC = 3/4 = 0,75.

**ECE là gì.** Ví dụ dự báo thời tiết: nếu đài nói "70% mưa", thì trong những ngày đài nói vậy, khoảng 70% số ngày phải mưa. Cách tính:
- chia ứng viên vào 10 ô theo điểm;
- trong mỗi ô, so điểm trung bình ("model nói") với tỉ lệ đúng thật;
- ECE là độ lệch trung bình, có trọng số theo số ứng viên mỗi ô. 0 là khớp hoàn hảo.

ECE chỉ cho biết độ lệch lớn hay nhỏ, **không cho biết chiều lệch**. Muốn biết chiều thì phải xem từng ô.

**Kết quả (7B).**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| AUROC trên mọi từ ứng viên: theo nhóm / theo từ | 0,761 / 0,578 | 0,831 / 0,616 | 0,774 / 0,589 | 0,772 / 0,584 |
| **AUROC trên nhóm duy nhất** | **0,749** | **0,809** | **0,783** | **0,777** |
| ECE trên nhóm duy nhất | 0,149 | 0,096 | 0,086 | 0,138 |
| Model nói ≈ 6% → đúng thật | 23% | 16% | 15% | 8% |
| Model nói ≈ 53% → đúng thật | 64% | 63% | 50% | 28% |
| Model nói ≈ 97% → đúng thật | 88% | 93% | 88% | 71% |

Backbone khác: AUROC nhóm duy nhất 0,75–0,81 (3B) và 0,71–0,79 (MiniCPM-o).

**Đọc kết quả.**
- **Phân biệt:** tần suất nhóm là tín hiệu **khá** (0,75–0,81). Tần suất từ **yếu** (0,58–0,62, chỉ hơn tung đồng xu một chút), vì từ đồng nghĩa chia phiếu. Số chính là AUROC trên **nhóm duy nhất**: mỗi nhóm chỉ tính một lần mỗi clip và mỗi bánh, tránh đếm trùng từ đồng nghĩa.
- **Hiệu chỉnh đổi chiều theo benchmark:**
  - Ở MER25 (người gán ghi nhiều nhãn), đám đông **thiếu tự tin**: nhóm chỉ 1/16 câu nhắc tới vẫn đúng 23%.
  - Ở EmoS (người gán thường ghi 1 nhãn), đám đông **quá tự tin**: nhóm được nửa số câu nhắc tới chỉ đúng 28%.
  - Hai tập có ECE gần như bằng nhau nhưng lệch theo hai chiều ngược nhau.

**Ý nghĩa.**
- Ủng hộ RQ1: đếm theo nhóm là đúng hướng.
- Đặt **trần** cho mọi bộ giải mã chỉ dựa vào tần suất (xem mục 11).
- **Cầu nối sang RQ3:** CONSTRUCT đọc tần suất như xác suất. Đám đông thiếu tự tin thì CONSTRUCT ra thiếu nhãn; quá tự tin thì ra thừa nhãn (mục 14).

> "Group-level support separates correct from incorrect emotion groups (AUROC 0.75–0.81 on unique groups pooled over the five wheels, against 0.58–0.62 for exact-word support). Its calibration, however, depends on the benchmark: the crowd is under-confident on densely annotated references and over-confident on sparse ones, which anticipates the density effect in §4.4."

### Mục 08. Độ phủ, và độ bất đồng có báo trước lỗi không — mô tả

**Câu hỏi.**
1. 16 câu trả lời có chứa đủ nhãn đúng không?
2. Khi 16 câu trả lời bất đồng, CONSTRUCT có dễ sai hơn không?

**Cách làm: độ phủ.** Với N câu trả lời, tính tỉ lệ nhóm (hoặc từ) trong tham chiếu có xuất hiện trong ít nhất một câu.

**Cách làm: độ bất đồng và mức sai.** Mỗi clip có hai con số:
- **Độ bất đồng:** entropy của phân bố nhóm trong 16 câu, trung bình trên 5 bánh. Đo được không cần nhãn.
- **Mức sai:** 1 − F của CONSTRUCT so với nhãn người trên clip đó.

Rồi tính hai thước đo:
- **Spearman:** xếp các clip theo độ bất đồng và theo mức sai, rồi xem hai bảng xếp hạng giống nhau đến đâu. 1 là trùng hệt, 0 là không liên quan.
- **AURC:** giả sử hệ thống được phép từ chối trả lời. Trả lời dần các clip từ ít bất đồng đến nhiều bất đồng; sau mỗi bước tính mức sai trung bình của các clip đã trả lời; AURC là trung bình các con số đó. **Càng nhỏ càng tốt.** So với hai mốc: sắp ngẫu nhiên, và sắp theo mức sai thật (oracle).

**Ví dụ** với 4 clip:

| Clip | Độ bất đồng | Mức sai |
|---|---|---|
| A | 0,1 | 0,0 |
| B | 0,4 | 0,2 |
| C | 0,8 | 0,6 |
| D | 1,2 | 0,4 |

- Spearman = 0,8: hai bảng chỉ đảo vị trí C và D.
- Trả lời theo thứ tự A, B, C, D, mức sai trung bình lần lượt là 0; 0,10; 0,27; 0,30, nên AURC = **0,17**.
- Mốc ngẫu nhiên: 0,30. Mốc oracle: 0,15. Sắp theo độ bất đồng ở đây gần oracle.

**Kết quả (7B).**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Phủ nhóm N = 1 / 4 / 16 | 45 / 70 / 86% | 55 / 77 / 91% | 56 / 78 / 89% | 55 / 78 / 91% |
| Phủ từ N = 16 | 34% | 20% | 44% | 30% |
| AURC theo độ bất đồng | 0,368 | 0,278 | 0,268 | 0,375 |
| AURC ngẫu nhiên / oracle | 0,401 / 0,210 | 0,328 / 0,132 | 0,360 / 0,147 | 0,480 / 0,209 |
| Spearman(bất đồng, mức sai) | +0,15 | +0,22 | +0,44 | +0,39 |

**Đọc kết quả.**
- **Độ phủ:** 16 câu gần như luôn chứa đúng **họ cảm xúc** (86–91%) nhưng hiếm khi chứa đúng **từ** (20–44%). Thêm một lý do để gộp theo nhóm. Từ N = 8 trở đi, độ phủ tăng chậm.
- **Độ bất đồng:** luôn tốt hơn ngẫu nhiên. Tín hiệu rõ ở OV và EmoS (ρ khoảng 0,4), yếu ở MER25 (0,15), và còn xa mốc oracle.

**Ý nghĩa.**
- Ủng hộ RQ1 và việc gộp theo nhóm.
- Đám đông cho thêm một **ước lượng độ tin cậy miễn phí**: clip bất đồng nên được coi là kém chắc chắn, ví dụ chuyển cho người kiểm tra.

> "Sixteen answers cover 86–91% of the reference groups but only 20–44% of the reference words. Crowd disagreement also flags likely errors: abstaining on the least consistent clips lowers the area under the risk–coverage curve from 0.33–0.48 (random order) to 0.27–0.37."

### Mục 09. Đa dạng đến từ MLLM hay từ extractor — mô tả

**Câu hỏi.** Pipeline có hai nguồn ngẫu nhiên: MLLM lấy mẫu khi viết mô tả (temperature 1,0), và extractor lấy mẫu khi đọc mô tả (temperature 0,7). Sự khác nhau giữa 16 câu trả lời đến từ đâu?

**Cách làm.** Tắt lần lượt từng nguồn:

| Cấu hình | MLLM ngẫu nhiên? | Extractor ngẫu nhiên? | Clip có 16 tập giống hệt | Phủ nhóm | CONSTRUCT (MER25 / MER26 / OV / EmoS) |
|---|---|---|---|---|---|
| (a) Hiện tại | có | có | 0,1–0,2% | 86–91% | 64,67 / 72,13 / 68,52 / 59,99 |
| (b) 16 mô tả, trích greedy | có | **không** | 0,1–0,2% | 86–91% | 64,46 / 72,16 / 68,78 / 60,06 |
| (c) 1 mô tả × 16 lần trích | **không** | có | **83–89%** | 47–58% | 54,86 / 62,88 / 62,13 / 54,51 |

**Đọc kết quả.**
- Nếu đa dạng đến từ extractor, (b) phải sụp và (c) phải còn đa dạng. Thực tế ngược lại:
  - tắt ngẫu nhiên của extractor gần như không đổi gì (≤ 0,3 điểm);
  - tắt ngẫu nhiên của MLLM thì đám đông sụp và CONSTRUCT mất 5,5–9,8 điểm.
- Extractor gần như **tất định**: cùng một mô tả thì trích ra cùng một tập.
- Sự khác nhau nằm ở **nội dung MLLM viết ra**: mỗi lần mô tả, model chú ý vào manh mối khác nhau và suy ra cảm xúc khác nhau.

**Ý nghĩa.**
- Tên "inner crowd" đúng nghĩa: đó là các cách đọc khác nhau của chính MLLM.
- Có thể cho extractor chạy greedy mà không mất gì.
- Muốn đám đông tốt hơn thì phải tác động vào MLLM.

> "The diversity is the MLLM's: re-extracting one fixed description sixteen times yields identical label sets on 83–89% of clips and lowers CONSTRUCT by 5.5–9.8 points, whereas greedy extraction from the sixteen descriptions changes it by at most 0.3."

---

## Phần 5. Khối 3 (RQ2): ráp tập được lợi bao nhiêu

### Mục 10. Regret theo mục tiêu của chính model — mô tả

**Câu hỏi.**
1. Chỉ được chọn một câu có sẵn thì thiệt bao nhiêu so với được ráp tự do?
2. Thuật toán thêm dần từng từ có tìm được tập tốt nhất không?

Mục này **không dùng nhãn người**; mọi thứ chấm bằng R̂.

**Cách làm, cho từng clip.**

| Ký hiệu | Cách tính |
|---|---|
| u_chọn | R̂ cao nhất trong 17 tập có sẵn (cái MBR lấy) |
| u_tối ưu | R̂ cao nhất trong **mọi tập ráp được**, tìm bằng vét cạn. Kho từ gồm 12 từ hàng đầu, từ của câu greedy và mọi từ trong 16 câu; thử mọi tổ hợp tối đa 6 cảm xúc. Mọi câu có sẵn đều ráp lại được từ kho này, nên u_tối ưu ≥ u_chọn |
| u_CONSTRUCT | R̂ của tập CONSTRUCT ráp ra |

- **Regret chọn = u_tối ưu − u_chọn:** cái giá của việc chỉ được chọn.
- **Regret tối ưu = u_tối ưu − u_CONSTRUCT:** cái giá của tìm kiếm tham lam.
- Lấy trung bình trên các clip. Tính lại với N = 4 và 8 (rút ngẫu nhiên N trong 16 câu), và chia clip thành 5 nhóm bằng nhau theo độ đa dạng của câu trả lời.
- Đơn vị: thang 0–1, nên 0,01 ≈ 1 điểm F theo clip.

**Ví dụ** (đám đông ở 0.1): u_chọn = 0,50 ({sad}); u_tối ưu = u_CONSTRUCT = 0,61 ({sad, worried}). Regret chọn 0,11, regret tối ưu 0. Nếu cả 16 câu đều là {sad} thì regret chọn = 0.

**Kết quả (7B).**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Regret chọn, N = 4 / 16 | 0,021 / 0,010 | 0,018 / 0,007 | 0,014 / 0,007 | 0,016 / 0,008 |
| Tỉ lệ clip có regret chọn > 0 (N = 16) | 32% | 25% | 27% | 33% |
| Regret chọn ở 20% clip đa dạng nhất | 0,035 | 0,027 | 0,025 | 0,027 |
| Regret tối ưu (N = 16) | 0,0010 | 0,0010 | 0,0006 | 0,0008 |
| Phần lợi CONSTRUCT lấy được = (chọn − tối ưu) / chọn | 90% | 86% | 91% | 90% |

MiniCPM-o: regret chọn 0,012–0,016, lớn hơn 7B, khớp với việc CONSTRUCT − MBR lớn hơn (+1,74).

**Đọc kết quả.**
1. **Regret chọn giảm khi N tăng:** nhiều câu hơn thì dễ có một câu tình cờ nói đúng điều đám đông đồng thuận. Vì vậy ráp tập có lợi nhất khi ít mẫu, tức **tiết kiệm mẫu**. Đường cong theo N ở phụ lục xác nhận: CONSTRUCT hơn MBR ở mọi N ≥ 2.
2. **Regret chọn dồn vào clip bất đồng**, gấp 3–4 lần trung bình. Khi đám đông chia ra nhiều hướng, điều nó đồng thuận là một tổ hợp mà không ai nói nguyên vẹn, nên chọn kiểu gì cũng thiệt.
3. **Regret tối ưu chỉ bằng khoảng 1/10 regret chọn:** thuật toán tham lam lấy khoảng 90% phần lợi có thể. Tìm kiếm không phải nút thắt.
4. **Độ lớn:** trung bình khoảng 0,01, tức khoảng 1 điểm F theo clip, khớp với mức CONSTRUCT hơn MBR khoảng 1 điểm EW-F. Lợi thì thật nhưng nhỏ khi tính trung bình, và lớn ở một nhóm clip cụ thể.

**Ý nghĩa cho RQ2:** ráp tập có lợi đúng ở chỗ chọn buộc phải thua (clip bất đồng, ít mẫu), và cách ráp đơn giản đã gần tối ưu theo mục tiêu của model.

> "Selection is costly exactly where the crowd disagrees: its regret on the crowd's own objective is three to four times the average in the most diverse fifth of clips, and it is largest with few answers (0.014–0.021 with four answers against 0.007–0.010 with sixteen). Greedy construction recovers about 90% of this regret, so the search procedure is not what limits the method."

### Mục 11. Oracle theo nhãn người: khoảng trống và phân rã — mô tả (phân rã là làm thêm)

**Câu hỏi.** Nếu biết trước đáp án của người gán, ráp có thể hơn chọn bao nhiêu? CONSTRUCT thực tế lấy được bao nhiêu phần trong đó?

**Cách làm.** Với mỗi clip, nhìn nhãn người rồi:
- **Oracle chọn:** lấy câu có sẵn khớp nhãn người nhất. Đây là trần của mọi cách "chọn".
- **Oracle ráp:** lấy tập ráp được khớp nhãn người nhất. Đây là trần của mọi cách "ráp".
- Rồi tính EW-F trên cả tập.

**Khoảng trống** = oracle ráp − oracle chọn. **Phần lấy được** = (phương pháp − MBR) / khoảng trống.

**Ví dụ** (đám đông ở 0.1; MBR ra {sad}, CONSTRUCT ra {sad, worried}):
- **Trường hợp A, người gán ghi {sad, anxious}:** oracle chọn 0,67, oracle ráp 1,0. CONSTRUCT đạt 1,0: lấy trọn khoảng trống.
- **Trường hợp B, người gán ghi {sad, surprised}:** oracle ráp {sad, surprised} đạt 1,0. CONSTRUCT ra {sad, worried} chỉ đạt 0,50, **thua cả MBR** (0,67). Nhãn đúng *surprised* có trong đám đông nhưng chỉ 2/16 câu nhắc tới; không có tín hiệu nào cho CONSTRUCT biết nó đúng.

**Kết quả (7B).**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Oracle chọn / oracle ráp | 80,45 / 88,74 | 88,57 / 93,27 | 85,53 / 90,66 | 84,34 / 91,56 |
| **Khoảng trống** | **8,29** | **4,70** | **5,13** | **7,22** |
| MBR / CONSTRUCT | 63,03 / 64,67 | 70,98 / 72,13 | 68,21 / 68,52 | 59,07 / 59,99 |
| Phần lấy được: CONSTRUCT | 19,8% | 24,5% | 6,0% | 12,7% |
| … phương án B (mục tiêu corpus, không nhãn) | 34,1% | 49,1% | 28,5% | 20,8% |
| … CONSTRUCT-β\* (một β chung, dùng nhãn) | 73,3% | 69,4% | 40,0% | 12,7% |
| … CC-full, β = 1 (mục tiêu corpus, không nhãn; 18/12) | 33,9% | 50,0% | 26,5% | 18,4% |
| … CC-full, β\* chọn bằng nhãn của tập (18/12) | 74,4% | 71,7% | 44,1% | 18,4% |
| Clip có khoảng trống nhưng CONSTRUCT ≤ MBR | 56% | 37% | 40% | 43% |

**Đọc kết quả.**
1. **Về nguyên tắc, ráp đúng hướng.** Khoảng trống 4,7–8,3 điểm: ở khoảng một nửa số clip, đáp án tốt nhất là tập mà không câu nào nói nguyên vẹn, nhưng các mảnh đều có trong đám đông.
2. **CONSTRUCT chỉ lấy 6–25%, vì hai lý do:**
   - **Sai số lượng nhãn** (tập dày): chỉ cần chỉnh một β chung cho cả tập đã lấy lại khoảng 70%. Một phần sửa được không cần nhãn (phương án B).
   - Cùng ở β tối ưu, mục tiêu corpus (CC) và mục tiêu theo clip lấy được gần như nhau (74,4 / 71,7 / 44,1 / 18,4% so với 73,3 / 69,4 / 40,0 / 12,7%): khác biệt giữa dòng B/CC và dòng CONSTRUCT-β\* nằm ở β (1 so với chọn bằng nhãn), không ở hàm mục tiêu.
   - **Sai nhãn nào** (tập thưa, như trường hợp B): chỉnh số lượng không giúp gì trên EmoS. Giới hạn ở đây là AUROC 0,75–0,81 của tần suất.
3. **Không phải do tìm kiếm** (mục 10).
4. **100% không phải mục tiêu thực tế:** oracle nhìn đáp án, kể cả phần ngẫu nhiên của quá trình gán nhãn.
5. Oracle tối ưu per-clip F nên **không phải cận trên chặt của EW-F**.

**Thông tin đã nằm trong đám đông chưa?** Cần tách hai loại:
- **Ứng viên đúng** thì gần như có đủ (phủ 86–91%).
- **Dấu hiệu cho biết ứng viên nào đúng** thì chỉ có một phần. Các tín hiệu không nhãn khác đã thử (nội dung mô tả, hỏi lại model, đồng xuất hiện) đều không thêm gì so với tần suất nhóm.

Vì vậy không nói "CONSTRUCT bỏ phí thông tin". Nói đúng: đáp án nằm trong kho ứng viên, nhưng đám đông chỉ phát tín hiệu yếu về việc ứng viên nào đúng.

**Ý nghĩa cho RQ2:**
- Nêu cả hai mặt: khoảng trống lớn, phần lấy được nhỏ, kèm phân rã.
- Hướng cải tiến về sau là **nguồn bằng chứng độc lập với MLLM** hoặc thông tin về độ dày tham chiếu, không phải bộ giải mã khác.

> "With access to the human reference, the best constructed set exceeds the best available answer by 4.7–8.3 EW-F points, so the construction space holds substantial headroom. CONSTRUCT realises 6–25% of it. On densely annotated benchmarks most of the shortfall is the number of labels: a single label-informed β recovers about 70% of the headroom. On sparse references it is identification, bounded by the discriminative power of crowd support."

### Mục 12–13. Model đã được huấn luyện cho cảm xúc — mô tả

**Câu hỏi.** Gắn CONSTRUCT lên model đã huấn luyện (SFT, hoặc SFT rồi RL) thì sao? Độ đa dạng của đám đông thay đổi thế nào?

**Thiết lập.**
- AffectGPT (SFT): checkpoint công khai trên HF.
- AffectGPT-RL: checkpoint Stage-2 epoch 60.
- Prompt của AffectGPT; 16 câu trả lời; extractor chính thức; OV-MERD+ (532 clip).
- Điểm tái lập: AffectGPT 59,86 so với 62,52 công bố (không tái lập được); AffectGPT-RL 67,96 so với 68,05 (khớp).

**Kết quả** (★ = điểm tái lập từ checkpoint công khai):

| | Một câu | MBR | CONSTRUCT | C − MBR | 16 câu trùng hệt | Clip cần ráp | Nhóm/đám đông | Khoảng trống oracle |
|---|---|---|---|---|---|---|---|---|
| Omni-7B đông cứng | 59,60 | 68,21 | 68,52 | +0,31 | 0,2% | 25,8% | 3,53 | +5,26 |
| AffectGPT (SFT)★ | 60,63 | 65,60 | 66,03 | +0,43 [−0,13; +0,92] | 0,8% | 23,3% | 3,49 | +7,31 |
| AffectGPT-RL★ | 67,86 | 68,29 | 68,35 | +0,07 [−0,09; +0,26] | **36,1%** | **2,8%** | **2,06** | +6,99 |

**Đọc kết quả.**
- Model đông cứng và model SFT có đám đông đa dạng như nhau. Tổng hợp thêm 5–9 điểm so với một câu.
- Model RL đã công bố cho đám đông **sụp**: ở 36% clip, 16 câu trả lời như nhau. CONSTRUCT không còn gì để ráp.
- **RL và CONSTRUCT làm cùng một việc ở hai thời điểm khác nhau.** RL kéo mỗi câu trả lời về gần điểm đồng thuận ngay khi huấn luyện; CONSTRUCT tìm điểm đó lúc suy luận. Kết quả gần như bằng nhau: 68,52 so với 67,86–68,35.
- **Không suy ra được "RL gây sụp":** AffectGPT-RL đi tiếp từ checkpoint Stage-1 riêng (chỉ có trên Baidu), không phải từ checkpoint AffectGPT đang dùng.

**Ý nghĩa cho RQ2b:** đặt **phạm vi áp dụng**. CONSTRUCT dành cho model có câu trả lời đa dạng (đông cứng hoặc SFT); nó là cách thay thế lúc suy luận cho huấn luyện RL, không phải thứ cộng thêm lên model RL.

> "Construction needs a diverse crowd. On a supervised fine-tuned model it still improves over a single answer by 5.4 points, but the released RL-trained model returns the same label set in all sixteen samples for 36% of clips, and construction adds only 0.07 over MBR. Because the two released checkpoints do not share a training lineage, we do not attribute the collapse to RL itself."

---

## Phần 6. Khối 4 (RQ3): độ dày tham chiếu

### Cách EmoS-MELD được gán nhãn (để hiểu vì sao nó thưa)

Theo bài gốc EmoS (ACL 2026, §3.1–3.2, Bảng 3–4):
- **Clip:** câu thoại MELD từ phim sitcom *Friends*. Nhóm EmoS bỏ đoạn ngắn hơn 1 giây, đoạn có tiếng cười thu sẵn và đoạn hình bị che, còn khoảng 5.000 clip.
- **Người gán:** mỗi clip có **3 người gán độc lập**, chọn **nhiều nhãn** trong **28 loại GoEmotions** (từ vựng đóng).
- Nhãn lưu dưới dạng **mềm**: tỉ lệ người chọn mỗi loại (0, 1/3, 2/3 hoặc 1).
- Người gán khá bất đồng: hai người trùng nhau chỉ khoảng 0,37–0,45 (Jaccard); cả ba chọn giống hệt ở 31% / 9% số clip.

**Mình dựng tham chiếu như sau** (đây là lựa chọn của mình):
1. Giữ loại có **ít nhất 2/3 người chọn**.
2. Bỏ neutral và unsure; bỏ clip trống.
3. Bỏ 800 clip đã dùng ở các pilot trước. Còn 1.931 clip.

Kết quả: 1,31 từ và **0,98 nhóm** mỗi tham chiếu (trung bình 5 bánh).

EmoS thưa vì ba lý do: từ vựng đóng; luật "2 trên 3" cắt mạnh khi người gán ít trùng nhau; clip sitcom ngắn, thường chỉ có một cảm xúc chính.

### Mục 14. Số nhóm của tham chiếu và của đám đông — mô tả

**Câu hỏi.** Người gán và đám đông có "nói cùng một lượng" không?

**Cách làm.** Đếm số nhóm mỗi clip, trung bình trên 5 bánh, ở ba nơi: tham chiếu, từng câu trả lời, tập CONSTRUCT trả ra. Đếm theo nhóm chứ không theo từ, vì metric chấm theo nhóm. MER25 có 6,23 từ nhưng chỉ 2,19 nhóm: người gán ghi nhiều từ đồng nghĩa.

**Kết quả (7B).**

| Số nhóm (trung bình 5 bánh) | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Tham chiếu | **2,19** | 1,74 | 1,66 | **0,98** |
| Mỗi câu trả lời | 1,39 | 1,31 | 1,42 | **1,54** |
| CONSTRUCT | 1,71 | 1,50 | 1,65 | 1,83 |
| (clip, bánh) có đúng 1 nhóm: tham chiếu / CONSTRUCT | 23% / 46% | 41% / 60% | 45% / 48% | 74% / 39% |

**Đọc kết quả.**
- Tham chiếu lệch nhau **hơn gấp đôi** giữa các tập. Đám đông gần như không đổi, và còn **ngược chiều**: EmoS thưa nhất nhưng model nêu nhiều nhóm nhất ở tập này.
- Hệ quả: CONSTRUCT ra **thiếu** ở tập dày, **thừa** ở EmoS, và khớp ở OV.

**Ý nghĩa cho RQ3:** đây là cơ sở số liệu, đo đúng ở mức nhóm.

> "References differ more than twofold in the number of wheel groups per clip (2.19 on MER2025-FG to 0.98 on EmoS-MELD, averaged over the five wheels), while the crowd names 1.3–1.5 groups per answer on every benchmark, and the most on the sparsest one."

### Mục 15. Làm thưa tham chiếu có kiểm soát — mô tả

**Câu hỏi.** So sánh 4 tập tự nhiên chỉ cho thấy tương quan, vì các tập còn khác nhau ở nhiều thứ khác. Nếu giữ nguyên mọi thứ và **chỉ làm tham chiếu thưa đi**, cấu hình tối ưu có dịch chuyển không?

**Cách làm.**
- Trên MER2025-FG, giữ nguyên clip, câu trả lời và dự đoán.
- Với mỗi tham chiếu, **xóa ngẫu nhiên cả cụm cảm xúc** (mọi từ cùng nhóm trên 5 bánh) cho tới khi còn tối đa k cụm; lặp 20 lần.
- Xóa theo cụm chứ không theo từ, vì xóa một từ đồng nghĩa không làm tham chiếu thưa hơn theo metric.
- Tìm β\* và τ\* trên từng bản đã làm thưa.

**Kết quả (7B).**

| Giữ tối đa k cảm xúc | Nhóm/tham chiếu | β\* | τ\* | Lợi β\* so với β = 1 |
|---|---|---|---|---|
| Gốc | 2,19 | 2,25 | 0,10 | +4,43 |
| 3 | 1,73 | 2,17 | 0,19 | +2,59 |
| 2 | 1,30 | 1,62 | 0,31 | +1,32 |
| 1 | 0,72 | 1,43 | 0,44 | +0,63 |
| *EmoS tự nhiên* | *0,98* | *1,0* | | *0* |

3B và MiniCPM-o ở mức 1 cụm: β\* 1,11 và 1,24. EmoS tự nhiên trên hai backbone này: 0,75 và 1,0.

**Đọc kết quả.**
- **Chiều:** đúng dự đoán. Tham chiếu càng thưa thì β\* càng nhỏ (bớt ưu tiên recall), τ\* càng lớn (ngưỡng chặt hơn), lợi của ưu tiên recall càng giảm. Độ dày **gây ra** sự dịch chuyển.
- **Độ lớn:** nội suy ở đúng độ dày của EmoS (0,98) được β\* khoảng 1,5. Độ dày giải thích **khoảng 60%** sự dịch chuyển từ 2,25 về 1,0 trên 7B, và **gần như toàn bộ** trên 3B và MiniCPM-o.
- **Phần còn lại trên 7B** là thành phần tham chiếu (từ vựng GoEmotions, clip sitcom): ngay cả khi thưa hơn EmoS (0,72 nhóm), bản làm thưa vẫn chọn β\* 1,43.

**Ý nghĩa cho RQ3:** độ dày là **nguyên nhân chính**, có kiểm soát; thành phần tham chiếu là phụ.

> "Thinning MER2025-FG references by removing whole emotions, with clips and predictions fixed, moves the best β from 2.25 to about 1.5 at the density of EmoS-MELD and the best threshold from 0.10 to about 0.4. Density thus accounts for most of the shift between benchmarks with the main backbone, and nearly all of it with the other two; the remainder reflects reference composition."

### Bổ sung. EmoS-MELD với tham chiếu lấy hợp 3 người — làm thêm

**Câu hỏi.** Mục 15 làm thưa một tập dày. Nếu làm ngược lại, **làm dày một tập thưa** bằng cách đổi quy tắc gộp nhãn trên cùng dữ liệu người gán, thì sao?

**Cách làm.** Cùng 1.931 clip, cùng dự đoán. Tham chiếu lấy mọi loại có **ít nhất 1/3** người chọn (hợp), thay vì ít nhất 2/3 (đa số).

**Kết quả.**

| EmoS-MELD | Đa số (đang dùng) | Hợp 3 người |
|---|---|---|
| Nhóm/tham chiếu (5 bánh) | 0,98 | **1,57** |
| CONSTRUCT / MBR | 59,99 / 59,07 | 63,46 / 62,14 |
| CONSTRUCT − MBR | +0,91 [+0,48; +1,36] | +1,32 [+0,92; +1,73] |
| β\* (lợi so với β = 1) | 1,0 (+0,00) | **1,5 (+0,51)** |
| Đem β = 2,25 của MER25 sang | −3,49 | **−0,34** |

3B ra cùng chiều: β\* từ 0,75 lên 1,25.

**Đọc kết quả.**
- Chỉ đổi quy tắc gộp nhãn đã đưa EmoS từ "đầu thưa" vào giữa trục độ dày, và cấu hình tối ưu dịch đúng chiều.
- Ở cùng độ dày với OV, EmoS-hợp chọn β\* 1,5 (OV: 1,75) và lợi ít hơn (+0,51 so với +1,75): phần thành phần tham chiếu vẫn còn.
- CONSTRUCT vẫn hơn MBR, và hơn nhiều hơn khi dùng hợp. Luật "đa số" không phải lựa chọn có lợi cho CONSTRUCT.

**Ý nghĩa cho RQ3:** cùng với mục 15, có **bằng chứng hai chiều**: làm thưa tập dày và làm dày tập thưa đều dịch cấu hình tối ưu đúng chiều.

### Mục 16. Giới hạn 4 nhãn của extractor — mô tả

**Câu hỏi.** Extractor chính thức chỉ cho tối đa 4 nhãn. Có phải vì thế mà đám đông thưa hơn tham chiếu dày?

**Kết quả.** Bỏ giới hạn hoặc nâng lên 8 chỉ thêm 0,01–0,12 từ mỗi câu; EW-F đổi ≤ 0,5; β\* đổi ≤ 0,25.

**Ý nghĩa.** Model tự nêu khoảng 2,5 nhãn mỗi câu nên giới hạn này **không ràng buộc**. Việc đám đông thưa là tính chất của MLLM. Chặn một phản biện về RQ3.

### Mục 17. Đường β và chuyển tham số giữa các tập — mô tả

**Câu hỏi.** Một tham số (β, τ hay k) chọn trên tập này có dùng được trên tập khác không?

**Kết quả (7B).**

| β | 0,5 | 1,0 | 1,5 | 2,0 | 2,5 | 3,0 |
|---|---|---|---|---|---|---|
| MER25 | 59,41 | 64,68 | 67,52 | 68,71 | 69,09 | 69,03 |
| MER26 | 68,66 | 72,15 | 73,78 | 74,24 | 73,67 | 72,94 |
| OV | 65,81 | 68,52 | 70,18 | 70,23 | 69,21 | 68,99 |
| EmoS | 59,03 | 59,99 | 58,89 | 57,35 | 55,88 | 54,32 |

| β chọn trên → chấm trên | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| MER25 (2,25) | +4,44 | +1,81 | +1,33 | **−3,49** |
| MER26 (2,0) | +4,04 | +2,11 | +1,72 | **−2,64** |
| OV (1,75) | +3,52 | +1,91 | +1,75 | **−1,77** |
| EmoS (1,0) | +0,01 | +0,02 | +0,00 | +0,00 |

Số trong bảng thứ hai là chênh so với CONSTRUCT β = 1. Với τ, mức mất trên EmoS là 2,3–4,9; với k là 2,7–4,8.

**Đọc kết quả.**
- Tập dày "muốn" ưu tiên recall (β khoảng 2); EmoS muốn cân bằng hoặc ưu tiên precision.
- Lý do (xem 0.3): trong EW-F, recall có giá trị gấp (P̄/R̄)² lần precision. Trên MER25, P̄ = 73,9 và R̄ = 57,5, nên recall đáng **1,65 lần**. Trên EmoS, P̄ = 51,5 và R̄ = 72,0, nên recall chỉ đáng **0,51 lần**.
- Mọi tham số chọn trên tập dày đều làm mất điểm trên tập thưa. Tham số chọn trên EmoS chính là β = 1.

**Ý nghĩa.**
- Ủng hộ RQ3. β = 1 là lựa chọn có tổn thất tệ nhất thấp nhất khi không biết độ dày, nên giữ CONSTRUCT không tham số là có lý do.
- **Khuyến nghị cho cộng đồng:** báo độ dày tham chiếu khi công bố; không chuyển tham số decoder giữa các benchmark.

> "Any β, τ or k selected on a densely annotated benchmark loses 1.8–4.9 points on EmoS-MELD, whereas the value selected on EmoS-MELD coincides with the parameter-free rule. We therefore recommend reporting reference density alongside OV-MER results and not transferring decoder settings across benchmarks."

### Mục 18. Đám đông có đoán được độ dày không — mô tả

**Câu hỏi.** Nếu đám đông cho biết tham chiếu dày hay thưa, ta có thể tự chỉnh số nhãn mà không cần nhãn. Có làm được không?

**Cách làm.**
- **Trong một tập:** tương quan Spearman giữa thống kê của đám đông và số nhóm tham chiếu.
- **Giữa các tập:** học một hồi quy tuyến tính trên 3 tập, đoán số nhóm tham chiếu của tập còn lại.

**Kết quả (7B).**
- Trong tập: Spearman giữa số nhóm mỗi câu trả lời và số nhóm tham chiếu là +0,23 / +0,31 / +0,18 / +0,04.
- Giữa các tập: đoán EmoS **2,03** trong khi thật là **0,98**. R² theo clip **âm ở cả 4 tập** (−1,45 / −0,18 / −0,11 / −6,58), tức đoán còn tệ hơn đoán bằng trung bình.

**Đọc kết quả.** Độ dày là thuộc tính của **quy trình gán nhãn** từng benchmark, đám đông không nhìn thấy được: tập thưa nhất lại có đám đông nêu nhiều nhóm nhất.

**Ý nghĩa.** Ủng hộ RQ3 và giải thích vì sao **không thêm module tự chỉnh số nhãn**: không có tín hiệu không nhãn nào cho phép làm vậy giữa các benchmark.

> "Crowd statistics track reference density only weakly within a benchmark (Spearman at most 0.31) and not across benchmarks: a predictor fitted on the other three sets expects 2.03 groups per clip on EmoS-MELD, which has 0.98. Density is a property of the annotation protocol that the model cannot observe."

---

## Phần 7. Khối 5: mở rộng phương pháp

### Mục 19–20. Tối ưu theo corpus (B) và chỉnh độ dày (C) — Q3 ĐẠT

**Câu hỏi.** CONSTRUCT tối ưu F **theo từng clip**, còn metric tính F **trên cả corpus** (mục 0.3). Có hai nguồn lệch:
- (i) **lệch mục tiêu**: theo clip so với theo corpus;
- (ii) **lệch độ dày**: đám đông nói nhiều hay ít nhóm hơn tham chiếu.

Sửa từng cái thì được bao nhiêu?

**Cách làm (bảng 2 × 2).**
- **A** = CONSTRUCT.
- **B** = tối đa **EW-F kỳ vọng trên cả corpus**, coi đám đông là đáp án. Mỗi clip có một thực đơn khoảng 15–17 tập ứng viên không dùng nhãn (A, CONSTRUCT-β với mọi β, MBR, các câu trả lời). Coordinate ascent: lần lượt đổi lựa chọn của từng clip trong khi giữ các clip khác cố định. Không dùng nhãn, nhưng cần cả tập test cùng lúc (transductive). *(Sửa 18/12: lượt chạy đầu cho thực đơn của B chứa cả đầu ra của C, vốn dùng nhãn; bản sửa bỏ C khỏi thực đơn, kết quả gần như không đổi.)*
- **C** = CONSTRUCT với các câu trả lời được đánh trọng số sao cho phân phối số nhóm khớp với tham chiếu của tập đích. Đây là **oracle**, dùng nhãn, chỉ để chẩn đoán.
- **D** = B kết hợp trọng số của C.

**Kết quả.**

| | MER25 | MER26 | OV | EmoS | Gộp 7B | Gộp 3B | Gộp MiniCPM-o |
|---|---|---|---|---|---|---|---|
| A | 64,67 | 72,13 | 68,52 | 59,99 | | | |
| B | 65,86 | 73,29 | 69,67 | 60,57 | | | |
| **B − A** | +1,20 | +1,16 | +1,15 | +0,58 | **+1,02 [+0,70; +1,35]** | +0,91 | +0,70 |
| C − A | +1,84 | +0,65 | +0,85 | −1,39 | +0,49 [+0,08; +0,90] | −0,00 | +0,37 |
| D − C | −0,25 | +0,80 | +0,68 | +1,21 | +0,61 | +0,84 | +0,46 |

Q3 (đổi sang B chỉ khi cận dưới gộp > 0 và không tập nào dưới −0,5): **ĐẠT ở cả ba backbone**.

**B thay đổi quyết định ở đâu** (7B, không dùng nhãn):

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Clip giữ nguyên tập của CONSTRUCT | 63% | 67% | 70% | 64% |
| Clip thêm từ / bớt từ | 25% / 3% | 21% / 4% | 18% / 5% | 23% / 5% |
| Số từ thêm, theo 5 nhóm độ bất đồng (thấp → cao) | +0,01 / +0,12 / +0,14 / +0,47 / +1,06 | +0,03 / +0,03 / +0,10 / +0,27 / +1,04 | +0,01 / +0,01 / +0,00 / +0,32 / +0,92 | +0,02 / +0,05 / +0,09 / +0,38 / +1,04 |

B gần như chỉ **thêm khoảng một nhãn ở 20% clip bất đồng nhất**, còn các clip đồng thuận giữ nguyên. Lý do: per-clip F lấy trung bình điều hòa của P và R **trong từng clip**, nên một clip lệch P/R bị phạt nặng. EW-F lấy trung bình P và R **trên cả tập** rồi mới lấy trung bình điều hòa, nên chịu được việc một số clip mơ hồ đổi precision lấy recall, miễn là các clip đồng thuận vẫn chính xác.


**Bản tối ưu đầy đủ và bản không cần cả tập test (làm thêm, 18/12; `v31_report_corpus_construct_2026-12-18.md`).** Thực đơn của B là một không gian ứng viên tùy ý. **CONSTRUCT theo corpus (CC)** bỏ thực đơn: giữ đúng không gian của CONSTRUCT (12 từ ứng viên, tối đa 6 từ), chỉ thay thước đo. Mỗi bước thêm hoặc bớt một từ được chấm bằng mức thay đổi của EW-F ước lượng trên cả tập (theo đám đông, không nhãn). Có ba cách lấy "phần còn lại của tập":
- **CC-full:** dùng chính tập đang chấm, lặp trên mọi clip (cần cả tập test).
- **CC-xfit (cross-fitting):** chia đôi tập; clip ở nửa này quyết định dựa trên thống kê của nửa kia, rồi đổi vai.
- **CC-loso:** mỗi clip quyết định dựa trên thống kê của **ba benchmark khác**; không dùng bất kỳ thống kê nào của tập đang chấm.

| Gộp 4 tập, so với A | 7B | 3B | MiniCPM-o |
|---|---|---|---|
| B (thực đơn) | +1,02 [+0,70; +1,35] | +0,91 | +0,70 |
| CC-full | +0,96 [+0,67; +1,27] | +0,89 | +0,92 |
| CC-xfit | +1,02 [+0,71; +1,33] | +1,04 | +0,97 |
| **CC-loso** | **+1,01 [+0,71; +1,32]** | **+0,96** | **+0,88** |

Từng tập trên 7B (CC-loso): +1,61 / +0,92 / +1,29 / +0,23 (EmoS không có ý nghĩa). Cả ba bản đều giữ khoảng 2/3 clip như A và thêm khoảng 1 từ ở 20% clip bất đồng nhất.

**Hệ quả:** lợi ích **không phụ thuộc** việc có cả tập test. Thống kê "phần còn lại của tập" lấy từ benchmark khác cũng cho cùng mức lợi. Vậy CC-loso là một **quy tắc cho từng clip**: chỉ cần mức precision và recall điển hình mà đám đông của các benchmark khác ước lượng, và dùng được cho clip mới. Phản biện "transductive" được gỡ.

**Đọc kết quả.**
- **Lệch mục tiêu là nguồn mất điểm thật, khoảng 1 điểm, sửa được không cần nhãn**, và dương ở mọi tập và mọi backbone. B ra thêm 0,25–0,37 từ mỗi clip, đặt vào những clip đám đông có bằng chứng; đúng như EW-F thưởng cho recall trên tập dày.
- **Lệch độ dày khó sửa:** ngay cả khi biết trước độ dày đích (C), kết quả giúp ở tập dày, hại EmoS (−1,39) và không ổn định giữa các backbone. Lý do: đánh lại trọng số câu trả lời không tạo ra bằng chứng mới.
- Lợi của B vẫn cộng thêm được khi đám đông đã được chỉnh (D − C dương ở 3/4 tập).

**Ý nghĩa.**
- Đóng góp mới, cỡ bằng CONSTRUCT − MBR.
- Làm rõ RQ3: lệch mục tiêu sửa được, lệch độ dày thì không (khi không có nhãn).
- **Rủi ro:** B cần cả tập test, không chạy cho một clip lẻ; reviewer sẽ hỏi.
- [Đánh giá] Khuyến nghị giữ A làm phương pháp chính, trình bày B như "corpus-aware CONSTRUCT" trong phần độ dày.

> "CONSTRUCT optimises a per-clip F, whereas EW-F pools precision and recall over the corpus. Optimising the corpus objective directly (by coordinate ascent over each clip's candidate sets, using no labels but the whole test pool) adds 1.02 points (95% CI [0.70, 1.35]) and improves every benchmark and backbone. Re-weighting the crowd toward the true reference density, even with oracle knowledge, helps on dense references but hurts on the sparse one."

---

## Phần 8. Claim trong bản thảo cần sửa

| Câu / claim hiện tại | Sửa thành | Căn cứ |
|---|---|---|
| CONSTRUCT giữ đồng xuất hiện giữa các nhóm, không giả định nhãn độc lập | Lợi ích đến từ quyết định F kỳ vọng trên mức ủng hộ theo nhóm; giả định độc lập cho kết quả tương đương | 02 |
| AUROC nhóm 0,84–0,91 | AUROC nhóm duy nhất 0,75–0,81 (5 bánh); theo từ 0,58–0,62 | 07 |
| CONSTRUCT tốt nhất trong các decoder | Cao nhất trong các decoder thật sự không nhãn; chỉnh công bằng thì cao nhất 3/4 tập, thua luật ngưỡng trên MER2026-FG | 05, 2.2 |
| CONSTRUCT − MBR không có ý nghĩa trên OV-MERD+ | Trung bình 3 lượt +0,84; 2/3 lượt có CI loại 0 | 06a |
| Độ dày tham chiếu giải thích sự đảo cấu hình (chưa định lượng) | Độ dày là nguyên nhân chính (khoảng 60% đến gần toàn bộ), có bằng chứng hai chiều; thành phần tham chiếu là phụ | 15, EmoS hợp |
| CONSTRUCT chậm hơn AffectGPT-RL khoảng 3,3 lần | Từ video thô, độ trễ ngang nhau (7,9 so với 7,8 giây/clip); GPU tốn khoảng 3,6 lần | độ trễ |
| (chưa có) | Đám đông không quan sát được độ dày giữa các benchmark | 18 |
| (chưa có) | Lệch mục tiêu theo clip / theo corpus là nguồn mất điểm sửa được không cần nhãn (+1,02) | 19–20 |
| (chưa có) | Khoảng trống: ở tập dày là số lượng nhãn, ở tập thưa là xác định nhãn | 11 |
| (chưa có) | Ráp cần đám đông đa dạng; model RL đã công bố cho đám đông sụp | 12–13 |
| (chưa có) | Đa dạng đến từ MLLM; giới hạn 4 nhãn của extractor không ràng buộc | 09, 16 |

## Phần 9. Việc còn lại

1. Mục 06a trên MER2026-FG và EmoS-MELD (notebook 40, `NAME='D'` và `'C'`).
2. Đối chiếu số 06b trong bảng đã sửa trên GitHub (68,08) với output thật.
3. Quyết định khung bài ("nghiên cứu ra quyết định" hay "vượt mô hình RL"); quyết định trình bày B; chuyển Agent-MER và MultiMER sang Bảng B.
4. Mục 21–30: hình, bảng và viết lại bài.
5. Đọc kỹ ranh giới novelty của tối ưu F trên corpus (Ye et al. 2012 và các bài liên quan) trước khi viết B.

## Phụ lục. Report gốc (chỉ số tổng hợp, trong `explore/ovmer/`)

| Nội dung | File |
|---|---|
| Mục 01, 02, 04, 05 | `v23_report_addendum7_baselines_2026-12-15.md` |
| Mục 07–08, 10–11, 14–20 | `v25_report_addendum7_cpu_2026-12-15.md` |
| Mục 12–13 | `v25_report_trained_2026-12-15.md` |
| Mục 03, 09, 16 | `v26_report_x38_2026-12-16.md` |
| Mục 06a | `v28_report_seeds_AB_2026-12-16.md` |
| Mục 06b | `v20_report_prereg5_agrl_2026-12-16.md` |
| Độ trễ từ video thô | `v29_report_e2e_latency_2026-12-17.md` |
| EmoS hợp/đa số | `v30_report_emos_union_2026-12-17.md` |
| Bảng B | `v16_report_tables_7B_2026-12-12.md`, `v16_report_tables_3B_2026-12-12.md` |
