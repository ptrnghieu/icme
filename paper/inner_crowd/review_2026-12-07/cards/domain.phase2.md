contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: block
trigger: "a closely related prior method is omitted or misdescribed so that the novelty claim is overstated"
block_class: repairable

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

Người chấm: Peer Reviewer 2 (Domain), Card #3: nhà nghiên cứu multimodal emotion recognition, quen chuỗi MER challenge, OV-MER, AffectGPT và metric emotion wheel. Calibration status: `NOT_CALIBRATED`. Confidence tổng: 4/5 (OV-MER và evaluation là chuyên môn chính; phần lý thuyết F-measure là vùng lân cận).

**Tóm tắt.** Bài đề xuất CONSTRUCT: từ 16 câu trả lời lấy mẫu của một MLLM đông cứng (Qwen2.5-Omni-3B), dựng một tập nhãn mới bằng cách tối đa EW-F kỳ vọng tính ở cấp nhóm cảm xúc, thay vì chọn một câu trả lời (MBR, USC). Kết quả: hơn GREEDY 5,2–13,3 và hơn MBR 1,0–1,9 EW-F trên ba tập, kém AffectGPT-RL 0,4 trên OV-MERD+. Về độ chính xác chuyên môn, phần định nghĩa metric và phần nối với lý thuyết F-measure làm tốt. Vấn đề nằm ở cách bài định vị so với các công trình OV-MER trước và cách so với hệ thống đã công bố. (1) Khung "chọn so với dựng" bỏ qua việc các hệ thống OV-MER trước đã dựng tập nhãn bằng bỏ phiếu qua nhiều lần chạy hoặc nhiều model. (2) Bảng 2 và Hình 1 bỏ MER-R1, hệ thống RL đã công bố mạnh nhất trên OV-MERD+, dù bài có trích dẫn MER-R1. (3) Protocol so sánh với số đã công bố không được ghi. (4) EmoS-MELD-2 chưa được chứng minh là tập OV-MER hợp lệ. (5) Baseline USC, chiến lược training-free mạnh nhất mà chính bài dẫn, vẫn còn [pending]. Tất cả đều sửa được nên tôi chấm D2 là block loại repairable. Lý do chấm block chứ không phải warn: khung novelty ở tiêu đề, abstract và kết luận dựa trên một mô tả lĩnh vực không đúng với các phương pháp OV-MER gần nhất, và con số headline bỏ qua đối thủ cùng họ backbone.

**Reference date:** `unknown`. Bản PDF chỉ ghi "Anonymous ACL submission", không ghi ngày phiên bản. Coverage date là ngày review, 2026-12-07.

### S1: Metric EW-F được định nghĩa chính xác, và chỗ lệch giữa per-clip với corpus-level được chỉ ra
Eq. 1 tính precision và recall trung bình trên corpus cho từng wheel rồi mới lấy F, sau đó lấy trung bình 5 wheel; các quy tắc bỏ clip và tập rỗng được ghi rõ. §3.4 chỉ ra rằng R̂ là trung bình của F theo clip, khác với F tính trên trung bình corpus. Đây là điểm ít bài OV-MER nói ra, và nó giải thích được hiện tượng đảo chiều ở §4.4. Hình 3 dùng được cho người mới vào OV-MER.
**Evidence Anchor**: `equation: Eq. 1 — P̄w, R̄w averaged over clips, then F per wheel, mean over 5 wheels`

### S2: Nối OV-MER với văn liệu tối ưu F-measure
Đoạn related work thứ ba đặt CONSTRUCT vào dòng plug-in rule tối đa F kỳ vọng (Jansche; Ye et al.; Dembczyński et al.; Waegeman et al.) và nêu ba chỗ khác biệt: phân phối lấy từ MLLM đông cứng, nhãn mở, utility theo nhóm. Như vậy bài không trình bày lại như phát minh một bài toán vốn đã kinh điển.
**Evidence Anchor**: `text: §2 "Choosing the label set that maximises an expected F-score under a predictive distribution is a classical inference problem"`

### S3: Đối chứng hoán vị chỉ ra phần điểm không phụ thuộc input, và bài tự báo điều bất lợi cho mình
Cột S − Sperm cho thấy phần hơn MBR (1,0–1,9) nằm gần như hết ở phần điểm không phụ thuộc input (chênh ≤ 0,31). Đây là một quan sát có ích cho cộng đồng về giới hạn của EW-F, và bài báo cáo nó thẳng thắn.
**Evidence Anchor**: `table: Table 1 — S−Sperm columns for MBR vs CONSTRUCT on all three sets`

