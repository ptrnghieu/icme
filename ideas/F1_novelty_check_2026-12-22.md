# Kiểm tra novelty bài F1 theo claim hiện tại (2026-12-22)

Theo CLAUDE.md §4.2. Nối tiếp `F1_novelty_full_2026-12-06.md` và `F1_V1_novelty_2026-12-21.md`; đợt này phủ phần hai đợt trước còn hở: Mệnh đề 1–2 bản chính xác, tổng hợp nhiều mẫu thành **tập** ở miền LLM nói chung, và bài mới tới 22/12.

## 1. Claim và kịch bản bị scoop

| # | Claim trong bài | Bị scoop nếu một bài trước đã |
|---|---|---|
| K1 | Số cảm xúc cần dự đoán là bài toán quyết định dưới EW-F (tính trên cả tập); đặc trưng nghiệm tối ưu (MĐ 1, 2) | suy ra luật theo clip từ EW-F, hoặc giải đúng bài F(P̄, R̄) với P, R trung bình theo mẫu |
| K2 | BALANCE: ghép tập từ nhiều câu trả lời của MLLM đông cứng, không huấn luyện, không nhãn | có luật không nhãn, không tham số để ghép tập từ nhiều mẫu cho OV-MER |
| K3 | Câu trả lời đồng thuận theo nhóm; ghép hơn chọn; mật độ nhãn quyết định số cảm xúc tốt nhất và mẫu không cho biết mật độ | cho thấy cùng các điều này trên bài toán cảm xúc |

## 2. Kết luận

**Chưa có bài nào scoop trong MER/affective computing. Nhưng có 1 bài rất gần và 2 tiền lệ ở miền khác mà bài chưa trích; nếu bỏ qua, reviewer có thể đánh giá novelty thấp.**

| Bài | Đọc | Trùng ở đâu | Khác ở đâu | Verdict |
|---|---|---|---|---|
| **Kotte, "Sample Frequencies Are Not Probabilities: Label-Free Thresholds for Set-Valued Self-Consistency", arXiv 2612.13423 (08/12/2026, preprint)** | Phần chính (§1–11) và Phụ lục D.5–D.7, H, R; các phụ lục khác chỉ tra cứu | Ghép tập từ nhiều mẫu; θ_self không nhãn, không tham số, một ngưỡng chung cho cả benchmark; ngưỡng tối ưu phụ thuộc **số nhãn vàng** (MĐ 1 của họ; sửa bằng số nhãn của 10 mẫu); 1 trong 9 tập là GoEmotions (văn bản, 27 nhãn đóng) | F1 **micro**, ngưỡng cho từng nhãn riêng lẻ; tự nêu "instance-wise averaging has a different optimum" (§10, D.5). Không có tập nhãn mở, không gộp theo nhóm, không multimodal. So với chọn cả mẫu chỉ ở Phụ lục H. | **Trùng một phần, gần nhất** |
| **Thirukovalluru et al., Atomic Self-Consistency, EMNLP 2024** | Phần chính full text | "Ghép nhiều mẫu tốt hơn chọn một mẫu" (gồm QA dạng danh sách, precision/recall/F1), kèm phân tích oracle | Ngưỡng Θ chỉnh trên validation; ghép bằng LLM; không suy ra từ metric | Trùng một phần (K3, miền khác) |
| **Raina & Gales, MBR for GEC system combination, IJCNLP-AACL 2023** | Phần chính full text | Dựng **tập chỉnh sửa mới** bằng tìm tham lam, cực đại F kỳ vọng so với các output → cùng ý với **Clip-F**; nêu "mismatch" giữa tiêu chí giải mã và đánh giá | Nhiều hệ GEC; F của từng câu, không xét F tính trên cả tập | Trùng một phần (Clip-F, miền khác) |
| Goto et al., Edit-level Majority Voting, BEA 2026 | Abstract và phần đầu | Bỏ phiếu từng chỉnh sửa qua nhiều mẫu của một LLM, không huấn luyện; abstract nêu hơn greedy và MBR trong phần lớn trường hợp | Ngưỡng số phiếu đặt trước | Miền khác, nên trích |
| Narasimhan et al., ICML 2015 (Consistent multiclass algorithms …) | §3–5 | Metric lõm theo confusion matrix (gồm H-mean) giải bằng chuỗi bài toán tuyến tính (Frank–Wolfe) | Không có dạng F(P̄, R̄) theo mẫu, không có λ đóng, không có cận kiểu MĐ 2 | Nền lý thuyết, nên trích ở MĐ 1 |
| Li et al., Set-Valued Prediction for LLMs (2603.22966) | Phần đầu | Tập từ nhiều mẫu | Conformal, cần dữ liệu hiệu chỉnh, mục tiêu là chứa ít nhất một đáp án đúng | Không trùng |
| CARPO (2612.06841), UEmo-D1 (2611.24481), survey 2611.40573, ConGrs (COLM 2026) | Abstract | – | RL; mô hình quyết định huấn luyện; survey; ghép văn bản dài | Không trùng |

