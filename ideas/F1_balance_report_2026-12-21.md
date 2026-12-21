---
title: "Báo cáo BALANCE"
subtitle: "Khác CONSTRUCT ở đâu, vì sao không cần corpus-level CONSTRUCT, kết quả Qwen2.5-Omni-7B, lý thuyết và chứng minh, framing và RQ"
date: "2026-12-21"
---

Mọi số trong báo cáo là chỉ số tổng hợp, đã có trong repo. Nguồn chính:

- Bảng kết quả: `paper/inner_crowd/tab_main.tex`, `explore/ovmer/v43_report_seed_tables_2026-12-21.md` (3 lượt lấy mẫu, mean ± SD, CI bootstrap).
- Corpus-level CONSTRUCT: `explore/ovmer/v45_report_balance_vs_cc_2026-12-21.md` (3 lượt), `v31_report_*_2026-12-18.md`, `v44_report_batch_theory_2026-12-21.md`.
- Đường EW-F theo số từ: `explore/ovmer/v47_report_frontier_2026-12-21.md`.
- Tách tổng số nhãn / phân bổ: `explore/ovmer/v46_report_level_vs_allocation_2026-12-21.md`.
- Chứng minh đầy đủ: `paper/inner_crowd/app_v1_proof.tex`.

Tên gọi: **CONSTRUCT** là phương pháp cũ, trong bài đổi tên thành **Clip-F** và chỉ còn là một baseline. **CC** là corpus-level CONSTRUCT. **BALANCE** là phương pháp chính.

# 1. BALANCE là gì

Với mỗi clip $i$, lấy mẫu MLLM đông cứng $N = 16$ lần; extractor chính thức trích mỗi mô tả thành một tập từ $L_{i1},\dots,L_{i16}$ (đám đông bên trong). Với một tập ứng viên $Y$, tính precision và recall kỳ vọng so với đám đông (theo nhóm cảm xúc trên bánh xe):

$$
p_i(Y) = \frac{1}{N}\sum_{j=1}^{N} P(Y, L_{ij}),
\qquad
r_i(Y) = \frac{1}{N}\sum_{j=1}^{N} R(Y, L_{ij}).
$$

BALANCE chọn

$$
\boxed{\;\hat Y_i = \arg\max_{Y\in\mathcal D_i}\; p_i(Y) + r_i(Y)\;}
\qquad(\text{cộng trên 5 bánh xe}),
$$

với $\mathcal D_i$ là mọi tập tối đa $M=6$ từ có chữ ký nhóm khác nhau, lấy trong $K=12$ từ đám đông nêu nhiều nhất. Tìm vét cạn, khoảng 20 ms/clip trên một lõi CPU. Không huấn luyện, không dùng nhãn, không có hằng số chỉnh theo tập ($N$, $K$, $M$ cố định cho mọi benchmark).

Luật bằng lời: **giữ một nhãn khi recall kỳ vọng nó thêm vào lớn hơn precision kỳ vọng nó làm mất, ở mọi clip như nhau.**

# 2. BALANCE khác CONSTRUCT ở đâu

CONSTRUCT (Clip-F) chọn tập cực đại F kỳ vọng **của từng clip**:

$$
\bar F_i(Y) = \frac{1}{N}\sum_{j=1}^{N} F\big(P(Y,L_{ij}),\, R(Y,L_{ij})\big),
\qquad F(p,r)=\frac{2pr}{p+r}.
$$

| | CONSTRUCT (Clip-F) | BALANCE |
|---|---|---|
| Mục tiêu mỗi clip | $\bar F_i(Y)$, F kỳ vọng của riêng clip | $p_i(Y)+r_i(Y)$, dạng bậc một của EW-F tính trên cả tập |
| Tỉ giá recall/precision ngầm | riêng mỗi clip, xấp xỉ $(p_i/r_i)^2$ | chung cho mọi clip, $\lambda = 1$ |
| Tìm kiếm | tham lam, thêm từ tới khi $\bar F_i$ không tăng | vét cạn trên cùng kho ứng viên |
| Kho ứng viên | top 12 từ, tối đa 6 từ | giống hệt |
| Nhãn, huấn luyện, tham số chỉnh | không | không |
| Cần các clip khác | không | không |