### S4: Dự đoán đăng ký trước về đảo chiều theo độ dày nhãn, báo cả kết quả âm
Bảng 6 liệt kê các quyết định đăng ký trước, có cả những cái trượt (T9v, H4). Dự đoán H3 (U2m3 thấp hơn CONSTRUCT trên EmoS-MELD-2) đứng vững. Đây là bằng chứng có giá trị về việc cấu hình decoder không chuyển được giữa các benchmark OV-MER.
**Evidence Anchor**: `table: Table 6 — H3 −4.03 [−4.85, −3.19] holds; T9v and H4 fail`

### W1: Khung "các decoder hiện có chỉ chọn một câu trả lời" không đúng với các phương pháp OV-MER gần nhất
**Problem**: Abstract, intro và kết luận đặt đóng góp ở phép đối lập dựng tập với chọn câu trả lời. Nhưng chính §2 mô tả Agent-MER là "votes over repeated runs", và MultiMER, ZeroES, MAGIC-MER là "aggregate the outputs of several models". Bỏ phiếu qua nhiều lần chạy là một luật dựng tập trên không gian 2^C mà Proposition ở §3.3 nói tới, không phải luật chọn. Cụ thể, Agent-MER (Eq. 3, "self-consistent voting") giữ những nhãn xuất hiện trong ít nhất k trên N lần chạy. MultiMER giữ những từ có điểm phiếu vượt ngưỡng tương đối và kẹp số từ trong khoảng [3, 6]. Như vậy, ý "dựng một tập không trùng câu trả lời nào" đã có trong OV-MER. Phần mới thật sự là mục tiêu EW-F kỳ vọng tính ở cấp nhóm wheel, đối lập với bỏ phiếu theo ngưỡng tần suất trên từ khớp chính xác. Baseline VOTE (ngưỡng cố định N/2, kết quả tệ nhất) không được gắn với Agent-MER và không có k chỉnh trên dev. Vì vậy hiện bài chưa cho thấy CONSTRUCT hơn phiên bản dựng tập mạnh nhất đã có trong lĩnh vực.
**Evidence Anchor**: `text: Abstract "existing decoders select one"`
**Why it matters**: Tiêu đề ("Constructing Label Sets Beats Selecting Answers") và câu kết luận "the right use of that crowd is to construct a new set rather than to select one answer" đều dựa trên khung này. Reviewer quen OV-MER sẽ coi đây là overclaim novelty.
**Suggestion**: Sửa abstract, intro và kết luận để đối lập ba họ: chọn (MBR, USC), dựng theo ngưỡng tần suất (Agent-MER, MultiMER) và dựng theo utility kỳ vọng ở cấp nhóm (CONSTRUCT). Thêm trên cùng 16 mẫu một baseline k-of-N kiểu Agent-MER với k chỉnh trên dev, và một luật ngưỡng có kẹp số từ kiểu MultiMER. Ghi rõ VOTE là trường hợp k = N/2. Proposition và RQ2 nên được trình bày là so sánh với các luật chọn, không phải với "mọi decoder hiện có".
**Severity**: Major
**Confidence**: 4 — core expertise: OV-MER literature; cơ chế bỏ phiếu của Agent-MER và MultiMER lấy từ bản đọc toàn văn hai bài này

