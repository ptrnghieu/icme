# Kiểm tra độ vững của các claim trong bài F1 (23/12/2026)

Bản được kiểm: `submission/main.tex` ngày 22/12 (commit 646c649). Số liệu lượt 1, chỉ số tổng hợp, chạy trên CPU (`explore/ovmer/v53_claims_scores.py`, `v53_claims_agreement.py`, `v53_claims_agrl.py`). Bài chưa sửa.

## 1. BALANCE so với hai decoder mạnh nhất, dưới năm cách chấm
Mức 2: cùng công thức EW-F nhưng dùng nhóm mịn hơn; challenge MER2025 xếp hạng bằng trung bình hai mức (2504.19423, §3.2.2), MER2026 bằng mức 1 (2604.19417). Mức ngẫu nhiên: điểm kỳ vọng khi ghép dự đoán với tham chiếu của clip khác. Kappa: (điểm − ngẫu nhiên) / (100 − ngẫu nhiên). CI 95%, bootstrap 1.000 lượt.

**BALANCE − MBR**

| Ô | EW-F (mức 1) | Mức 2 | Trung bình hai mức | Trừ mức ngẫu nhiên | Hiệu chỉnh kiểu kappa |
|---|---|---|---|---|---|
| Omni-7B / MER2025-FG | +3.88 [+3.04; +4.73] | +2.62 [+1.57; +3.64] | +3.25 [+2.36; +4.13] | -1.45 [-2.25; -0.62] | +1.15 [-0.18; +2.48] |
| Omni-7B / MER2026-FG | +2.52 [+1.71; +3.39] | +2.70 [+1.70; +3.77] | +2.61 [+1.75; +3.51] | -1.04 [-1.89; -0.24] | +1.45 [+0.15; +2.72] |
| Omni-7B / OV-MERD+ | +1.75 [+0.69; +2.86] | +1.72 [+0.43; +3.11] | +1.74 [+0.70; +2.90] | -1.43 [-2.47; -0.28] | +0.41 [-1.10; +2.05] |
| Omni-7B / EmoS-MELD | +1.01 [+0.38; +1.60] | +1.02 [+0.24; +1.81] | +1.02 [+0.39; +1.63] | -1.02 [-1.61; -0.45] | -0.15 [-0.98; +0.62] |
| MiniCPM-o / MER2025-FG | +4.77 [+3.90; +5.65] | +2.52 [+1.54; +3.53] | +3.64 [+2.78; +4.52] | -0.88 [-1.63; -0.12] | +1.94 [+0.67; +3.25] |
| MiniCPM-o / MER2026-FG | +3.67 [+2.86; +4.46] | +2.91 [+1.92; +3.90] | +3.29 [+2.39; +4.08] | -0.34 [-1.14; +0.51] | +2.66 [+1.33; +3.97] |
| MiniCPM-o / OV-MERD+ | +2.72 [+1.77; +3.75] | +1.63 [+0.30; +2.86] | +2.17 [+1.18; +3.21] | -0.69 [-1.61; +0.27] | +1.13 [-0.28; +2.55] |
| MiniCPM-o / EmoS-MELD | +1.22 [+0.50; +1.87] | +0.41 [-0.42; +1.23] | +0.82 [+0.15; +1.45] | -1.38 [-2.05; -0.73] | -0.86 [-1.78; +0.02] |

**BALANCE − Clip-F**

