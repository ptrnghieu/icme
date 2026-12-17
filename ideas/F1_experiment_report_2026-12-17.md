# Báo cáo kết quả thực nghiệm F1 (CONSTRUCT), bản cập nhật 17/12/2026

Báo cáo này gom toàn bộ thực nghiệm của checklist 14/12 (mục 01–20) và các phép đo bổ sung tới 17/12: lấy mẫu nhiều lượt, độ trễ đầu-cuối từ video thô, EmoS-MELD với tham chiếu lấy hợp 3 người. Với mỗi thí nghiệm có thiết kế, kết quả, diễn giải và ảnh hưởng tới claim hoặc giả thuyết của bài.

---

## 0. Quy ước và nguồn

**Dữ liệu và model.**
- Bốn tập đánh giá, viết tắt MER25 / MER26 / OV / EmoS:
  - MER2025-FG: 1.000 clip;
  - MER2026-FG: 997 clip có tham chiếu;
  - OV-MERD+: 532 clip;
  - EmoS-MELD: 1.931 clip, tham chiếu là các loại GoEmotions có ít nhất 2/3 người gán chọn.
- Backbone chính: Qwen2.5-Omni-7B. Omni-3B và MiniCPM-o-2.6 dùng để kiểm tra chiều kết quả có lặp lại không.
- Cấu hình CONSTRUCT: 16 câu trả lời; 12 từ ứng viên (K = 12); tối đa 6 từ (M = 6); β = 1. Prompt mô tả chính thức của OV-MER và extractor chính thức.

**Metric.**
- EW-F chính thức: precision và recall theo nhóm cấp 1 trên **5 bánh xe cảm xúc**, mỗi bánh 6–7 nhóm. Năm bánh là 5 cách phân nhóm khác nhau, không phải 5 mức chi tiết. Precision và recall được lấy trung bình trên corpus trước, rồi mới tính F cho từng bánh, rồi lấy trung bình 5 bánh.
- **Mọi thống kê nhóm trong báo cáo dùng cả 5 bánh:**
  - số nhóm là trung bình trên 5 bánh;
  - đơn vị của AUROC và ECE là (clip, bánh xe, nhóm), gộp trên 5 bánh;
  - một "cảm xúc", khi bỏ phiếu hoặc làm thưa, là một cụm từ có cùng nhóm trên cả 5 bánh, tức đồng nghĩa với metric.

**Thống kê.**
- CI: bootstrap ghép cặp trên clip, 2.000 lượt, seed 7.
- "Gộp": trung bình không trọng số của hiệu từng tập; mỗi tập được bootstrap độc lập.

**Trạng thái kết quả.**
- **ĐẠT / KHÔNG ĐẠT**: quyết định đăng ký trước (addendum 7: Q1, Q2, Q3).
- **mô tả**: không có cổng quyết định.
- **làm thêm (post hoc)**: phân tích làm sau khi đã thấy kết quả. Đây là mức bằng chứng yếu nhất.

**Report gốc trong repo** (chỉ số tổng hợp):

| Nội dung | File trong `explore/ovmer/` |
|---|---|
| Mục 01, 02, 04, 05 | `v23_report_addendum7_baselines_2026-12-15.md` |
| Mục 07–08, 10–11, 14–20 | `v25_report_addendum7_cpu_2026-12-15.md` |
| Mục 12–13 | `v25_report_trained_2026-12-15.md` |
| Mục 03, 09, 16 | `v26_report_x38_2026-12-16.md` |
| Mục 06a (lấy mẫu nhiều lượt) | `v28_report_seeds_AB_2026-12-16.md` |
| Mục 06b (prompt khớp AffectGPT-RL) | `v20_report_prereg5_agrl_2026-12-16.md` |
| Độ trễ đầu-cuối từ video thô | `v29_report_e2e_latency_2026-12-17.md` |
| EmoS hợp/đa số | `v30_report_emos_union_2026-12-17.md` |
| Bảng B (chỉnh trên tập chấm) | `v16_report_tables_7B_2026-12-12.md`, `..._3B_...` |

---

## 1. Tóm tắt theo claim và giả thuyết

