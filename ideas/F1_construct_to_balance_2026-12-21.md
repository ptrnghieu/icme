# Từ CONSTRUCT sang BALANCE: lý do, chứng minh dễ hiểu, kết quả (Omni-7B), và vì sao BALANCE thay luôn corpus-level CONSTRUCT

Ngày 2026-12-21. Mọi số trong tài liệu là chỉ số tổng hợp. Nguồn:
- `explore/ovmer/v43_report_seed_tables_2026-12-21.md`: 3 lượt lấy mẫu Omni-7B, mean ± SD, CI bootstrap.
- `explore/ovmer/v45_report_balance_vs_cc_2026-12-21.md`: so sánh BALANCE với corpus-level CONSTRUCT trên 3 lượt; mới chạy hôm nay.
- `explore/ovmer/v31_report_corpus_construct_2026-12-18.md` và `v31_report_beta_grid_2026-12-18.md`: corpus-level CONSTRUCT và lưới β.
- `explore/ovmer/v44_report_batch_theory_2026-12-21.md`: theo batch, bảng 2×2, điểm hoạt động.

Tên gọi trong tài liệu:
- **CONSTRUCT** (trong bài đổi tên thành **Clip-F**): dựng tập nhãn tối đa EW-F kỳ vọng **của từng clip**.
- **CC** (corpus-level CONSTRUCT, bản CC-full): tối ưu EW-F **của cả tập** bằng cách lặp qua các clip.
- **BALANCE**: luật mới, mỗi clip chọn tập có (precision kỳ vọng + recall kỳ vọng) lớn nhất.

---

## 0. Tóm tắt trong 6 câu

1. EW-F chính thức là metric **tính trên cả tập** (corpus-level): lấy trung bình precision và recall qua mọi clip **rồi mới** ghép thành F, chứ không lấy trung bình F của từng clip.
2. CONSTRUCT tối ưu F **của từng clip**, tức là tối ưu một mục tiêu khác với mục tiêu được chấm.
3. Chứng minh ở mục 3 cho thấy: với EW-F corpus-level, quyết định tốt nhất cho một clip là cực đại `p_i + λ·r_i`, trong đó **λ dùng chung cho mọi clip**. Mỗi clip chỉ chiếm 1/n của trung bình, nên tác động của nó gần như tuyến tính.
4. CONSTRUCT ngầm dùng một tỉ giá riêng cho từng clip. Ở clip mà đám đông bất đồng, tỉ giá này chỉ còn 0,42–0,54, nên CONSTRUCT dừng thêm nhãn quá sớm.
5. BALANCE dùng λ = 1 cho mọi clip: không ước lượng, không chỉnh tham số, không cần nhãn, mỗi clip quyết định độc lập. Trên Omni-7B (3 lượt), BALANCE hơn CONSTRUCT ở cả 4 tập: +2,53 / +1,38 / +1,13 / +0,32. Ba tập đầu có CI loại 0; trên EmoS-MELD cận dưới của CI là −0,01.
6. Corpus-level CONSTRUCT chính là "BALANCE với λ ước lượng từ đám đông" (λ ≈ 0,8). So với nó, BALANCE hơn hoặc ngang trên cả 4 tập và không cần batch. Vì vậy CC không còn lý do để giữ.

---

## 1. Xuất phát điểm: EW-F là metric corpus-level (đã kiểm chứng)

**[Sự thật đã xác minh]**
- AffectGPT (ICML 2025, arXiv 2501.16566), Eq. 9–12: Precision = trung bình precision của từng mẫu, Recall = trung bình recall của từng mẫu, F = trung bình điều hòa của hai trung bình đó, sau đó lấy trung bình qua 5 bánh xe.
- Code chính thức (repo AffectGPT-RL, commit 95b9257):
  - `my_affectgpt/evaluation/wheel.py::calculate_openset_overlap_rate` lấy `np.mean` của precision từng clip và của recall từng clip, rồi mới tính F.
  - `ew_metric.py::wheel_metric_calculation` lấy trung bình qua 5 bánh xe.

