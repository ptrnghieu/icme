contract_role: eic
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "Localised clarity problems such as undefined symbols or acronyms"

### D6: venue_fit_and_contribution
score: block
block_class: repairable
trigger: "its significance to the readership is not established by the evidence presented"

## Review Body

criteria_binding_unavailable

Danh tính: Area Chair ACL 2027 (ARR), area sentiment analysis / multimodality. Không có Target Criteria Brief, nên mọi nhận xét về độ hợp venue dưới đây là đánh giá chuyên môn về originality và significance, không phải đối chiếu với tiêu chí chính thức của venue.

Tóm tắt: Bài đề xuất CONSTRUCT, một quy tắc quyết định không huấn luyện, dựng tập nhãn từ 16 câu trả lời lấy mẫu của một MLLM đông cứng bằng cách tối đa EW-F kỳ vọng ở cấp nhóm cảm xúc, so với GREEDY và các quy tắc chọn mẫu (MBR, TOPK, VOTE; USC còn pending) trên ba tập OV-MER. Bài viết gọn, có đăng ký trước và tự kiểm soát phần điểm không phụ thuộc input, điều hiếm thấy trong mảng này. Tuy vậy, chính kiểm soát đó cho thấy phần hơn MBR (thông điệp ở tiêu đề) nằm ở phần điểm không phụ thuộc input; so sánh với AffectGPT-RL ở Hình 1 không cùng protocol; baseline chọn mẫu mạnh nhất (USC) và backbone thứ hai chưa có; và cơ chế là quy tắc plug-in F-measure đã biết. Với trạng thái hiện tại, significance của đóng góp "construct beats select" chưa được bằng chứng xác lập. Tín hiệu sơ bộ của tôi: Major Revision (sửa được bằng kết quả còn thiếu cộng với đóng khung lại đóng góp).

### S1: Đăng ký trước và báo cáo cả kết quả âm
Bảng 6 liệt kê các quyết định đăng ký trước khi đọc nhãn test, mỗi quyết định chấm một lần, kể cả hai giả thuyết trượt (H4, T9v) và dự đoán định lượng về chiều đảo theo độ dày nhãn (H3, dự đoán khoảng −3, đo được −4,03). Với ACL, đây là điểm cộng rõ về độ tin cậy, khác hẳn thói quen chọn checkpoint theo test của mảng OV-MER.
- **Evidence Anchor**: table: Table 6 (Appendix C, pre-registered decisions and outcomes)

### S2: Kiểm soát phần điểm không phụ thuộc input là đóng góp đánh giá có ích cho cộng đồng
Bài chỉ ra rằng một tập nhãn cố định đã vượt phần lớn MLLM đã công bố, rồi báo S − S_perm cạnh EW-F. Đây là phát hiện có thể thay đổi cách cộng đồng OV-MER báo cáo kết quả.
- **Evidence Anchor**: text: §4.1 Evaluation "a fixed set of common emotions reaches 48.93 on OV-MERD+, more than 15 of the 19 MLLM rows"

### S3: Định vị đúng với văn liệu tối ưu F-measure
Related work không giả vờ phát minh quy tắc quyết định: bài nối CONSTRUCT với GFM / ước lượng từ mẫu (Dembczyński et al. 2011; Waegeman et al. 2014) và nêu rõ chỗ khác (phân phối từ MLLM, nhãn mở, utility theo nhóm), cùng với độ lệch giữa F theo instance và F trên corpus.
- **Evidence Anchor**: text: §2 "these quantities can be estimated by counting over label sets sampled from a model"

### S4: Phân tích RQ2 gắn phần lợi với không gian quyết định một cách sạch sẽ
Tách clip "novel" (tập dựng không trùng mẫu nào ở cấp nhóm) bằng tiêu chí không dùng nhãn; phần hơn MBR dồn hết vào nhóm này và bằng 0 ở nhóm còn lại trên cả ba tập. Đây là kiểm định trực tiếp hệ quả của Proposition, không chỉ là ablation.
- **Evidence Anchor**: table: Table 3 (CONSTRUCT − MBR on novel vs other clips)

### S5: Cấu trúc theo RQ, tiêu đề tiểu mục viết thành kết luận, vừa 8 trang
Phần chính kết thúc ở cột trái trang 8; các tiểu mục §4.3–§5 có tiêu đề dạng kết luận, giúp AC đọc nhanh. Phương pháp tái dựng được từ Eq. 2 và Algorithm 1.
- **Evidence Anchor**: text: §4.3 "RQ1: The crowd agrees on groups, not on words."

