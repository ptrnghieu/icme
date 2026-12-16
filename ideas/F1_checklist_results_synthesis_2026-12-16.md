# Tổng hợp kết quả checklist CONSTRUCT (mục 01–20), ngày 16/12/2026

Nguồn số liệu (chỉ số tổng hợp, mỗi phân tích chấm đúng một lần theo addendum 7):
- `explore/ovmer/v23_report_addendum7_baselines_2026-12-15.md`: mục 01, 02, 04, 05
- `explore/ovmer/v26_report_x38_2026-12-16.md`: mục 03, 09, 16
- `explore/ovmer/v25_report_addendum7_cpu_2026-12-15.md`: mục 07, 08, 10, 11, 14, 15, 17, 18, 19, 20
- `explore/ovmer/v25_report_trained_2026-12-15.md`: mục 12, 13
- `explore/ovmer/v20_report_prereg5_agrl_2026-12-16.md` và `v18_report_2026-12-12.md`: mục 06b (cùng prompt với AffectGPT-RL)

Quy ước:
- Số chính là Qwen2.5-Omni-7B. Omni-3B và MiniCPM-o-2.6 chỉ dùng để kiểm tra chiều kết quả có lặp lại không.
- Bốn tập theo thứ tự: MER2025-FG (1.000 clip), MER2026-FG (997), OV-MERD+ (532), EmoS-MELD (1.931).
- "Gộp" là trung bình không trọng số của hiệu từng tập. CI là bootstrap ghép cặp 2.000 lượt, seed 7.

---

## 0. Kết luận chung

1. **Lợi ích của CONSTRUCT đến từ hai thứ: đếm theo nhóm cảm xúc và quyết định số nhãn bằng F kỳ vọng.**
   - Bỏ quyết định F kỳ vọng thì mất 6–24 điểm (mục 01).
   - Bỏ nhóm, đếm theo từ, thì mất 0,9–4,0 điểm (mục 04).
   - Cấu trúc đồng xuất hiện giữa các nhãn **không** đóng góp gì đo được: mục 02 cho kết quả bằng CONSTRUCT.
2. **"Ráp" có khoảng trống lớn, nhưng CONSTRUCT lấy được ít.**
   - Oracle ráp tập cao hơn oracle chọn câu 4,7–8,3 điểm.
   - CONSTRUCT chỉ lấy được 6–25% khoảng đó (mục 11).
   - Tìm kiếm tham lam không phải nút thắt: regret tối ưu nhỏ hơn regret chọn khoảng 10 lần (mục 10).
   - Nút thắt là chất lượng bằng chứng của MLLM.
3. **Đám đông thật sự là của MLLM**, không phải của bộ trích nhãn (mục 09). Đám đông cũng chứa đúng *họ cảm xúc* hơn là đúng *từ*: phủ 86–93% nhóm đúng nhưng chỉ 20–44% từ đúng (mục 08).
4. **Độ dày nhãn tham chiếu quyết định cấu hình tốt nhất.** Nó không quan sát được từ đám đông (mục 18). Nó cũng chỉ giải thích một phần sự đảo chiều giữa các tập, khoảng 27% ở thí nghiệm làm thưa (mục 15).
5. **Một sửa đổi không cần nhãn có hiệu quả: tối ưu EW-F trên cả corpus thay vì từng clip (phương án B).**
   - Tăng +0,98 điểm gộp; dương trên mọi tập và cả 3 backbone; Q3 ĐẠT.
   - Sửa phân phối mật độ, kể cả bằng oracle, thì không giúp (mục 19–20).
6. **Bất lợi cần viết thẳng trong bài:**
   - (a) Luật MultiMER với τ công bố (0,29) hơn CONSTRUCT trên hai tập dày, và hơn gộp 4 tập trên 7B (−0,68).
   - (b) Với model đã huấn luyện RL (AffectGPT-RL), đám đông sụp và CONSTRUCT không còn tác dụng.
   - (c) Với cùng prompt trả lời ngắn của AffectGPT-RL, CONSTRUCT 7B đạt 66,58, thấp hơn AffectGPT-RL (68,05).

---

## Khối 1: thí nghiệm chính và tính hợp lệ

### Mục 01: Group Top-k / Group Majority (đếm theo nhóm nhưng không có quyết định F kỳ vọng)