Các tiền lệ đã xử lý ở đợt trước giữ nguyên verdict: Tromble 2008, Koyejo 2015, Schultheis 2023/2024, Agent-MER, MultiMER, USC (2512.20938), Task-Aware Calibration.

## 3. So với luật gần nhất trên dữ liệu của mình (thăm dò, không đăng ký trước)

`explore/ovmer/v52_theta_self.py`, số ở `paper/inner_crowd/data/theta_self_v52.json`. θ_self tính trên câu trả lời của cả benchmark, không đọc nhãn, áp dụng theo hai cách: theo từ (đúng như bài gốc) và theo nhóm (dùng mức ủng hộ nhóm như Group majority). Omni-7B: trung bình 3 lượt.

| Omni-7B, EW-F | MER25 | MER26 | OV | EmoS | TB |
|---|---|---|---|---|---|
| θ_self theo từ | 60,47 | 68,25 | 66,63 | 57,48 | 63,21 |
| θ_self theo nhóm | 65,45 | 70,34 | 67,18 | 54,59 | 64,39 |
| **BALANCE** | **67,31** | **73,90** | **70,07** | **60,45** | **67,93** |

TB của MiniCPM-o: 54,44 / 58,68 / **62,14**; Omni-3B: 62,41 / 63,42 / **67,60**. BALANCE hơn ở cả 24 phép so (3 model × 4 tập × 2 cách), hiệu 1,86 đến 11,16, mọi CI 95% loại 0. Lưu ý: θ_self được thiết kế cho F1 micro, không phải EW-F.

## 4. Đánh giá [Đánh giá chuyên môn]

- **C4 đạt**: trong affective computing không thấy bài cùng ý tưởng cốt lõi. Kotte có dùng GoEmotions như một tập kiểm thử của phương pháp tổng quát, không phải bài về cảm xúc.
- **Điểm mới còn đứng vững:** (a) mục tiêu F của precision và recall trung bình theo mẫu, đúng dạng EW-F, với luật tối ưu chính xác và cận của tỉ lệ cố định; (b) chấm cả tập trên các nhóm cảm xúc thay vì cắt ngưỡng từng từ; (c) nghiên cứu thực nghiệm trên OV-MER với 4 benchmark.
- **Không được nói là mới:** ghép tốt hơn chọn (nói chung); ghép tập không cần nhãn; Clip-F; việc tuyến tính hóa. Chiều "đủ" của MĐ 1 là điều kiện tối ưu bậc nhất chuẩn của hàm lõm; phần riêng của bài là λ = (p̄/r̄)² cho EW-F và MĐ 2.
- **Mật độ nhãn:** Kotte đã cho thấy ngưỡng tối ưu phụ thuộc số nhãn vàng (F1 micro). Phần của mình: đo trên các benchmark cảm xúc, thí nghiệm làm thưa, và cho thấy mẫu không dự đoán được mật độ. Phải nhắc họ ở §5.4.
- **Quy định ARR** (`acl-org/aclrollingreview`, `cfp.md` dòng 133): bài xuất hiện dưới 3 tháng trước hạn nộp là đồng thời, không bắt buộc so sánh thực nghiệm. Kotte (08/12/2026) thuộc diện này. ASC (2024) và Raina & Gales (2023) **không** thuộc diện này, nên thiếu trích dẫn là lỗi thật.