Ba điểm cần biết:

1. **Khác biệt nằm ở mục tiêu, không ở tìm kiếm.** Tối ưu chính xác $\bar F_i$ bằng vét cạn chỉ khác tham lam −0,06 đến +0,04 điểm trên test (addendum 3, `explore/f1rq/addendum3_report_2026-12-06.md`).
2. **Tỉ giá ngầm của CONSTRUCT thay đổi theo độ bất đồng của đám đông.** Đo trên Omni-7B (lượt 2, không dùng nhãn), theo ngũ phân vị entropy của phiếu nhóm:

| Tập | Q1 (đám đông nhất quán nhất) | Q5 (bất đồng nhất) |
|---|---|---|
| MER2025-FG | 1,08 | 0,48 |
| MER2026-FG | 1,08 | 0,54 |
| OV-MERD+ | 1,04 | 0,42 |
| EmoS-MELD | 1,03 | 0,47 |

   Ở clip đám đông chia nhiều nhóm, $p_i < r_i$ nên tỉ giá dưới 1: CONSTRUCT cho recall trọng số thấp hơn và giữ ít nhãn hơn. Hệ quả đo được: CONSTRUCT dự đoán ít hơn BALANCE 0,27–0,49 từ/clip (Omni-7B) và 0,35–0,66 (MiniCPM-o).

3. **Phần chênh BALANCE − CONSTRUCT gồm hai phần** (Omni-7B lượt 1, so ở cùng số từ mỗi dự đoán, nội suy trên lưới β của CONSTRUCT):

| Tập | BALANCE − CONSTRUCT | do tổng số nhãn | do phân bổ giữa các clip |
|---|---|---|---|
| MER2025-FG | +2,24 | +2,57 | −0,33 |
| MER2026-FG | +1,37 | +1,20 | +0,17 |
| OV-MERD+ | +1,45 | +0,88 | +0,57 |
| EmoS-MELD | +0,09 | −0,77 | +0,86 |

   Trên các tập dày, phần lớn chênh lệch đến từ việc BALANCE dự đoán nhiều nhãn hơn. Phần phân bổ (tỉ giá chung thay vì tỉ giá riêng từng clip) đóng góp −0,33 đến +0,86. Bài vì vậy không claim rằng phần lớn lợi ích đến từ việc sửa tỉ giá theo từng clip.

# 3. Vì sao không cần thiết kế corpus-level CONSTRUCT

**CC làm gì.** CC tối ưu trực tiếp $J = F(\bar p, \bar r)$ trên cả tập, với $\bar p, \bar r$ là trung bình của $p_i, r_i$ trên các clip. Thuật toán: bắt đầu từ CONSTRUCT, lần lượt từng clip đổi tập (thêm hoặc bớt một từ) nếu $J$ tăng, lặp tới khi không clip nào đổi. CC hội tụ sau 3–4 vòng trên mọi tập và mọi lượt.

**Lập luận 1: CC và BALANCE thuộc cùng một luật, chỉ khác $\lambda$.**

- Mỗi bước của CC là quyết định tốt nhất cho một clip khi các clip khác cố định. Theo Mệnh đề ở mục 5, quyết định đó là cực đại $p_i + \lambda\, r_i$ với $\lambda = (\bar p/\bar r)^2$.
- Khi CC dừng, mọi clip thỏa luật này với $\lambda_{\text{CC}}$ đo tại điểm dừng (bằng đám đông): **0,78 / 0,87 / 0,83 / 0,80** (Omni-7B lượt 1; MER2025-FG / MER2026-FG / OV-MERD+ / EmoS-MELD).
- Kiểm chứng: lặp "BALANCE cập nhật $\lambda$ từ đám đông" tới điểm bất động cho cùng EW-F với CC trong vòng 0,13 điểm trên cả 4 tập.
- Kết luận: **CC = BALANCE với $\lambda$ ước lượng từ đám đông**, thay vì $\lambda = 1$.

