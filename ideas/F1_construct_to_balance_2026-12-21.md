---
title: "Từ CONSTRUCT sang BALANCE"
subtitle: "Lý do, chứng minh dễ hiểu, kết quả Omni-7B, và vì sao BALANCE thay luôn corpus-level CONSTRUCT"
date: "2026-12-21"
---

Mọi số trong tài liệu là chỉ số tổng hợp. Nguồn:

- `explore/ovmer/v43_report_seed_tables_2026-12-21.md`: 3 lượt lấy mẫu Omni-7B, mean ± SD, CI bootstrap.
- `explore/ovmer/v45_report_balance_vs_cc_2026-12-21.md`: BALANCE so với corpus-level CONSTRUCT trên 3 lượt.
- `explore/ovmer/v31_report_corpus_construct_2026-12-18.md`, `v31_report_beta_grid_2026-12-18.md`: corpus-level CONSTRUCT và lưới $\beta$.
- `explore/ovmer/v44_report_batch_theory_2026-12-21.md`: theo batch, bảng 2×2, điểm hoạt động.

Bản PDF (công thức hiển thị đầy đủ): `ideas/F1_construct_to_balance_2026-12-21.pdf`.

Tên gọi:

- **CONSTRUCT** (trong bài đổi tên là **Clip-F**): dựng tập nhãn tối đa EW-F kỳ vọng **của từng clip**.
- **CC** (corpus-level CONSTRUCT): tối ưu EW-F **của cả tập** bằng cách lặp qua các clip.
- **BALANCE**: mỗi clip chọn tập có (precision kỳ vọng + recall kỳ vọng) lớn nhất.

## Bảng ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| $n$ | số clip của benchmark |
| $\hat Y_i$, $Y_i$ | tập từ dự đoán và tập từ tham chiếu của clip $i$ |
| $G(\cdot)$ | ánh xạ một tập từ sang tập nhóm cảm xúc trên một bánh xe |
| $P_i$, $R_i$ | precision và recall của clip $i$ |
| $\bar P$, $\bar R$ | trung bình của $P_i$, $R_i$ trên cả tập |
| $F(p,r)=2pr/(p+r)$ | trung bình điều hòa |
| $L_{i1},\dots,L_{iN}$ | $N=16$ câu trả lời (đám đông bên trong) của clip $i$ |
| $p_i(Y)$, $r_i(Y)$ | precision, recall kỳ vọng của tập $Y$ so với đám đông |
| $\bar p$, $\bar r$ | trung bình của $p_i$, $r_i$ trên cả tập |
| $J$ | EW-F tính bằng đám đông thay cho tham chiếu |
| $\lambda$ | tỉ giá: một đơn vị recall đáng bao nhiêu đơn vị precision |

## 0. Tóm tắt trong 6 câu

1. EW-F chính thức là metric **tính trên cả tập** (corpus-level): lấy trung bình precision và recall qua mọi clip **rồi mới** ghép thành F, không lấy trung bình F của từng clip.
2. CONSTRUCT tối ưu F **của từng clip**, tức là tối ưu một mục tiêu khác với mục tiêu được chấm.
3. Với EW-F corpus-level, quyết định tốt nhất cho một clip là cực đại $p_i + \lambda\, r_i$, trong đó **$\lambda$ dùng chung cho mọi clip** (mục 3).
4. CONSTRUCT ngầm dùng một tỉ giá riêng cho từng clip. Ở clip đám đông bất đồng, tỉ giá chỉ còn 0,42–0,54, nên CONSTRUCT dừng thêm nhãn quá sớm.
5. BALANCE dùng $\lambda = 1$ cho mọi clip: không ước lượng, không chỉnh tham số, không cần nhãn, mỗi clip quyết định độc lập. Trên Omni-7B (3 lượt), BALANCE hơn CONSTRUCT ở cả 4 tập: +2,53 / +1,38 / +1,13 / +0,32. Ba tập đầu có CI loại 0; trên EmoS-MELD cận dưới của CI là −0,01.
6. Corpus-level CONSTRUCT chính là BALANCE với $\lambda$ ước lượng từ đám đông ($\lambda \approx 0{,}8$). BALANCE hơn hoặc ngang nó trên cả 4 tập và không cần batch. Vì vậy CC không còn lý do để giữ.