| CONSTRUCT − baseline, gộp 4 tập | Omni-7B | Omni-3B | MiniCPM-o |
|---|---|---|---|
| GROUP-TOPK | +14,00 [13,20; 14,82] | +15,77 | +24,44 |
| GROUP-MAJ | +6,31 [5,74; 6,92] | +7,20 | +8,23 |

**Diễn giải.**
- GROUP-TOPK chỉ trả 1,2–1,6 từ: quá ít, nên recall thấp.
- GROUP-MAJ (nhóm được quá nửa số câu trả lời nêu) trả 2,5–3,8 từ, nhưng vẫn thua 5–10 điểm trên từng tập.
- Vậy chỉ đếm theo nhóm thì chưa đủ. Phần "giữ bao nhiêu nhãn" được quyết định bằng F kỳ vọng là thành phần chính.
- Q1 cho mục 01: ĐẠT ở cả ba backbone.

### Mục 02: Marginal expected-F (vẫn tối ưu F kỳ vọng, nhưng coi các nhóm độc lập)

| | Omni-7B | Omni-3B | MiniCPM-o |
|---|---|---|---|
| CONSTRUCT − MARGINAL-EF, gộp | −0,05 [−0,25; +0,16] | −0,14 [−0,33; +0,05] | −0,28 [−0,50; −0,07] |

**Diễn giải.**
- Hai cách cho kết quả gần như trùng nhau trên mọi tập; chênh từng tập trong khoảng ±0,5. Riêng MiniCPM-o, bản biên còn hơn chút.
- Q1 cho mục 02: KHÔNG ĐẠT.
- Hệ quả: việc CONSTRUCT dùng cả tập mẫu làm tham chiếu (nhãn nào đi với nhãn nào, mỗi câu có mấy nhãn) **không đem lại lợi ích đo được** so với chỉ dùng tần suất từng nhóm.
- Bài phải **bỏ claim về đồng xuất hiện hay cấu trúc chung của tập**. Nên mô tả CONSTRUCT là quy tắc plug-in tối đa F kỳ vọng trên tần suất nhóm. Dạng "so với từng câu trả lời" chỉ là một cách tính tương đương trong thực tế.
- Kết quả này khác addendum 3 (06/12): ở đó quy tắc độc lập kém U0, nhưng quy tắc đó không bị giới hạn cùng pool và cùng số từ như MARGINAL-EF ở đây.

### Mục 03: LLM sinh tập tổng hợp từ 16 mô tả (fusion)

| Omni-7B | MER25 | MER26 | OV | EmoS | Gộp |
|---|---|---|---|---|---|
| Fusion EW-F | 64,20 | 69,34 | 67,71 | 58,09 | |
| CONSTRUCT − fusion | +0,47 [−0,43; +1,38] | +2,80 [+1,68; +3,96] | +0,80 [−0,44; +2,07] | +1,90 [+1,20; +2,61] | **+1,49 [+0,99; +2,01]** |

**Diễn giải.**
- Q2 ĐẠT: để một LLM tự viết tập nhãn tổng hợp kém hơn ráp tập theo quy tắc.
- LLM gần như không thêm gì mới: chỉ 2–3% từ nằm ngoài 16 câu trả lời, và 4–5% nằm ngoài từ vựng của bánh xe cảm xúc.
- Fusion tốn thêm một lượt gọi LLM, 2,72 giây/clip.
- Đây là câu trả lời cho phản biện "sao không để LLM tự gộp".

### Mục 04: CONSTRUCT theo từ (bỏ ánh xạ sang bánh xe cảm xúc)

| CONSTRUCT − WORD-CONSTRUCT, gộp | Omni-7B | Omni-3B | MiniCPM-o |
|---|---|---|---|
| | +0,90 [0,51; 1,32] | +1,69 | +3,95 |

**Diễn giải.**
- Q1 ĐẠT: ánh xạ nhóm có đóng góp.
- Đóng góp lớn hơn khi model dùng từ đa dạng hơn (MiniCPM-o +3,95).
- Trên 7B, mức chênh ở MER26 và OV-MERD+ không có ý nghĩa thống kê (+0,08; +0,50).
- Bản theo từ trả nhiều từ hơn (3,0–3,3 so với 2,1–2,5), vì từ đồng nghĩa không được gộp.

### Mục 05: luật của Agent-MER và MultiMER, không dùng nhãn của tập đang chấm