| Claim / giả thuyết | Bằng chứng | Kết luận | Thay đổi so với bản thảo |
|---|---|---|---|
| **K1. CONSTRUCT là bộ giải mã không nhãn tốt nhất** | Thắng Greedy, MBR, USC, Top-k, Majority, LLM fusion và luật Agent-MER (01, 03, 05, 06a, Bảng A). Hơn MBR gộp +1,00 [+0,71; +1,31]. Thua luật ngưỡng của MultiMER với τ công bố trên 2 tập dày | **Được ủng hộ có điều kiện** | Nói "cao nhất trong các decoder thật sự không nhãn"; MultiMER đặt ở Bảng B |
| **K2. Cơ chế: quyết định F kỳ vọng trên đồng thuận theo nhóm** | Bỏ quyết định F kỳ vọng mất 4,6–8,8 điểm (01). Bỏ ánh xạ nhóm mất 0,9–4,0 (04). Giả định nhóm độc lập cho kết quả bằng CONSTRUCT (02) | **Được ủng hộ; một phần cơ chế bị bác** | **Bỏ claim "khai thác đồng xuất hiện"** |
| **RQ1. Đám đông chứa thông tin hữu ích ở mức nhóm** | AUROC nhóm duy nhất 0,75–0,81 so với từ 0,58–0,62; phủ 86–91% nhóm đúng; độ bất đồng dự báo rủi ro; đa dạng đến từ MLLM (07, 08, 09) | **Được ủng hộ**, kèm giới hạn calibration | Số AUROC đổi sang 5 bánh, nhóm duy nhất |
| **RQ2. Ráp tốt hơn chọn ở clip mơ hồ** | Regret khi chọn tập trung ở clip đa dạng; tìm kiếm gần tối ưu; khoảng trống oracle 4,7–8,3 điểm nhưng CONSTRUCT lấy 6–25% (10, 11) | **Được ủng hộ về hướng, lợi ích thực hiện được nhỏ** | Phải nêu cả khoảng trống lẫn phần lấy được, kèm phân rã |
| **RQ2b. Cần đám đông đa dạng** | Model SFT: ráp có ích (+6,2 so với một câu). Model RL: đám đông sụp, không có ích (+0,07 so với MBR) (12–13) | **Được ủng hộ** (mô tả) | Đặt phạm vi áp dụng; không claim "RL gây sụp" |
| **RQ3. Độ dày tham chiếu quyết định cấu hình tối ưu** | Độ dày lệch gấp hơn 2 lần giữa các tập (14). Làm thưa có kiểm soát giải thích khoảng 60% dịch chuyển của β\* trên 7B, gần toàn bộ trên 3B và MiniCPM-o (15). Đổi cách gộp nhãn EmoS dịch β\* đúng chiều (bổ sung). Đám đông không đoán được độ dày (18) | **Được ủng hộ mạnh** | Từ "một nguyên nhân" thành **"nguyên nhân chính"**; thành phần tham chiếu là phụ |
| **Mở rộng. Lệch mục tiêu theo clip / theo corpus** | B − A +1,03 [+0,71; +1,35], dương ở mọi tập và mọi backbone; Q3 ĐẠT (19–20) | **Được ủng hộ** | Đóng góp mới; cần quyết định cách trình bày |
| **Chi phí. CONSTRUCT đắt hơn hệ đã huấn luyện** | Từ video thô: CONSTRUCT N = 8 mất 7,87 giây/clip so với AffectGPT-RL 7,75 giây; GPU-giây 14,6 so với 4,1 | **Đổi kết luận**: độ trễ ngang nhau, GPU đắt hơn khoảng 3,6 lần | Bảng chi phí: dùng độ trễ đầu-cuối và GPU-giây |
| **Độ ổn định** | 3 lượt lấy mẫu: SD khoảng 0,5; CONSTRUCT cao nhất ở 6/6 lượt (06a, mới có 2/4 tập) | **Được ủng hộ** | Báo mean ± SD; trên OV, CONSTRUCT − MBR trung bình +0,84 |

**Sổ quyết định đăng ký trước (addendum 7):**

| Quyết định | Nội dung | Kết quả |
|---|---|---|
| Q1, mục 01 | CONSTRUCT > bỏ phiếu theo nhóm | **ĐẠT** (3 backbone) |
| Q1, mục 02 | CONSTRUCT > giả định nhóm độc lập | **KHÔNG ĐẠT** (3 backbone) |
| Q1, mục 04 | CONSTRUCT > CONSTRUCT theo từ | **ĐẠT** (3 backbone) |
| Q2, mục 03 | CONSTRUCT > LLM fusion | **ĐẠT** |
| Q3, mục 20 | Phương án B được phép thay A | **ĐẠT** (3 backbone) |

---

## 2. Kết quả chính (Bảng A và Bảng B)

### 2.1 Bộ giải mã không nhãn (Omni-7B, một lượt)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Một câu trả lời (trung bình 16 vị trí) | 53,33 | 60,58 | 59,60 | 51,69 |
| MBR | 63,03 | 70,98 | 68,21 | 59,07 |
| **CONSTRUCT** | **64,67** | **72,13** | **68,52** | **59,99** |
| CONSTRUCT − MBR | +1,64 [+0,98; +2,27] | +1,15 [+0,59; +1,71] | +0,30 [−0,36; +1,08] | +0,91 [+0,48; +1,36] |

- Gộp CONSTRUCT − MBR: **+1,00 [+0,71; +1,31]** (7B), +1,44 (3B), +1,74 (MiniCPM-o).
- Các quyết định đăng ký trước (prereg 2–4) đã chấm từ 08–13/12:
  - CONSTRUCT hơn Greedy, USC-text và USC-self trên mọi tập và mọi backbone (D1, D2, D9, D11, D14, D16).
  - CONSTRUCT hơn MBR trên MiniCPM-o ở cả 4 tập (D15).
  - Riêng trên Omni-7B tại OV-MERD+, CONSTRUCT − MBR không có ý nghĩa ở lượt gốc (D8 KHÔNG ĐẠT); xem 06a.

**Diễn giải.**
- So với cách chọn tốt nhất (MBR), CONSTRUCT hơn khoảng 1 điểm, nhất quán trên 3 backbone.
- So với một câu trả lời đơn lẻ, CONSTRUCT hơn khoảng 9–11 điểm. Phần lớn lợi ích này là của việc tổng hợp nhiều câu trả lời nói chung, không riêng của việc ráp tập.

**Ảnh hưởng tới K1.** Claim "hơn MBR" đứng được khi gộp 4 tập. Trên từng tập, cần báo theo nhiều lượt lấy mẫu (06a).

### 2.2 Mỗi phương pháp chọn một tham số trên chính tập chấm (Bảng B)

