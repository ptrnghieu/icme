# Bỏ EmoS-MELD: phần lý thuyết hỏng ở đâu, chứng minh lại thế nào (2026-12-23)

Trạng thái: **đề xuất, bài chưa sửa.** Bản nháp LaTeX: `draft_s34_no_density.tex` (§3.4), `draft_s54_no_density.tex` (§5.4), `draft_tab_calibrated.tex`. Số liệu: `data/calibrated_rate_v77.json`, `data/thinned_mer_v78.json`; script `explore/ovmer/v77_calibrated_rate.py`, `v77b_closed_loop.py`, `v78_thinned_all.py`. Thăm dò, chạy sau khi đã thấy điểm.

## 1. Hỏng ở đâu
| Phần | Khi bỏ EmoS-MELD |
|---|---|
| EW-F, p_i, r_i, J, Mệnh đề 1, Bổ đề 1–2, công thức BALANCE | Không đổi, không chứng minh nào dùng tới dữ liệu |
| Mệnh đề 2 hiện tại (λ = 1 an toàn nhất khi nhãn có thể thưa hoặc dày hơn câu trả lời) | Chứng minh vẫn đúng, **tiền đề mất chỗ dựa**: cả ba bộ MER đều dày hơn câu trả lời (s = 1,17–1,62), chỉ EmoS-MELD thưa hơn (0,64). Nếu biết nhãn chỉ có thể dày hơn thì mức an toàn nhất lớn hơn 1 (1,26 khi s ∈ [1; 1,62], c = 1,5) |
| Abstract, intro (đóng góp 2), kết luận: "best worst-case guarantee when annotation density is unknown" | Phải viết lại |
| Abstract câu cuối, §5.4 Transfer: "settings tuned on one benchmark can be harmful on another" | Không còn đúng cho λ: chọn trên một bộ MER rồi dùng cho bộ khác có lợi 11/12 lần. Với ngưỡng của MultiMER vẫn đúng (chọn trên MER2025-FG mất 0,3–1,9 điểm so với ngưỡng tốt nhất của bộ kia) |
| §5.4 "một λ chọn từ các bộ khác không lợi", "mức cố định tốt nhất chỉ hơn 0,3" | Không còn đúng: trên ba bộ MER, mức tốt nhất hơn 1,04 (Omni-7B) và 0,84 (MiniCPM-o) |

Mệnh đề 2 hiện tại thật ra **khớp dữ liệu hơn khi bỏ EmoS-MELD**: thay khoảng s và κ đo được vào, mức λ an toàn nhất là 1,02 / 0,97 với ba bộ MER, nhưng là 0,67 khi có EmoS-MELD.

## 2. Mệnh đề 2 mới (không cần giả định mật độ)
Với một bánh xe và **bất kỳ** phân phối nào của nhãn: nếu mọi clip cực đại p_i + r_i, với trung bình p̄ và r̄, thì không cách chọn tập nào khác đạt quá F(p̄, r̄) + (p̄ − r̄)² / (2(p̄ + r̄)).

Chứng minh: (1) trung bình điều hòa ≤ trung bình cộng, nên F(p′, r′) ≤ (p′ + r′)/2; (2) mỗi clip đã cực đại p_i + r_i, nên (p′ + r′)/2 ≤ (p̄ + r̄)/2; (3) (p̄ + r̄)/2 − F(p̄, r̄) chính là (p̄ − r̄)² / (2(p̄ + r̄)). ∎ Kiểm bằng 4.000 bài toán ngẫu nhiên vét cạn: 0 vi phạm, bất đẳng thức gần như chặt (dùng tới 98,9% cận).

Hệ quả (tùy chọn, phụ lục): BALANCE đạt ít nhất 4κ/(1 + κ)² của mức cao nhất, κ = p̄/r̄; nếu chỉ biết 1/c ≤ κ ≤ c thì không λ cố định nào khác bảo đảm được bằng (trường hợp d = 1 của Mệnh đề 2 hiện tại, chứng minh cũ dùng lại được). Đo với nhãn người, κ ở λ = 1 là 0,91–1,14 trên ba bộ MER, tức nằm hai bên mức 1.