| CONSTRUCT − luật, gộp (7B) | Gộp | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|---|
| Agent-MER, k công bố (7/16) | +10,95 | +15,78 | +11,80 | +9,50 | +6,72 |
| **MultiMER, τ công bố 0,29** | **−0,68 [−1,19; −0,15]** | −2,06 | −2,99 | +0,03 | +2,30 |
| Agent-MER, k chỉnh trên MER25 | +0,24 [−0,31; +0,81] | −3,27 | −1,09 | +0,50 | +4,80 |
| MultiMER, τ chỉnh trên MER25 | +0,31 [−0,29; +0,93] | −3,17 | −1,29 | +0,76 | +4,94 |

Trên 3B, MultiMER-pub gộp −0,42 [−0,91; +0,07]; trên MiniCPM-o +0,49 [−0,05; +0,99].

**Diễn giải.**
- Luật k-of-N của Agent-MER với cấu hình công bố rất yếu: k = 7/16 quá chặt, chỉ ra khoảng 1,5 từ.
- **Luật ngưỡng của MultiMER với τ = 0,29 là baseline mạnh nhất tìm được.**
  - Nó hơn CONSTRUCT 2–3 điểm trên MER2025-FG và MER2026-FG, bằng trên OV-MERD+, thua 2,3 điểm trên EmoS-MELD.
  - Theo bài MultiMER (đã đọc, §3.3), τ được chọn bằng các lần nộp leaderboard test MER2025. Tập MER2025-FG của mình là tập đó trừ 200 clip trùng OV-MERD+. Vậy τ này mang thông tin nhãn của chính một tập đánh giá, và của loại tham chiếu dày.
- Hệ quả cho bài:
  - Không được viết "CONSTRUCT tốt nhất trong các decoder không dùng nhãn" mà không kèm điều kiện.
  - Nên viết: CONSTRUCT có điểm thấp nhất so với decoder tốt nhất ở tập kém nhất, tức là ổn định nhất qua các mức độ dày; luật ngưỡng thắng ở tập dày nhưng thua ở tập thưa.
  - Phải đưa MultiMER-pub vào Bảng A, kèm ghi chú nguồn gốc của τ.

### Mục 06: độ tin cậy và chi phí

- **(a) Nhiều lượt lấy mẫu độc lập** (`explore/ovmer/v28_report_seeds_AB_2026-12-16.md`; seed 1000 / 2000 / 3000; mới có MER2025-FG và OV-MERD+, còn MER2026-FG và EmoS-MELD):

| Omni-7B, mean ± SD qua 3 lượt | Greedy | MBR | CONSTRUCT | CONSTRUCT − MBR từng lượt [95% CI] |
|---|---|---|---|---|
| MER2025-FG | 54,64 ± 0,05 | 62,71 ± 0,31 | 64,78 ± 0,50 | +1,64 [+0,98; +2,27]; +1,94 [+1,31; +2,57]; +2,62 [+1,99; +3,30] |
| OV-MERD+ | 61,75 ± 0,17 | 68,10 ± 0,13 | 68,94 ± 0,47 | +0,30 [−0,36; +1,08]; +1,48 [+0,52; +2,49]; +0,74 [+0,07; +1,38] |

  Lượt 1 tái lập đúng số trong bài. Trên OV-MERD+, lượt gốc là lượt có CONSTRUCT − MBR thấp nhất (+0,30); hai lượt mới có CI loại 0. Độ lệch chuẩn của CONSTRUCT qua các lượt (khoảng 0,5) nhỏ so với hiệu với Greedy (7–10) nhưng cùng cỡ với hiệu với MBR (0,3–2,6), nên hiệu với MBR phải báo kèm biến thiên giữa các lượt. Greedy trùng 97,7–99,5% giữa các lượt (fp16 không hoàn toàn tất định giữa các phiên).
- **(b) Cùng prompt với AffectGPT-RL** (OV-MERD+, prereg 5):

| | CONSTRUCT N=16 | N=8 | N=4 | Greedy | MBR | So với prompt chính thức | Độ trễ N=8/16 |
|---|---|---|---|---|---|---|---|
| Omni-7B | 66,58 [64,00; 69,05] | 66,03 | 65,01 | 62,46 | 66,11 | −1,94 [−3,64; −0,20] | 7,45 / 8,44 s |
| MiniCPM-o | 65,44 [62,81; 67,71] | 64,59 | 62,98 | 57,37 | 64,21 | +3,31 [+1,34; +5,28] | 3,03 / 3,45 s |
| AffectGPT-RL | 68,05 (công bố); 67,96 (tái lập) | | | | | | 2,29 s |