**Lập luận 2: $\lambda$ ước lượng từ đám đông bị lệch so với $\lambda$ thật trên 3/4 tập.**

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| Số từ mỗi tham chiếu | 6,2 | 5,1 | 3,8 | 1,3 |
| $\lambda$ thật (đo bằng nhãn người) | 1,29 | 1,16 | 0,91 | 0,43 |
| $\lambda_{\text{CC}}$ (đám đông, không nhãn) | 0,78 | 0,87 | 0,83 | 0,80 |
| BALANCE | 1 | 1 | 1 | 1 |
| BALANCE − CC (3 lượt) | +1,25 [+0,96; +1,56] | +0,28 [+0,05; +0,51] | +0,30 [−0,04; +0,65] | −0,14 [−0,41; +0,11] |

$\lambda_{\text{CC}}$ gần như phẳng vì nó đo bằng chính câu trả lời của mô hình, không nhìn thấy độ dày nhãn người. Trên 3 tập dày, $\lambda = 1$ gần $\lambda$ thật hơn nên BALANCE hơn CC; trên EmoS-MELD thì CC nhỉnh hơn, CI chứa 0.

**Lập luận 3: chỉnh $\beta$ cho CC bằng nhãn cho cùng cận trên với BALANCE-$\lambda^*$.** CC với $\beta^*$: 69,20 / 74,35 / 70,47 / 60,40; BALANCE-$\lambda^*$ (cùng lượt): 69,29 / 74,40 / 70,99 / 60,53. Chọn $\beta$ trên 3 tập kia rồi áp sang EmoS-MELD thì CC chỉ đạt 57,14, kém CONSTRUCT 2,85 điểm.

**Lập luận 4: BALANCE không phụ thuộc batch.** CC cần thống kê của một tập clip; khi chạy theo batch, EW-F đổi 0,38–0,97 điểm theo cỡ batch (Omni-7B). BALANCE quyết định từng clip độc lập, không lặp.

| Tiêu chí | CC | BALANCE |
|---|---|---|
| Mục tiêu | $J$ tối ưu trực tiếp | dạng bậc một của $J$ tại điểm cân bằng |
| Tương đương | BALANCE với $\lambda$ từ đám đông ($\approx 0{,}8$) | $\lambda = 1$ |
| EW-F (7B, 3 lượt) | thua trên MER2025-FG, MER2026-FG; ngang trên OV-MERD+, EmoS-MELD | hơn hoặc ngang trên cả 4 tập |
| Cần batch, lặp | có | không |

Vì vậy corpus-level CONSTRUCT đã được bỏ khỏi bài (quyết định của user ngày 2026-12-21).

# 4. Kết quả trên Qwen2.5-Omni-7B (Bảng kết quả chính của bài)

Mean ± SD qua 3 lượt lấy mẫu, trên các clip có mặt ở cả 3 lượt (1.000 / 997 / 532 / 1.931 clip). Mọi decoder dùng chung 16 câu trả lời và một câu greedy cho mỗi clip.