Viết cho một bánh xe. `G(·)` ánh xạ một tập từ sang tập nhóm cảm xúc; `Ŷ_i` là tập dự đoán của clip i; `Y_i` là tập tham chiếu.

```
P_i = |G(Ŷ_i) ∩ G(Y_i)| / |G(Ŷ_i)|        R_i = |G(Ŷ_i) ∩ G(Y_i)| / |G(Y_i)|
P̄ = (1/n) Σ_i P_i                          R̄ = (1/n) Σ_i R_i
EW-F = F(P̄, R̄),   với F(p, r) = 2pr / (p + r)
```

Hệ quả: một nhãn giúp hay hại một clip **phụ thuộc vào các clip khác** (qua P̄ và R̄), chứ không chỉ vào F của riêng clip đó.

## 2. Đám đông bên trong và CONSTRUCT

- Lấy mẫu MLLM đông cứng N = 16 lần với prompt mô tả chính thức; extractor chính thức trích mỗi mô tả thành một tập từ `L_i1, …, L_i16` (đám đông bên trong).
- Với một tập ứng viên Y của clip i, coi các câu trả lời như những tham chiếu giả:
  - precision kỳ vọng `p_i(Y) = (1/16) Σ_j P(Y, L_ij)`
  - recall kỳ vọng `r_i(Y) = (1/16) Σ_j R(Y, L_ij)`
  - F kỳ vọng của clip `F̄_i(Y) = (1/16) Σ_j F(P(Y, L_ij), R(Y, L_ij))`
- **CONSTRUCT (Clip-F)**: chọn Y cực đại `F̄_i(Y)`, tức F **của từng clip**. MBR cũng dùng `F̄_i`, nhưng chỉ được chọn một trong 16 câu trả lời; CONSTRUCT được dựng tập mới từ các từ của đám đông.
- Mục tiêu mà EW-F thật sự chấm, khi thay tham chiếu bằng đám đông: `J = F(p̄, r̄)`, với `p̄ = (1/n) Σ_i p_i(Ŷ_i)` và `r̄ = (1/n) Σ_i r_i(Ŷ_i)`.

`F̄_i` và `J` là hai mục tiêu khác nhau. Mục 3 chỉ ra `J` đòi hỏi gì ở từng clip.

---

## 3. Chứng minh dễ hiểu

### 3.1. Ý tưởng một dòng

Một clip chỉ đóng góp 1/n vào P̄ và R̄. Đổi quyết định của nó chỉ đẩy điểm (P̄, R̄) đi một đoạn rất nhỏ, và trên đoạn nhỏ thì hàm F gần như là một mặt phẳng. Trên mặt phẳng, giá trị của một thay đổi = (độ dốc theo p) × (thay đổi p) + (độ dốc theo r) × (thay đổi r). Hai độ dốc này lấy tại điểm của cả tập, nên **giống nhau cho mọi clip**.

### 3.2. Năm bước

