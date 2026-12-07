contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "only one backbone or one evaluation set for a claim stated generally"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "selective emphasis that omits a reported negative result from the abstract or conclusion"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

Đánh giá tổng quát (Peer Reviewer 1, phương pháp luận). Thiết kế so sánh decoder của bài rất sạch: mọi decoder dùng chung 16 mẫu và cùng câu trả lời greedy, có paired bootstrap theo clip, có đối chứng hoán vị S − Sperm, có một tập test mới chưa từng chấm (EmoS-MELD-2), có một thao tác kiểm soát (làm thưa reference trên dev), và báo cáo cả các kiểm định đăng ký trước bị trượt (T9v, H4). Tôi đã tự tính lại các hiệu số chính từ Bảng 1–5 và Bảng 7; chúng khớp với văn bản (13,25 / 5,49 / 5,16 so với GREEDY; 1,89 / 1,08 / 0,98 so với MBR; 0,40 so với AffectGPT-RL; 4,66 / 0,37 / 2,29 cho S − Sperm). Tuy vậy D1 ở mức warn vì baseline USC và backbone thứ hai còn [pending] trong khi claim được phát biểu chung, độ bất định chỉ tính trên clip (một lượt lấy mẫu duy nhất), và so sánh "0.4 below AffectGPT-RL" là so với số đã công bố khác backbone, khác dữ liệu, không có khoảng tin cậy. D3 ở mức warn vì abstract và conclusion nêu phần hơn MBR 1,0–1,9 điểm mà không nói rằng, theo chính đối chứng hoán vị của bài, phần hơn này nằm hết ở phần điểm không phụ thuộc input; ngoài ra claim RQ2 "comes entirely" gần như đúng theo định nghĩa và bảng phân rã của nó không cộng lại được. Không có lỗi nào ở mức block: không thấy rò rỉ nhãn test vào thiết kế phương pháp chưa công bố, và quy tắc quyết định được mô tả đủ để tái lập.

### S1: Baseline cùng ngân sách và cùng pipeline
**Evidence Anchor**: text: §4.1 Baselines "All decoders use the same 16 samples and the same greedy answer."

GREEDY, TOPK, VOTE, MBR và CONSTRUCT dùng chung 16 mẫu, cùng extractor, cùng bộ chấm; MBR còn được xét thêm câu trả lời greedy. Vì vậy so sánh CONSTRUCT với MBR tách đúng yếu tố "không gian quyết định" (chọn một mẫu so với dựng tập con), và chi phí của hai bên bằng nhau (10,0 GPU-giây/clip, Bảng 2). Đây là thiết kế so sánh decoder đúng chuẩn mà nhiều bài MBR không làm.

### S2: Đăng ký trước, chấm một lần, báo cả kết quả âm
**Evidence Anchor**: text: §4.1 Statistics and pre-registration "Every analysis that reads a test label was registered in the repository before it was run and was scored once"

Bảng 6 liệt kê quyết định kèm khoảng tin cậy và kết luận, trong đó có hai quyết định trượt (T9v: sinh trực tiếp kém −2,85 [−3,89; −1,83]; H4: hiệu chỉnh β trên 20 clip đích không đạt ở cả hai tập). Dự đoán H3 được ghi trước cả độ lớn ("by about 3 points") và kết quả −4,03 [−4,85; −3,19] được báo đúng hướng. Việc báo kết quả âm với cùng mức chi tiết là điểm mạnh rõ về độ tin cậy.

### S3: Đối chứng hoán vị tách phần điểm không phụ thuộc input
**Evidence Anchor**: text: §4.1 Evaluation "The permutation keeps the distribution of set sizes and labels and removes only the link to the input."

S − Sperm là một đối chứng rẻ và hợp lý cho metric EW-F vốn thưởng việc phủ các nhóm cảm xúc phổ biến (một tập cố định đạt 48,93 trên OV-MERD+). Bài dùng nó một cách trung thực: chỉ ra rằng M (bản tune) tăng EW-F nhưng giảm S − Sperm (34,15 → 30,79), và đưa nhận xét này vào Limitations.