### W2: So sánh với hệ thống huấn luyện bằng RL bỏ MER-R1, hệ thống đã công bố mạnh nhất trên OV-MERD+
**Problem**: Bảng 2 và Hình 1 chỉ có AffectGPT (62,52) và AffectGPT-RL (68,05). Abstract viết "comes within 0.4 points of an RL-trained model". MER-R1 được trích dẫn ở §1 và §2 (Han et al., 2026), và Bảng 1 của MER-R1 (arXiv 2606.27652v1, "under the official benchmark protocol") báo OV-MERD+ F1 70,68. MER-R1 cũng dùng backbone Qwen2.5-Omni, cùng họ với bài này. Bảng đó còn báo AffectGPT-R1 68,39. CONSTRUCT (67,65) vì thế kém hệ thống RL tốt nhất đã công bố 3,03 điểm, không phải 0,4.
**Evidence Anchor**: `table: Table 2 — published rows limited to AffectGPT 62.52 and AffectGPT-RL 68.05`
**Why it matters**: Thông điệp "a frozen model approaches an RL-trained system" ở tiêu đề Hình 1 và mục 4.2 chọn đối thủ có lợi cho bài. Việc MER-R1 là preprint không biện minh được cho việc bỏ nó, vì bài vẫn dùng AffectGPT-R1 (cũng là preprint arXiv) làm trích dẫn chính.
**Suggestion**: Thêm MER-R1 (70,68) và AffectGPT-R1 (68,39) vào Bảng 2 và Hình 1, kèm chú thích về backbone và trạng thái công bố. Đổi headline thành "kém AffectGPT-RL 0,4 và kém MER-R1 3,0, không cần huấn luyện". Nếu muốn loại preprint, áp dụng cùng một quy tắc cho mọi dòng trong bảng.
**Severity**: Major
**Confidence**: 5 — core expertise; tôi đã đối chiếu trực tiếp số trong Bảng 1 của MER-R1 (arXiv PDF v1)

### W3: Protocol so sánh với số đã công bố không được ghi, trong khi khoảng chênh được nhấn mạnh nhỏ hơn mức dao động khi tái lập
**Problem**: §4.1 chỉ ghi model nhận "the video frames, the audio track and the English subtitle". Bài không ghi số frame, độ phân giải, và phụ đề là bản dịch hay bản gốc. Các clip MER vốn từ phim truyền hình tiếng Trung. Bài cũng không ghi AffectGPT và AffectGPT-RL đã dùng phụ đề ngôn ngữ nào, extractor nào và bộ chấm nào. Chú thích Bảng 2 chỉ ghi "the systems use different backbones and training data". Bảng 1 của MER-R1 cho thấy tái lập làm số dịch đi đáng kể: AffectGPT 62,52 → 59,89 và AffectGPT-R1 68,39 → 64,08. Mức dao động 2,6–4,3 điểm này lớn hơn nhiều so với khoảng 0,4 mà bài nêu.
**Evidence Anchor**: `absence: §4.1 Model and sampling and Table 2 caption — expected the subtitle language, frame count and resolution, extractor and scorer used by the compared published systems, and whether they match this pipeline; checked §4.1, Table 2 caption, Limitations, Appendices A–E`
**Why it matters**: Card #3 yêu cầu so sánh với hệ thống huấn luyện phải khớp protocol. Khi protocol không khớp, khoảng 0,4 không phân biệt được với sai khác do protocol.
**Suggestion**: Thêm một đoạn (hoặc phụ lục) ghi protocol của từng dòng trong Bảng 2. Nếu có checkpoint công khai, chấm lại AffectGPT và AffectGPT-RL bằng chính bộ chấm của bài. Nếu không, viết khoảng chênh như một vùng ("trong khoảng dao động khi tái lập") thay vì một con số chính xác. Nêu rõ trong Limitations rằng số được chép lại có độ bất định khi tái lập.
**Severity**: Major
**Confidence**: 4 — core expertise: MER benchmark protocol; số tái lập lấy từ Bảng 1 của MER-R1

### W4: Chưa chứng minh EmoS-MELD-2 là một tập test OV-MER hợp lệ
**Problem**: EmoS-MELD-2 là tập test duy nhất có tham chiếu thưa (1,31 từ/clip), nên mọi kết luận RQ3 về độ dày đều dựa vào nó. Bài không nêu: (a) nhãn EmoS do người gán hay do model sinh rồi người kiểm, theo quy trình nào; (b) EmoS là benchmark "streaming", vậy nhãn theo đoạn được chuyển thành tham chiếu theo clip thế nào; (c) clip thuộc split nào của MELD; (d) bao nhiêu từ tham chiếu của EmoS nằm trong từ vựng V của mapping chính thức. Từ không ánh xạ được sẽ bị bỏ, và clip không có nhóm nào bị bỏ qua trên wheel đó, nên với 1,31 từ/clip tỉ lệ clip bị bỏ có thể lớn. Ngoài ra, tập con được định nghĩa là những clip "that none of our earlier experiments had scored", nên người khác không tái lập được nếu không có danh sách ID.
**Evidence Anchor**: `dataset: EmoS-MELD-2 — label provenance, streaming-to-clip mapping, MELD split and wheel-vocabulary coverage not reported (§4.1, Appendix B)`
**Why it matters**: Nếu tham chiếu EmoS có phân phối nhãn hay quy trình gán khác hẳn OV-MERD+ và MER2025-FG, thì "density" ở §4.4 lẫn với khác biệt về quy trình gán nhãn. Bài thừa nhận "the sets differ in other ways as well" nhưng không mô tả những khác biệt đó. Về mặt dữ liệu, kết luận "tuned decoders do not transfer across label densities" đang dựa trên một điểm duy nhất ở vùng thưa.
**Suggestion**: Mô tả quy trình gán nhãn của EmoS theo bài gốc. Báo tỉ lệ từ tham chiếu nằm trong V và số clip bị bỏ trên mỗi wheel cho cả ba tập. Nêu split MELD, công bố danh sách ID clip và commit đã ghim. Nếu được, thêm một tập OV gán tay thứ tư (ví dụ test set của MER challenge mới hơn) để tách độ dày khỏi quy trình gán nhãn.
**Severity**: Major
**Confidence**: 4 — core expertise: OV-MER datasets; tôi không tự kiểm tra repo EmoS, nên các điểm (a)–(d) là thiếu sót trong bản thảo, không phải khẳng định về EmoS

