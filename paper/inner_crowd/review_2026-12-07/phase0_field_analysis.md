# Field Analysis Report (Phase 0) — snapshot `review_v1` (commit f78fbe6, 2026-12-07)

## Paper Basic Information
- **Title**: Wisdom of the Inner Crowd: When Constructing Label Sets Beats Selecting Answers in Open-Vocabulary Emotion Recognition
- **Abstract length**: 205 từ
- **Full text length**: khoảng 7.200 từ (gồm phụ lục, theo `pdftotext`), 10 trang (phần chính kết thúc trang 7)
- **Number of references**: 29

## Field Analysis

| Dimension | Analysis Result |
|---|---|
| Primary Discipline | NLP / multimodal machine learning: open-vocabulary multimodal emotion recognition (OV-MER) với MLLM |
| Secondary Disciplines | Decoding / inference-time aggregation cho LLM (MBR, self-consistency); statistical decision theory cho set-valued prediction (tối ưu F-measure kỳ vọng); evaluation methodology (độ tin cậy của metric và benchmark) |
| Research Paradigm | Quantitative Research |
| Methodology Type | Experimental (so sánh decoder trên các benchmark có sẵn, có đăng ký trước) + Statistical Modeling / Machine Learning |
| Target Journal Tier | Tác giả xác nhận: ACL 2027 qua ARR, track: none given, article type: long paper (8 trang). Không có Target Criteria Brief → `criteria_binding_unavailable` cho tiêu chí riêng của venue |
| Paper Maturity | Pre-submission: cấu trúc đủ, số liệu đầy đủ cho 3B; còn ô [pending] (USC, Omni-7B) và Hình 2 dùng dữ liệu placeholder |

## Target Journal
ACL 2027 via ARR; track: none given; article type: long paper.

## Coverage

| Part | Status |
|---|---|
| Abstract, §1 Introduction, §2 Related Work, §3 Task and Metric, §4 Set-Valued Decisions from an Inner Crowd, §5 Experimental Setup, §6 Results, §7 Why Construction Helps, §8 RQ3, §9 Conclusion, Limitations | read (text layer + LaTeX source) |
| Figure 1 (teaser chart, trang 1) | read (render PNG) |
| Figure 2 (pipeline + case study, trang 2) | not readable as intended: bản build dùng dữ liệu **placeholder** (ô xám thay frame, chữ giả). Bố cục đọc được, nội dung case study thật không có trong bản này |
| Figure 3 (RQ3 density, trang 7) | read (text layer + script `fig_density.py`) |
| Table 1 (main results), Table 2 (published systems + cost), Table 3 (RQ2), Table 4 (gap decomposition) | read |
| Appendix A–F (Algorithm, Data, Pre-registered decisions, crowd-size table, Ablations, clip choice) | read |
| Embedded images khác | none |

Yêu cầu với user: Hình 2 bản thật chỉ có trong PDF nộp bài. Nếu muốn reviewer đánh giá nội dung case study, cần cung cấp bản PDF có dữ liệu thật (chỉ dùng cục bộ, không commit). Nếu không, các reviewer chỉ đánh giá bố cục và caption của Hình 2.

Ghi chú: các ô **[pending]** (USC-text, USC-self, Omni-7B ở Bảng 1–2, abstract, intro) là phần chưa có số, không phải phần không đọc được; reviewer coi đó là kết quả chưa nộp.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1
**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Area Chair của ACL 2027 (ARR), mảng Sentiment Analysis, Stylistic Analysis and Argument Mining / Multimodality; từng làm AC cho các bài về đánh giá MLLM và affective NLP.
**Review Focus**:
  1. Kiểm tra đóng góp có được trình bày như một đóng góp NLP tổng quát (giải mã tập nhãn từ nhiều mẫu) hay bị coi là mẹo riêng cho OV-MER [§1, danh sách đóng góp; §2].
  2. Kiểm tra vị trí so với hệ thống đã công bố (AffectGPT, AffectGPT-RL, MER-R1) có công bằng và đúng protocol [Bảng 2; Hình 1] [unverified].
  3. Kiểm tra bài có vừa 8 trang, phần chính tự đứng được không cần phụ lục, và mức độ sẵn sàng khi còn ô [pending] [Abstract; Bảng 1–2].
**Will particularly care about**: Thông điệp chính có đủ rộng với độc giả ACL ngoài cộng đồng MER, và kết luận có phụ thuộc vào số chưa có (7B, USC) hay không.
**Possible blind spots**: Chi tiết thống kê của bootstrap và đăng ký trước.