### S4: Tập test mới và một thao tác kiểm soát cho RQ3
**Evidence Anchor**: text: §4.4 "Thinning the dev references alone reproduces the sign change"

EmoS-MELD-2 gồm các clip chưa từng được chấm trong các thí nghiệm trước (Appendix B, commit được ghim), nên là tập test sạch về mặt lựa chọn cấu hình. Việc làm thưa reference của dev (20 lần rút) là một can thiệp có kiểm soát lên biến độ dày, và bài nói rõ nó chỉ tái tạo chiều chứ không tái tạo độ lớn của sự đảo dấu.

### S5: Ablation tách từng thành phần được claim
**Evidence Anchor**: table: Table 4, row word-level F1, column dev/OV/EmoS

Utility theo nhóm so với theo từ, năm wheel so với wheel 1, precision-only/recall-only, tìm kiếm chính xác so với tham lam, giới hạn ứng viên K và kích thước M, và bước VF đều được thay một-thành-phần-một-lần trên cùng 16 mẫu. Hiệu số utility theo từ có khoảng tin cậy trên cả ba tập (D6 trong Bảng 6).

### W1: Baseline USC và backbone thứ hai còn trống trong khi claim được phát biểu chung
**Severity**: Major
**Evidence Anchor**: table: Table 1, row USC-text / USC-self / Qwen2.5-Omni-7B, column EW-F
**Confidence**: 5 — đọc trực tiếp các ô [pending] trong Bảng 1, Bảng 2, Bảng 6 và abstract

Bài tự giới thiệu USC là "the best composite prompting strategy in a recent OV-MER benchmark" (§1), tức là baseline chọn-một-đáp-án mạnh nhất có sẵn cho OV-MER, nhưng toàn bộ hàng USC-text, USC-self và toàn bộ khối Qwen2.5-Omni-7B đều trống; các quyết định đăng ký trước D1–D4 cũng [pending]. Hiện tại claim "construction beats selection" chỉ được kiểm trên MBR (cùng utility với CONSTRUCT), TOPK và VOTE, với một backbone 3B. Như vậy kết luận khái quát ("the right use of that crowd is to construct a new set rather than to select one answer", §6) vượt quá bằng chứng hiện có. Cách sửa: điền USC-self, USC-text và Omni-7B theo đúng prereg đã khóa, báo cả khi D2 (CONSTRUCT > USC) trượt; nếu 7B không xong kịp, giới hạn mọi claim trong abstract, contribution và conclusion vào "một backbone 3B" và bỏ dòng 7B khỏi bảng.

### W2: Độ bất định bỏ qua tính ngẫu nhiên của việc lấy mẫu đám đông
**Severity**: Major
**Evidence Anchor**: text: §4.1 Statistics and pre-registration "Differences are paired bootstrap estimates over clips (2,000 resamples, 95% percentile intervals)."
**Confidence**: 4 — chuyên môn về bootstrap cặp cho so sánh decoder; Bảng 7 xác nhận ở N = 16 chỉ có một lượt rút

Mọi khoảng tin cậy chỉ phản ánh phương sai do chọn clip. 16 mẫu được rút đúng một lần (temperature 1,0, min-p 0,05), nên phương sai do RNG của bước sinh, và do kernel fp16 của vLLM, không được ước lượng; Bảng 7 dùng 20 lần rút con cho N < 16 nhưng ở N = 16 chỉ có một lượt. Với so sánh CONSTRUCT − MBR (cùng mẫu) thì phần lớn nhiễu này triệt tiêu, nhưng với so sánh với GREEDY (một lượt greedy duy nhất, khoảng tin cậy không được báo trong §4.2 hay Bảng 1) và với số đã công bố thì không. Cách sửa: chạy lại bước lấy mẫu với ít nhất 3 seed (hoặc bootstrap hai tầng: theo clip và theo mẫu trong clip bằng cách rút lại 16 trong một kho lớn hơn), báo mean ± std của EW-F cho từng decoder, và thêm khoảng tin cậy cho hiệu số CONSTRUCT − GREEDY trong Bảng 1.