| CONSTRUCT-β\* trừ… | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Agent-MER k\* (7B) | +1,17 [+0,61; +1,80] | +0,82 [−0,03; +1,70] | +2,06 [+1,10; +3,12] | +2,59 [+1,87; +3,32] |
| MultiMER τ\* (7B) | +1,27 [+0,59; +2,03] | **−0,97 [−1,75; −0,14]** | +1,57 [+0,66; +2,50] | +2,24 [+1,57; +2,94] |
| MultiMER τ\* (3B) | +0,62 | **−1,16** | +1,58 | +2,01 |

**Diễn giải.** Khi mọi phương pháp được chỉnh công bằng, CONSTRUCT-β cao nhất ở 3/4 tập. Nó thua luật ngưỡng của MultiMER trên MER2026-FG, tập có tham chiếu dày tương tự leaderboard mà MultiMER đã dùng để chọn τ. Trên MiniCPM-o, hai bên hòa (−0,12).

**Ảnh hưởng tới K1.** Không được viết "tốt nhất mọi nơi". Viết đúng: tốt nhất 3/4 tập khi chỉnh công bằng; trên tập dày, luật ngưỡng có thể ngang hoặc hơn.

---

## 3. Chi tiết từng thí nghiệm

### Khối 1: tính hợp lệ của phương pháp (K1, K2)

#### Mục 01. Bỏ phiếu theo cảm xúc với ngưỡng cố định — Q1 ĐẠT

**Thiết kế.** Giữ phần đếm theo nhóm, bỏ phần quyết định F kỳ vọng.
- Cảm xúc = cụm từ có cùng nhóm trên cả 5 bánh; mỗi cụm được thay bằng từ được nêu nhiều nhất.
- Điểm của một cảm xúc = tỉ lệ câu trả lời nêu nó, trung bình trên 5 bánh.
- Group-TopK giữ k cảm xúc điểm cao nhất, với k = trung vị số cảm xúc mỗi câu trả lời.
- Group-Majority giữ cảm xúc có điểm ≥ 0,5.

**Kết quả.**

| CONSTRUCT − baseline | MER25 | MER26 | OV | EmoS | Gộp 7B | Gộp 3B | Gộp MiniCPM-o |
|---|---|---|---|---|---|---|---|
| Group-TopK | +13,00 | +9,65 | +7,53 | +5,06 | **+8,81 [8,18; 9,50]** | +9,64 | +13,16 |
| Group-Majority | +4,19 | +5,79 | +3,53 | +4,96 | **+4,62 [4,06; 5,18]** | +5,80 | +5,67 |

Group-TopK ra 1,8–2,1 từ; Group-Majority ra 3,4–5,1 từ; CONSTRUCT ra 2,1–2,5 từ.

**Diễn giải.**
- Đếm theo nhóm là cần nhưng chưa đủ.
- Ngưỡng cố định thì hoặc giữ quá ít (TopK, vì mỗi câu chỉ nêu 1–2 cảm xúc), hoặc giữ không đúng chỗ (Majority).
- Quyết định F kỳ vọng thích nghi với từng clip: thêm một nhóm khi lợi về recall lớn hơn thiệt về precision.

**Ảnh hưởng.** Ủng hộ K2: **quy tắc quyết định là thành phần chính**.

#### Mục 02. Giả định các nhóm độc lập (Marginal expected-F) — Q1 KHÔNG ĐẠT

**Thiết kế.** Cùng tìm kiếm, cùng pool ứng viên, cùng giới hạn số từ. Điểm khác duy nhất: F kỳ vọng tính từ tần suất từng nhóm theo giả định các nhóm độc lập (quy hoạch động Poisson-binomial chính xác), thay vì so với từng câu trả lời.

**Kết quả.** CONSTRUCT − Marginal-EF, gộp:
- 7B −0,05 [−0,25; +0,16]
- 3B −0,14 [−0,33; +0,05]
- MiniCPM-o −0,28 [−0,50; −0,07]

Mọi tập đều nằm trong ±0,5.

**Diễn giải.** Toàn bộ thông tin CONSTRUCT dùng được nằm trong **tần suất của từng nhóm**. Việc so với từng câu trả lời thật, tức giữ thông tin "nhóm nào đi cùng nhóm nào" và "mỗi câu nêu mấy nhóm", không thêm gì.

**Ảnh hưởng.**
- Một phần K2 bị bác: **bỏ câu "preserves the co-occurrence of groups … instead of assuming independent labels"** trong `sec_method.tex`.
- Trình bày CONSTRUCT là quy tắc plug-in tối đa F kỳ vọng trên mức ủng hộ theo nhóm. Cách trình bày này nối thẳng với lý thuyết tối ưu F-measure (Jansche 2007; Ye et al. 2012).

#### Mục 03. LLM tự viết tập tổng hợp (fusion) — Q2 ĐẠT

**Thiết kế.** LLM trích nhãn đọc 16 mô tả và viết ra một tập nhãn (greedy, 128 token). Khác USC: USC *chọn* một câu, fusion *viết* tập mới.

**Kết quả.**

| | MER25 | MER26 | OV | EmoS | Gộp |
|---|---|---|---|---|---|
| Fusion | 64,20 | 69,34 | 67,71 | 58,09 | |
| CONSTRUCT − fusion | +0,47 [−0,43; +1,38] | +2,80 [+1,68; +3,96] | +0,80 [−0,44; +2,07] | +1,90 [+1,20; +2,61] | **+1,49 [+0,99; +2,01]** |

Thêm:
- Fusion ra 3,3–3,6 từ.
- Chỉ 2–3% từ nằm ngoài 16 câu trả lời.
- Tốn thêm 2,72 giây/clip.