### Reviewer Configuration Card #2
**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Nhà nghiên cứu về phương pháp đánh giá trong NLP, chuyên paired bootstrap, kiểm định đăng ký trước và thiết kế so sánh decoder ở inference time (MBR, self-consistency).
**Review Focus**:
  1. Kiểm tra cách tách dev/test, việc chọn cấu hình trên dev và khóa trước khi chấm test [§5; Appendix C].
  2. Kiểm tra paired bootstrap, khoảng tin cậy và số lần chạy (một lượt sinh mẫu, không nhiều seed) có đủ để đỡ các chênh lệch 1–2 điểm [§6, Bảng 1, Bảng 3].
  3. Kiểm tra chỉ số S − S_perm (định nghĩa, 20 hoán vị) và cách diễn giải phần điểm không phụ thuộc input [§3; Bảng 1; §6].
  4. Kiểm tra baseline có cùng điều kiện (cùng 16 mẫu, cùng extractor, MBR có greedy) và USC có được cài đặt trung thực [§4.2; §5 Baselines].
**Will particularly care about**: Các claim "toàn bộ phần hơn nằm ở clip mới" và "tìm kiếm không phải nút thắt" có dựa trên phép đo đủ power hay không.
**Possible blind spots**: Bối cảnh văn liệu MER và tính hợp lý về mặt cảm xúc học của emotion wheel.

### Reviewer Configuration Card #3
**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Nhà nghiên cứu multimodal emotion recognition, quen chuỗi MER challenge, OV-MER, AffectGPT và các metric dựa trên emotion wheel.
**Review Focus**:
  1. Kiểm tra mô tả metric EW-F (5 wheel, level-1, P/R tính trên corpus) khớp với code chính thức và với cách các bài trước báo cáo [§3, Eq. 1].
  2. Kiểm tra độ phủ văn liệu OV-MER 2024–2026 (huấn luyện RL, agent, ensemble, benchmark prompting) và các phát biểu về từng bài [§2].
  3. Kiểm tra ba tập dữ liệu (MER2025-FG dev, OV-MERD+, EmoS-MELD-2): nguồn nhãn, độ dày nhãn, rò rỉ và cách dựng EmoS-MELD-2 [§5 Data; Appendix B].
  4. Stakeholder: kiểm tra bài giả định ai hưởng lợi (người dùng hệ thống OV-MER, nhóm có ít compute) và ai chịu chi phí hay bị bỏ ngoài (người được nhận diện cảm xúc, các ngôn ngữ và văn hóa ngoài tiếng Anh/Trung trong dữ liệu) [§1; Limitations].
**Will particularly care about**: Việc so điểm với hệ thống đã huấn luyện có cùng protocol (độ phân giải, prompt, extractor), và EmoS-MELD-2 có phải là một benchmark OV-MER hợp lệ.
**Possible blind spots**: Lý thuyết ra quyết định cho F-measure.

### Reviewer Configuration Card #4
**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Nhà nghiên cứu statistical learning theory, chuyên Bayes-optimal prediction cho multi-label và set-valued output dưới F-measure (plug-in rules, EUM vs DTA).
**Review Focus**:
  1. Kiểm tra Proposition về quan hệ bao hàm giữa không gian chọn và không gian dựng, và mức độ nó dự đoán được kết quả RQ2 [§4.2].
  2. Kiểm tra liên hệ giữa utility theo clip R̂ và metric tỉ số trên corpus EW-F, và cách giải thích RQ3 bằng độ dày tham chiếu [§4.3; §8; Hình 3].
  3. Kiểm tra định vị so với văn liệu tối ưu F-measure (Jansche 2007; Ye et al. 2012; Dembczyński et al. 2011; Waegeman et al. 2014) [§2, đoạn thứ ba].
**Will particularly care about**: CONSTRUCT có thực chất là quy tắc plug-in đã biết, và phần mới có nằm ở utility theo nhóm cảm xúc và phân tích thực nghiệm hay không.
**Possible blind spots**: Chi tiết thực thi pipeline MLLM, chi phí GPU.

## Stakeholder Coverage

Seat: Card #3 (Peer Reviewer 2), Review Focus item 4
Check: Kiểm tra bài giả định ai hưởng lợi, ai chịu chi phí và ai bị bỏ ngoài khi triển khai OV-MER không huấn luyện, dựa trên §1 và Limitations.
Competence basis: Chuyên môn MER và dữ liệu MER challenge (nguồn dữ liệu, ngôn ngữ, cách gán nhãn) cho phép đánh giá phạm vi người và bối cảnh mà benchmark đại diện.

## Review Strategy Recommendations
- Bài vừa là phương pháp (CONSTRUCT) vừa là phân tích/đánh giá (RQ1–RQ3, S − S_perm). Card #2 và #4 có thể căng nhau: #2 hỏi về độ vững thống kê, #4 hỏi phần nào đã biết về mặt lý thuyết.
- Các ô [pending] và Hình 2 placeholder: reviewer nên đánh giá trên phần đã có và ghi rõ claim nào phụ thuộc kết quả chưa có.
- Bài có nhiều kết quả âm đã đăng ký trước (H4, T9v); Devil's Advocate nên kiểm tra việc trình bày chúng có cân bằng không.