## 1. Xuất phát điểm: EW-F là metric corpus-level

**[Sự thật đã xác minh]**

- AffectGPT (ICML 2025, arXiv 2501.16566), Eq. 9–12: Precision là trung bình precision của từng mẫu, Recall là trung bình recall của từng mẫu, F là trung bình điều hòa của hai trung bình đó; sau đó lấy trung bình qua 5 bánh xe.
- Code chính thức (repo AffectGPT-RL, commit 95b9257): `my_affectgpt/evaluation/wheel.py::calculate_openset_overlap_rate` lấy `np.mean` của precision và recall từng clip rồi mới tính F; `ew_metric.py::wheel_metric_calculation` lấy trung bình qua 5 bánh xe.

Viết cho một bánh xe. Precision và recall của clip $i$:

$$
P_i = \frac{|G(\hat Y_i)\cap G(Y_i)|}{|G(\hat Y_i)|},
\qquad
R_i = \frac{|G(\hat Y_i)\cap G(Y_i)|}{|G(Y_i)|}.
$$

EW-F lấy trung bình trước, ghép F sau:

$$
\bar P = \frac{1}{n}\sum_{i=1}^{n} P_i,
\qquad
\bar R = \frac{1}{n}\sum_{i=1}^{n} R_i,
\qquad
\text{EW-F} = F(\bar P, \bar R) = \frac{2\bar P\bar R}{\bar P + \bar R}.
$$

Hệ quả: một nhãn giúp hay hại một clip **phụ thuộc vào các clip khác** (qua $\bar P$ và $\bar R$), không chỉ vào F của riêng clip đó.

## 2. Đám đông bên trong và CONSTRUCT

Lấy mẫu MLLM đông cứng $N=16$ lần với prompt mô tả chính thức; extractor chính thức trích mỗi mô tả thành một tập từ $L_{ij}$. Coi các câu trả lời như những tham chiếu giả. Với một tập ứng viên $Y$ của clip $i$:

$$
p_i(Y) = \frac{1}{N}\sum_{j=1}^{N} P(Y, L_{ij}),
\qquad
r_i(Y) = \frac{1}{N}\sum_{j=1}^{N} R(Y, L_{ij}),
$$

$$
\bar F_i(Y) = \frac{1}{N}\sum_{j=1}^{N} F\big(P(Y, L_{ij}),\, R(Y, L_{ij})\big).
$$

- **CONSTRUCT (Clip-F)** chọn $Y$ cực đại $\bar F_i(Y)$, tức F **của từng clip**. MBR cũng dùng $\bar F_i$ nhưng chỉ được chọn một trong 16 câu trả lời; CONSTRUCT được dựng tập mới từ các từ của đám đông.
- Mục tiêu mà EW-F thật sự chấm, khi thay tham chiếu bằng đám đông:

$$
J = F(\bar p, \bar r),
\qquad
\bar p = \frac{1}{n}\sum_{i} p_i(\hat Y_i),
\qquad
\bar r = \frac{1}{n}\sum_{i} r_i(\hat Y_i).
$$

$\bar F_i$ và $J$ là hai mục tiêu khác nhau. Mục 3 chỉ ra $J$ đòi hỏi gì ở từng clip.

## 3. Chứng minh dễ hiểu

### 3.1. Ý tưởng một dòng

Một clip chỉ đóng góp $1/n$ vào $\bar p$ và $\bar r$. Đổi quyết định của nó chỉ đẩy điểm $(\bar p, \bar r)$ đi một đoạn rất nhỏ, và trên đoạn nhỏ thì F gần như một mặt phẳng. Trên mặt phẳng:

$$
\text{thay đổi của } J \;\approx\; (\text{độ dốc theo } p)\times(\text{thay đổi } p) \;+\; (\text{độ dốc theo } r)\times(\text{thay đổi } r).
$$

Hai độ dốc lấy tại điểm của cả tập, nên **giống nhau cho mọi clip**.

### 3.2. Năm bước

**Bước 1: một clip chỉ dịch trung bình một chút.** Giữ nguyên mọi clip khác, đổi tập của clip $i$ từ $Y$ sang $Y'$. Đặt