**Diễn giải.** Để LLM tự ráp kém hơn ráp theo quy tắc. LLM gần như không thêm từ mới, chỉ gộp lại kém chính xác hơn.

**Ảnh hưởng.** Ủng hộ K1 trước phản biện hiển nhiên "sao không để LLM tự gộp".

#### Mục 04. CONSTRUCT theo từ — Q1 ĐẠT

**Kết quả.** CONSTRUCT − Word-CONSTRUCT, gộp:
- 7B **+0,90 [+0,51; +1,32]**. Từng tập: +2,00 / +0,08 / +0,50 / +1,02; MER26 và OV không có ý nghĩa.
- 3B +1,69.
- MiniCPM-o +3,95.

Bản theo từ ra nhiều từ hơn: 3,0–3,9 so với 2,1–3,1.

**Diễn giải.** Ánh xạ sang bánh xe có đóng góp vừa phải, và lớn hơn khi model dùng từ đa dạng. Lý do: từ đồng nghĩa chia phiếu, rồi được thêm vào thừa.

**Ảnh hưởng.** Ủng hộ K2 (thành phần thứ hai). Nói "vừa phải, nhất quán", không nói "lớn".

#### Mục 05. Luật của Agent-MER và MultiMER với cấu hình công bố — mô tả

**Kết quả (7B).**
- Agent-MER (k = 7/16): CONSTRUCT hơn **+10,95** gộp. Cấu hình này quá chặt, chỉ ra khoảng 1,5 từ.
- MultiMER (τ = 0,29): CONSTRUCT − MultiMER = **−0,68 [−1,19; −0,15]** gộp. Từng tập: −2,06 / −2,99 / +0,03 / +2,30.
- Gộp ở backbone khác: 3B −0,42; MiniCPM-o +0,49.

**Diễn giải.**
- τ = 0,29 được chọn qua leaderboard test MER2025 (bài MultiMER §3.3), nên đã mang thông tin nhãn kiểu tham chiếu dày. Vì vậy nó mạnh trên tập dày và thua 2,3 điểm trên tập thưa.
- Trên cả 4 tập, τ\* của Bảng B đều ≥ τ = 0,29, nên dòng cấu hình công bố không thêm thông tin.

**Ảnh hưởng.** K1 phải có điều kiện (mục 2.2). Đề xuất: Agent-MER và MultiMER ở Bảng B, cấu hình công bố là một câu ở phụ lục, bỏ các dòng chỉnh trên MER2025-FG.

#### Mục 06a. Ba lượt lấy mẫu độc lập — mô tả (2/4 tập)

**Kết quả (seed 1000 / 2000 / 3000).**

| Mean ± SD | Greedy | Top-k | Majority | MBR | CONSTRUCT | CONSTRUCT − MBR từng lượt |
|---|---|---|---|---|---|---|
| MER25 | 54,64 ± 0,05 | 57,97 ± 0,25 | 47,26 ± 0,18 | 62,71 ± 0,31 | **64,78 ± 0,50** | +1,64 / +1,94 / +2,62 (mọi CI loại 0) |
| OV | 61,75 ± 0,17 | 65,09 ± 0,65 | 57,68 ± 0,58 | 68,10 ± 0,13 | **68,94 ± 0,47** | +0,30 [−0,36; +1,08] / +1,48 [+0,52; +2,49] / +0,74 [+0,07; +1,38] |

**Diễn giải.**
- CONSTRUCT cao nhất ở 6/6 lượt.
- Trên OV, lượt đang dùng trong bài là lượt kém nhất; trung bình CONSTRUCT − MBR là +0,84.
- SD giữa các lượt (khoảng 0,5) cùng cỡ với hiệu so với MBR.

**Ảnh hưởng.** Củng cố K1. Bảng A nên báo mean ± SD qua 3 lượt. Còn thiếu MER2026-FG và EmoS-MELD (notebook 40, `NAME='D'` và `'C'`).

#### Mục 06b. Cùng prompt trả lời ngắn với AffectGPT-RL — mô tả (prereg 5)

**Kết quả đã chấm (OV-MERD+, 532 clip)**, theo `v20_report_prereg5_agrl_2026-12-16.md`:

| | CONSTRUCT N = 16 | N = 8 | N = 4 | Greedy | MBR | So với prompt chính thức |
|---|---|---|---|---|---|---|
| Omni-7B | 66,58 [64,00; 69,05] | 66,03 | 65,01 | 62,46 | 66,11 | −1,94 [−3,64; −0,20] |
| MiniCPM-o | 65,44 [62,81; 67,71] | 64,59 | 62,98 | 57,37 | 64,21 | +3,31 [+1,34; +5,28] |
| AffectGPT-RL | 68,05 (công bố) / 67,96 (tái lập) | | | | | |

> **Lưu ý:** bảng tổng hợp `F1_checklist_results_table_2026-12-17.md` (sửa trên GitHub, commit ec07d92) ghi 68,08 / 67,03 / 67,11 / −0,44 cho Omni-7B. Các số đó **không khớp** report chấm điểm và các file nhãn hiện có. Báo cáo này dùng số đã chấm. Nếu có một lượt chạy khác cho ra 68,08, cần gửi output để chấm và lưu report riêng.

**Diễn giải.** Ở prompt trả lời ngắn, CONSTRUCT vẫn hơn Greedy và MBR. Với Omni-7B nó thấp hơn AffectGPT-RL khoảng 1,5 điểm; với MiniCPM-o thì prompt ngắn lại tốt hơn prompt chính thức.

**Ảnh hưởng.** Số chính của bài dùng prompt chính thức của OV-MER. Phụ lục chi phí nêu EW-F ở prompt này để minh bạch.