| Decoder | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| *Không dùng nhãn* | | | | |
| Greedy | 54,64 ± 0,05 | 62,45 ± 0,01 | 61,75 ± 0,17 | 54,41 ± 0,03 |
| MBR | 62,71 ± 0,31 | 70,90 ± 0,14 | 68,10 ± 0,13 | 59,41 ± 0,29 |
| USC (MLLM chọn) | 53,70 ± 0,81 | 61,86 ± 0,44 | 60,49 ± 0,84 | 53,63 ± 0,11 |
| USC† (LLM văn bản chọn) | 54,06 ± 0,64 | 61,41 ± 0,31 | 61,13 ± 1,55 | 53,24 ± 0,69 |
| Top-k voting | 57,97 ± 0,25 | 67,54 ± 0,59 | 65,09 ± 0,65 | 57,43 ± 0,31 |
| Majority voting | 47,26 ± 0,18 | 58,08 ± 0,76 | 57,68 ± 0,58 | 52,24 ± 0,16 |
| Clip-F (CONSTRUCT) | 64,78 ± 0,50 | 72,53 ± 0,35 | 68,94 ± 0,47 | 60,13 ± 0,14 |
| **BALANCE** | **67,31 ± 0,48** | **73,90 ± 0,35** | **70,07 ± 0,50** | **60,45 ± 0,33** |
| *Có dùng nhãn (một tham số chọn trên tập chấm)* | | | | |
| Agent-MER ($k$) | 67,94 ± 0,17 | 73,93 ± 0,46 | 68,74 ± 0,56 | 57,50 ± 0,22 |
| MultiMER ($\tau$) | 68,12 ± 0,24 | **75,72 ± 0,44** | 68,78 ± 0,44 | 58,09 ± 0,31 |
| **BALANCE ($\lambda$)** | **69,41 ± 0,38** | 74,56 ± 0,21 | **71,00 ± 0,47** | **60,71 ± 0,25** |
| *Không có trong bài, để đối chiếu* | | | | |
| Corpus-level CONSTRUCT (CC) | 66,05 ± 0,36 | 73,63 ± 0,27 | 69,78 ± 0,64 | 60,59 ± 0,18 |

Hiệu và CI 95% (bootstrap clip chung cho 3 lượt, 2.000 lần):

| Hiệu | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| BALANCE − MBR | +4,59 [+3,94; +5,28] | +3,00 [+2,35; +3,67] | +1,97 [+1,24; +2,75] | +1,04 [+0,63; +1,46] |
| BALANCE − Clip-F | +2,53 [+2,06; +3,04] | +1,38 [+0,92; +1,86] | +1,13 [+0,62; +1,69] | +0,32 [−0,01; +0,65] |
| BALANCE − Agent-MER (có nhãn) | −0,63 [−1,30; +0,06] | −0,03 [−0,71; +0,67] | +1,33 [+0,48; +2,23] | +2,94 [+2,45; +3,46] |
| BALANCE − MultiMER (có nhãn) | −0,81 [−1,54; −0,06] | −1,82 [−2,58; −1,05] | +1,29 [+0,44; +2,14] | +2,36 [+1,82; +2,90] |
| BALANCE ($\lambda$) − MultiMER (cùng có nhãn) | +1,29 [+0,80; +1,81] | −1,16 [−1,83; −0,53] | +2,22 [+1,50; +2,96] | +2,62 [+2,05; +3,16] |

Đọc bảng:

- BALANCE cao nhất trong khối không dùng nhãn trên cả 4 tập; hơn MBR với CI loại 0 ở cả 4 tập.
- So với Clip-F: hơn rõ trên 3 tập MER; trên EmoS-MELD cận dưới của CI là −0,01.
- So với hai luật tần suất **có chỉnh trên tập chấm**: BALANCE không dùng nhãn hơn trên OV-MERD+ và EmoS-MELD; thua MultiMER trên MER2025-FG và MER2026-FG.
- Khi cùng được chỉnh một tham số bằng nhãn, BALANCE ($\lambda$) cao nhất trên 3/4 tập; MultiMER cao nhất trên MER2026-FG.
- So với hệ đã công bố trên OV-MERD+ (Bảng 3 của bài): BALANCE 70,07 ± 0,50 (A+V+T), AffectGPT-RL báo cáo 68,05 ± 0,33. Đây là so sánh giữa các bài, khác mô hình ngôn ngữ, encoder, cách lấy frame và dữ liệu huấn luyện.

# 5. Lý thuyết và chứng minh

## 5.1. EW-F là metric tính trên cả tập

**[Sự thật đã xác minh]** AffectGPT (ICML 2025, arXiv 2501.16566), Eq. 9–12, và code chính thức (repo AffectGPT-RL, commit 95b9257, `wheel.py::calculate_openset_overlap_rate`): lấy trung bình precision và recall của từng clip **rồi mới** ghép F, sau đó trung bình qua 5 bánh xe.