### W5: Baseline USC, chiến lược training-free mạnh nhất mà bài tự dẫn, chưa có kết quả
**Problem**: §1 viết "USC is also the best composite prompting strategy in a recent OV-MER benchmark", nhưng cả hai dòng USC-text và USC-self trong Bảng 1 đều [pending] trên cả ba tập. Abstract cũng ghi "[pending: 7B and USC]". Như vậy, kết luận "construction beats selection" hiện chỉ dựa trên MBR.
**Evidence Anchor**: `table: Table 1 — USC-text and USC-self rows are [pending] on all three sets`
**Why it matters**: USC là đối thủ được lĩnh vực xác định là mạnh nhất trong họ chọn câu trả lời. Không có USC thì luận điểm ở tiêu đề chưa được kiểm chứng. Thêm nữa, Han et al. (2025) đánh giá trên OV-MERD với metric gộp nhóm riêng, nên cấu hình USC của bài là một bản dựng lại, cần ghi rõ.
**Suggestion**: Điền USC-text và USC-self (và bản 7B) trước khi nộp. Mô tả cấu hình USC (số ứng viên, prompt, cách xử lý câu trả lời quá dài) và chỗ nó khác với Han et al. (2025). Nếu USC có thiên lệch vị trí (luôn chọn câu trả lời đầu), báo tỉ lệ đó.
**Severity**: Major
**Confidence**: 4 — core expertise: OV-MER prompting baselines

### W6: Nhận xét về điểm không phụ thuộc input chưa nêu đủ chi tiết và chưa nối với nhận xét tương tự trước đó
**Problem**: Câu "a fixed set of common emotions reaches 48.93 on OV-MERD+, more than 15 of the 19 MLLM rows" không cho biết tập cố định gồm những từ nào, chọn theo cách nào (từ dev hay từ test), và so với bảng nào của Lian et al. (2025a). MER-R1 (§4, Phụ lục) đã nêu rằng Hitrate "does not penalize over-prediction" và đổi sang F1 cho các tập basic emotion. Bài nên trích dẫn nhận xét đó và nói rõ điểm khác: EW-F có phạt precision nhưng vẫn thưởng việc phủ các nhóm phổ biến.
**Evidence Anchor**: `text: §4.1 "a fixed set of common emotions reaches 48.93 on OV-MERD+"`
**Why it matters**: Khuyến nghị cho cộng đồng ("report S − Sperm next to EW-F") là một đóng góp về đánh giá. Nó cần một baseline hằng số tái lập được và cần ghi công cho những quan sát đã có.
**Suggestion**: Ghi tập hằng số và cách chọn (tốt nhất là chọn trên dev), số bảng của Lian et al. (2025a), và một câu về quan sát của MER-R1 về HIT.
**Severity**: Minor
**Confidence**: 4 — core expertise: OV-MER metrics; tôi đã đọc phát biểu về HIT trong PDF MER-R1