**Diễn giải.**
- Ở prompt ngắn, CONSTRUCT vẫn hơn Greedy (+4,1 / +8,1) và MBR (+0,5 / +1,2).
- Tuy nhiên CONSTRUCT 7B thấp hơn AffectGPT-RL khoảng 1,5 điểm, dù vẫn chậm hơn 3,3–3,7 lần.
- Bảng latency trong bài (không có EW-F) không sai. Nhưng nên có một câu ở phụ lục nêu EW-F ở prompt này, để không bị coi là giấu số.

---

## Khối 2: RQ1, đám đông chứa thông tin gì

### Mục 07: phân biệt và hiệu chỉnh (Omni-7B)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| AUROC trên mọi từ ứng viên, nhóm / từ | 0,858 / 0,585 | 0,912 / 0,613 | 0,853 / 0,602 | 0,835 / 0,584 |
| AUROC trên nhóm duy nhất | 0,741 | 0,817 | 0,786 | 0,778 |
| ECE trên nhóm duy nhất | 0,148 | 0,095 | 0,082 | 0,150 |

**Diễn giải.**
- Tần suất nhóm phân biệt nhãn đúng với nhãn sai tốt hơn hẳn tần suất từ.
- Nhưng con số 0,84–0,91 bị phồng vì một nhóm có nhiều từ đồng nghĩa được tính nhiều lần. Số trung thực là trên nhóm duy nhất: 0,74–0,82. Bài phải dùng số này.
- Hiệu chỉnh phụ thuộc vào tập:
  - Ở tập dày (MER25), nhóm hiếm vẫn hay đúng: tần suất 0,06 thì đúng 24%. Model *thiếu tự tin*.
  - Ở EmoS-MELD, nhóm được 97% câu trả lời nêu chỉ đúng 72%, nhóm 53% chỉ đúng 26%. Model *quá tự tin*.
  - Đây chính là hiệu ứng độ dày của RQ3, nhìn từ phía hiệu chỉnh.
- 3B và MiniCPM-o cùng chiều (AUROC nhóm duy nhất 0,70–0,82).

### Mục 08: độ phủ và bất định

| Độ phủ (từ / nhóm) | N=1 | N=4 | N=16 |
|---|---|---|---|
| MER25 | 9% / 45% | 21% / 69% | 34% / 86% |
| MER26 | 3% / 56% | 8% / 79% | 20% / 91% |
| OV | 14% / 59% | 28% / 79% | 44% / 89% |
| EmoS | 4% / 59% | 13% / 82% | 30% / 93% |

| AURC (càng thấp càng tốt) | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Sắp theo entropy của đám đông | 0,368 | 0,280 | 0,267 | 0,374 |
| Ngẫu nhiên | 0,401 | 0,328 | 0,360 | 0,480 |
| Spearman(entropy, rủi ro) | +0,13 | +0,22 | +0,44 | +0,42 |

**Diễn giải.**
- 16 câu trả lời gần như luôn chứa đúng họ cảm xúc (86–93%), nhưng hiếm khi chứa đúng từ người gán (20–44%). Đây là lý do khoa học cho việc gộp theo nhóm.
- Từ N = 8 trở đi, độ phủ nhóm tăng chậm.
- Độ bất đồng của đám đông dùng được làm tín hiệu "nên tin kết quả hay không": loại bỏ clip bất đồng nhất trước thì rủi ro giảm so với ngẫu nhiên. Tín hiệu này rõ trên OV và EmoS, yếu trên MER25.

### Mục 09: đa dạng đến từ MLLM hay từ bộ trích nhãn

| Omni-7B | 16 mô tả + trích như hiện tại | 16 mô tả + trích greedy | 1 mô tả × 16 lần trích ngẫu nhiên |
|---|---|---|---|
| Chữ ký trùng hệt | 0,1–0,2% | 0,1–0,2% | **83–89%** |
| Độ phủ nhóm | 86–93% | 86–93% | 46–63% |
| CONSTRUCT (MER25 / MER26 / OV / EmoS) | 64,67 / 72,13 / 68,52 / 59,99 | 64,46 / 72,16 / 68,78 / 60,06 | 54,86 / 62,88 / 62,13 / 54,51 |