#### Bổ sung. Độ trễ đầu-cuối từ video thô — mô tả (notebook 41)

**Thiết kế.**
- Cùng một phiên Kaggle (2 × T4, 4 vCPU), cùng 48 clip OV-MERD+, mỗi lần một clip, chỉ có mp4 và phụ đề.
- AffectGPT-RL chạy cả tiền xử lý chính thức của MERTools: ffmpeg tách audio, OpenFace 2.2 cắt mặt.

**Kết quả.**

| Giây/clip | AffectGPT-RL | CONSTRUCT N = 8 | CONSTRUCT N = 16 | Greedy |
|---|---|---|---|---|
| Tiền xử lý trên CPU (ffmpeg + OpenFace) | 0,14 + **5,48** | — | — | — |
| **Độ trễ đầu-cuối** | **7,75** | **7,87** | **8,93** | 6,34 |
| GPU-giây | **4,07** | 14,60 | 16,71 | 11,55 |

Kiểm tra độ trung thực: 47/47 clip có đúng số frame mặt như dữ liệu phát hành; độ lệch pixel trung vị 0,05; không clip nào phải dùng lại file cũ.

**Diễn giải.**
- Với một video mới, CONSTRUCT N = 8 có độ trễ ngang AffectGPT-RL. Thời gian của AffectGPT-RL chủ yếu nằm ở OpenFace trên CPU.
- Về GPU, CONSTRUCT tốn khoảng 3,6 lần.
- Mỗi hệ chạy bằng engine phát hành của nó (transformers so với vLLM).

**Ảnh hưởng.** **Đổi kết luận về chi phí**: bỏ cách nói "CONSTRUCT chậm hơn 3,3 lần" (số cũ không tính OpenFace). Bảng chi phí báo cả độ trễ đầu-cuối lẫn GPU-giây.

### Khối 2: RQ1, đám đông chứa thông tin gì

#### Mục 07. Phân biệt (AUROC) và hiệu chỉnh (ECE) — mô tả

**Kết quả (7B, 5 bánh gộp).**

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| AUROC, mọi từ ứng viên: theo nhóm / theo từ | 0,761 / 0,578 | 0,831 / 0,616 | 0,774 / 0,589 | 0,772 / 0,584 |
| **AUROC, nhóm duy nhất** | **0,749** | **0,809** | **0,783** | **0,777** |
| ECE, nhóm duy nhất | 0,149 | 0,096 | 0,086 | 0,138 |
| Tần suất ≈ 6% → tỉ lệ đúng | 23% | 16% | 15% | 8% |
| Tần suất ≈ 53% → tỉ lệ đúng | 64% | 63% | 50% | 28% |
| Tần suất ≈ 97% → tỉ lệ đúng | 88% | 93% | 88% | 71% |

AUROC nhóm duy nhất trên backbone khác: 3B 0,75–0,81; MiniCPM-o 0,71–0,79.

**Diễn giải.**
- Tần suất nhóm phân biệt nhãn đúng/sai khá tốt; tần suất từ gần như không (từ đồng nghĩa chia phiếu).
- Hiệu chỉnh đổi chiều theo benchmark: MER25 **thiếu tự tin** (nhóm hiếm vẫn hay đúng), EmoS **quá tự tin** (nhóm được nửa số câu nêu chỉ đúng 28%).

**Ảnh hưởng.**
- Ủng hộ RQ1.
- Số AUROC chính là **0,75–0,81** (nhóm duy nhất, 5 bánh).
- Calibration là cầu nối sang RQ3: cùng một tần suất nhưng mức đúng phụ thuộc độ dày tham chiếu.
- Đặt trần cho mọi bộ giải mã không nhãn.

#### Mục 08. Độ phủ và bất định — mô tả

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Phủ nhóm N = 1 / 4 / 16 | 45 / 70 / 86% | 55 / 77 / 91% | 56 / 78 / 89% | 55 / 78 / 91% |
| Phủ từ N = 16 | 34% | 20% | 44% | 30% |
| AURC: entropy / ngẫu nhiên / oracle | 0,368 / 0,401 / 0,210 | 0,278 / 0,328 / 0,132 | 0,268 / 0,360 / 0,147 | 0,375 / 0,480 / 0,209 |
| Spearman(entropy, rủi ro) | +0,15 | +0,22 | +0,44 | +0,39 |

**Diễn giải.**
- 16 câu trả lời gần như luôn chứa đúng họ cảm xúc (86–91%), nhưng hiếm khi chứa đúng từ (20–44%).
- Độ bất đồng của đám đông là tín hiệu "có nên tin kết quả không": rõ trên OV và EmoS, yếu trên MER25.

**Ảnh hưởng.** Ủng hộ RQ1 và việc gộp theo nhóm. Thêm một giá trị ứng dụng: ước lượng độ tin cậy không tốn thêm chi phí.

#### Mục 09. Đa dạng đến từ MLLM hay bộ trích — mô tả

| | 16 mô tả, trích như hiện tại | 16 mô tả, trích greedy | 1 mô tả × 16 lần trích |
|---|---|---|---|
| Clip có 16 tập trùng hệt | 0,1–0,2% | 0,1–0,2% | **83–89%** |
| Phủ nhóm | 86–91% | 86–91% | 47–58% |
| CONSTRUCT (MER25 / MER26 / OV / EmoS) | 64,67 / 72,13 / 68,52 / 59,99 | 64,46 / 72,16 / 68,78 / 60,06 | 54,86 / 62,88 / 62,13 / 54,51 |