## 5. Truy vấn (2026-12-22)

- **arXiv API**, 14 truy vấn trên abstract: "expected precision" ∧ "expected recall" (0); Kulczynski (0); "sum of precision and recall" (0); emotion ∧ "minimum Bayes risk" (1); set-valued ∧ language models ∧ samples (8); self-consistency ∧ precision ∧ recall ∧ language model (7); "minimum Bayes risk" ∧ set (35); corpus-level ∧ F1 ∧ decoding (0); open-vocabulary ∧ emotion (18, mới nhất 15/09); multimodal emotion recognition ∧ sampling (30); "number of labels" ∧ emotion (8); multi-label ∧ self-consistency (2); F-measure ∧ harmonic ∧ arithmetic mean (0); non-decomposable ∧ test set (0).
- **OpenAlex**: từ khóa OV-MER/MER2026 × decoding/voting/ensemble từ 2026 (40/93 mới nhất); open-vocabulary × emotion từ 15/11 (3/3); emotion × self-consistency × LLM × multi-label (30/36); ngữ nghĩa: ghép nhiều mẫu thành tập (25), F của P, R trung bình (25), mật độ nhãn (20); "arithmetic mean of precision and recall"/"expected precision" ∧ "expected recall" (3/3).
- **Snowball tiến**: ASC (17/17, tìm ra Kotte); Raina & Gales (7/7); sáu bài OV-MER gốc (OV-MER, AffectGPT, AffectGPT-RL, Agent-MER, MER2026, MultiMER) từ 01/11/2026 (50/74 mới nhất, xem tiêu đề).
- **WebSearch**: 3 truy vấn.

**Chưa kiểm được:** full text MAGIC-MER, ZeroES, DCPM-OVMER (user quyết bỏ qua; ACM chặn), Berger & Guda 2020 (closed access; F của macro precision/recall, miền khác). Vì DCPM-OVMER có khâu chọn tập theo EW-F, bài không được claim "đầu tiên hướng theo EW-F".

## 6. Đề xuất sửa bài (chưa áp dụng)

**Related Work, đoạn "Inference-Time Aggregation":**

```latex
\paragraph{Inference-Time Aggregation.}
Methods that sample a language model repeatedly often return one of the samples: the most frequent answer \citep{wang2023selfconsistency}, the one an LLM judges most consistent \citep{chen2023usc}, a central one \citep{choi2026modex}, or, in MBR decoding, the one with the highest expected utility \citep{freitag2022mbr,vamvas2024linear,kamigaito2025diversity,ichihara2025mbrtheory,eikema2025structure}. Others combine parts of several samples, such as facts and list items \citep{thirukovalluru2024atomic}, translation hypotheses \citep{vernikos2024combine}, numerical estimates \citep{chuang2025woc}, or edits in grammatical error correction, chosen by votes \citep{goto2026edit} or by their expected F-score \citep{raina2023mbrgec}. In concurrent work, \citet{kotte2026frequencies} derives a label-free threshold on sample frequencies for the micro-averaged F1 of set-valued outputs. EW-F instead averages precision and recall over clips and compares groups of emotions, so \balance{} scores whole sets rather than thresholding single words.
```

**§3.3**, câu về tuyến tính hóa: thêm `\citep{narasimhan2015multiclass}` cạnh Koyejo và Schultheis.
**§3.5**, câu về Clip-F: `and \textsc{Clip-F}, an analogue of the edit-level search of \citet{raina2023mbrgec}, returns the subset of sampled words with the highest $\bar F_i$.`
**§5.4**, cuối đoạn "what the answers reveal": `For micro-averaged F1, \citet{kotte2026frequencies} likewise finds that the best threshold depends on the number of reference items.`
**Bảng 2** (tùy chọn): thêm dòng θ_self theo từ và theo nhóm, nhãn "concurrent".