### W7: Cận trên của oracle dựa trên một con số của tập và metric khác
**Problem**: Bài dùng 80,05 / 85,16 (Lian et al., 2025c, Table 2) để nói oracle là cận lỏng trên cả ba tập. Hai số này đo trên OV-MERD, ứng với hai nhánh ngôn ngữ của quy trình trích nhãn, bằng metric của bài OV-MER. Chúng không áp dụng trực tiếp cho MER2025-FG (nhãn gộp từ dự đoán rồi người kiểm) hay EmoS-MELD-2.
**Evidence Anchor**: `text: §5 "re-extracting labels from the same annotated cues reaches only 80.05 and 85.16"`
**Why it matters**: Đây là phần diễn giải khoảng cách 21–32 điểm tới oracle ở Bảng 5. Nếu trích sai phạm vi thì người đọc sẽ hiểu sai mức headroom thật.
**Suggestion**: Ghi rõ hai số này thuộc OV-MERD, nhánh ngôn ngữ nào và metric gì, và nói rằng không có số tương đương cho hai tập kia.
**Severity**: Minor
**Confidence**: 3 — core expertise; chi tiết về Table 2 của OV-MER tôi nắm từ ghi chú đọc, không mở lại PDF trong lượt này

### W8: Không có câu nào về tính độc lập giữa dev MER2025-FG và test OV-MERD+
**Problem**: Cả hai tập đều lấy từ corpus MER. Bài không ghi đã kiểm tra trùng clip (hoặc trùng nguồn video và người nói) giữa dev và test hay chưa, cũng không ghi nhãn MER2025-FG được tạo ra thế nào. CONSTRUCT không có tham số, nhưng cấu hình lấy mẫu, decoder M và các kết luận "tuned on dev" đều phụ thuộc vào dev.
**Evidence Anchor**: `absence: §4.1 Datasets and Appendix B — expected a dev–test overlap check and the label provenance of MER2025-FG; checked §4.1, Appendix B, Appendix C, Limitations`
**Why it matters**: Card #3 yêu cầu kiểm tra rò rỉ. Nếu có trùng, chênh lệch dev→test của M (§4.4) sẽ bị đánh giá thấp hơn thực tế.
**Suggestion**: Thêm một câu báo số clip trùng (theo ID và theo video nguồn) và nguồn gốc nhãn của MER2025-FG.
**Severity**: Minor
**Confidence**: 3 — core expertise; tôi không biết hai tập có trùng thật hay không, đây là thiếu sót trong báo cáo

### W9: Không bàn về rủi ro của nhận dạng cảm xúc tự động và phạm vi ngôn ngữ, văn hóa của dữ liệu
**Problem**: Bài đề cao chi phí suy luận thấp ("about twice the inference cost of greedy decoding", T4) và đưa ra khuyến nghị cho cả lĩnh vực. Nhưng Limitations không bàn ai chịu rủi ro: những người có cảm xúc bị suy ra từ khuôn mặt và giọng nói, trong bối cảnh giám sát hoặc thiếu đồng ý. Bài cũng không ghi ngôn ngữ và văn hóa của dữ liệu: phim truyền hình tiếng Trung cho MER, sitcom Mỹ cho MELD, từ vựng wheel và phụ đề tiếng Anh. Câu duy nhất liên quan là về giấy phép MER. [Căn cứ chuẩn mực: ARR Responsible NLP Research checklist, mục A2 "Did you discuss any potential risks of your work?" (nêu rõ surveillance, fairness) và B5 "Be sure to report the language of any language data, even if it is commonly-used benchmarks", tại aclrollingreview.org/responsibleNLPresearch, truy cập 2026-12-07, HTTP 200.]
**Evidence Anchor**: `absence: Limitations and §6 Conclusion — expected a risk statement on automatic emotion inference about people in video and documentation of the languages and cultures in the data; checked §1, §6, Limitations, Appendices B and E`
**Why it matters**: Người hưởng lợi mà bài ngầm giả định là người dùng hệ thống OV-MER có ít compute. Người chịu chi phí là những người bị nhận dạng, và những ngôn ngữ, văn hóa nằm ngoài tiếng Trung và tiếng Anh, vì từ vựng wheel có thể không phù hợp với họ. Cả hai nhóm này đều không được nhắc tới.
**Suggestion**: Thêm một đoạn Ethics/Risks (tham khảo Ethics Sheet của Mohammad, 2022) và một dòng ghi ngôn ngữ, miền dữ liệu cho mỗi tập. Nêu rằng các kết luận về độ dày nhãn chỉ được kiểm trên dữ liệu tiếng Trung và tiếng Anh.
**Severity**: Minor
**Confidence**: 4 — chuẩn mực đã đối chiếu với checklist ARR