**Diễn giải.**
- Bộ trích nhãn gần như tất định: cùng một mô tả thì trích ra cùng một tập.
- Toàn bộ sự đa dạng, và toàn bộ lợi ích của CONSTRUCT, đến từ việc MLLM mô tả khác nhau.
- Trích greedy cho kết quả như pipeline hiện tại (chênh −0,2 đến +0,3), nên có thể đơn giản hóa phần trích mà không mất gì.
- Ý nghĩa cho bài: tên "inner crowd" đúng nghĩa là đám đông của MLLM.

---

## Khối 3: RQ2, khoảng trống khi ráp tập

### Mục 10: regret theo mục tiêu của chính model (R̂, thang 0–1, Omni-7B)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Regret chọn, N=4 | 0,021 | 0,018 | 0,014 | 0,016 |
| Regret chọn, N=16 (tỉ lệ clip > 0) | 0,0096 (32%) | 0,0072 (25%) | 0,0067 (27%) | 0,0079 (33%) |
| Regret chọn, nhóm 20% đa dạng nhất | 0,035 | 0,027 | 0,025 | 0,027 |
| Regret tối ưu (exact − CONSTRUCT), N=16 | 0,0010 | 0,0010 | 0,0006 | 0,0008 |

**Diễn giải.**
- **Regret chọn** là cái giá của việc chỉ được chọn một câu. Nó khác 0 ở 25–33% clip, và dồn gần hết vào nhóm clip đa dạng nhất (gấp khoảng 3–4 lần trung bình).
- Nó giảm khi N tăng: càng nhiều câu trả lời thì càng dễ có một câu nằm gần "trung tâm".
- **Regret tối ưu** nhỏ hơn khoảng 10 lần, nên thuật toán tham lam gần tối ưu.
- Kết luận: theo đúng mục tiêu của model, ráp tập có lợi thật nhưng nhỏ và tập trung ở clip mơ hồ.
- MiniCPM-o: regret chọn 0,012–0,016, lớn hơn 7B. Khớp với việc CONSTRUCT − MBR lớn hơn trên MiniCPM-o (+1,74 so với +1,00).

### Mục 11: oracle theo nhãn người (EW-F corpus, Omni-7B)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Oracle chọn câu tốt nhất | 80,45 | 88,57 | 85,53 | 84,34 |
| Oracle ráp tập tốt nhất | 88,74 | 93,27 | 90,66 | 91,56 |
| MBR / CONSTRUCT | 63,03 / 64,67 | 70,98 / 72,13 | 68,21 / 68,52 | 59,07 / 59,99 |
| Phần khoảng trống CONSTRUCT lấy được | 19,7% | 24,5% | 5,9% | 12,7% |
| Clip có headroom nhưng CONSTRUCT ≤ MBR | 56% | 37% | 40% | 43% |

**Diễn giải.**
- Không gian ráp chứa đáp án tốt hơn hẳn không gian chọn: hơn 4,7–8,3 điểm. Vậy về nguyên tắc, "ráp" là đúng hướng.
- Nhưng CONSTRUCT chỉ lấy được 6–25% khoảng đó. Lý do: tần suất trong đám đông chỉ là bằng chứng yếu về việc nhóm nào đúng (AUROC 0,74–0,82 ở mục 07).
- Đây là giới hạn phải nêu: nút thắt nằm ở bằng chứng của MLLM, không ở bộ giải mã. Kết quả này khớp với phân tích headroom từ 01/12.
- Hai oracle chỉ là trần theo từng clip, không phải cận trên chặt của EW-F corpus.

### Mục 12–13: model đã huấn luyện (OV-MERD+, 532 clip, 16 câu trả lời, MBR trên 16 câu)

| | Một câu | MBR | CONSTRUCT | CONSTRUCT − MBR | Trùng hệt | Clip mới | Nhóm/đám đông | Headroom oracle |
|---|---|---|---|---|---|---|---|---|
| Omni-7B, đông cứng | 59,60 | 68,21 | 68,52 | +0,31 [−0,36; +1,08] | 0,2% | 25,8% | 3,58 | +5,26 |
| AffectGPT (SFT)★ | 60,63 | 65,60 | 66,03 | +0,43 [−0,13; +0,92] | 0,8% | 23,3% | 3,66 | +7,31 |
| AffectGPT-RL (SFT + RL)★ | 67,86 | 68,29 | 68,35 | +0,07 [−0,09; +0,26] | 36,1% | 2,8% | 2,08 | +6,99 |

★ = điểm tái lập từ checkpoint công khai.