## 3. Vì sao λ tốt nhất đo được lại là 1,2–2,2
| Lượt 1 | 7B MER25 | MER26 | OV | MC MER25 | MER26 | OV |
|---|---|---|---|---|---|---|
| λ theo Mệnh đề 1, trung bình đo bằng nhãn người | 1,17 | 1,10 | 0,94 | 1,10 | 0,99 | 0,88 |
| λ tốt nhất đo được | 2,16 | 1,50 | 1,56 | 2,14 | 1,19 | 1,57 |
| λ tốt nhất khi nhãn được mô phỏng từ tần suất đã hiệu chỉnh | 2,08 | 1,55 | 1,50 | 1,82 | 1,17 | 1,43 |
| **Hiệu chỉnh tần suất:** λ theo Mệnh đề 1 | 0,84 | 0,95 | 0,79 | 0,84 | 0,93 | 0,67 |
| λ tốt nhất đo được | 0,89 | 0,87 | 0,87 | 0,93 | 1,00 | 0,77 |
| λ = 1,5 trừ λ = 1 (CI đều loại 0) | −0,96 | −0,79 | −1,42 | −1,16 | −1,40 | −1,10 |

- Nguyên nhân: nhóm chỉ được khoảng 1/12 số câu trả lời nhắc tới lại có trong 16–26% nhãn. λ > 1 bù cho phần bị đánh giá thấp này.
- Hiệu chỉnh: hồi quy đơn điệu theo từng bánh xe, học trên nhãn của các clip khác (5 phần). Bền với cách chia khác, hồi quy logistic, lượt lấy mẫu 2–3 của Omni-7B (λ tốt nhất 0,83–1,06), backbone 3B, và khi học từ hai bộ MER còn lại (0,66–1,25).
- Sau hiệu chỉnh, BALANCE bằng nghiệm chính xác của Mệnh đề 1: +0,02 [−0,16; 0,18] và −0,09 [−0,44; 0,24]; EW-F tăng 1,17 / 0,90 so với BALANCE trong bài.
- EmoS-MELD cũng khớp (λ theo Mệnh đề 1 là 0,51 / 0,36; tốt nhất 0,49 / 0,39). Trên 12 trường hợp, tương quan log giữa hai mức là 0,97.

## 4. Cái giá
- Sau hiệu chỉnh, BALANCE chỉ còn hơn Clip-F 0,25 [−0,01; 0,50] / 0,58 [0,17; 0,95] (bản gốc 1,62 / 1,68). Đưa phép thử này vào bài thì phải báo cả số này: phần lớn mức hơn Clip-F đến từ việc BALANCE chịu được tần suất bị đánh giá thấp, phần nhỏ đến từ mục tiêu tính trên cả benchmark.
- Phép thử dùng nhãn, nên chỉ là phân tích, không phải cách chọn λ.
- Không còn chữ "best worst-case guarantee"; thay bằng "loss is bounded".

## 5. Mật độ nhãn khi không có EmoS-MELD
Làm thưa nhãn trên cả ba bộ (bài hiện chỉ có MER2025-FG): giữ một cảm xúc mỗi nhãn thì λ tốt nhất giảm ở 6/6 trường hợp, từ 1,2–2,2 xuống 0,8–1,2; λ = 2 đổi từ −0,9…+2,4 thành −0,5…−2,4 (CI loại 0 ở 4/6). λ = 1,5 không còn lợi (−0,9…0,0; CI loại 0 ở 2/6).

## 6. Câu thay cho phần đã khóa (chờ duyệt)
- Abstract: "We show that optimal decisions under this metric apply one trade-off between precision and recall to all clips, and bound the loss of weighing the two equally."
- Câu cuối abstract: "Favoring recall scores higher on current benchmarks because the sampled answers understate less frequent emotions; once this is corrected, near-equal weights are best, as the analysis predicts."
- Intro, đóng góp 2: "We derive BALANCE, a decoder that requires neither training nor labels and whose loss from equal weights is provably small, and evaluate it on three benchmarks with two model families."