### W1: Phần hơn chọn mẫu (thông điệp ở tiêu đề) nằm ở phần điểm không phụ thuộc input
Tiêu đề và Conclusion nói dựng tập là "the right use of that crowd", nhưng theo kiểm soát hoán vị của chính bài, S − S_perm của CONSTRUCT bằng MBR trong ±0,31 trên cả ba tập, tức 1,0–1,9 điểm hơn MBR là phần mà một phép hoán vị dự đoán giữa các clip vẫn giữ. Trên OV-MERD+ (tập dùng cho so sánh với AffectGPT-RL), phần phụ thuộc input chỉ tăng 0,37 so với GREEDY dù EW-F tăng 5,49. Như vậy bằng chứng hiện có cho thấy CONSTRUCT khai thác tốt hơn thiên lệch độ phủ của EW-F, chưa cho thấy nhận diện cảm xúc tốt hơn. Bài trung thực nêu điều này trong §4.2 và Limitations, nhưng abstract, tiêu đề, Hình 1 và Conclusion vẫn đóng khung như một cải thiện nhận diện. Đây là vấn đề significance cho người đọc ACL.
- **Severity**: Major
- **Evidence Anchor**: text: §4.2 "Most of the gain is in the input-independent part of the score."
- **Confidence**: 4 — đã đối chiếu từng số S − S_perm trong Bảng 1 với câu trong §4.2
- **Sửa**: (a) Đưa S − S_perm (hoặc một metric phạt độ phủ không phụ thuộc input) vào abstract và Bảng 2 cùng EW-F; (b) hoặc chứng minh phần phụ thuộc input tăng bằng một biến thể utility có trừ phần nền (ví dụ trừ tần suất nhóm trên corpus), hoặc (c) đóng khung lại bài thành bài phân tích/đánh giá: "set decoding tối đa metric, và phần lợi đó cho thấy gì về EW-F", với CONSTRUCT là công cụ phân tích, không phải phương pháp nhận diện tốt hơn.

### W2: Định vị so với AffectGPT-RL ở Hình 1 và abstract không cùng protocol
Hình 1 (teaser) và abstract đặt một pipeline Qwen2.5-Omni-3B đông cứng, chấm bằng extractor và scorer tái hiện, cạnh số đã công bố của AffectGPT-RL với backbone, dữ liệu huấn luyện và cách chạy khác. Khoảng cách 0,4 phụ thuộc vào việc chọn 68,05 (bảng chính) thay vì 68,39 (bảng ablation của cùng bài; khi đó là 0,74). Không có S − S_perm cho AffectGPT-RL, nên không biết hai hệ thống có cùng tỉ lệ điểm không phụ thuộc input hay không (xem W1). Thông điệp "a frozen 3B MLLM approaches an RL-trained model" vì thế chưa được xác lập.
- **Severity**: Major
- **Evidence Anchor**: text: Table 2 caption "the systems use different backbones and training data"
- **Confidence**: 4 — đọc Bảng 2, chú thích Hình 1 và mục Limitations về 68,05/68,39
- **Sửa**: Phương án tối thiểu: hạ so sánh này khỏi tiêu đề Hình 1 và câu chính của abstract, thay bằng so sánh cùng protocol (GREEDY / MBR / CONSTRUCT cùng backbone). Phương án mạnh hơn: chạy checkpoint AffectGPT(-RL) công khai (nếu có) qua cùng extractor và scorer, báo cả EW-F và S − S_perm; hoặc áp CONSTRUCT lên mẫu của chính AffectGPT để chứng minh tính bổ trợ với huấn luyện.

### W3: Baseline chọn mẫu mạnh nhất và backbone thứ hai còn pending
Bài tự dẫn USC là chiến lược prompting tổng hợp tốt nhất trong một benchmark OV-MER gần đây, nhưng mọi ô USC-text, USC-self và toàn bộ khối Qwen2.5-Omni-7B đều là [pending]. Vì thế claim "construct beats select" hiện chỉ dựa vào MBR trên một backbone 3B. Các dấu [pending] cũng lan sang abstract, danh sách đóng góp, Limitations và Bảng 6 (D1–D4), nên bản thảo ở dạng hiện tại không nộp được.
- **Severity**: Major
- **Evidence Anchor**: table: Table 1, rows USC-text, USC-self and the Qwen2.5-Omni-7B block, all marked [pending]
- **Confidence**: 5 — các ô trống thấy trực tiếp trên trang 6
- **Sửa**: Hoàn tất USC (cả hai biến thể) và Omni-7B theo đăng ký trước; nếu USC-self ngang hoặc hơn CONSTRUCT ở phần phụ thuộc input thì phải nói thẳng trong abstract. Xóa mọi dấu [pending] khỏi abstract và đóng góp trước khi nộp ARR.

### W4: Novelty phương pháp mỏng với người đọc ACL ngoài OV-MER
Bài tự nhận CONSTRUCT là một quy tắc plug-in tối đa F kỳ vọng ước lượng từ mẫu; dựng output mới từ nhiều giả thuyết cũng đã có (QE-fusion). Phần mới nằm ở utility theo nhóm cảm xúc và ở phân tích, nhưng đóng góp số 1 vẫn được gắn nhãn "(Method)" và toàn bộ thực nghiệm chỉ trên OV-MER với một họ metric (EW-F). Bài không cho thấy bài học "construct vs select" đúng ngoài một metric cụ thể, nên người đọc ACL ngoài MER khó dùng lại.
- **Severity**: Major
- **Evidence Anchor**: text: §2 "is such a plug-in rule, with three differences: the distribution is the answer sets of a frozen MLLM"
- **Confidence**: 4 — đối chiếu đoạn related work thứ ba với danh sách đóng góp ở §1
- **Sửa**: Tối thiểu: đổi loại đóng góp chính thành Analysis/Evaluation (decision space, groups vs words, đảo chiều theo độ dày, S − S_perm), coi CONSTRUCT là quy tắc tham chiếu. Mạnh hơn: thêm một task tập nhãn thứ hai ngoài OV-MER (ví dụ phân loại cảm xúc đa nhãn trên văn bản bằng LLM lấy mẫu, chấm bằng F-measure) để chứng minh độ rộng.