**Diễn giải.**
- Với model SFT, đám đông đa dạng như Omni. CONSTRUCT hơn một câu trả lời +6,2 điểm và ngang MBR.
- Với AffectGPT-RL, đám đông sụp: 36% clip có 16 câu trả lời cùng một chữ ký, chỉ 2,8% clip cần tập mới. CONSTRUCT không còn gì để ráp (−0,20 so với câu trả lời số 0).
- Headroom oracle của RL vẫn còn +7: tập tốt hơn tồn tại, nhưng không nằm trong đám đông.
- **Không được viết "RL gây sụp đám đông".** AffectGPT-RL không được huấn luyện tiếp từ checkpoint AffectGPT mình dùng: nó đi từ checkpoint Stage-1 r1stage1, chỉ có trên Baidu.
- Được viết: CONSTRUCT cần một đám đông đa dạng; model RL đã công bố cho đám đông hẹp, và trên đó CONSTRUCT không thêm gì.
- Điểm Omni-7B đông cứng + CONSTRUCT (68,52) ngang điểm tái lập của AffectGPT-RL (67,86–68,35).

---

## Khối 4: RQ3, độ dày tham chiếu và chuyển giao

### Mục 14: số nhóm (wheel 1) theo từng phía (Omni-7B)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Tham chiếu người | 2,21 | 1,73 | 1,63 | 1,04 |
| Mỗi câu trả lời | 1,40 | 1,28 | 1,44 | 1,62 |
| CONSTRUCT | 1,67 | 1,44 | 1,65 | 1,92 |
| % tham chiếu có đúng 1 nhóm / % CONSTRUCT có đúng 1 nhóm | 23% / 49% | 45% / 63% | 49% / 49% | 81% / 35% |

**Diễn giải.**
- Tham chiếu dao động gấp đôi giữa các tập. Đám đông thì gần như hằng số, và còn **ngược chiều**: EmoS-MELD có tham chiếu thưa nhất nhưng đám đông nêu nhiều nhóm nhất.
- Hệ quả: CONSTRUCT dự đoán thiếu nhóm trên tập dày và thừa nhóm trên EmoS-MELD.
- Lệch thật sự nằm ở mức nhóm, đúng như checklist yêu cầu đo.

### Mục 15: làm thưa tham chiếu MER2025-FG có kiểm soát (20 seed, amendment 7-1)

| Giữ tối đa k nhóm | Nhóm/tham chiếu | β* | τ* | Lợi của β* so với β = 1 |
|---|---|---|---|---|
| gốc (5–6) | 2,21 | 2,25 | 0,10 | +4,43 |
| 3 | 2,08 | 2,25 | 0,10 | +4,14 |
| 2 | 1,73 | 2,25 | 0,14 | +3,35 |
| 1 | 0,98 | 1,91 | 0,25 | +1,70 |
| So sánh: EmoS-MELD tự nhiên | 1,04 | 1,0 | | 0 |

**Diễn giải.**
- Làm thưa đúng là đẩy β* và τ* về phía "ít nhãn hơn", tức có quan hệ nhân quả theo đúng chiều.
- Nhưng ngay cả khi MER25 thưa bằng EmoS (khoảng 1 nhóm), β* vẫn là 1,91 chứ không phải 1,0. Độ dày giải thích khoảng 27% dịch chuyển của β, tính bằng (2,25 − 1,91) / (2,25 − 1,0).
- Phần còn lại đến từ *thành phần* tham chiếu: nhãn nào, gán thế nào, nguồn video.
- Làm thưa theo từ (1 từ, 0,58 nhóm) cho β* 1,31. Kết luận giống nhau.
- MiniCPM-o cùng chiều: β* 1,60 ở mức 1 nhóm.
- Bài phải viết: độ dày là **một** nguyên nhân có kiểm soát, không phải nguyên nhân duy nhất.

### Mục 16: giới hạn 4 nhãn của bộ trích nhãn

| Omni-7B | max 4 (hiện tại) | không giới hạn | max 8 |
|---|---|---|---|
| Từ/câu trả lời | 2,44–2,60 | 2,47–2,66 | 2,52–2,72 |
| CONSTRUCT (MER25 / MER26 / OV / EmoS) | 64,67 / 72,13 / 68,52 / 59,99 | 64,14 / 71,82 / 68,62 / 60,23 | 64,54 / 72,33 / 68,52 / 59,84 |
| β* | 2,25 / 2,0 / 1,75 / 1,0 | 2,5 / 1,75 / 1,5 / 1,0 | 2,25 / 2,0 / 1,5 / 0,75 |