**Diễn giải.** Bộ trích gần như tất định. Toàn bộ sự đa dạng và toàn bộ lợi ích của CONSTRUCT đến từ MLLM.

**Ảnh hưởng.** Ủng hộ tên gọi "inner crowd" và RQ1. Chặn phản biện "đám đông chỉ là nhiễu của bộ trích".

### Khối 3: RQ2, ráp tập được lợi bao nhiêu

#### Mục 10. Regret theo mục tiêu của chính model — mô tả

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Regret chọn, N = 4 / 16 | 0,021 / 0,010 | 0,018 / 0,007 | 0,014 / 0,007 | 0,016 / 0,008 |
| Tỉ lệ clip có regret chọn > 0 (N = 16) | 32% | 25% | 27% | 33% |
| Regret chọn ở 20% clip đa dạng nhất | 0,035 | 0,027 | 0,025 | 0,027 |
| Regret tối ưu (tham lam so với vét cạn) | 0,0010 | 0,0010 | 0,0006 | 0,0008 |

MiniCPM-o: regret chọn 0,012–0,016.

**Diễn giải.**
- Chỉ được chọn thì thiệt ở khoảng 1/4–1/3 số clip, dồn vào clip mơ hồ.
- Thuật toán tham lam gần như tối ưu.
- Backbone có đám đông đa dạng hơn (MiniCPM-o) được lợi nhiều hơn khi ráp (+1,74 so với MBR).

**Ảnh hưởng.** Ủng hộ RQ2 về hướng: lợi ích tập trung ở clip bất đồng. Chứng minh tìm kiếm không phải nút thắt.

#### Mục 11. Oracle theo nhãn người và phân rã khoảng trống — mô tả (phân rã là làm thêm)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Oracle chọn / oracle ráp | 80,45 / 88,74 | 88,57 / 93,27 | 85,53 / 90,66 | 84,34 / 91,56 |
| Khoảng trống (ráp − chọn) | 8,29 | 4,70 | 5,13 | 7,22 |
| Phần lấy được: CONSTRUCT | 19,8% | 24,5% | 6,0% | 12,7% |
| … B (mục tiêu corpus, không nhãn) | 34,4% | 49,8% | 27,9% | 20,9% |
| … CONSTRUCT-β\* (một β dùng nhãn) | 73,3% | 69,4% | 40,0% | 12,7% |
| Clip có khoảng trống nhưng CONSTRUCT ≤ MBR | 56% | 37% | 40% | 43% |

Phần lấy được = (phương pháp − MBR) / (oracle ráp − oracle chọn).

**Diễn giải.**
- Về nguyên tắc ráp đúng hướng, nhưng CONSTRUCT chỉ lấy được 6–25% khoảng trống.
- Ở tập dày, phần thiếu chủ yếu là **số lượng nhãn**: chỉnh một β cho cả tập lấy lại khoảng 70%.
- Ở tập thưa, phần thiếu là **xác định nhãn nào**: bị giới hạn bởi AUROC 0,75–0,81.
- Oracle nhìn nhãn người, nên 100% không phải mục tiêu thực tế.

**Ảnh hưởng.**
- RQ2 phải nêu cả hai mặt: khoảng trống lớn, phần lấy được nhỏ.
- Phân rã nối RQ1, RQ2 và RQ3; ghi rõ là phân tích làm thêm.
- Hướng cải tiến về sau là nguồn bằng chứng độc lập với MLLM, không phải bộ giải mã khác.

#### Mục 12–13. Model đã huấn luyện cho cảm xúc — mô tả

| OV-MERD+ (★ = tái lập) | Một câu | MBR | CONSTRUCT | C − MBR | 16 câu trùng hệt | Clip cần ráp | Nhóm/đám đông | Khoảng trống oracle |
|---|---|---|---|---|---|---|---|---|
| Omni-7B đông cứng | 59,60 | 68,21 | 68,52 | +0,31 | 0,2% | 25,8% | 3,53 | +5,26 |
| AffectGPT (SFT)★ | 60,63 | 65,60 | 66,03 | +0,43 [−0,13; +0,92] | 0,8% | 23,3% | 3,49 | +7,31 |
| AffectGPT-RL★ | 67,86 | 68,29 | 68,35 | +0,07 [−0,09; +0,26] | **36,1%** | **2,8%** | **2,06** | +6,99 |

**Diễn giải.**
- Ráp tập chỉ có ích khi đám đông đa dạng.
- Model RL đã công bố cho đám đông sụp: 36% clip có 16 câu như nhau. Vì vậy CONSTRUCT không thêm gì.
- Model đông cứng + CONSTRUCT (68,52) ngang AffectGPT-RL tái lập (67,86–68,35).
- AffectGPT-RL không huấn luyện tiếp từ checkpoint AffectGPT đang dùng, nên không suy ra được RL là nguyên nhân.

**Ảnh hưởng.** Ủng hộ RQ2b và đặt **phạm vi áp dụng**: CONSTRUCT là cách thay thế lúc suy luận cho huấn luyện RL, không phải thứ cộng thêm lên model RL.

### Khối 4: RQ3, độ dày tham chiếu

#### Mục 14. Số nhóm của tham chiếu và của đám đông — mô tả

| Số nhóm (trung bình 5 bánh) | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Tham chiếu | **2,19** | 1,74 | 1,66 | **0,98** |
| Mỗi câu trả lời | 1,39 | 1,31 | 1,42 | **1,54** |
| CONSTRUCT | 1,71 | 1,50 | 1,65 | 1,83 |
| (clip, bánh) có đúng 1 nhóm: tham chiếu / CONSTRUCT | 23% / 46% | 41% / 60% | 45% / 48% | 74% / 39% |

