# Đối chiếu nhận xét và đề xuất sửa (2026-12-23)

Trạng thái: **bài chưa sửa**, chờ user duyệt. Số mục (1–40) theo `thu_nhan_xet.md`. Mọi số mới tính từ output đã có, không chạy lại model.

## 1. Điều mình tự kiểm

| Nhận xét | Kết quả kiểm | Hệ quả |
|---|---|---|
| Mệnh đề 2 cần hai khoảng đối xứng; tính theo κ đo được (0,70–0,93) thì λ tốt nhất ≈ 0,66 | Đúng (tính lại từ Eq. 6: 0,66 với d = 2) | Phải sửa claim |
| Giả định của Mệnh đề 2 không thể xảy ra với nhãn dày (precision kỳ vọng 1,13 > 1 trên MER2025-FG) | Đúng | Table 6 không được đọc như bảo đảm cho benchmark |
| **λ = 1 còn cơ sở nào không** | **Có.** Dựng nhãn từ chính các câu trả lời, từ một cảm xúc đến gộp bốn câu (0,6–3,0 nhóm/bánh xe, phủ hết bốn benchmark): λ = 1 giữ ít nhất 95,0% điểm của λ cố định tốt nhất (96,5% khi nhãn lấy từ 8 câu trả lời để riêng); λ tối đa hóa J chỉ giữ 92–95%; λ có trường hợp xấu nhất tốt nhất là 1,0–1,25 (`v75_feasible_density.py`) | Thay cơ sở chính của λ = 1 |
| Track open-vocabulary của MER2024 xếp hạng bằng ½(P + R) | Đúng: arXiv 2404.17113, mục 3.4, Eq. 5–6 | BALANCE là nghiệm đúng của metric đó; nên trích |
| Câu "các clip giữ nguyên" ở mức ba phiếu | Sai (913/1.931 clip). Chấm lại trên cùng 913 clip, λ = 1,5 mất 0,5 / 2,0 / 2,4 điểm (Omni-7B) và 1,2 / 1,6 / 1,7 (MiniCPM-o) khi cần một / hai / ba phiếu (`v72_votes_common.py`) | Kết luận giữ nguyên, thay số và câu |
| Clip-F với một β cố định cho mọi benchmark có thể bằng BALANCE | Không vượt ở mọi β, cả ba backbone, tính trung bình bốn benchmark. Sát nhất: 67,84 (β = 1,75, chọn bằng nhãn) so với 67,93 | Thêm một câu ở §5.3 |
| Trọng số của Clip-F khác BALANCE | Cho dùng cùng trọng số, cùng vét cạn: BALANCE hơn ở 8/8, từ 0,2 đến 2,4 điểm (`v73_clipf_weighting.py`) | Thêm một câu ở Phụ lục A.3 |
| Bootstrap coi các clip độc lập | Lấy mẫu theo 795 hội thoại của EmoS-MELD: khoảng tin cậy lệch tối đa 0,06 (`v74_cluster_bootstrap.py`). Tên file MER không cho biết nguồn | Thêm một câu ở Phụ lục C.6 |
| USC có thể lùi về câu đầu tiên quá nhiều | Không: không đọc được lựa chọn ở nhiều nhất 2 clip trong các lượt đã báo | Thêm một câu ở Phụ lục B.3 |
| Cấu hình lấy mẫu chọn bằng điểm của ai | Bằng Clip-F và một biến thể của nó (tên cũ CONSTRUCT), không phải BALANCE; ba cấu hình, model 3B, MER2025-FG; chênh nhau tối đa 1,1 điểm | Thêm vào Phụ lục B.2 |
| Nhãn OV-MERD có dựa vào model cùng họ không | Manh mối ban đầu do GPT-4V và SALMONN sinh, hai vòng người kiểm (arXiv 2410.01495); không cùng họ Qwen-Omni hay MiniCPM-o. Phần mở rộng 200 mẫu của OV-MERD+ không được mô tả trong bài gốc (2501.16566) | Thêm vào Phụ lục B.1 |