### W3: So sánh "within 0.4" với AffectGPT-RL không cùng protocol và không có độ bất định
**Severity**: Major
**Evidence Anchor**: table: Table 2, row AffectGPT-RL and 3B CONSTRUCT, column EW-F
**Confidence**: 4 — đối chiếu caption Bảng 2, §3.1 về bộ chấm và Limitations

Claim này xuất hiện ở abstract, contribution 2, caption Hình 1 và conclusion, nhưng chính caption Bảng 2 ghi "the systems use different backbones and training data", Limitations ghi AffectGPT-RL "reports 68.05 in its main table and 68.39 in an ablation table", và bộ chấm của bài là "re-implemented line by line from the official code" mà không có bằng chứng đã tái tạo được một số đã công bố bằng bộ chấm này. Hiệu 0,40 là một điểm đơn lẻ, nhỏ hơn biên độ giữa hai số của chính AffectGPT-RL (0,34) cộng với phương sai lấy mẫu chưa đo (W2), nên không phân biệt được "kém 0,4" với "bằng" hay "kém 0,7". Cách sửa: (i) kiểm chứng bộ chấm bằng cách chấm lại output công khai của AffectGPT/AffectGPT-RL (nếu có) và báo độ lệch; (ii) xác nhận cùng phiên bản OV-MERD+, cùng ngôn ngữ phụ đề và cùng tập wheel; (iii) diễn đạt so sánh này là định tính ("comparable range") kèm cả hai số 68,05 và 68,39, và không đặt nó làm đóng góp "Performance".

### W4: Claim RQ2 "comes entirely" gần như đúng theo định nghĩa, và bảng phân rã không cộng lại được
**Severity**: Major
**Evidence Anchor**: table: Table 3, row CON. − MBR, novel and CON. − MBR, other, column dev/OV/EmoS
**Confidence**: 4 — tự tính lại phép cộng có trọng số từ Bảng 1 và Bảng 3; lập luận từ Eq. 2 và mệnh đề §3.3

Hai vấn đề. (a) R̂ chỉ phụ thuộc chữ ký nhóm trên năm wheel; trên clip "other", tập dựng có cùng chữ ký với một mẫu nào đó, nên mẫu đó đạt cùng R̂ và (khi tìm kiếm tham lam đạt cực đại) là một nghiệm của MBR. Khi đó dự đoán của hai decoder trùng nhau trên năm wheel, nên hiệu số ±0,11 trên nhóm "other" là hệ quả gần như cơ học (khác 0 chỉ do hòa điểm và câu trả lời greedy), không phải kiểm định một dự đoán như §3.3 trình bày ("We test this prediction in §4.3"). (b) EW-F là F-score của trung bình corpus nên không cộng tuyến tính theo tập con: tỉ lệ clip mới × hiệu trên clip mới cho 0,430 × 3,40 = 1,45 (dev), 0,293 × 2,83 = 0,84 (OV), 0,353 × 1,85 = 0,65 (EmoS), trong khi hiệu toàn tập là 1,89 / 1,08 / 0,98; tức là các số trong Bảng 3 chỉ giải thích 66–77% hiệu tổng, phần còn lại đến từ tính phi tuyến của metric. Câu "the whole gain sits on the novel clips" vì vậy đúng theo nghĩa phản thực (dự đoán chỉ khác nhau trên clip mới) nhưng không được chứng minh bằng các con số đang trình bày. Cách sửa: báo tỉ lệ clip "other" mà hai decoder cho cùng chữ ký nhóm; trình bày RQ2 là hệ quả của mệnh đề chứ không phải kiểm định; thay bảng con bằng một phân rã cộng được (ví dụ đóng góp theo clip vào P̄w và R̄w, hoặc đánh giá phản thực: MBR với dự đoán trên clip mới được thay bằng của CONSTRUCT).