| Ô | EW-F (mức 1) | Mức 2 | Trung bình hai mức | Trừ mức ngẫu nhiên | Hiệu chỉnh kiểu kappa |
|---|---|---|---|---|---|
| Omni-7B / MER2025-FG | +2.25 [+1.61; +2.85] | +1.64 [+0.93; +2.40] | +1.94 [+1.34; +2.57] | -1.19 [-1.86; -0.58] | +0.32 [-0.71; +1.32] |
| Omni-7B / MER2026-FG | +1.37 [+0.73; +2.10] | +1.44 [+0.64; +2.33] | +1.41 [+0.71; +2.15] | -0.99 [-1.73; -0.23] | +0.48 [-0.63; +1.66] |
| Omni-7B / OV-MERD+ | +1.45 [+0.56; +2.34] | +0.66 [-0.30; +1.76] | +1.06 [+0.21; +1.99] | -0.82 [-1.73; +0.05] | +0.60 [-0.72; +1.90] |
| Omni-7B / EmoS-MELD | +0.09 [-0.40; +0.60] | -0.56 [-1.15; +0.08] | -0.23 [-0.75; +0.28] | -1.20 [-1.69; -0.71] | -0.85 [-1.51; -0.18] |
| MiniCPM-o / MER2025-FG | +2.84 [+2.10; +3.58] | +1.71 [+0.87; +2.55] | +2.28 [+1.56; +2.98] | -0.69 [-1.32; -0.03] | +1.02 [-0.06; +2.25] |
| MiniCPM-o / MER2026-FG | +1.32 [+0.67; +1.95] | +0.92 [+0.04; +1.80] | +1.12 [+0.43; +1.82] | -1.03 [-1.75; -0.37] | +0.17 [-0.97; +1.32] |
| MiniCPM-o / OV-MERD+ | +0.94 [+0.13; +1.75] | +0.71 [-0.32; +1.72] | +0.82 [-0.02; +1.67] | -1.09 [-1.88; -0.29] | -0.33 [-1.47; +0.86] |
| MiniCPM-o / EmoS-MELD | +0.31 [-0.21; +0.87] | -0.04 [-0.66; +0.59] | +0.14 [-0.39; +0.66] | -1.29 [-1.80; -0.72] | -1.14 [-1.85; -0.35] |

BALANCE − greedy dương ở mọi ô và mọi cách chấm (trừ mức ngẫu nhiên: +1,57 đến +4,14, CI loại 0 ở 7/8 ô).

Đọc: ở EW-F, BALANCE cao nhất 8/8 ô; ở mức 2 là 6/8, ở trung bình hai mức là 7/8 (các ô còn lại là EmoS-MELD, không có ý nghĩa thống kê). Sau khi trừ mức ngẫu nhiên, BALANCE thấp hơn MBR và Clip-F ở 8/8 ô; theo kappa thì không thua MBR ở ô nào có ý nghĩa thống kê, ngang Clip-F trên ba benchmark MER và thấp hơn Clip-F trên EmoS-MELD (−0,85 và −1,14, CI loại 0). Phần hơn hai decoder này đến từ việc giữ thêm nhóm cảm xúc, có lợi cho EW-F, không phải từ việc bám clip tốt hơn.

## 2. So với AffectGPT-RL (chạy lại từ checkpoint, 532 clip OV-MERD+, trung bình 16 câu trả lời đơn)
| | Mức 1 | Mức 2 | Trung bình | Kappa |
|---|---|---|---|---|
| BALANCE (3 lượt) | 70,07 | 54,30 | 62,19 | 54,08 |
| MBR (3 lượt) | 68,10 | 52,60 | 60,35 | 53,21 |
| AffectGPT-RL | 67,86 | 54,55 | 61,20 | 50,93 |
| BALANCE − AffectGPT-RL | +2,22 [+0,12; +4,41] | −0,25 [−2,58; +2,11] | +0,98 [−1,13; +3,20] | +3,15 [−0,10; +6,37] |
| MBR − AffectGPT-RL | +0,24 [−1,96; +2,56] | −1,95 [−4,40; +0,46] | −0,85 [−3,14; +1,35] | +2,29 [−1,06; +5,60] |

## 3. Mức đồng thuận của 16 câu trả lời (khoảng trên 8 ô)
| | Từ | Nhóm (trung bình 5 bánh xe) |
|---|---|---|
| Từ hoặc nhóm phổ biến nhất, tỉ lệ câu trả lời nêu | 0.45–0.60 | 0.77–0.86 |
| Hai câu trả lời của cùng clip có chung ít nhất một | 0.37–0.53 | 0.75–0.83 |
| Hai câu trả lời của hai clip khác nhau có chung ít nhất một | 0.11–0.21 | 0.40–0.54 |