**Điểm phải nói thật.** Reviewer hỏi λ = 1 chốt trước hay sau khi thấy điểm trên bốn benchmark. Câu trả lời đúng là **sau** (nhật ký 20–21/12). Bài chưa nói điều này, và một reviewer ghi sẽ hạ điểm nếu đúng vậy. Đề xuất: tự nêu trong Limitations, kèm hai lý do làm nhẹ đi: λ = 1 không phải giá trị tốt nhất trên benchmark nào, và phép dựng nhãn từ câu trả lời, không dùng nhãn người, cũng cho kết quả 1,0–1,25.

## 2. Câu thay ở phần đã khóa (abstract, intro, related work)

**A1. Abstract, câu về λ.**
> We show that optimal decisions under this metric apply one trade-off between precision and recall to all clips, and that weighing the two equally is a robust default when annotation density is unknown: on references simulated from sparse to dense, it stays within about 5\% of the best fixed trade-off.

**A2. Abstract, câu "highest".**
> The resulting decoder, \balance{}, combines the sampled answers without any training and achieves a higher EW-F than existing label-free decoders across four benchmarks and two model families.

**A3. Abstract, cảm xúc được quan sát.**
> …: saying too little overlooks emotions that observers perceive, and saying too much attributes emotions that are not present.

**A4. Abstract, thêm sau A2.**
> It names more emotions when the answers disagree, so a long prediction can list alternatives as well as emotions that occur together.

**A5. Abstract, câu cuối:** "which helps explain why" → "which partly explains why".

**A6. Intro, đóng góp 2.**
> We derive \balance{}, a decoder that requires neither training nor labels and whose fixed trade-off is robust to unknown annotation density, and evaluate it on four benchmarks with two model families.

**A7. Intro, sau ví dụ happy/nervous.**
> When a model is unsure, a predicted set may also hold alternatives rather than emotions that occur together, a distinction that the metric does not make (\S\ref{sec:number}).

**A8. Related work, câu cuối.**
> It takes expectations over sampled answers and, since the right weight is unknown without labels, uses equal weights, which are robust to the density of the references.

Thêm trích dẫn ở Related work: MER2024 (metric ½(P + R)), semantic entropy (Kuhn et al. 2023; Farquhar et al. 2024), dự đoán dạng tập (del Coz et al. 2009; Mortier et al. 2021), sinh keyphrase với số lượng thay đổi (Yuan et al. 2020), cảm xúc pha trộn (Larsen et al. 2001; Cowen và Keltner 2017). Phải đọc toàn văn từng bài trước khi trích.

## 3. Câu thay ở phần không khóa

**B1. §3.4, thay từ "Equal weights are the safest fixed choice…" đến hết mục.** Mệnh đề 2 chuyển xuống Phụ lục A.2 với đủ điều kiện.
> Two observations support equal weights. First, $\frac12(p+r)$ is the score by which the first open-vocabulary track of the MER challenges ranked systems \citep{lian2024mer2024}, and Eq.~\ref{eq:balance} is its exact maximizer in expectation. EW-F replaces this arithmetic mean by the harmonic mean of the two averages; against references that resemble the sampled answers, \balance{} attains 99.0--99.9\% of the maximum $J^\star$ (Table~\ref{tab:optgap}).
>
> Second, equal weights are robust to the unknown density. We build references of different density from the sampled answers themselves, from one emotion of an answer to the union of four answers. They name 0.6--3.0 groups per wheel, a range that contains all four benchmarks. With $\lambda=1$, \balance{} reaches at least 95\% of the EW-F of the best fixed rate at every density, compared with 92\% for the rate that maximizes $J$, and the rate with the best worst case lies between 1.0 and 1.25 (Table~\ref{tab:refsize}). Appendix~\ref{app:v1proof} gives an analytic counterpart: if the references differ from the answers only in density, and both the density ratio and $\bar p/\bar r$ may lie equally far above or below one, no other fixed rate has a better worst case.

**B2. §4.2, câu đầu.**
> \balance{} obtains a higher EW-F than every existing label-free decoder on all four benchmarks and with both model families (Table~\ref{tab:main}, top). On EmoS-MELD, however, its margin over \textsc{Clip-F} is not significant, and the exact maximizer of $J$, which follows from the same analysis but needs the answers to the whole test set, scores 0.2 and 0.4 points higher (Table~\ref{tab:optgap}).

**B3. §4.2, cơ chế.** "This difference accounts for about half of the average gain over MBR." →
> As a result, \balance{} predicts more emotions, which explains most of the difference between the two (\S\ref{sec:number}); this difference makes up about half of the average gain over MBR.