### W5: Abstract và conclusion bỏ qua kết quả âm về phần điểm phụ thuộc input
**Severity**: Major
**Evidence Anchor**: text: Abstract "improves over greedy decoding by 5.2 to 13.3 points and over minimum Bayes risk selection by 1.0 to 1.9 points"
**Confidence**: 5 — số lấy trực tiếp từ Bảng 1, §4.2 và Limitations của bài

Theo Bảng 1, S − Sperm của CONSTRUCT so với MBR là −0,31 (dev), −0,16 (OV-MERD+), +0,05 (EmoS-MELD-2); §4.2 tự kết luận rằng 1,0–1,9 điểm hơn MBR "come from the part of EW-F that a permutation of the predictions would keep", và so với GREEDY phần phụ thuộc input chỉ tăng 0,37 trên OV-MERD+ (so với 5,49 EW-F). Abstract nêu các hiệu số thô mà không có câu nào về điều này; conclusion còn viết CONSTRUCT "gains over selection exactly where a new set is formed", tạo ấn tượng đây là cải thiện nhận dạng. Hai phát biểu không mâu thuẫn logic (dựng tập mới có thể phủ nhóm phổ biến), nhưng sự nhấn mạnh có chọn lọc làm người đọc hiểu sai bản chất lợi ích. Cách sửa: thêm vào abstract một mệnh đề nêu rằng phần hơn MBR không làm tăng phần điểm phụ thuộc input (kèm số), đưa cột S − Sperm vào mọi phát biểu kết quả chính, và viết lại câu tương ứng ở conclusion.

### W6: Thứ tự quyết định giữa M và CONSTRUCT chưa được nói rõ; so sánh chính không nằm trong các quyết định đăng ký trước
**Severity**: Major
**Evidence Anchor**: table: Table 6, row R1 (OV, EmoS), column Result
**Confidence**: 4 — đối chiếu Bảng 6 với §4.2 và §4.4

Các quyết định R1 trong Bảng 6 kiểm M − GREEDY, tức là phương pháp được đăng ký là bản tune M; còn các so sánh làm nên headline (CONSTRUCT − GREEDY, CONSTRUCT − MBR, Bảng 1) không có trong danh sách quyết định. §4.4 giải thích M bị loại khỏi Bảng 1 vì hai lý do đều đọc từ nhãn test (đảo dấu trên EmoS-MELD-2, S − Sperm giảm trên OV-MERD+). Lựa chọn này không tối đa hóa điểm test (M cao hơn CONSTRUCT 0,71 trên OV-MERD+), nên tôi không coi là gian lận; nhưng người đọc cần biết phương pháp đặt ở headline được chọn sau khi xem kết quả test, và rằng các khoảng tin cậy CONSTRUCT − MBR là phân tích mô tả đã đăng ký, không phải kiểm định có ngưỡng. Câu "K, M fixed before any test run" đúng nhưng chưa đủ. Cách sửa: trong §4.1 và Appendix C ghi rõ dòng thời gian (M đăng ký trước, quyết định chuyển sang CONSTRUCT sau H3), phân loại từng con số trong Bảng 1 là confirmatory hay descriptive, và dùng D2 (CONSTRUCT > USC, đã đăng ký) làm kiểm định chính khi có kết quả.

### W7: S − Sperm không có khoảng tin cậy; nhiều khoảng tin cậy không hiệu chỉnh đa so sánh
**Severity**: Minor
**Evidence Anchor**: text: §4.1 Evaluation "(mean of 20 permutations)"
**Confidence**: 3 — suy ra từ mô tả thủ tục; không có số liệu phương sai trong bài