**Diễn giải.**
- Giới hạn 4 nhãn không ràng buộc: model tự nêu khoảng 2,5 nhãn mỗi câu.
- Đám đông "thưa" hơn tham chiếu dày là tính chất của MLLM, không phải do bộ trích nhãn bị cắt.
- Loại được một phản biện tiềm năng.

### Mục 17: đường β và chuyển giao tham số (Omni-7B)

EW-F theo β:

| β | 0,5 | 1,0 | 1,5 | 2,0 | 2,5 | 3,0 |
|---|---|---|---|---|---|---|
| MER25 | 59,41 | 64,68 | 67,52 | 68,71 | 69,09 | 69,03 |
| MER26 | 68,66 | 72,15 | 73,78 | 74,24 | 73,67 | 72,94 |
| OV | 65,81 | 68,52 | 70,18 | 70,23 | 69,21 | 68,99 |
| EmoS | 59,03 | 59,99 | 58,89 | 57,35 | 55,88 | 54,32 |

Chuyển giao (tham số chọn trên tập ở hàng, chấm trên tập ở cột, trừ CONSTRUCT không nhãn):

| β chọn trên | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| MER25 (2,25) | +4,44 | +1,81 | +1,33 | **−3,49** |
| MER26 (2,0) | +4,04 | +2,11 | +1,72 | **−2,64** |
| OV (1,75) | +3,52 | +1,91 | +1,75 | **−1,77** |
| EmoS (1,0) | +0,01 | +0,02 | +0,00 | +0,00 |

Với τ, mức mất trên EmoS là −2,2 đến −4,9.

**Diễn giải.**
- Ở tập dày, tăng β (ưu tiên recall, ra thêm nhãn) tăng đều tới khoảng 2. Ở EmoS, β > 1 làm giảm điểm: precision rơi từ 51,5 xuống 40,1.
- Mọi tham số chọn trên một tập dày đều làm mất 1,8–4,9 điểm khi đem sang tập thưa.
- Tham số chọn trên EmoS-MELD chính là β = 1, tức CONSTRUCT.
- Ý nghĩa: β = 1 là lựa chọn "an toàn nhất" khi không biết tham chiếu dày hay thưa. Đây là lý do đúng để giữ CONSTRUCT không tham số.

### Mục 18: đám đông có đoán được độ dày không

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| Spearman trong tập (nhóm/câu trả lời ↔ nhóm tham chiếu) | +0,32 | +0,44 | +0,28 | +0,08 |
| Dự đoán leave-one-set-out: trung bình dự đoán / thật | 1,29 / 2,21 | 1,45 / 1,73 | 1,54 / 1,63 | 2,14 / 1,04 |
| R² theo clip | −0,75 | −0,05 | +0,01 | −6,73 |

**Diễn giải.**
- Trong một tập, clip nào đám đông nêu nhiều nhóm thì tham chiếu cũng dày hơn một chút (ρ 0,28–0,44 trên các tập MER).
- Giữa các tập thì không đoán được: mô hình học trên 3 tập đoán EmoS-MELD dày gấp đôi thực tế.
- Độ dày là thuộc tính của **quy trình gán nhãn** của từng benchmark, không nhìn thấy từ video hay từ đám đông.
- Đây là bằng chứng để không thêm module "tự điều chỉnh số nhãn" khi không có nhãn: không có tín hiệu nào cho phép làm vậy giữa các benchmark.
- MiniCPM-o cùng chiều (EmoS dự đoán 2,05 so với thật 1,04).

---

## Khối 5: mở rộng phương pháp (mục 19–20)

Bảng 2 × 2:
- **A** = CONSTRUCT.
- **B** = tối ưu EW-F trên cả corpus, coi đám đông là phân phối tham chiếu. Coordinate ascent trên tập ứng viên của từng clip. Không dùng nhãn, nhưng cần cả tập test (transductive).
- **C** = CONSTRUCT với mẫu được đánh trọng số cho khớp phân phối số nhóm của tham chiếu. Đây là oracle, chỉ để chẩn đoán.
- **D** = B kết hợp trọng số của C.