### W5: Tên nội bộ và mã đăng ký trước làm khó đọc
Văn bản và phụ lục dùng nhiều tên nội bộ không được định nghĩa đầy đủ trong phần chính: U2m3, M, VF, CD(β̂), U0 (tiêu đề Algorithm 1), và các mã R1, H3, H4, T9v, D1–D6 trong Bảng 6. Người đọc phải đoán "m3" và "CD" nghĩa là gì.
- **Severity**: Minor
- **Evidence Anchor**: text: §4.4 "scoring candidate sets against the union of three answers (U2m3), which favours recall"
- **Confidence**: 4 — rà toàn bộ §4.4, Bảng 6 và Algorithm 1
- **Sửa**: Đổi sang tên mô tả (ví dụ "recall-tuned decoder", "β calibrated on 20 target clips"), định nghĩa mỗi biến thể một lần ở §4.4, và thay mã đăng ký trước trong Bảng 6 bằng mô tả ngắn của giả thuyết.

### W6: Bảng ablation và bảng chính không có khoảng tin cậy
Bảng 1 và Bảng 4 chỉ có điểm, trong khi văn bản trích CI cho một số so sánh; nhiều chênh lệch trong Bảng 4 ở mức 0,0x điểm, người đọc không phân biệt được cái nào có nghĩa. Bảng 1 in đậm MBR ở cột S − S_perm mà chú thích không giải thích quy ước in đậm.
- **Severity**: Minor
- **Evidence Anchor**: table: Table 4 (ablations, point estimates only)
- **Confidence**: 4 — đối chiếu Bảng 4 với các CI trích trong §5
- **Sửa**: Thêm CI bootstrap ghép cặp (hoặc ký hiệu cho CI loại trừ 0) cho hiệu so với CONSTRUCT ở Bảng 4 và hiệu so với MBR ở Bảng 1; nêu quy ước in đậm trong chú thích.

### W7: Khuyến nghị cho cộng đồng bị chôn, §5 trộn ablation với phân tích
Đoạn "Recommendations" (đóng góp có giá trị thực hành nhất cho người đọc ACL) nằm cuối §4.4 và không xuất hiện trong abstract hay danh sách đóng góp. §5 "Ablation Study" chứa phân tích khoảng cách tới oracle và "How good would the evidence have to be?" (Bảng 5), vốn là phân tích, không phải ablation.
- **Severity**: Minor
- **Evidence Anchor**: text: §4.4 "Recommendations. OV-MER results should state the number of words per reference"
- **Confidence**: 3 — đánh giá về bố cục, dựa trên thói quen trình bày của bài ACL long
- **Sửa**: Đưa khuyến nghị vào đóng góp thứ ba và câu cuối abstract; tách Bảng 5 và hai đoạn liên quan thành tiểu mục phân tích riêng (ví dụ §4.5 "Where the remaining gap lies").

### W8: Dải số trong abstract gộp cả tập dev
Abstract nói cải thiện "on three OV-MER benchmarks" từ 5,2 đến 13,3 điểm so với greedy, nhưng 13,3 là MER2025-FG, tập dev đã dùng để chọn cấu hình lấy mẫu (Limitations). Trên hai tập test, mức tăng là 5,2–5,5.
- **Severity**: Minor
- **Evidence Anchor**: text: Abstract "with a frozen 3B MLLM and 16 sampled answers improves over greedy decoding by 5.2"
- **Confidence**: 5 — đối chiếu abstract với Bảng 1 và §4.1
- **Sửa**: Báo riêng số trên hai tập test trong abstract và danh sách đóng góp; nếu giữ dev thì ghi rõ là dev.

### W9: Cơ sở cho phép hiển thị frame MER trong Hình 2 chưa được nêu
Phụ lục B ghi điều khoản MER cấm phân phối lại, trong khi Hình 2 (bản nộp) dùng frame và phụ đề thật của một clip OV-MERD+ có người thật. Bài không nêu điều khoản nào cho phép hiển thị, cũng không nêu vấn đề đồng thuận của người trong clip; Responsible NLP checklist của ARR sẽ hỏi điều này.
- **Severity**: Minor
- **Evidence Anchor**: text: Limitations "The clip shown in Figure 2 is used with the frames and words needed to illustrate the method."
- **Confidence**: 3 — chỉ đọc được placeholder của Hình 2 trong bản build này; không đọc được văn bản license MER
- **Sửa**: Trích dẫn điều khoản hoặc tiền lệ cho phép hiển thị, làm mờ khuôn mặt, hoặc dùng clip từ một tập mà điều khoản cho phép hiển thị, và ghi rõ điều khoản đó trong bài.