**Bước 1: một clip chỉ dịch trung bình một chút.**
Giữ nguyên mọi clip khác, đổi tập của clip i từ Y sang Y'. Gọi Δp_i = p_i(Y') − p_i(Y) và Δr_i = r_i(Y') − r_i(Y). Khi đó
```
p̄ mới = p̄ + Δp_i / n        r̄ mới = r̄ + Δr_i / n
```
Vì p_i, r_i ∈ [0, 1] nên mỗi trung bình dịch nhiều nhất 1/n. Với n = 532 (OV-MERD+), đó là 0,0019.

**Bước 2: trên đoạn ngắn, F gần như tuyến tính.**
Đạo hàm riêng của F(p, r) = 2pr/(p + r):
```
a = ∂F/∂p = 2r² / (p + r)²          b = ∂F/∂r = 2p² / (p + r)²
```
(Ví dụ: ∂F/∂p = [2r(p + r) − 2pr] / (p + r)² = 2r² / (p + r)².)
Khai triển Taylor bậc một tại điểm của cả tập (p̄, r̄):
```
ΔJ ≈ a · Δp̄ + b · Δr̄ = (1/n) · (a · Δp_i + b · Δr_i)
```

**Bước 3: phần bỏ đi rất nhỏ.**
- Mọi đạo hàm bậc hai của F có trị tuyệt đối ≤ 4/(p + r).
- Bước dịch ≤ 1/n mỗi chiều.
- Vì vậy phần dư bậc hai ≤ ½ · (4/κ) · (2/n)², trong đó κ là cận dưới của p̄ + r̄ (điểm hoạt động không sát 0).
- So hai ứng viên thì sai số gấp đôi.

Với n = 532 và κ = 1,5 (thêm hệ số c = 0,9 cho phần clip có nhóm hợp lệ), sai số là 1,5 × 10⁻⁴, tức **0,015 điểm EW-F**. Chứng minh đầy đủ: `paper/inner_crowd/app_v1_proof.tex`.

**Bước 4: so sánh hai ứng viên chỉ còn là so một tổng có trọng số.**
- Theo bước 2, Y' tốt hơn Y khi và chỉ khi a·p_i(Y') + b·r_i(Y') > a·p_i(Y) + b·r_i(Y), sai khác trong phạm vi 0,015 điểm.
- Chia cho a > 0: quyết định tốt nhất của clip i là
```
cực đại   p_i(Y) + λ · r_i(Y),     λ = b / a = (p̄ / r̄)²
```
- **λ là tỉ giá giữa recall và precision, và nó giống nhau cho mọi clip**, vì a, b tính tại điểm của cả tập.
- Diễn giải:
  - nếu cả tập đang dư precision, thiếu recall (p̄ > r̄) thì λ > 1: nên thêm nhãn;
  - nếu cả tập dư recall (p̄ < r̄) thì λ < 1: nên bớt nhãn.

**Bước 5: chọn λ = 1, ra BALANCE.**
- Điểm hoạt động (p̄, r̄) chưa biết trước khi giải mã (biết thì cần nhãn).
- F đối xứng giữa p và r. Tại điểm cân bằng p̄ = r̄ thì a = b = ½, tức λ = 1.
- BALANCE dùng đúng giá trị đó:
```
Ŷ_i = argmax_{Y ∈ D_i}  p_i(Y) + r_i(Y)       (cộng trên 5 bánh xe)
```
- D_i gồm mọi tập ≤ 6 từ, có chữ ký nhóm khác nhau, lấy trong 12 từ đám đông nêu nhiều nhất. Tìm vét cạn, khoảng 20 ms/clip trên CPU.
- **Luật đọc ra bằng lời: giữ một nhãn khi recall kỳ vọng nó thêm vào lớn hơn precision kỳ vọng nó làm mất, ở mọi clip như nhau.**

### 3.3. Vì sao CONSTRUCT sai lệch (cùng phép tuyến tính hóa)

- Làm cùng phép tuyến tính hóa cho F của **một clip** thì tỉ giá là của **riêng clip đó**, khoảng (p_i / r_i)².
- Ở clip mà đám đông chia ra nhiều nhóm, p_i < r_i, nên tỉ giá < 1: CONSTRUCT đánh giá thấp recall và dừng thêm nhãn sớm.

Đo trên Omni-7B (lượt 2, không dùng nhãn), tỉ giá ngầm của CONSTRUCT theo ngũ phân vị entropy của đám đông:

| Tập | Q1 (đám đông nhất quán nhất) | Q5 (bất đồng nhất) |
|---|---|---|
| MER2025-FG | 1,08 | 0,48 |
| MER2026-FG | 1,08 | 0,54 |
| OV-MERD+ | 1,04 | 0,42 |
| EmoS-MELD | 1,03 | 0,47 |

Hệ quả thực nghiệm: BALANCE dự đoán nhiều từ hơn CONSTRUCT trên cả 4 tập (2,86 so với 2,37 trên MER2025-FG; bảng ở mục 5).

### 3.4. Ví dụ bằng số (đã tính lại bằng script)

Một clip, 16 câu trả lời: 11 câu nói nhóm {A}, 5 câu nói nhóm {B}.

| Tập | p_i | r_i | F kỳ vọng của clip (CONSTRUCT) | p_i + r_i (BALANCE) |
|---|---|---|---|---|
| {A} | 0,6875 | 0,6875 | **0,6875** | 1,375 |
| {A, B} | 0,5000 | 1,0000 | 0,6667 | **1,500** |

- CONSTRUCT giữ {A}: thêm B làm F của 11 câu "A" tụt từ 1 xuống 0,67, phạt nặng hơn phần lợi ở 5 câu "B".
- BALANCE thêm B: mất 0,1875 precision nhưng được 0,3125 recall.
- Ai đúng với EW-F corpus-level? Lấy n = 500 clip và tính **chính xác** J trước và sau khi đổi:
  - Cả tập đang cân bằng (p̄ = r̄ = 0,65; λ = 1): thêm B làm J tăng 1,246 × 10⁻⁴ (xấp xỉ tuyến tính cho 1,250 × 10⁻⁴). **BALANCE đúng, CONSTRUCT sai**, dù F của riêng clip giảm.
  - Cả tập đang dư recall (p̄ = 0,55, r̄ = 0,75; λ = 0,54): thêm B làm J giảm 2,6 × 10⁻⁵. Luật p + 0,54·r chọn {A} (1,031 > 1,000).

Ví dụ cho thấy cả hai ý: (i) quyết định đúng phụ thuộc vào cả tập qua λ, không phụ thuộc F của riêng clip; (ii) xấp xỉ tuyến tính khớp giá trị chính xác tới chữ số thứ ba.

---

## 4. Ba thay đổi từ CONSTRUCT sang BALANCE

| | CONSTRUCT (Clip-F) | BALANCE |
|---|---|---|
| Mục tiêu mỗi clip | F kỳ vọng của clip, F̄_i(Y) | p_i(Y) + r_i(Y) (dạng bậc một của EW-F corpus-level tại điểm cân bằng) |
| Tỉ giá recall/precision | riêng mỗi clip ≈ (p_i/r_i)², 0,42–1,08 | chung, λ = 1 |
| Tìm kiếm | tham lam, thêm từ tới khi F̄_i không tăng | vét cạn trên cùng kho ứng viên (top 12, ≤ 6 từ) |
| Tham số, nhãn, huấn luyện | không | không |
| Cần các clip khác? | không | không |

Phần tìm kiếm không giải thích được khoảng chênh. Tối ưu chính xác F̄_i bằng vét cạn chỉ khác tham lam −0,06 đến +0,04 điểm trên test (addendum 3, ngày 06/12; `explore/f1rq/addendum3_report_2026-12-06.md`). Toàn bộ lợi ích đến từ **đổi mục tiêu**.

---

## 5. Bảng kết quả: Qwen2.5-Omni-7B, 4 benchmark, mean ± SD qua 3 lượt lấy mẫu

- Clip có mặt ở cả 3 lượt: MER2025-FG 1.000, MER2026-FG 997, OV-MERD+ 532, EmoS-MELD 1.931.
- Số từ trung bình mỗi tham chiếu: 6,2 / 5,1 / 3,8 / 1,3.
- Nguồn:
  - v43 cho mọi dòng trừ CC;
  - v45 cho CC (chạy lại trên đúng các clip chung của cả 3 lượt; lượt 1 khớp v31: 65,84 / 73,33 / 69,57 / 60,40);
  - USC lấy từ Bảng 1 của bài (`tab_main.tex`, theo v34).

### 5a. Không dùng nhãn

| Decoder | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| Greedy | 54,64 ± 0,05 | 62,45 ± 0,01 | 61,75 ± 0,17 | 54,41 ± 0,03 |
| MBR | 62,71 ± 0,31 | 70,90 ± 0,14 | 68,10 ± 0,13 | 59,41 ± 0,29 |
| USC (MLLM tự chọn) | 53,70 ± 0,81 | 61,86 ± 0,44 | 60,49 ± 0,84 | 53,63 ± 0,11 |
| USC (LLM văn bản chọn) | 54,06 ± 0,64 | 61,41 ± 0,31 | 61,13 ± 1,55 | 53,24 ± 0,69 |
| Top-k voting | 57,97 ± 0,25 | 67,54 ± 0,59 | 65,09 ± 0,65 | 57,43 ± 0,31 |
| Majority voting | 47,26 ± 0,18 | 58,08 ± 0,76 | 57,68 ± 0,58 | 52,24 ± 0,16 |
| CONSTRUCT (Clip-F) | 64,78 ± 0,50 | 72,53 ± 0,35 | 68,94 ± 0,47 | 60,13 ± 0,14 |
| Corpus-level CONSTRUCT (CC-full) | 66,05 ± 0,36 | 73,63 ± 0,27 | 69,78 ± 0,64 | **60,59 ± 0,18** |
| **BALANCE** | **67,31 ± 0,48** | **73,90 ± 0,35** | **70,07 ± 0,50** | 60,45 ± 0,33 |

Số từ mỗi dự đoán (trung bình 3 lượt):

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| CONSTRUCT | 2,37 | 2,08 | 2,24 | 2,54 |
| CC-full | 2,66 | 2,32 | 2,47 | 2,80 |
| BALANCE | 2,86 | 2,35 | 2,57 | 2,95 |

### 5b. Hiệu và CI 95% (bootstrap clip chung cho 3 lượt, 2.000 lần, seed 7)

| Hiệu | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| BALANCE − CONSTRUCT | +2,53 [+2,06; +3,04] | +1,38 [+0,92; +1,86] | +1,13 [+0,62; +1,69] | +0,32 [−0,01; +0,65] |
| BALANCE − MBR | +4,59 [+3,94; +5,28] | +3,00 [+2,35; +3,67] | +1,97 [+1,24; +2,75] | +1,04 [+0,63; +1,46] |
| BALANCE − CC-full | +1,25 [+0,96; +1,56] | +0,28 [+0,05; +0,51] | +0,30 [−0,04; +0,65] | −0,14 [−0,41; +0,11] |
| CC-full − CONSTRUCT | +1,28 [+0,87; +1,66] | +1,10 [+0,72; +1,49] | +0,84 [+0,45; +1,25] | +0,46 [+0,19; +0,73] |

### 5c. Dùng nhãn của chính tập chấm (cận trên, mỗi phương pháp một tham số chọn trên tập)

| Decoder | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| Agent-MER (k chọn trên tập) | 67,94 ± 0,17 | 73,93 ± 0,46 | 68,74 ± 0,56 | 57,50 ± 0,22 |
| MultiMER (τ chọn trên tập) | 68,12 ± 0,24 | **75,72 ± 0,44** | 68,78 ± 0,44 | 58,09 ± 0,31 |
| BALANCE-λ* (λ chọn trên tập) | **69,41 ± 0,38** | 74,56 ± 0,21 | **71,00 ± 0,47** | **60,71 ± 0,25** |

Đọc nhanh:
- BALANCE **không dùng nhãn** đã hơn Agent-MER và MultiMER **có chỉnh trên tập** ở OV-MERD+ (+1,33 [+0,48; +2,23] và +1,29 [+0,44; +2,14]) và EmoS-MELD (+2,94 [+2,45; +3,46] và +2,36 [+1,82; +2,90]).
- Trên MER2025-FG, BALANCE kém MultiMER −0,81 [−1,54; −0,06] và kém Agent-MER −0,63 [−1,30; +0,06].
- Trên MER2026-FG, MultiMER hơn BALANCE-λ* −1,16 [−1,83; −0,53]. Đây là ô duy nhất mà một luật tần suất có chỉnh thắng phương pháp của mình có chỉnh.

---

## 6. Vì sao BALANCE đã thay thế corpus-level CONSTRUCT

### 6.1. CC là gì

CC-full tối ưu trực tiếp `J = F(p̄, r̄)` trên cả tập:
- bắt đầu từ CONSTRUCT;
- lần lượt từng clip, đổi tập (thêm hoặc bớt một từ) nếu J của cả tập tăng, giữ các clip khác cố định;
- lặp tới khi không clip nào đổi; hội tụ sau 3–4 vòng trên mọi tập và mọi lượt.

### 6.2. Lập luận 1: CC và BALANCE thuộc **cùng một luật**, chỉ khác giá trị λ

- Mỗi bước của CC là "phản ứng tốt nhất của clip i khi các clip khác cố định". Đó đúng là đối tượng của Mệnh đề ở mục 3.
- Vì vậy, khi CC dừng, mọi clip đều thỏa: tập của nó cực đại `p_i + λ_CC · r_i`, với λ_CC = (p̄/r̄)² tính tại điểm dừng của CC (đo bằng đám đông).
- Nói cách khác, **CC = BALANCE với λ được ước lượng từ đám đông thay vì cố định bằng 1.**

Kiểm chứng (v44):
- Một bản "BALANCE theo batch" cập nhật λ từ đám đông rồi lặp tới điểm bất động. Với batch = cả tập, nó cho cùng EW-F với CC-full trong vòng **≤ 0,13 điểm** trên cả 4 tập (65,92 / 73,27 / 69,55 / 60,53 so với 65,84 / 73,33 / 69,57 / 60,40).
- λ tại điểm dừng của CC (lượt 1): **0,78 / 0,87 / 0,83 / 0,80**.
- Quyết định của BALANCE và CC trùng chữ ký nhóm ở 75 / 87 / 84 / 74% clip. Phần khác nhau là CC chọn ít từ hơn: 2,66 so với 2,86 trên MER2025-FG.

### 6.3. Lập luận 2: λ ước lượng từ đám đông bị lệch, λ = 1 gần đúng hơn trên 3/4 tập

λ đúng là λ tại điểm hoạt động thật, tính bằng tham chiếu của người, (P̄/R̄)² của dự đoán BALANCE. Số đo (v44, lượt 1):

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| Số từ mỗi tham chiếu | 6,2 | 5,1 | 3,8 | 1,3 |
| λ thật (đo bằng nhãn người) | 1,29 | 1,16 | 0,91 | 0,43 |
| λ của CC (đo bằng đám đông, không nhãn) | 0,78 | 0,87 | 0,83 | 0,80 |
| BALANCE dùng | 1 | 1 | 1 | 1 |
| λ tốt nhất trên lưới (dùng nhãn) | 2,0 | 1,5 | 1,5 | 0,8 |
| BALANCE − CC-full (3 lượt) | +1,25 | +0,28 | +0,30 | −0,14 |

**Cơ chế.**
- λ thật đi theo độ dày tham chiếu: tham chiếu dày thì recall khó đạt, nên R̄ thấp và λ cao.
- λ của CC gần như phẳng (0,78–0,87): đo bằng đám đông nghĩa là lấy chính câu trả lời của mô hình làm tham chiếu (2,44 từ mỗi câu trả lời trên MER2026-FG, notebook 29), nên không nhìn thấy độ dày của nhãn người.
- Hệ quả:
  - Trên 3 tập dày, λ thật ≥ 0,91, nên λ = 1 gần đúng hơn 0,8 → BALANCE hơn CC (MER2025-FG +1,25, CI loại 0; MER2026-FG +0,28, CI loại 0; OV-MERD+ +0,30, CI chạm 0).
  - Trên EmoS-MELD (1,3 từ mỗi tham chiếu, λ thật 0,43), 0,8 gần đúng hơn 1 → CC nhỉnh hơn −0,14, CI chứa 0.
- Ước lượng λ từ đám đông không sửa được điều này: đám đông không mang thông tin về độ dày nhãn của từng benchmark (§7 của bài).

### 6.4. Lập luận 3: chỉnh β cho CC (dùng nhãn) cũng chỉ quay về BALANCE-λ*

Thay F bằng F_β trong mục tiêu của CC (lượt 1, v31) chỉ đổi tỉ giá λ, đúng như Mệnh đề dự đoán. Lấy β tốt nhất **bằng nhãn của chính tập**:

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| CC-full với β* (dùng nhãn) | 69,20 | 74,35 | 70,47 | 60,40 |
| BALANCE-λ* (dùng nhãn, cùng lượt 1) | 69,29 | 74,40 | 70,99 | 60,53 |

- Hai cận trên gần như bằng nhau: cùng một họ luật, nên chỉnh β của CC không thêm gì BALANCE-λ chưa có.
- Chọn β trên 3 tập kia rồi áp vào tập còn lại thì CC **hỏng trên EmoS-MELD**: 57,14, kém CONSTRUCT −2,85. Trong khi đó BALANCE (λ = 1, không chọn gì) không kém CONSTRUCT trên tập nào của Omni-7B (mục 5b).

### 6.5. Lập luận 4: BALANCE không phụ thuộc batch, CC thì có

CC cần thống kê của một tập clip. Khi triển khai theo batch, kết quả phụ thuộc cỡ batch B (v44, bản batch ≈ CC):
- biên độ EW-F theo B là 0,38–0,97 điểm (Omni-7B) và 0,38–1,24 (MiniCPM-o);
- ≤ 0,24 khi B ≥ 64.

BALANCE quyết định từng clip độc lập: kết quả của một clip không đổi dù nó đứng trong batch nào, kể cả khi chạy từng clip một (streaming). Không lặp, không cần thấy các clip khác, chi phí quyết định khoảng 20 ms/clip.

### 6.6. Kết luận về CC

| Tiêu chí | Corpus-level CONSTRUCT (CC) | BALANCE |
|---|---|---|
| Mục tiêu | J = F(p̄, r̄) tối ưu trực tiếp | dạng bậc một của J tại điểm cân bằng |
| Tương đương | BALANCE với λ ước lượng từ đám đông (≈ 0,8) | λ = 1 |
| EW-F (7B, 3 lượt) | thua BALANCE trên MER25, MER26 (CI loại 0); ngang trên OV, EmoS | hơn hoặc ngang trên cả 4 tập |
| Cần các clip khác / batch | có; nhạy với cỡ batch tới 0,97 điểm (7B) | không |
| Lặp | có (3–4 vòng) | không |
| Có tham số? | β = 1 (chỉnh β cần nhãn, chuyển tập hỏng trên EmoS) | không |

→ Mọi thứ CC làm được (tối ưu theo cả tập), BALANCE làm được bằng luật đóng, theo từng clip. Phần CC "ước lượng thêm" (λ từ đám đông) lại lệch trên 3/4 tập. Đây là lý do user quyết định **bỏ corpus-level khỏi bài** (2026-12-21).

---

## 7. Những gì tài liệu này **không** claim

- BALANCE không đạt cực đại toàn cục của J. Mệnh đề chỉ nói về quyết định của **một clip** tại một điểm hoạt động cố định, sai số ≤ 0,015 điểm ở n = 532.
- λ = 1 không phải λ tối ưu của từng tập. λ tối ưu (dùng nhãn) là 2,0 / 1,5 / 1,5 / 0,8. BALANCE chọn 1 vì không có thông tin nhãn, và vì F đối xứng.
- Trên EmoS-MELD, BALANCE ngang CONSTRUCT (+0,32 [−0,01; +0,65]) và ngang CC (−0,14 [−0,41; +0,11]). Tập này có tham chiếu thưa (1,3 từ), λ thật 0,43 < 1.
- Mọi kết quả ở đây là thăm dò, không đăng ký trước. User đã quyết không chạy lượt xác nhận cho BALANCE.