### Câu hỏi cho tác giả
1. Theo các bạn, CONSTRUCT khác gì về bản chất so với luật k-of-N của Agent-MER khi k được chỉnh trên dev? Trên cùng 16 mẫu, luật đó đạt bao nhiêu?
2. Bộ chấm viết lại "line by line" đã được kiểm chứng chưa, bằng cách tái lập đúng một số đã công bố từ dự đoán do tác giả gốc phát hành?
3. AffectGPT-RL và MER-R1 dùng phụ đề tiếng Trung hay tiếng Anh, bao nhiêu frame và extractor nào? Các thiết lập đó có khớp pipeline của bài không?
4. Bao nhiêu phần trăm từ tham chiếu của EmoS-MELD-2 nằm ngoài từ vựng V, và bao nhiêu clip bị bỏ trên từng wheel?

### Văn liệu
- **Missing key references.** (1) Kumar và Byrne (2004), nguồn gốc của MBR decoding. Bài chỉ dẫn Freitag et al. (2022) cho định nghĩa MBR, nên thêm nguồn gốc. (2) Mohammad (2022), Ethics Sheet cho nhận dạng cảm xúc tự động, phục vụ đoạn rủi ro ở W9. Các bài OV-MER chính (MER-R1, Agent-MER, MultiMER, AffectGPT-R1, AffectGPT-RL, Han et al. 2025) đã được trích dẫn. Vấn đề là cách chúng được dùng (W1, W2), không phải thiếu trích dẫn.
- **Later Work the Authors May Want to Note.** None.

~~~yaml suggested-references
- title: "Minimum Bayes-Risk Decoding for Statistical Machine Translation"
  authors: ["Kumar, S.", "Byrne, B."]
  year: "2004"
  doi: null
  arxiv_id: null
- title: "Ethics Sheet for Automatic Emotion Recognition and Sentiment Analysis"
  authors: ["Mohammad, S. M."]
  year: "2022"
  doi: "10.1162/coli_a_00433"
  arxiv_id: null
- title: "MER-R1: Multimodal Emotion Reasoning via Slow-Fast Thinking Synergy"
  authors: ["Han, Z."]
  year: "2026"
  doi: null
  arxiv_id: "2606.27652"
- title: "Agent-MER: A Cognitive Agent with Hierarchical Deliberation for Open-Vocabulary Multimodal Emotion Recognition"
  authors: ["Lai, Z."]
  year: "2025"
  doi: null
  arxiv_id: null
- title: "MultiMER: Vocabulary-Aligned Multi-Model Ensemble for Fine-grained Emotion Recognition"
  authors: ["Bao, Q."]
  year: "2026"
  doi: null
  arxiv_id: null
- title: "AffectGPT-R1: Leveraging Reinforcement Learning for Open-Vocabulary Multimodal Emotion Recognition"
  authors: ["Lian, Z."]
  year: "2025"
  doi: null
  arxiv_id: "2508.01318"
- title: "AffectGPT-RL: Revealing Roles of Reinforcement Learning in Open-Vocabulary Emotion Recognition"
  authors: ["Lian, Z."]
  year: "2026"
  doi: null
  arxiv_id: "2605.06126"
- title: "OV-MER: Towards Open-Vocabulary Multimodal Emotion Recognition"
  authors: ["Lian, Z."]
  year: "2025"
  doi: null
  arxiv_id: "2410.01495"
- title: "Pioneering Multimodal Emotion Recognition in the Era of Large Models: From Closed Sets to Open Vocabularies"
  authors: ["Han, J."]
  year: "2025"
  doi: null
  arxiv_id: "2512.20938"
~~~

### Ghi chú nhỏ (dưới ngưỡng finding)
- Limitations ghi AffectGPT-RL có hai số (68,05 và 68,39). Nên ghi số nào lấy từ bảng nào ngay trong chú thích Bảng 2, không chỉ ở Limitations.
- Câu "instance-wise and corpus-level F-scores coincide only in special cases (Dembczyński et al., 2011)": nên chỉ ra mục cụ thể của bài được trích, vì bài NeurIPS 2011 chủ yếu bàn về F theo từng instance.
- Hình 3 ghi "wheel 1 of the five shown": nên ghi số nhóm level-1 của từng wheel để người đọc thấy mức độ gộp khác nhau giữa các wheel.