| Omni-7B | MER25 | MER26 | OV | EmoS | Gộp |
|---|---|---|---|---|---|
| A | 64,67 | 72,13 | 68,52 | 59,99 | |
| B | 65,82 | 73,26 | 69,57 | 60,58 | |
| B − A | +1,15 | +1,13 | +1,05 | +0,60 | **+0,98 [+0,67; +1,30]** |
| C − A | +1,32 | +0,15 | +0,24 | **−1,06** | +0,16 [−0,20; +0,55] |
| D − C | +0,74 | +1,05 | +1,05 | +0,93 | +0,94 [+0,68; +1,21] |

| B − A gộp | Omni-3B +0,92 [+0,63; +1,22] | MiniCPM-o +0,73 [+0,41; +1,06] |
|---|---|---|

**Diễn giải.**
- **Q3 ĐẠT ở cả ba backbone**: cận dưới gộp > 0, không tập nào dưới −0,5.
- Lệch giữa mục tiêu "F theo từng clip" và metric "F trên corpus" là một nguồn mất điểm thật, khoảng 1 điểm, và sửa được mà không cần nhãn.
  - Cơ chế: EW-F trung bình precision và recall trên cả corpus trước rồi mới tính F. Vì vậy nó thưởng cho việc ra thêm nhãn ở những clip đám đông nhiều bằng chứng, điều mà tối ưu từng clip không thấy.
  - B ra thêm 0,24–0,35 từ mỗi clip.
- Sửa phân phối mật độ (C), kể cả dùng oracle mật độ của tập đích, **không giúp gộp và làm hại EmoS-MELD**. Lý do: đánh lại trọng số mẫu không tạo ra bằng chứng mới; nó chỉ đẩy về số nhóm trung bình.
- D − C dương ổn định: lợi của B cộng được vào bất kỳ đám đông nào.
- Mức tăng của B (khoảng +1) bằng cỡ CONSTRUCT − MBR. Đây là đóng góp đáng kể.
- **Cái giá:** B là transductive, cần toàn bộ tập test cùng lúc. Một clip lẻ không chạy được, và reviewer sẽ hỏi điều đó.

**Quyết định còn mở (cần user):**
- (i) Giữ A làm phương pháp chính và trình bày B như phần mở rộng "corpus-aware CONSTRUCT" (khuyến nghị); hoặc
- (ii) đổi phương pháp chính sang B.
- [Đánh giá] Khuyến nghị (i):
  - A là quy tắc cho một clip, dùng được khi triển khai thật; B phụ thuộc thành phần tập test.
  - B vẫn là bằng chứng mạnh cho RQ3: lệch mục tiêu là nguồn mất điểm sửa được, còn lệch mật độ thì không.
  - Đặt B trong mục phân tích RQ3 kèm một dòng ở Bảng A (ghi rõ transductive) là đủ để lấy điểm cộng mà không mở thêm mặt trận phản biện.

---

## Những claim của bài phải đổi

1. Bỏ claim về đồng xuất hiện hay cấu trúc chung của tập (mục 02). CONSTRUCT = quyết định F kỳ vọng trên tần suất nhóm.
2. AUROC báo trên nhóm duy nhất (0,74–0,82); số trên mọi từ chỉ để tham khảo (mục 07).
3. Đưa MultiMER-pub vào Bảng A; thay "tốt nhất" bằng "ổn định nhất qua các mức độ dày" (mục 05).
4. RQ2: nêu cả hai mặt. Khoảng trống ráp tập lớn (4,7–8,3 điểm), nhưng CONSTRUCT chỉ lấy 6–25%. Tìm kiếm không phải nút thắt (mục 10–11).
5. RQ3 viết lại quanh hai nguồn lệch: lệch mục tiêu (sửa được, +1) và lệch độ dày (có thật nhưng chỉ khoảng 27%, không quan sát được từ đám đông) (mục 15, 18, 19–20).
6. Thêm kết quả fusion (mục 03) và phát hiện về bộ trích nhãn (mục 09, 16) vào phần phân tích hoặc phụ lục.
7. Model đã huấn luyện: CONSTRUCT cần đám đông đa dạng; không viết "RL gây sụp" (mục 12–13).
8. Nêu EW-F ở prompt ngắn của AffectGPT-RL trong phụ lục chi phí (mục 06b).

## Còn thiếu

- Mục 06a: MER2026-FG và EmoS-MELD (notebook 40, NAME D và C).
- Mục 13, dòng dõi checkpoint: chỉ làm được nếu user tải checkpoint Stage-1 r1stage1 (Baidu). Không bắt buộc.
- Mục 21–30: hình, bảng, viết lại. Bắt đầu sau khi user chốt A hay B làm phương pháp chính.