Phát biểu "the input-dependent parts are equal within 0.31 on every set" là kết luận về sự bằng nhau mà không có khoảng tin cậy cho hiệu S − Sperm, và Sperm là trung bình của chỉ 20 hoán vị. Ngoài ra bài báo cáo hàng chục khoảng tin cậy 95% (Bảng 1, 3, 4, 6, Hình 4) mà không bàn về đa so sánh. Cách sửa: bootstrap hiệu S − Sperm (lồng hoán vị trong bootstrap), tăng số hoán vị hoặc báo sai số Monte Carlo, và ghi rõ họ kiểm định nào là confirmatory để chỉ họ đó cần hiệu chỉnh.

### W8: Không báo cáo kiểm tra trùng clip giữa dev và test, cũng như rủi ro pretraining
**Severity**: Minor
**Evidence Anchor**: absence: §4.1 Datasets and Appendix B — expected a clip-level overlap check between MER2025-FG (dev) and OV-MERD+ (test) and a statement on MELD exposure in Qwen2.5-Omni pretraining; checked §4.1, §4.4, Appendix B, Limitations
**Confidence**: 3 — rủi ro chung của các tập MER cùng nguồn; bài không cung cấp thông tin để loại trừ

Cấu hình lấy mẫu và mọi tuning được chọn trên MER2025-FG; OV-MERD+ và MER2025-FG cùng thuộc hệ MER challenge. Bài không nói đã kiểm tra trùng video hay trùng người nói giữa hai tập. Với EmoS-MELD-2, clip MELD (2019) có thể đã nằm trong dữ liệu pretraining của backbone. Vì CONSTRUCT không có tham số, ảnh hưởng tới claim chính là nhỏ, nhưng các claim RQ3 và về M phụ thuộc vào việc dev độc lập với test. Cách sửa: báo số clip trùng (theo tên và theo hash khung hình) giữa dev và hai tập test và loại chúng nếu có; thêm một câu về khả năng phơi nhiễm MELD.

### W9: Một số số liệu không khớp giữa văn bản và bảng
**Severity**: Minor
**Evidence Anchor**: table: Table 5, row crowd frequency, column EmoS
**Confidence**: 4 — đối chiếu trực tiếp các con số

(a) §4.3 báo AUROC theo nhóm 0,842 trên EmoS-MELD-2, Bảng 5 ghi ".83"; nếu hai đại lượng khác đơn vị (từ so với nhóm) thì cần định nghĩa. (b) §5 viết tìm kiếm chính xác nằm "within 0.08 EW-F of the greedy search on every set, with or without the 12-word candidate limit", nhưng Bảng 4 trên dev cho greedy toàn bộ ứng viên 65,27 và tìm kiếm chính xác toàn bộ ứng viên 65,17 (chênh 0,10). Cách sửa: thống nhất số và ghi rõ cặp nào đang được so.

### W10: Thiếu vài chi tiết để tái lập
**Severity**: Minor
**Evidence Anchor**: text: §3.3 "In our experiments MBR also considers the greedy answer; the inclusion below then holds with C extended by the greedy words."
**Confidence**: 3 — đối chiếu §3.3, §3.4, Algorithm 1 và §4.1

Không rõ câu trả lời greedy có nằm trong tập ứng viên C và trong tập tham chiếu J của CONSTRUCT hay không (Eq. 2 và Algorithm 1 chỉ nhắc các mẫu). Thiếu phiên bản vLLM, tham số giải mã của extractor, số clip và độ biến thiên của phép đo chi phí 10,0 / 5,3 GPU-giây, và cách xử lý hòa điểm trong MBR. Cách sửa: bổ sung các mục này vào phụ lục và đính kèm prompt USC đã khóa.

### W11: Ngôn ngữ nhân quả cho độ dày reference vượt quá thiết kế ba benchmark
**Severity**: Minor
**Evidence Anchor**: text: Abstract "decoder settings tuned on one benchmark reverse on another as the number of words per reference changes"
**Confidence**: 3 — dựa trên Hình 4 và đoạn §4.4 của chính bài