```bibtex
@inproceedings{thirukovalluru2024atomic, title={Atomic Self-Consistency for Better Long Form Generations}, author={Thirukovalluru, Raghuveer and Huang, Yukun and Dhingra, Bhuwan}, booktitle={Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing}, pages={12681--12694}, year={2024}, publisher={Association for Computational Linguistics}, url={https://aclanthology.org/2024.emnlp-main.706/}}
@inproceedings{raina2023mbrgec, title={Minimum {B}ayes' Risk Decoding for System Combination of Grammatical Error Correction Systems}, author={Raina, Vyas and Gales, Mark}, booktitle={Proceedings of the 13th International Joint Conference on Natural Language Processing and the 3rd Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 2: Short Papers)}, pages={105--112}, year={2023}, publisher={Association for Computational Linguistics}, url={https://aclanthology.org/2023.ijcnlp-short.12/}}
@inproceedings{goto2026edit, title={Edit-level Majority Voting Mitigates Over-Correction in {LLM}-based Grammatical Error Correction}, author={Goto, Takumi and Sakai, Yusuke and Watanabe, Taro}, booktitle={Proceedings of the 21st Workshop on Innovative Use of {NLP} for Building Educational Applications (BEA 2026)}, pages={899--913}, year={2026}, publisher={Association for Computational Linguistics}, url={https://aclanthology.org/2026.bea-1.60/}}
@article{kotte2026frequencies, title={Sample Frequencies Are Not Probabilities: Label-Free Thresholds for Set-Valued Self-Consistency}, author={Kotte, Varun}, journal={arXiv preprint arXiv:2612.13423}, year={2026}}
@inproceedings{narasimhan2015multiclass, title={Consistent Multiclass Algorithms for Complex Performance Measures}, author={Narasimhan, Harikrishna and Ramaswamy, Harish G. and Saha, Aadirupa and Agarwal, Shivani}, booktitle={Proceedings of the 32nd International Conference on Machine Learning}, year={2015}, url={https://proceedings.mlr.press/v37/narasimhanb15.html}}
```

## Cập nhật 2026-12-24: đã đọc toàn văn DCPM-OVMER (Wan et al., MRAC 2026)

- **Kịch bản đã xảy ra:** họ tuyến tính hóa EW-F và dùng trọng số chung cho mọi clip, đúng dạng luật ở Mệnh đề 1 (kiểm số: hệ số trùng nhau tới 1e-10). Trọng số bằng nhau cũng là một lựa chọn trong hệ của họ.
- **Còn khác:** (1) họ huấn luyện mạng trên nhãn và chọn hệ số recall, kiểu trọng số, trần số nhãn trên dữ liệu có nhãn; BALANCE không huấn luyện, không nhãn; (2) bằng chứng của họ là điểm của 253 từ cố định, của mình là câu trả lời tự do; (3) họ không chứng minh khi nào luật này tối ưu và không chặn được phần mất do trọng số; (4) họ không tách phần do metric với phần do bằng chứng.
- **Trên cùng bằng chứng,** luật chọn của họ trùng với BALANCE (λ chọn bằng nhãn) khi coi các nhóm độc lập: EW-F lệch tối đa 0,23 điểm (lượt 1, sáu trường hợp).
- **Quy định ARR** (cfp.md): bài đăng dưới 3 tháng trước hạn nộp được coi là đồng thời, không bắt buộc so sánh chi tiết. Bài đăng 10/11/2026 → đồng thời nếu nộp trước 10/02/2027.
- **Không được nói:** "existing decoders" chung chung chỉ dùng ngưỡng hoặc F từng clip (phải là "existing label-free decoders"); "đầu tiên đưa cách tổng hợp của EW-F vào khâu giải mã".
- **Verdict C4: đạt, trùng một phần với bài đồng thời.** Phần mới còn lại: thiết lập không nhãn, chứng minh và cận, phân tích metric so với bằng chứng.