**Diễn giải.**
- Tham chiếu lệch nhau hơn gấp đôi giữa các tập; đám đông gần như không đổi, và còn ngược chiều.
- CONSTRUCT ra thiếu nhãn ở tập dày, thừa nhãn ở EmoS, và khớp ở OV.

**Ảnh hưởng.** Cơ sở số liệu của RQ3, đo đúng ở mức nhóm mà metric dùng.

#### Mục 15. Làm thưa tham chiếu có kiểm soát — mô tả

**Thiết kế.**
- Trên MER2025-FG, giữ nguyên clip và dự đoán.
- Xóa ngẫu nhiên cả cụm cảm xúc (cùng nhóm trên 5 bánh) cho tới khi tham chiếu còn tối đa k cụm; 20 seed.
- Tìm β\* và τ\* trên từng bản tham chiếu đã làm thưa.

| Giữ tối đa k cảm xúc | Nhóm/tham chiếu | β\* | τ\* | Lợi β\* so với β = 1 |
|---|---|---|---|---|
| Gốc | 2,19 | 2,25 | 0,10 | +4,43 |
| 3 | 1,73 | 2,17 | 0,19 | +2,59 |
| 2 | 1,30 | 1,62 | 0,31 | +1,32 |
| 1 | 0,72 | 1,43 | 0,44 | +0,63 |
| *EmoS tự nhiên* | *0,98* | *1,0* | | *0* |

3B và MiniCPM-o ở mức 1 cụm: β\* 1,11 và 1,24. EmoS tự nhiên trên hai backbone này: 0,75 và 1,0.

**Diễn giải.**
- Độ dày **gây ra** sự dịch chuyển của cấu hình tối ưu, đúng chiều dự đoán.
- Nội suy ở đúng độ dày của EmoS (0,98) được β\* khoảng 1,5. Như vậy độ dày giải thích **khoảng 60%** sự dịch chuyển trên 7B, và gần như toàn bộ trên 3B và MiniCPM-o.
- Phần còn lại trên 7B đến từ thành phần tham chiếu: từ vựng đóng GoEmotions, nguồn sitcom.

**Ảnh hưởng.** **RQ3 mạnh lên**: độ dày là nguyên nhân chính, thành phần là nguyên nhân phụ. Bản chỉ dùng bánh 1 trước đây ước lượng thấp (27%), vì không làm thưa đều trên 5 bánh.

#### Bổ sung. EmoS-MELD: tham chiếu lấy hợp thay vì đa số — làm thêm

**Thiết kế.** Cùng 1.931 clip, cùng dự đoán. Tham chiếu lấy mọi nhãn có ít nhất 1/3 người gán chọn (hợp), thay vì ít nhất 2/3 (đa số).

| EmoS-MELD | Đa số (đang dùng) | Hợp |
|---|---|---|
| Nhóm/tham chiếu (5 bánh) | 0,98 | **1,57** |
| CONSTRUCT / MBR | 59,99 / 59,07 | 63,46 / 62,14 |
| CONSTRUCT − MBR | +0,91 [+0,48; +1,36] | +1,32 [+0,92; +1,73] |
| β\* (lợi so với β = 1) | 1,0 (+0,00) | **1,5 (+0,51)** |
| Đem β = 2,25 của MER25 sang | −3,49 | **−0,34** |

3B ra cùng chiều: β\* từ 0,75 lên 1,25.

**Diễn giải.** Chỉ đổi quy tắc gộp nhãn của **cùng một dữ liệu người gán** đã dịch cấu hình tối ưu đúng chiều độ dày. Đây là chiều ngược lại của mục 15: làm dày một tập thưa.

**Ảnh hưởng.**
- Củng cố RQ3 bằng hai chiều: làm thưa tập dày và làm dày tập thưa.
- Cho thấy luật đa số không làm lợi riêng cho CONSTRUCT (với luật hợp, CONSTRUCT − MBR còn lớn hơn).

#### Mục 16. Giới hạn 4 nhãn của bộ trích — mô tả

Bỏ giới hạn hoặc nâng lên 8 chỉ thêm 0,01–0,12 từ mỗi câu; EW-F đổi ≤ 0,5; β\* đổi ≤ 0,25.

**Ảnh hưởng.** Việc đám đông thưa hơn tham chiếu dày là tính chất của MLLM, không do bộ trích. Chặn một phản biện về RQ3.

#### Mục 17. Đường β và chuyển tham số giữa các tập — mô tả

- Tập dày: EW-F tăng theo β tới khoảng 2 (MER25 từ 64,68 lên 69,11).
- EmoS: đỉnh ở β 0,75–1,0, giảm còn 54,32 ở β = 3.
- Tham số chọn trên tập dày mất trên EmoS: β 1,77–3,49; τ 2,3–4,9; k 2,7–4,8.
- β chọn trên EmoS bằng 1, tức chính CONSTRUCT.

**Ảnh hưởng.** Ủng hộ RQ3 và lý do giữ β = 1: đó là lựa chọn có tổn thất tệ nhất thấp nhất khi không biết độ dày. Khuyến nghị cho cộng đồng: báo độ dày tham chiếu và không chuyển tham số decoder giữa các benchmark.

#### Mục 18. Đám đông có đoán được độ dày không — mô tả