## 4. Nguồn của phần tăng so với greedy (Bảng 1, trung bình bốn benchmark)
| | Greedy → BALANCE | MBR đã đạt | Clip-F đã đạt | BALANCE hơn Clip-F |
|---|---|---|---|---|
| Omni-7B | +9,62 | +6,97 (72%) | +8,28 (86%) | +1,34 |
| MiniCPM-o-2.6 | +11,45 | +8,36 (73%) | +10,10 (88%) | +1,35 |

## 5. Dữ kiện khác đã kiểm
- **Hai backbone dùng chung LLM.** Model card MiniCPM-o-2.6: "based on SigLip-400M, Whisper-medium-300M, ChatTTS-200M, and Qwen2.5-7B"; báo cáo Qwen2.5-Omni (2503.20215): LLM "initialized using the parameters from Qwen2.5". Bài chưa nêu.
- **MER-R1** (2606.27652v1, 26/06/2026, "Under review") báo 70,68 trên OV-MERD+, cao hơn 70,07, và tinh chỉnh chính Qwen2.5-Omni (SFT rồi RL), tức cùng họ backbone với bài. Bài trích ở phần mở đầu nhưng không nêu số. Quy định ARR (`cfp.md`, Citation and Comparison) miễn so sánh với bài ra dưới 3 tháng trước hạn. **Đính chính:** hướng dẫn cho reviewer (`reviewerguidelines.md`, H12) chỉ coi thiếu bài liên quan là lỗi khi bài đó đã được công bố chính thức; bài mới có trên arXiv thuộc mục góp ý. MER-R1 vì vậy không bắt buộc phải so sánh.
- **Nghiệm tối ưu của J** (`v54`, đính chính số cũ lấy từ bản gần đúng `v45`): λ = 1 hơn +1,09 / +0,22 / +0,19 điểm EW-F trên ba benchmark MER và kém −0,22 [−0,47; +0,03] trên EmoS-MELD (Omni-7B, 3 lượt). Chi tiết: `ideas/F1_second_task_2026-12-23.md`.
- **λ = 1 không phải giá trị cho điểm trung bình cao nhất:** 67,61 so với 68,18 ở λ = 1,5 (Omni-7B, lượt 1).
- **Nhãn OV-MERD:** bài gốc (2410.01495) dựng bằng phối hợp người và LLM; AffectGPT-RL (Phụ lục J.2) ghi "fully annotated by humans". EmoS-MELD dùng bộ 28 loại đóng của GoEmotions. Câu "four human-annotated OV-MER benchmarks" cần viết chính xác hơn; Phụ lục B.1 chưa mô tả OV-MERD+.
- Chứng minh Mệnh đề 1 và 2 đọc lại từng bước: đúng.
- **Dự đoán hằng số** (cùng một tập 4–5 từ cho mọi clip, chọn bằng nhãn; `v53_claims_constant.py`): 57,97 / 56,03 / 49,24 / 38,01 (MER2025-FG / MER2026-FG / OV-MERD+ / EmoS-MELD). Trên MER2025-FG số này cao hơn greedy (54,64). BALANCE với Omni-7B cao hơn dự đoán hằng số 9,3 / 17,9 / 20,8 / 22,4 điểm.
- **Độ dài:** phần nội dung hiện kết thúc ở trang 12; ARR giới hạn 8 trang (không tính Limitations, tài liệu tham khảo, phụ lục), vượt thì bị desk reject.

## 6. Kết luận theo từng contribution
| Contribution | Đánh giá | Cần sửa |
|---|---|---|
| 1. Đặt bài toán và nghiệm tối ưu | Vững; kỹ thuật chuẩn, đã trích tiền lệ | Không |
| 2. BALANCE | Vững về EW-F; yếu ở bước từ lý thuyết sang λ = 1 và ở "two model families" | Báo EW-F của nghiệm tối ưu J; nêu LLM chung |
| 3. Phân tích | Vững nhất | "rarely agree on words" nói quá: từ phổ biến nhất vẫn có ở 45–60% câu trả lời |