$$
\Delta p_i = p_i(Y') - p_i(Y),
\qquad
\Delta r_i = r_i(Y') - r_i(Y).
$$

Khi đó

$$
\bar p \;\to\; \bar p + \frac{\Delta p_i}{n},
\qquad
\bar r \;\to\; \bar r + \frac{\Delta r_i}{n}.
$$

Vì $p_i, r_i \in [0,1]$, mỗi trung bình dịch nhiều nhất $1/n$. Với $n = 532$ (OV-MERD+) đó là 0,0019.

**Bước 2: trên đoạn ngắn, F gần như tuyến tính.** Đạo hàm riêng của $F(p,r) = 2pr/(p+r)$:

$$
a = \frac{\partial F}{\partial p} = \frac{2r^2}{(p+r)^2},
\qquad
b = \frac{\partial F}{\partial r} = \frac{2p^2}{(p+r)^2}.
$$

Ví dụ, theo quy tắc đạo hàm thương:

$$
\frac{\partial F}{\partial p} = \frac{2r(p+r) - 2pr}{(p+r)^2} = \frac{2r^2}{(p+r)^2}.
$$

Khai triển Taylor bậc một tại điểm của cả tập $(\bar p, \bar r)$:

$$
\Delta J \;\approx\; a\,\frac{\Delta p_i}{n} + b\,\frac{\Delta r_i}{n}
\;=\; \frac{1}{n}\big(a\,\Delta p_i + b\,\Delta r_i\big).
$$

**Bước 3: phần bỏ đi rất nhỏ.** Mọi đạo hàm bậc hai của F có trị tuyệt đối không quá $4/(p+r)$, và bước dịch không quá $1/n$ mỗi chiều. Gọi $\kappa$ là cận dưới của $\bar p + \bar r$ (điểm hoạt động không sát 0). Phần dư bậc hai:

$$
|\text{phần dư}| \;\le\; \frac{1}{2}\cdot\frac{4}{\kappa}\cdot\Big(\frac{2}{n}\Big)^2 = \frac{8}{\kappa n^2}.
$$

So hai ứng viên thì sai số gấp đôi. Với $n = 532$, $\kappa = 1{,}5$, và hệ số $c = 0{,}9$ cho phần clip có nhóm hợp lệ, sai số là $1{,}5\times10^{-4}$, tức **0,015 điểm EW-F**. Chứng minh đầy đủ: `paper/inner_crowd/app_v1_proof.tex`.

**Bước 4: so hai ứng viên chỉ còn là so một tổng có trọng số.** Theo bước 2, $Y'$ tốt hơn $Y$ khi và chỉ khi

$$
a\,p_i(Y') + b\,r_i(Y') \;>\; a\,p_i(Y) + b\,r_i(Y)
$$

(sai khác trong phạm vi 0,015 điểm). Chia cho $a > 0$, quyết định tốt nhất của clip $i$ là

$$
\boxed{\;\max_{Y}\; p_i(Y) + \lambda\, r_i(Y),
\qquad
\lambda = \frac{b}{a} = \Big(\frac{\bar p}{\bar r}\Big)^2\;}
$$

**$\lambda$ là tỉ giá giữa recall và precision, và nó giống nhau cho mọi clip**, vì $a, b$ tính tại điểm của cả tập.

- Cả tập dư precision, thiếu recall ($\bar p > \bar r$): $\lambda > 1$, nên thêm nhãn.
- Cả tập dư recall ($\bar p < \bar r$): $\lambda < 1$, nên bớt nhãn.

**Bước 5: chọn $\lambda = 1$, ra BALANCE.** Điểm hoạt động $(\bar p, \bar r)$ chưa biết trước khi giải mã (biết thì cần nhãn). F đối xứng giữa $p$ và $r$; tại điểm cân bằng $\bar p = \bar r$ thì $a = b = \tfrac12$, tức $\lambda = 1$. BALANCE dùng đúng giá trị này:

$$
\boxed{\;\hat Y_i = \arg\max_{Y\in\mathcal D_i}\; p_i(Y) + r_i(Y)\;}
\qquad(\text{cộng trên 5 bánh xe}).
$$

- $\mathcal D_i$: mọi tập tối đa 6 từ, có chữ ký nhóm khác nhau, lấy trong 12 từ đám đông nêu nhiều nhất. Tìm vét cạn, khoảng 20 ms/clip trên CPU.
- **Luật đọc ra bằng lời: giữ một nhãn khi recall kỳ vọng nó thêm vào lớn hơn precision kỳ vọng nó làm mất, ở mọi clip như nhau.**

### 3.3. Vì sao CONSTRUCT sai lệch

Làm cùng phép tuyến tính hóa cho F của **một clip** thì tỉ giá là của **riêng clip đó**:

$$
\lambda_i \;\approx\; \Big(\frac{p_i}{r_i}\Big)^2 .
$$

Ở clip đám đông chia ra nhiều nhóm, $p_i < r_i$, nên $\lambda_i < 1$: CONSTRUCT đánh giá thấp recall và dừng thêm nhãn sớm.

Đo trên Omni-7B (lượt 2, không dùng nhãn), $\lambda_i$ của CONSTRUCT theo ngũ phân vị entropy của đám đông:

| Tập | Q1 (đám đông nhất quán nhất) | Q5 (bất đồng nhất) |
|---|---|---|
| MER2025-FG | 1,08 | 0,48 |
| MER2026-FG | 1,08 | 0,54 |
| OV-MERD+ | 1,04 | 0,42 |
| EmoS-MELD | 1,03 | 0,47 |

Hệ quả thực nghiệm: BALANCE dự đoán nhiều từ hơn CONSTRUCT trên cả 4 tập (2,86 so với 2,37 trên MER2025-FG; bảng ở mục 5).

### 3.4. Ví dụ bằng số (đã tính lại bằng script)

Một clip, 16 câu trả lời: 11 câu nói nhóm $\{A\}$, 5 câu nói nhóm $\{B\}$.

| Tập | $p_i$ | $r_i$ | $\bar F_i$ (CONSTRUCT) | $p_i + r_i$ (BALANCE) |
|---|---|---|---|---|
| $\{A\}$ | 0,6875 | 0,6875 | **0,6875** | 1,375 |
| $\{A, B\}$ | 0,5000 | 1,0000 | 0,6667 | **1,500** |

- CONSTRUCT giữ $\{A\}$: thêm B làm F của 11 câu "A" tụt từ 1 xuống 0,67, phạt nặng hơn phần lợi ở 5 câu "B".
- BALANCE thêm B: mất 0,1875 precision nhưng được 0,3125 recall.

Ai đúng với EW-F corpus-level? Lấy $n = 500$ clip và tính **chính xác** $J$ trước và sau khi đổi:

- Cả tập cân bằng ($\bar p = \bar r = 0{,}65$, $\lambda = 1$): thêm B làm $J$ tăng $1{,}246\times10^{-4}$ (xấp xỉ tuyến tính cho $1{,}250\times10^{-4}$). **BALANCE đúng, CONSTRUCT sai**, dù F của riêng clip giảm.
- Cả tập dư recall ($\bar p = 0{,}55$, $\bar r = 0{,}75$, $\lambda = 0{,}54$): thêm B làm $J$ giảm $2{,}6\times10^{-5}$. Luật $p + 0{,}54\,r$ chọn $\{A\}$ (1,031 > 1,000).

Ví dụ cho thấy: (i) quyết định đúng phụ thuộc vào cả tập qua $\lambda$, không phụ thuộc F của riêng clip; (ii) xấp xỉ tuyến tính khớp giá trị chính xác tới chữ số thứ ba.

## 4. Ba thay đổi từ CONSTRUCT sang BALANCE

| | CONSTRUCT (Clip-F) | BALANCE |
|---|---|---|
| Mục tiêu mỗi clip | $\bar F_i(Y)$ | $p_i(Y) + r_i(Y)$ |
| Tỉ giá recall/precision | riêng mỗi clip, $(p_i/r_i)^2$: 0,42–1,08 | chung, $\lambda = 1$ |
| Tìm kiếm | tham lam, thêm từ tới khi $\bar F_i$ không tăng | vét cạn trên cùng kho ứng viên (top 12, tối đa 6 từ) |
| Tham số, nhãn, huấn luyện | không | không |
| Cần các clip khác? | không | không |

Phần tìm kiếm không giải thích được khoảng chênh: tối ưu chính xác $\bar F_i$ bằng vét cạn chỉ khác tham lam −0,06 đến +0,04 điểm trên test (addendum 3, `explore/f1rq/addendum3_report_2026-12-06.md`). Toàn bộ lợi ích đến từ **đổi mục tiêu**.

## 5. Kết quả: Qwen2.5-Omni-7B, mean ± SD qua 3 lượt lấy mẫu

- Clip có mặt ở cả 3 lượt: MER2025-FG 1.000, MER2026-FG 997, OV-MERD+ 532, EmoS-MELD 1.931.
- Số từ trung bình mỗi tham chiếu: 6,2 / 5,1 / 3,8 / 1,3.
- Nguồn: v43 cho mọi dòng trừ CC; v45 cho CC (lượt 1 khớp v31: 65,84 / 73,33 / 69,57 / 60,40); USC lấy từ Bảng 1 của bài (`tab_main.tex`, theo v34).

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
| Corpus-level CONSTRUCT (CC) | 66,05 ± 0,36 | 73,63 ± 0,27 | 69,78 ± 0,64 | **60,59 ± 0,18** |
| **BALANCE** | **67,31 ± 0,48** | **73,90 ± 0,35** | **70,07 ± 0,50** | 60,45 ± 0,33 |

Số từ mỗi dự đoán (trung bình 3 lượt):

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| CONSTRUCT | 2,37 | 2,08 | 2,24 | 2,54 |
| CC | 2,66 | 2,32 | 2,47 | 2,80 |
| BALANCE | 2,86 | 2,35 | 2,57 | 2,95 |

### 5b. Hiệu và CI 95% (bootstrap clip chung cho 3 lượt, 2.000 lần, seed 7)

| Hiệu | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| BALANCE − CONSTRUCT | +2,53 [+2,06; +3,04] | +1,38 [+0,92; +1,86] | +1,13 [+0,62; +1,69] | +0,32 [−0,01; +0,65] |
| BALANCE − MBR | +4,59 [+3,94; +5,28] | +3,00 [+2,35; +3,67] | +1,97 [+1,24; +2,75] | +1,04 [+0,63; +1,46] |
| BALANCE − CC | +1,25 [+0,96; +1,56] | +0,28 [+0,05; +0,51] | +0,30 [−0,04; +0,65] | −0,14 [−0,41; +0,11] |
| CC − CONSTRUCT | +1,28 [+0,87; +1,66] | +1,10 [+0,72; +1,49] | +0,84 [+0,45; +1,25] | +0,46 [+0,19; +0,73] |

### 5c. Dùng nhãn của chính tập chấm (cận trên; mỗi phương pháp một tham số chọn trên tập)

| Decoder | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| Agent-MER ($k$ chọn trên tập) | 67,94 ± 0,17 | 73,93 ± 0,46 | 68,74 ± 0,56 | 57,50 ± 0,22 |
| MultiMER ($\tau$ chọn trên tập) | 68,12 ± 0,24 | **75,72 ± 0,44** | 68,78 ± 0,44 | 58,09 ± 0,31 |
| BALANCE-$\lambda^*$ ($\lambda$ chọn trên tập) | **69,41 ± 0,38** | 74,56 ± 0,21 | **71,00 ± 0,47** | **60,71 ± 0,25** |

Đọc nhanh:

- BALANCE **không dùng nhãn** đã hơn Agent-MER và MultiMER **có chỉnh trên tập** ở OV-MERD+ (+1,33 [+0,48; +2,23] và +1,29 [+0,44; +2,14]) và EmoS-MELD (+2,94 [+2,45; +3,46] và +2,36 [+1,82; +2,90]).
- Trên MER2025-FG, BALANCE kém MultiMER −0,81 [−1,54; −0,06] và kém Agent-MER −0,63 [−1,30; +0,06].
- Trên MER2026-FG, MultiMER hơn BALANCE-$\lambda^*$ −1,16 [−1,83; −0,53]. Đây là ô duy nhất mà một luật tần suất có chỉnh thắng phương pháp của mình có chỉnh.

## 6. Vì sao BALANCE đã thay thế corpus-level CONSTRUCT

### 6.1. CC là gì

CC tối ưu trực tiếp $J = F(\bar p, \bar r)$ trên cả tập:

- bắt đầu từ CONSTRUCT;
- lần lượt từng clip, đổi tập (thêm hoặc bớt một từ) nếu $J$ của cả tập tăng, giữ các clip khác cố định;
- lặp tới khi không clip nào đổi; hội tụ sau 3–4 vòng trên mọi tập và mọi lượt.

### 6.2. Lập luận 1: CC và BALANCE là cùng một luật, chỉ khác $\lambda$

- Mỗi bước của CC là "phản ứng tốt nhất của clip $i$ khi các clip khác cố định", đúng đối tượng của bước 4 ở mục 3.
- Vì vậy khi CC dừng, mọi clip đều thỏa: tập của nó cực đại $p_i + \lambda_{\text{CC}}\, r_i$, với $\lambda_{\text{CC}} = (\bar p/\bar r)^2$ tính tại điểm dừng của CC (đo bằng đám đông).
- Nói cách khác: **CC = BALANCE với $\lambda$ ước lượng từ đám đông thay vì cố định bằng 1.**

Kiểm chứng:

- Một bản "BALANCE theo batch" cập nhật $\lambda$ từ đám đông rồi lặp tới điểm bất động (v44). Với batch = cả tập, nó cho cùng EW-F với CC trong vòng **0,13 điểm** trên cả 4 tập (65,92 / 73,27 / 69,55 / 60,53 so với 65,84 / 73,33 / 69,57 / 60,40).
- $\lambda_{\text{CC}}$ tại điểm dừng (lượt 1): **0,78 / 0,87 / 0,83 / 0,80**.
- Quyết định của BALANCE và CC trùng chữ ký nhóm ở 75 / 87 / 84 / 74% clip. Chỗ khác nhau: CC chọn ít từ hơn (2,66 so với 2,86 trên MER2025-FG).

### 6.3. Lập luận 2: $\lambda$ ước lượng từ đám đông bị lệch; $\lambda = 1$ gần đúng hơn trên 3/4 tập

$\lambda$ đúng là $(\bar P/\bar R)^2$ tại điểm hoạt động thật, tính bằng tham chiếu của người cho dự đoán của BALANCE (v44, lượt 1):

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| Số từ mỗi tham chiếu | 6,2 | 5,1 | 3,8 | 1,3 |
| $\lambda$ thật (nhãn người) | 1,29 | 1,16 | 0,91 | 0,43 |
| $\lambda_{\text{CC}}$ (đám đông, không nhãn) | 0,78 | 0,87 | 0,83 | 0,80 |
| BALANCE dùng | 1 | 1 | 1 | 1 |
| $\lambda$ tốt nhất trên lưới (dùng nhãn) | 2,0 | 1,5 | 1,5 | 0,8 |
| BALANCE − CC (3 lượt) | +1,25 | +0,28 | +0,30 | −0,14 |

Cơ chế:

- $\lambda$ thật đi theo độ dày tham chiếu: tham chiếu dày thì recall khó đạt, $\bar R$ thấp, $\lambda$ cao.
- $\lambda_{\text{CC}}$ gần như phẳng (0,78–0,87): đo bằng đám đông nghĩa là lấy chính câu trả lời của mô hình làm tham chiếu (2,44 từ mỗi câu trả lời trên MER2026-FG, notebook 29), nên không nhìn thấy độ dày nhãn của người.
- Trên 3 tập dày, $\lambda$ thật từ 0,91 trở lên, nên $\lambda = 1$ gần đúng hơn 0,8: BALANCE hơn CC (MER2025-FG +1,25 và MER2026-FG +0,28, CI loại 0; OV-MERD+ +0,30, CI chạm 0).
- Trên EmoS-MELD (1,3 từ, $\lambda$ thật 0,43), 0,8 gần đúng hơn 1: CC nhỉnh hơn 0,14, CI chứa 0.
- Ước lượng $\lambda$ từ đám đông không sửa được điều này: đám đông không mang thông tin về độ dày nhãn của từng benchmark (§7 của bài).

### 6.4. Lập luận 3: chỉnh $\beta$ cho CC (dùng nhãn) chỉ quay về BALANCE-$\lambda^*$

Thay F bằng $F_\beta$ trong mục tiêu của CC (lượt 1, v31) chỉ đổi tỉ giá $\lambda$, đúng như mục 3 dự đoán. Lấy $\beta$ tốt nhất **bằng nhãn của chính tập**:

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| CC với $\beta^*$ (dùng nhãn) | 69,20 | 74,35 | 70,47 | 60,40 |
| BALANCE-$\lambda^*$ (dùng nhãn, lượt 1) | 69,29 | 74,40 | 70,99 | 60,53 |

- Hai cận trên gần như bằng nhau: cùng một họ luật, nên chỉnh $\beta$ của CC không thêm gì BALANCE-$\lambda$ chưa có.
- Chọn $\beta$ trên 3 tập kia rồi áp vào tập còn lại thì CC **hỏng trên EmoS-MELD**: 57,14, kém CONSTRUCT 2,85 điểm. BALANCE ($\lambda = 1$, không chọn gì) không kém CONSTRUCT trên tập nào của Omni-7B (mục 5b).

### 6.5. Lập luận 4: BALANCE không phụ thuộc batch, CC thì có

CC cần thống kê của một tập clip. Khi triển khai theo batch, kết quả phụ thuộc cỡ batch $B$ (v44, bản batch tương đương CC):

- biên độ EW-F theo $B$: 0,38–0,97 điểm (Omni-7B), 0,38–1,24 (MiniCPM-o);
- không quá 0,24 khi $B \ge 64$.

BALANCE quyết định từng clip độc lập: kết quả một clip không đổi dù nó nằm trong batch nào, kể cả khi chạy từng clip một (streaming). Không lặp, không cần thấy các clip khác, quyết định khoảng 20 ms/clip.

### 6.6. Kết luận về CC

| Tiêu chí | Corpus-level CONSTRUCT (CC) | BALANCE |
|---|---|---|
| Mục tiêu | $J = F(\bar p, \bar r)$, tối ưu trực tiếp | dạng bậc một của $J$ tại điểm cân bằng |
| Tương đương | BALANCE với $\lambda$ từ đám đông ($\approx 0{,}8$) | $\lambda = 1$ |
| EW-F (7B, 3 lượt) | thua BALANCE trên MER2025-FG, MER2026-FG (CI loại 0); ngang trên OV-MERD+, EmoS-MELD | hơn hoặc ngang trên cả 4 tập |
| Cần các clip khác, batch | có; nhạy với cỡ batch tới 0,97 điểm (7B) | không |
| Lặp | có (3–4 vòng) | không |
| Tham số | $\beta = 1$ (chỉnh $\beta$ cần nhãn; chuyển tập hỏng trên EmoS-MELD) | không |

Mọi thứ CC làm được (tối ưu theo cả tập), BALANCE làm được bằng luật đóng, theo từng clip. Phần CC ước lượng thêm ($\lambda$ từ đám đông) lại lệch trên 3/4 tập. Đây là lý do user quyết định **bỏ corpus-level khỏi bài** (2026-12-21).

## 7. Những gì tài liệu này không claim

- BALANCE không đạt cực đại toàn cục của $J$. Mục 3 chỉ nói về quyết định của **một clip** tại một điểm hoạt động cố định, sai số tối đa 0,015 điểm ở $n = 532$.
- $\lambda = 1$ không phải $\lambda$ tối ưu của từng tập; $\lambda$ tối ưu (dùng nhãn) là 2,0 / 1,5 / 1,5 / 0,8. BALANCE chọn 1 vì không có thông tin nhãn, và vì F đối xứng.
- Trên EmoS-MELD, BALANCE ngang CONSTRUCT (+0,32 [−0,01; +0,65]) và ngang CC (−0,14 [−0,41; +0,11]). Tập này có tham chiếu thưa (1,3 từ), $\lambda$ thật 0,43.
- Mọi kết quả ở đây là thăm dò, không đăng ký trước. User đã quyết không chạy lượt xác nhận cho BALANCE.