- Trong một tập: Spearman giữa số nhóm mỗi câu trả lời và số nhóm tham chiếu là +0,23 / +0,31 / +0,18 / +0,04.
- Giữa các tập (học trên 3 tập, đoán tập còn lại): đoán EmoS 2,03 so với thật 0,98. R² theo clip âm ở **cả 4 tập** (−1,45 / −0,18 / −0,11 / −6,58).

**Diễn giải.** Độ dày là thuộc tính của quy trình gán nhãn, đám đông không thấy được.

**Ảnh hưởng.** Ủng hộ RQ3. Biện minh cho việc không thêm module tự chỉnh số nhãn khi không có nhãn.

### Khối 5: mở rộng phương pháp

#### Mục 19–20. Mục tiêu corpus (B) và chỉnh độ dày (C) — Q3 ĐẠT

**Thiết kế.**
- A = CONSTRUCT.
- B = tối ưu EW-F kỳ vọng trên cả corpus (coordinate ascent), không nhãn nhưng cần cả tập test.
- C = đánh trọng số mẫu theo phân phối số nhóm của tham chiếu đích (oracle).
- D = B kết hợp C.

| | MER25 | MER26 | OV | EmoS | Gộp 7B | Gộp 3B | Gộp MiniCPM-o |
|---|---|---|---|---|---|---|---|
| A | 64,67 | 72,13 | 68,52 | 59,99 | | | |
| B | 65,88 | 73,32 | 69,64 | 60,58 | | | |
| **B − A** | +1,21 | +1,19 | +1,12 | +0,59 | **+1,03 [+0,71; +1,35]** | +0,92 | +0,73 |
| C − A | +1,84 | +0,65 | +0,85 | −1,39 | +0,49 [+0,08; +0,90] | −0,00 | +0,37 |
| D − C | −0,25 | +0,80 | +0,68 | +1,21 | +0,61 | +0,84 | +0,46 |

**Diễn giải.**
- **Lệch giữa mục tiêu theo clip và metric theo corpus** làm mất khoảng 1 điểm. Sửa được mà không cần nhãn, dương ở mọi tập và mọi backbone. B ra thêm 0,24–0,36 từ mỗi clip.
- Chỉnh độ dày bằng oracle giúp ở tập dày nhưng hại EmoS, không ổn định giữa các backbone, và cần nhãn.

**Ảnh hưởng.**
- Đóng góp mới, cỡ bằng CONSTRUCT − MBR.
- Làm rõ RQ3: lệch mục tiêu sửa được không cần nhãn; lệch độ dày thì không.
- Rủi ro: B cần cả tập test (transductive).
- [Đánh giá] Khuyến nghị giữ A làm phương pháp chính và trình bày B ở §4.4 như "corpus-aware CONSTRUCT".

---

## 4. Claim trong bản thảo cần sửa

| Câu / claim hiện tại | Sửa thành | Căn cứ |
|---|---|---|
| CONSTRUCT giữ đồng xuất hiện giữa các nhóm, không giả định nhãn độc lập | Lợi ích đến từ quyết định F kỳ vọng trên mức ủng hộ theo nhóm; giả định độc lập cho kết quả tương đương | 02 |
| AUROC nhóm 0,84–0,91 | AUROC nhóm duy nhất 0,75–0,81 (5 bánh); theo từ 0,58–0,62 | 07 |
| CONSTRUCT tốt nhất trong các decoder | Cao nhất trong các decoder thật sự không nhãn; khi chỉnh công bằng, cao nhất 3/4 tập, thua luật ngưỡng trên MER2026-FG | 05, 2.2 |
| CONSTRUCT − MBR không có ý nghĩa trên OV-MERD+ | Trung bình 3 lượt +0,84; 2/3 lượt có CI loại 0 | 06a |
| Độ dày tham chiếu giải thích sự đảo cấu hình (chưa định lượng) | Độ dày là nguyên nhân chính: làm thưa giải thích khoảng 60% (7B) đến gần toàn bộ (3B, MiniCPM-o); đổi cách gộp nhãn cho thấy cả chiều ngược lại; thành phần tham chiếu là nguyên nhân phụ | 15, EmoS hợp |
| CONSTRUCT chậm hơn AffectGPT-RL khoảng 3,3 lần | Từ video thô, độ trễ ngang nhau (7,9 so với 7,8 giây/clip); tốn GPU khoảng 3,6 lần | Bổ sung độ trễ |
| (chưa có) | Đám đông không quan sát được độ dày tham chiếu giữa các benchmark | 18 |
| (chưa có) | Lệch mục tiêu theo clip / theo corpus là nguồn mất điểm sửa được không cần nhãn (+1,03) | 19–20 |
| (chưa có) | Khoảng trống ráp: ở tập dày là số lượng nhãn, ở tập thưa là xác định nhãn | 11 |
| (chưa có) | Ráp cần đám đông đa dạng; model RL đã công bố cho đám đông sụp | 12–13 |
| (chưa có) | Đa dạng đến từ MLLM; giới hạn 4 nhãn của bộ trích không ràng buộc | 09, 16 |

## 5. Việc còn lại

1. Mục 06a trên MER2026-FG và EmoS-MELD (notebook 40).
2. Đối chiếu số 06b trong bảng tổng hợp đã sửa trên GitHub (68,08) với output thật.
3. Quyết định: B là phần mở rộng hay phương pháp chính; Agent-MER và MultiMER đặt ở Bảng B.
4. Mục 21–30: hình, bảng và viết lại bài theo mục 4.
5. Đọc kỹ ranh giới novelty của tối ưu F trên corpus (Ye et al. 2012 và các bài liên quan) trước khi viết B.