Chỉ có ba điểm tự nhiên, và độ dày đồng biến với nguồn dữ liệu, loại nhãn và quy trình gán nhãn; thí nghiệm làm thưa trên dev tái tạo chiều nhưng không tái tạo độ lớn (−1,31 so với −4,03), điều mà §4.4 tự thừa nhận. Abstract và contribution 3 vẫn gắn sự đảo dấu với "the number of words per reference". Cách sửa: diễn đạt là "co-varies with" ở abstract, và nêu rằng làm thưa chỉ giải thích một phần độ lớn.

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 3, row Novel clips, column OV
reported_inputs: novel-clip share 29.3%; OV-MERD+ n = 532 clips (§4.1); "29 of 156 novel clips" (Appendix E)
assumptions: share is a count of clips over all 532 scored OV-MERD+ clips, reported as a percentage to one decimal; rounding rule unstated
derivation: granularity 1/532 = 0.188 percentage points; 156/532 = 29.323%; 155/532 = 29.135%; 157/532 = 29.511%
derived_value_or_range: 156/532 = 29.323% lies inside the rounding interval; 156 also matches Appendix E
comparison_rule: a reported value is reachable if some k/532 lies in its one-decimal rounding interval; value is not on an interval boundary so the rounding rule does not affect the verdict
rounding_interval: [29.25%, 29.35%)
nearest_achievable: 155/532 = 29.135% and 157/532 = 29.511% straddle the interval; 156/532 = 29.323% inside
status: consistent

### AR2
procedure_id: grim
evidence_anchor: table: Table 3, row Novel clips, column EmoS
reported_inputs: novel-clip share 35.3%; EmoS-MELD-2 n = 1,931 scored clips (§4.1)
assumptions: share is a count of clips over the 1,931 scored clips, reported to one decimal; rounding rule unstated
derivation: granularity 1/1931 = 0.052 percentage points; 681/1931 = 35.267%; 682/1931 = 35.318%
derived_value_or_range: k = 681 and k = 682 both lie inside the rounding interval
comparison_rule: reachable if some k/1931 lies in the one-decimal rounding interval; granularity below 0.1 points makes every value reachable, so the check is uninformative but passes
rounding_interval: [35.25%, 35.35%)
nearest_achievable: 680/1931 = 35.215% and 683/1931 = 35.370% straddle the interval; 681/1931 and 682/1931 inside
status: consistent

### AR3
procedure_id: grim
evidence_anchor: table: Table 3, row Novel clips, column dev
reported_inputs: novel-clip share 43.0%; MER2025-FG dev n = 1,000 clips (§4.1)
assumptions: share is a count of clips over 1,000 dev clips, reported to one decimal; rounding rule unstated
derivation: granularity 1/1000 = 0.1 percentage points; 430/1000 = 43.0% exactly
derived_value_or_range: k = 430 gives exactly 43.0%
comparison_rule: reachable if some k/1000 lies in the one-decimal rounding interval
rounding_interval: [42.95%, 43.05%)
nearest_achievable: 429/1000 = 42.9% and 431/1000 = 43.1% straddle; 430/1000 = 43.0% inside
status: consistent

### AR4
procedure_id: grim
evidence_anchor: text: §4.3 RQ1 "The 16 answers of the 3B model contain 88, 91 and 94% of the reference groups on wheel 1"
reported_inputs: 88%, 91%, 94% shares of reference groups on wheel 1 (dev, OV-MERD+, EmoS-MELD-2)
assumptions: the denominator is the number of reference groups pooled over clips, which the paper does not report
derivation: reachability needs the analytic count of reference groups per set; only clip counts are given
derived_value_or_range: not derivable without the group-level denominator
comparison_rule: reachability of k/n at integer-percent precision requires n
status: not_computable
not_computable_reason: analytic_n_ambiguous