**B4. §5.3, so ở cùng số nhóm.** Thay "At an equal number of groups, the average is 0.3 points."
> At an equal number of groups, the difference is 1.1 points on EmoS-MELD with both models, but 0.0 on average on the MER benchmarks, where it ranges from $-0.66$ [$-$1.18, $-$0.13] on MER2025-FG with the main backbone to $+0.63$ [0.10, 1.15] on MER2026-FG with MiniCPM-o-2.6. When both decoders are tuned on the benchmark, the shared rate scores higher in all eight cases, and six intervals exclude zero (Table~\ref{tab:ci}). With one weight $\beta$ for all benchmarks, \textsc{Clip-F} does not exceed \balance{} on average for any value of $\beta$.

**B5. §5.3, cặp cảm xúc.** Thêm:
> Overall, the reference confirms both groups of a pair in 28, 23, 19, and 3\% of the cases on the four benchmarks, against 42, 40, 28, and 5\% for MBR, although \balance{} finds more confirmed pairs in total because it names 2.2--2.6 times as many.

**B6. §5.4, số phiếu.** Thay số bằng kết quả trên cùng 913 clip:
> To keep the clips fixed, all thresholds are scored on the 913 clips that retain an emotion under the strictest one. The references then contain 2.5, 1.4, and 1.1 words. […] The rate 1.5 costs 0.5, 2.0, and 2.4 points of EW-F relative to $\lambda=1$ with the main backbone and 1.2, 1.6, and 1.7 points with MiniCPM-o-2.6.

**B7. §5.4, λ = 1.** Thay "Even in hindsight, the best single rate is only 0.3 points better on average" (sửa 23/12: thêm khoảng tin cậy của λ = 1,25, vốn bất lợi cho λ = 1 và bản đầu của đề xuất này bỏ sót):
> The evidence differs between the two kinds of benchmarks. On the three MER benchmarks, rates of 1.25 and 1.5 raise EW-F in all six cases, by 0.6 and 0.8--1.0 points on average. On EmoS-MELD, whose references use a fixed inventory and are sparser than the answers, they lower it by 0.7 and 1.2--1.5 points. Averaged over the four benchmarks, the rate 1.25 scores 0.3 points above $\lambda=1$ with both models (95\% confidence intervals [0.15, 0.46] and [0.00, 0.48]), but it is known only from the labels. Equal weights are therefore a neutral default for an unknown annotation protocol and not the best rate for the MER benchmarks.

Table 27 thêm ba dòng: khoảng tin cậy cho 1,25 và 1,5; trung bình riêng ba benchmark MER; mức mất lớn nhất so với λ tốt nhất của từng benchmark (Omni-7B: 2,0 / 1,1 / 1,8 với λ = 1 / 1,25 / 1,5; MiniCPM-o: 1,7 / 1,1 / 1,6). Số lấy từ `data/universal_rate_v57.json`.

**B8. Conclusion.** Bỏ "which have the best worst-case guarantee…" và "the highest EW-F"; thêm: phần lớn mức hơn bộ giải mã theo từng clip đến từ việc đoán nhiều cảm xúc hơn, và dự đoán dài có thể là danh sách khả năng.

**B9. Limitations.** Thêm:
> The rate $\lambda=1$ was adopted when scores on the four benchmarks were already known; it is not the best rate on any of them, and the label-free test of \S\ref{sec:balance} supports it independently. The four benchmarks therefore do not provide a blind test of this choice.

## 4. Các mục còn lại

- **Mình sửa được ngay, không cần quyết định (chủ yếu ở phụ lục và caption):** 9–11, 15–17, 19–22, 24, 27–31, 35–40.
- **Chờ dữ liệu của user:** 13 (notebook 35), 23 (notebook 37), 14 (link repo ẩn danh).
- **Cần user quyết:** 12 (đọc toàn văn Wan et al. 2026 hay giữ một câu theo abstract); 14 (cơ sở để in hai khung hình của clip MER trong Figure 2).
- **Đề nghị không làm:** 18 (chi phí trong abstract: đã ghi "16 sampled answers", số cụ thể ở §4.4); 25 (tập test mới); 34 (đếm theo từng người gán).
- **8 và 26** đã có kết quả ở phần 1.