Câu dễ bị phản biện nhất: "surpassing strong baselines fine-tuned for the task" (abstract). Câu thay an toàn hơn: "on par with the strongest systems fine-tuned for the task", kèm một câu về MER-R1 ở §4.3. "Better predictions" ở kết luận nên viết thành "higher EW-F".

## Bổ sung 23/12: vì sao BALANCE hơn Clip-F khoảng 1 điểm (`explore/ovmer/v55_clipf_gain.py`, `data/clipf_gain_v55.json`)
- Hai decoder phủ cùng nhóm cảm xúc ở 38–67% số clip. Ở các clip còn lại BALANCE giữ thêm khoảng một từ: recall trung bình tăng 3,6–6,6, precision giảm 1,4–2,4, ở cả 8 ô.
- Cùng một mức đánh đổi nhưng giá trị khác nhau: +2,5 đến +2,8 EW-F trên MER2025-FG (recall thấp hơn precision), +0,3 trên EmoS-MELD (recall đã cao hơn precision). Thứ tự của mức tăng trùng thứ tự của λ_ref ở cả hai backbone.
- Mức tăng có ý nghĩa: CI loại 0 ở 6/6 ô MER (và 3/3 ô MER của Omni-3B); bằng khoảng một nửa mức hơn MBR (1,34/2,65 và 1,35/3,09); bằng gần 60% mức mà λ chọn bằng nhãn đạt được so với Clip-F (1,34/2,33 và 1,35/2,26). EmoS-MELD: CI chứa 0 ở cả ba backbone.
- Theo F trung bình từng clip, hai decoder gần bằng nhau (trung bình +0,16, lượt 1) → chỉ viết "EW-F cao hơn".
- Bài hiện mới giải thích hai decoder khác nhau ở đâu (§5.3), chưa giải thích độ lớn. Đoạn đề xuất cho cuối "Size and disagreement", câu thay ở §4.2 và bảng phụ lục đã gửi user, chờ duyệt. Bảng:

```latex
\begin{table}[!htb]
\centering\small
\setlength{\tabcolsep}{4pt}
\begin{tabular}{l cccc}
\toprule
& MER25 & MER26 & OV & EmoS \\
\midrule
\multicolumn{5}{l}{\emph{Qwen2.5-Omni-7B}} \\
Same groups (\%) & 56 & 67 & 66 & 60 \\
\textsc{Clip-F} precision & 73.9 & 78.5 & 70.2 & 51.7 \\
\textsc{Clip-F} recall & 57.7 & 67.4 & 67.8 & 72.0 \\
$\Delta$ precision & $-$2.4 & $-$1.8 & $-$1.4 & $-$1.5 \\
$\Delta$ recall & +5.9 & +3.9 & +3.6 & +4.2 \\
$\Delta$ EW-F & +2.53 & +1.38 & +1.13 & +0.32 \\
\midrule
\multicolumn{5}{l}{\emph{MiniCPM-o-2.6}} \\
Same groups (\%) & 47 & 55 & 55 & 38 \\
\textsc{Clip-F} precision & 70.3 & 72.5 & 61.8 & 39.5 \\
\textsc{Clip-F} recall & 56.7 & 67.5 & 62.5 & 63.1 \\
$\Delta$ precision & $-$1.7 & $-$1.8 & $-$1.7 & $-$1.8 \\
$\Delta$ recall & +6.2 & +4.3 & +3.9 & +6.6 \\
$\Delta$ EW-F & +2.84 & +1.32 & +0.94 & +0.31 \\
\bottomrule
\end{tabular}
\caption{\balance{} compared with \textsc{Clip-F}: share of clips on which both cover the same groups on all five wheels, average precision and recall of \textsc{Clip-F}, and the change ($\Delta$) obtained with \balance{}. Main backbone: mean of three runs.}
\label{tab:clipfgain}
\end{table}
```