$$
\text{EW-F} = F(\bar P, \bar R),
\qquad
\bar P = \frac1n\sum_i P_i,
\qquad
\bar R = \frac1n\sum_i R_i.
$$

## 5.2. Mệnh đề (phát biểu dễ hiểu)

Giữ nguyên quyết định của mọi clip trừ clip $i$. Đổi tập của clip $i$ từ $Y$ sang $Y'$, với $\Delta p_i = p_i(Y') - p_i(Y)$ và $\Delta r_i = r_i(Y') - r_i(Y)$. Khi đó

$$
\Delta J = \frac{1}{n}\big(a\,\Delta p_i + b\,\Delta r_i\big) + \rho,
\qquad
a = \frac{2\bar r^2}{(\bar p+\bar r)^2},
\quad
b = \frac{2\bar p^2}{(\bar p+\bar r)^2},
\quad
|\rho| \le \frac{8}{\kappa n^2}.
$$

Hệ quả: quyết định tốt nhất của clip $i$ là

$$
\boxed{\;\max_{Y}\; p_i(Y) + \lambda\, r_i(Y),
\qquad
\lambda = \frac{b}{a} = \Big(\frac{\bar p}{\bar r}\Big)^2\;}
$$

với $\lambda$ **dùng chung cho mọi clip**.

## 5.3. Chứng minh trong 5 bước

**Bước 1. Một clip chỉ dịch trung bình tối đa $1/n$.** $\bar p \to \bar p + \Delta p_i/n$ và $\bar r \to \bar r + \Delta r_i/n$. Vì $p_i, r_i \in [0,1]$, mỗi trung bình dịch nhiều nhất $1/n$ (0,0019 với $n = 532$).

**Bước 2. Đạo hàm riêng của $F$.** Theo quy tắc đạo hàm thương:

$$
\frac{\partial F}{\partial p} = \frac{2r(p+r) - 2pr}{(p+r)^2} = \frac{2r^2}{(p+r)^2},
\qquad
\frac{\partial F}{\partial r} = \frac{2p^2}{(p+r)^2}.
$$

**Bước 3. Khai triển Taylor bậc một** tại điểm của cả tập $(\bar p, \bar r)$:

$$
\Delta J \approx a\,\frac{\Delta p_i}{n} + b\,\frac{\Delta r_i}{n}.
$$

**Bước 4. Chặn phần dư.** Đạo hàm bậc hai của $F$:

$$
\partial_{pp}F = -\frac{4r^2}{(p+r)^3},
\qquad
\partial_{rr}F = -\frac{4p^2}{(p+r)^3},
\qquad
\partial_{pr}F = \frac{4pr}{(p+r)^3},
$$

nên mỗi đạo hàm bậc hai có trị tuyệt đối không quá $4/(p+r)$. Giả sử $\bar p + \bar r \ge \kappa + 2/n$ (điểm hoạt động không sát 0). Phần dư Lagrange của khai triển bậc một không quá

$$
\frac12\cdot\frac{4}{\kappa}\cdot\Big(\frac{2}{n}\Big)^2 = \frac{8}{\kappa n^2}.
$$

**Bước 5. So hai ứng viên.** Hai phần dư cộng lại không quá $16/(\kappa n^2)$. Với $n = 532$, $\kappa = 1{,}5$ và hệ số $c = 0{,}9$ cho tỉ lệ clip có nhóm hợp lệ, sai số là $1{,}5\times 10^{-4}$, tức **0,015 điểm EW-F**. Chia cho $a > 0$ được luật $p_i + \lambda r_i$.

**Chọn $\lambda = 1$.** Điểm hoạt động $(\bar p, \bar r)$ chưa biết trước khi giải mã. F đối xứng giữa $p$ và $r$; tại điểm cân bằng $\bar p = \bar r$ thì $a = b = \tfrac12$, tức $\lambda = 1$. Đó là BALANCE.

**Giới hạn của Mệnh đề.** Mệnh đề nói về quyết định của **một clip** tại một điểm hoạt động cố định, không nói BALANCE đạt cực đại toàn cục của $J$. $J$ dùng đám đông thay cho tham chiếu; $\lambda$ đo bằng tham chiếu người thì khác (mục 3, Lập luận 2).

## 5.4. Tỉ giá ngầm của CONSTRUCT

Tuyến tính hóa F của **một clip** tại điểm $(p_i, r_i)$ của chính clip đó cho tỉ giá $\lambda_i \approx (p_i/r_i)^2$. Đây là xấp xỉ, vì CONSTRUCT cực đại F kỳ vọng chứ không phải F của các kỳ vọng. Bảng ở mục 2 đo $\lambda_i$ này.

## 5.5. Ví dụ bằng số

Một clip, 16 câu trả lời: 11 câu nói nhóm $\{A\}$, 5 câu nói $\{B\}$.

| Tập | $p_i$ | $r_i$ | $\bar F_i$ (CONSTRUCT) | $p_i + r_i$ (BALANCE) |
|---|---|---|---|---|
| $\{A\}$ | 0,6875 | 0,6875 | **0,6875** | 1,375 |
| $\{A,B\}$ | 0,5000 | 1,0000 | 0,6667 | **1,500** |

Với $n = 500$ clip, tính chính xác $J$:

- cả tập cân bằng ($\bar p = \bar r = 0{,}65$): thêm B làm $J$ tăng $1{,}246\times 10^{-4}$ (xấp xỉ tuyến tính $1{,}250\times10^{-4}$), tức quyết định của BALANCE đúng;
- cả tập dư recall ($\bar p = 0{,}55$, $\bar r = 0{,}75$, $\lambda = 0{,}54$): thêm B làm $J$ giảm $2{,}6\times10^{-5}$, và luật $p + 0{,}54\,r$ chọn $\{A\}$.

# 6. Framing của bài

**Bài toán.** Một hệ OV-MER phải quyết định dự đoán bao nhiêu cảm xúc. Thiếu thì mất recall, thừa thì mất precision; số phù hợp đổi theo clip và theo benchmark (tham chiếu 1,3–6,2 từ mỗi clip trên 4 tập). Bài gọi đây là **enumeration problem**.

**Cộng đồng đang xử lý bằng quy tắc cố định** (đã kiểm):

- extractor chính thức: "at most four labels for each input" (`toolkit/utils/qwen.py`, repo AffectGPT-RL, commit 95b9257);
- AffectGPT-RL so sánh nhiều length penalty trong reward;
- Agent-MER chọn $k$ trên dữ liệu có nhãn, MultiMER chọn $\tau$ qua leaderboard.

**Vì sao khó hơn một đánh đổi trong một clip.** (i) EW-F tính trên cả tập, nên giá trị của một nhãn ở một clip phụ thuộc mọi clip khác. (ii) Độ dày tham chiếu do quy trình gán nhãn của benchmark quyết định, mô hình không quan sát được.

**Góc nhìn.** Đám đông bên trong của một MLLM đông cứng; các decoder hiện có thuộc ba họ: theo tần suất (Top-k, Majority, Agent-MER, MultiMER), theo LLM (USC), theo utility (MBR, Clip-F).

**Giọng văn.** Bài viết theo giọng mô tả: tiêu đề đoạn là tên chủ đề, so sánh luôn kèm điều kiện đo, không dùng câu hỏi tu từ hay động từ quảng bá.

**Tiêu đề hiện tại.** "Deciding How Many Emotions to Predict: Decoding the Inner Crowd of Multimodal LLMs for Open-Vocabulary Emotion Recognition".

**Đóng góp.**

1. Phân tích bậc một của EW-F tính trên cả tập, đưa việc chọn số cảm xúc về quyết định theo từng clip với một tỉ giá precision–recall chung, và chỉ ra utility theo từng clip lệch khỏi tỉ giá này như thế nào.
2. BALANCE, decoder không huấn luyện suy ra từ phân tích trên, đánh giá trên 4 benchmark với 2 họ mô hình.
3. Phân tích đám đông bên trong: thông tin tập trung ở mức nhóm cảm xúc, dự đoán tốt hơn ghép từ nhiều câu trả lời, và khoảng cách còn lại tới decoder chỉnh bằng nhãn gắn với độ dày tham chiếu.

**Cấu trúc bài.** §3 bài toán và lý thuyết (Mệnh đề, BALANCE) → §4 setup → §5 kết quả chính → §6–§9 bốn RQ → kết luận.

# 7. Các RQ đề xuất

| RQ | Câu hỏi | Câu trả lời và bằng chứng | Vị trí trong bài |
|---|---|---|---|
| RQ1 | Đám đông bên trong chứa thông tin gì về cảm xúc của clip, ở mức nào? | Ở mức nhóm cảm xúc: AUROC của tỉ lệ câu trả lời nêu một nhóm 0,835–0,912, của tỉ lệ nêu đúng từ 0,584–0,613. 16 câu trả lời phủ 89% nhóm tham chiếu nhưng 44% từ tham chiếu (OV-MERD+). Đám đông càng bất đồng, EW-F theo clip càng thấp (OV-MERD+ 0,79 → 0,53). | §6, phụ lục Evidence, Entropy |
| RQ2 | Dự đoán tốt nhất nằm trong một câu trả lời hay ghép từ nhiều câu? | Oracle chọn một câu: 80,5 / 88,6 / 85,5 / 84,3; oracle dựng tập: 88,7 / 93,3 / 90,7 / 91,6. BALANCE trả tập không trùng câu nào ở 31–42% clip; dùng BALANCE riêng trên các clip này và MBR ở chỗ khác giữ được 97–102% lợi ích so với MBR. Tỉ lệ clip mới tăng từ 0–1% lên 85–96% theo độ đa dạng của đám đông. | §7, bảng 2×2, hình độ đa dạng |
| RQ3 | Mỗi clip nên dự đoán bao nhiêu cảm xúc dưới EW-F tính trên cả tập? | Lý thuyết: tỉ giá chung (mục 5). Ở cùng số từ, Agent-MER và Top-k thấp hơn BALANCE 2,8–7,2 (Omni-7B) và 4,3–12,7 (MiniCPM-o); Clip-F thấp hơn −0,31 đến +0,86; MultiMER cao hơn trên MER2026-FG. $\lambda = 1$ cách đỉnh đường BALANCE 0,28–2,38 điểm. | §3, §8, teaser, phụ lục Frontier |
| RQ4 | Số phù hợp phụ thuộc benchmark như thế nào? | $\lambda$ thật giảm theo độ dày tham chiếu (1,29 → 0,43, Omni-7B); $\lambda$ đo bằng đám đông phẳng (0,53–0,83 trên 2 backbone). Làm thưa nhãn MER2025-FG: $\lambda$ tốt nhất 2,0 → 0,93. Tham số chọn trên tập dày làm BALANCE mất 1,4–2,5 điểm trên EmoS-MELD. | §9, bảng λ, hình độ dày, phụ lục chuyển tham số |

**Điểm cần ghi rõ trong bài:**

- RQ3: MultiMER (chuẩn hóa từ đồng nghĩa, luôn trả 3–6 từ) cao hơn BALANCE trên MER2026-FG ở vùng 3–4 từ.
- RQ4: chỉ thí nghiệm làm thưa nhãn cô lập được độ dày; giữa 4 tập, quy trình gán nhãn và độ dày đi cùng nhau.
- Các phân tích RQ dùng lượt lấy mẫu 1; bảng kết quả chính dùng 3 lượt.

# 8. Việc còn mở

- Phần chính của bài vượt 8 trang khoảng một trang (Kết luận ở cuối trang 9).
- Phụ lục mô hình đã huấn luyện vẫn dùng Clip-F (dữ liệu AffectGPT không còn trong container).
- Toàn bộ kết quả BALANCE là thăm dò, không đăng ký trước; user đã quyết không chạy lượt xác nhận.
