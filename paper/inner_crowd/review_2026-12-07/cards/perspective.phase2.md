# Perspective Review Card (Peer Reviewer 3), Phase 2

contract_role: perspective
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "The framing is substantively sound but adjacent-field readers are underserved"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

### Reviewer Identity
Nhà nghiên cứu lý thuyết học thống kê, chuyên về dự đoán Bayes-optimal cho đầu ra multi-label và set-valued dưới F-measure (plug-in rules, EUM vs DTA). Tôi đọc bài từ góc nhìn decision theory, không phải từ cộng đồng MER: các nhận xét về pipeline MLLM, chi phí GPU và chất lượng benchmark nằm ngoài chuyên môn của tôi và tôi không chấm chúng.

### Overall Recommendation
Major Revision (chỉ xét trong phạm vi D4).

### Confidence Score
4

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status
`NOT_CALIBRATED`

### Summary Assessment
Bài đặt bài toán giải mã OV-MER thành quyết định dạng tập dưới phân phối dự đoán của một MLLM đông cứng: lấy 16 câu trả lời ("inner crowd"), rồi dùng CONSTRUCT dựng tập nhãn tối đa hóa trung bình F theo từng clip trên các bánh xe cảm xúc, so với các luật chọn (MBR, USC). Bài có ba phân tích: crowd đồng thuận ở cấp nhóm (RQ1), lợi ích chỉ nằm ở các clip "novel" (RQ2), và cấu hình tune trên một benchmark đảo dấu khi độ dày tham chiếu đổi (RQ3). Từ góc nhìn decision theory, bài đáng khen vì đã đặt CONSTRUCT cạnh dòng tối ưu F-measure (GFM, Jansche, Ye et al.), nêu rõ hàm mục tiêu (Eq. 2) và thừa nhận khoảng cách giữa utility theo clip và metric trên corpus. Tuy vậy ba chỗ sẽ khiến người đọc từ learning theory không đồng ý: (1) phép thử RQ2 gần như đúng theo định nghĩa, nên không là bằng chứng cho "gain of the decision space"; (2) abstract và đóng góp nói CONSTRUCT tối đa hóa "expected emotion-wheel F-score", trong khi EW-F là metric không phân rã theo clip và luật Bayes cho nó khác; (3) nhãn "parameter-free" và khuyến nghị "avoids the last problem by construction" che đi việc luật này cố định một điểm cân bằng P/R (β = 1) và giả định ngầm rằng các mẫu của model là mẫu của quá trình tạo tham chiếu. Cả ba sửa được bằng viết lại và một ít phân tích, không cần chạy thêm GPU, nên tôi chấm D4 là warn.

### S1: Định vị đúng so với lý thuyết tối ưu F-measure
Đoạn "F-measure-optimal set prediction" mô tả chính xác điều kiện của luật Bayes dưới phụ thuộc nhãn (cần xác suất đồng thời của nhãn với kích thước tập), và câu về Ye et al. (2012) khớp với abstract của bài đó (tôi đã đọc abstract arXiv 1206.4625: hai hướng "asymptotically equivalent given large training and test sets"). Hiếm bài ứng dụng ở ACL đặt được phương pháp vào đúng dòng lý thuyết này.
**Evidence Anchor**: `text: §2, third paragraph "the exact maximiser needs, for each label, its joint probability with the size of the true set"`

### S2: Dự đoán định lượng đăng ký trước và can thiệp kiểm soát độ dày
Bài ghi trước dấu và độ lớn của hiệu ứng (khoảng −3, đo được −4,03) rồi tách độ dày khỏi các khác biệt khác của tập bằng cách làm mỏng tham chiếu dev. Với người đọc từ thống kê, đây là thiết kế can thiệp đúng chuẩn, và bài nói thẳng rằng độ dày chỉ giải thích chiều chứ không giải thích hết độ lớn.
**Evidence Anchor**: `figure: Figure 4 — line "dev, references thinned" versus diamonds for the three benchmarks`

### S3: Định nghĩa metric tự đủ cho người ngoài ngành
Eq. 1 cùng Hình 3 định nghĩa EW-F đủ để một người đọc từ multi-label learning thấy ngay đây là F của precision và recall đã lấy trung bình theo clip (không phải instance-F hay micro-F), kể cả quy ước dự đoán rỗng và bỏ clip không ánh xạ. Chính độ rõ này cho phép kiểm tra các claim decision-theoretic ở dưới.
**Evidence Anchor**: `equation: Eq. 1 — EW-F as the F-score of clip-averaged P̄w and R̄w, averaged over five wheels`

### S4: Kiểm soát hoán vị cho phần điểm không phụ thuộc input
Đối chứng S − S_perm là một null model theo kiểu thống kê hoán vị, và bài báo cáo trung thực rằng phần CONSTRUCT hơn MBR không nằm ở phần phụ thuộc input. Người đọc từ lý thuyết F-measure sẽ đánh giá cao việc này, vì expected-F maximiser vốn có xu hướng đẩy về các nhãn có tần suất tiên nghiệm cao.
**Evidence Anchor**: `table: Table 1 — S−Sperm of CONSTRUCT vs MBR: 23.58/23.89, 34.15/34.31, 32.13/32.08`

### W1: Phép thử RQ2 gần như đúng theo định nghĩa, không kiểm chứng được claim "gain of the decision space"
**Problem**: Mệnh đề ở §3.3 nói về cực đại của R̂, và bài lập luận rằng nếu lợi ích đến từ chỗ khác thì nó "would also appear on the other clips". Nhưng tập clip "other" được định nghĩa bằng chính output của CONSTRUCT: chữ ký nhóm trên 5 wheel trùng với một mẫu. Vì u(Y, L) chỉ phụ thuộc vào chữ ký nhóm, và MBR dùng cùng hàm R̂ trên tập mẫu (cộng greedy), nên trên các clip này hai luật cho cùng chữ ký, trừ trường hợp hòa điểm hoặc greedy search của CONSTRUCT dừng ở một mẫu không phải argmax. Do đó chênh lệch ±0,11 ở Bảng 3 là hệ quả cơ học, không phải dự đoán có thể bị bác. Thêm ba điểm: (a) mệnh đề áp dụng cho cực đại chính xác trên 2^C, còn CONSTRUCT được cài đặt là tham lam với K = 12, M = 6, nên bao hàm D_sel ⊆ D_con không đúng cho decoder thật (một mẫu có hơn 6 từ, hoặc có từ ngoài top-12, không nằm trong miền tìm kiếm); (b) mệnh đề nói về R̂ (utility ước lượng từ crowd), không nói gì về EW-F so với tham chiếu thật; (c) EW-F không cộng được theo tập con: 0,430 × 3,40 = 1,46 so với tổng 1,89 trên dev, 0,293 × 2,83 = 0,83 so với 1,08, và 0,353 × 1,85 = 0,65 so với 0,98. Vì vậy "the whole gain sits on the novel clips" là phát biểu về EW-F tính riêng trên tập con, không phải một phân rã của lợi ích tổng.
**Evidence Anchor**: `text: §4.3 RQ2 "The gain of construction is thus a gain of the decision space, not of a different scoring of the same answers"`
**Why it matters**: RQ2 là một trong ba đóng góp phân tích, và được trình bày như dự đoán lý thuyết đã được xác nhận. Một reviewer từ decision theory sẽ coi đây là lập luận vòng: phép chia đã đảm bảo kết quả.
**Suggestion**: (1) Trình bày RQ2 như mô tả: tỉ lệ clip novel (29–43%) và lợi ích trên mỗi clip novel. Bỏ ngôn ngữ "predicts/test". (2) Báo phân rã cộng được: EW-F toàn corpus của dự đoán lai (CONSTRUCT trên clip novel, MBR trên clip còn lại) so với MBR. (3) Báo tỉ lệ clip mà decoder tham lam thật có R̂ thấp hơn R̂ của MBR, để người đọc biết mệnh đề đúng đến đâu cho decoder đã cài. (4) Nếu muốn một phép thử có thể bị bác: so với một baseline "chọn rồi đệm" (MBR cộng nhóm có tần suất cao nhất chưa có), vì đây là cách giải thích thay thế trực tiếp cho lợi ích không phụ thuộc input ở Bảng 1.
**Severity**: Major
**Confidence**: 4 — core expertise: decision-theoretic set prediction; arithmetic checked from Tables 1 and 3

### W2: "Maximising the expected emotion-wheel F-score" mô tả sai đối tượng tối ưu; EW-F không phân rã theo clip
**Problem**: Eq. 2 tối đa hóa trung bình theo mẫu của F (dạng Dice) theo từng clip, lấy trung bình trên các wheel mà mẫu ánh xạ được. EW-F (Eq. 1) là F của P̄ và R̄ đã lấy trung bình trên corpus, tức là một metric không phân rã (non-decomposable). Với metric dạng Φ(P̄, R̄), dự đoán tối ưu trên corpus lớn tối đa hóa một utility tuyến tính hóa theo từng clip, với trọng số ∂Φ/∂P̄ ∝ R̄² và ∂Φ/∂R̄ ∝ P̄² khi Φ là F1, đánh giá tại điểm tối ưu. Như vậy trọng số giữa precision và recall phụ thuộc vào P̄/R̄ trên corpus, mà P̄/R̄ lại phụ thuộc vào độ dày tham chiếu. Bài thừa nhận khoảng cách này ở §2 và §3.4, nhưng abstract và gạch đầu dòng đóng góp vẫn nói CONSTRUCT tối đa hóa expected EW-F. Ngoài ra, câu "The best per-clip decision therefore depends on the balance of P̄ and R̄ over the corpus" dẫn Ye et al. (2012). Theo abstract tôi đã đọc, bài đó so EUM với decision-theoretic, chứ không suy ra sự phụ thuộc này. Nguồn trực tiếp hơn là Lipton et al. (2014): ngưỡng tối ưu bằng một nửa F tối ưu; và một classifier không mang thông tin thì tối ưu là dự đoán mọi nhãn dương. Kết quả thứ hai giải thích luôn hiện tượng output hằng số đạt 48,93 và phần lợi ích không phụ thuộc input ở §4.2.
**Evidence Anchor**: `text: Abstract "builds a new label set from the inner crowd by maximising the expected emotion-wheel F-score"`
**Why it matters**: Người đọc từ learning theory sẽ hiểu claim này là CONSTRUCT xấp xỉ luật Bayes cho EW-F, và điều đó sai. Đồng thời bài bỏ lỡ một lời giải thích có nguyên lý cho RQ3. Với tham chiếu dày, R̄ thấp so với P̄, nên trọng số recall tăng và recall-favouring decoder thắng; bài không báo P̄ và R̄ theo tập, nên người đọc chưa kiểm được điều này. Với tham chiếu thưa, điều ngược lại xảy ra. RQ3 hiện được trình bày như phát hiện thực nghiệm, trong khi lý thuyết consistent plug-in cho metric không phân rã dự đoán đúng chiều này.
**Suggestion**: (1) Sửa abstract và đóng góp thành "expected per-clip emotion-wheel F-score". (2) Thêm 3–4 dòng ở §3.4 nêu dạng tuyến tính hóa của F(P̄, R̄) và hệ quả: trọng số P/R tối ưu là một đại lượng của corpus, không của clip. Dùng nó để dự đoán chiều của Hình 4 trước khi đưa số. (3) Dẫn Lipton et al. (2014) cho cả quan hệ ngưỡng–F tối ưu lẫn hành vi "predict all" khi không có thông tin, và nối với baseline hằng số 48,93.
**Severity**: Major
**Confidence**: 4 — core expertise: Bayes-optimal F-measure prediction; Ye et al. and Lipton et al. checked at abstract level only

### W3: "Parameter-free" che đi một điểm cân bằng P/R cố định và một giả định plug-in không được nêu
**Problem**: Luật plug-in dùng các mẫu L_j như các tham chiếu có thể xảy ra. Nó chỉ là ước lượng không chệch của utility kỳ vọng nếu L_j có cùng phân phối với tham chiếu Y, kể cả phân phối kích thước tập. Giả định này không được phát biểu. Nhưng chính bài cho thấy nó sai có hệ thống: độ dày tham chiếu thay đổi từ 1,31 đến 6,23 từ/clip, còn crowd là của cùng một model và extractor trên cả ba tập. Bài cũng không báo số từ trung bình trên mỗi mẫu, nên người đọc không kiểm được crowd lệch bao xa so với từng benchmark. Ye et al. (2012), bài mà manuscript đã dẫn, kết luận trong abstract rằng hướng decision-theoretic kém bền hơn EUM khi model bị misspecified; đây đúng là tình huống này. Tiếp theo, CONSTRUCT dùng F1 theo clip, tức β = 1. Theo chính §4.4, β tốt nhất là 2,5, 1,5 và 0,9 trên ba tập, vậy β = 1 không tối ưu ở tập nào. Luật "không có tham số" ở đây nghĩa là tham số được cố định ở một giá trị mặc định, và giá trị đó tình cờ nằm gần đầu thưa của dải độ dày. Do đó khuyến nghị ở §4.4 rằng một luật không tham số tránh được vấn đề chuyển giao "by construction" chỉ đúng theo nghĩa hẹp (không có gì để mang sang). Luật vẫn nhạy với độ dày như mọi luật khác.
**Evidence Anchor**: `text: §4.4 Recommendations "A parameter-free decision rule avoids the last problem by construction."`
**Why it matters**: Khuyến nghị này nhắm tới cả cộng đồng, nên nó cần đúng ở mức lý thuyết. Một người đọc từ decision theory sẽ thấy CONSTRUCT bền hơn U2m3 vì điểm β = 1 của nó nằm giữa các điểm tối ưu, chứ không phải vì nó không có tham số. Ở một benchmark có tham chiếu dày hơn dev, CONSTRUCT cũng sẽ thua một luật nghiêng về recall.
**Suggestion**: (1) Nêu giả định plug-in ở §3.2/§3.3 và gọi rõ hệ quả: crowd đại diện cho model, không cho quá trình gán nhãn, nên luật nào chỉ dùng crowd cũng không xác định được độ dày tham chiếu. (2) Đổi "parameter-free" thành "tuning-free (β = 1 fixed by the metric's F1 form)" hoặc tương đương. (3) Đặt CONSTRUCT lên trục của Hình 4 (vị trí của β = 1 so với β tối ưu ở từng độ dày) để người đọc thấy nó bền ở đâu và không bền ở đâu. (4) Báo số từ trung bình trên mỗi mẫu cho từng tập. (5) Viết lại khuyến nghị thành: không mang tham số đã tune sang benchmark khác, và báo độ dày tham chiếu, vì mọi luật cố định đều đặt cược ngầm vào một độ dày.
**Severity**: Major
**Confidence**: 4 — core expertise: plug-in rules under model misspecification

### W4: Khái niệm "inner crowd / wisdom" được mượn mà không kèm điều kiện làm nên "wisdom"
**Problem**: Ở Vul và Pashler (2008), lợi ích của crowd within đến từ việc lấy trung bình các ước lượng số có sai số độc lập một phần. Bài dùng thuật ngữ này cho mẫu của một MLLM và đặt nó vào tiêu đề, nhưng không kiểm tra hay thảo luận cơ chế tương ứng (sai số giữa các mẫu bù trừ nhau). Bằng chứng trong bài còn đi ngược hướng đó: phần CONSTRUCT hơn MBR nằm ở phần điểm không phụ thuộc input (Bảng 1), tức là ở phần metric thưởng cho việc phủ các nhóm phổ biến, chứ không ở phần thông tin về clip.
**Evidence Anchor**: `text: §1 "Following Vul and Pashler (2008), we call these samples"`
**Why it matters**: Người đọc từ cognitive science hoặc từ dòng wisdom-of-crowds sẽ hiểu tiêu đề là aggregation làm giảm sai số nhờ đa dạng. Kết quả của bài không chứng minh điều này. Đây là vấn đề đóng khung, không ảnh hưởng tới kết quả chính.
**Suggestion**: Thêm một câu nói rõ phép tương tự dừng ở đâu: tập trả lời là mẫu từ phân phối dự đoán, không phải các phán đoán độc lập; lợi ích so với chọn mẫu chủ yếu không phụ thuộc input. Có thể bổ sung một chẩn đoán nhỏ: tương quan sai số giữa các mẫu, hoặc lợi ích theo N so với kỳ vọng nếu các mẫu độc lập.
**Severity**: Minor
**Confidence**: 3 — adjacent field: general wisdom-of-crowds literature, not cognitive-science specialist

### Assumption Audit
- Explicit assumptions: mẫu của MLLM được coi là mẫu từ phân phối dự đoán của model (§3.2). Phát biểu này đúng theo định nghĩa. Vấn đề là bước tiếp theo, dùng các mẫu này làm tham chiếu thay thế (W3).
- Implicit assumptions: (a) cực đại hóa utility theo clip là cách đúng để nhắm tới một metric trên corpus (W2); (b) trọng số đồng đều của 5 wheel trong u(Y, L) chỉ tính trên W_L, khác cách EW-F bỏ clip theo tham chiếu. Hai cách nhất quán về tinh thần, nhưng bài nên nói một câu về điều đó; (c) bỏ các mẫu rỗng khỏi J đồng nghĩa với việc bỏ khối xác suất "không có cảm xúc" khỏi ước lượng utility. Điều này nhất quán với việc EW-F bỏ tham chiếu không ánh xạ, nhưng nên được nêu.
- Paradigmatic assumptions: bài nhận EW-F làm chuẩn rồi phân tích các điểm yếu của nó (độ dày, phần không phụ thuộc input). Đây là cách làm tốt. Bước còn thiếu là nhận ra rằng các điểm yếu này là tính chất đã biết của F trên corpus (W2), chứ không riêng của OV-MER.

### Cross-Disciplinary Connections
- Parallel research: dòng consistent plug-in classifiers cho metric không phân rã (Koyejo và cộng sự; Narasimhan và cộng sự) và phân biệt EUM với population utility trong multi-label. Dòng này cho đúng khung để nói về RQ3.
- Borrowing opportunities: tuyến tính hóa F(P̄, R̄) cho ra một luật theo clip có trọng số P/R tính từ corpus. Nếu cộng thêm tiên nghiệm về độ dày tham chiếu được khai báo tường minh (thứ bài đã gợi ý ở cuối §5: "would also need a model of the reference size"), ta được một luật có nguyên lý thay cho việc tune β.
- Methodological borrowing: phân rã khoảng cách tới oracle (Bảng 5) theo kiểu coverage / decision space / evidence rất gần với phân rã regret trong decision theory. Có thể trình bày nó như phân rã regret để người đọc ngoài ngành nhận ra ngay.

### Practical Impact
- Real-world application: một luật không huấn luyện, chi phí khoảng 2 lần greedy, có giá trị cho các nhóm ít compute. Nhưng người dùng thực tế không biết độ dày tham chiếu của ứng dụng mình, nên khuyến nghị ở §4.4 cần nói rõ điều này (W3).
- Stakeholders: thuộc phạm vi của Peer Reviewer 2 theo card; tôi không đánh giá.

### Broader Implications
- Việc EW-F thưởng cho phần phủ không phụ thuộc input là phát hiện có ích vượt ra ngoài OV-MER: bất kỳ benchmark nào chấm tập nhãn bằng F trên P và R đã lấy trung bình đều có tính chất này (xem Lipton et al., 2014, về classifier không mang thông tin).

### Cross-Disciplinary Reading Recommendations
- Lipton, Elkan và Narayanaswamy (2014), "Thresholding Classifiers to Maximize F1 Score" (arXiv 1402.1892; đã đọc abstract trong phiên này): quan hệ ngưỡng–F tối ưu, và kết quả "predict all positive" khi classifier không mang thông tin. Liên quan tới W2 và tới baseline hằng số.
- [UNVERIFIED] Search lead: Koyejo, Natarajan, Ravikumar, Dhillon, consistent multilabel classification (NeurIPS 2015), về Bayes-optimal classifier cho multi-label metric lấy trung bình theo instance, micro và macro.
- [UNVERIFIED] Search lead: Narasimhan, Vaish, Agarwal, consistency of plug-in classifiers for non-decomposable performance measures (NeurIPS 2014).
- [UNVERIFIED] Search lead: Dembczyński, Kotłowski, Koyejo, Natarajan, consistency analysis for binary classification revisited (ICML 2017), về phân biệt EUM với population utility.

~~~yaml suggested-references
- title: "Thresholding Classifiers to Maximize F1 Score"
  authors: ["Lipton, Z. C.", "Elkan, C.", "Narayanaswamy, B."]
  year: "2014"
  doi: null
  arxiv_id: "1402.1892"
- title: "Consistent Multilabel Classification"
  authors: ["Koyejo, O.", "Natarajan, N.", "Ravikumar, P.", "Dhillon, I. S."]
  year: "2015"
  doi: null
  arxiv_id: null
- title: "On the Statistical Consistency of Plug-in Classifiers for Non-decomposable Performance Measures"
  authors: ["Narasimhan, H.", "Vaish, R.", "Agarwal, S."]
  year: "2014"
  doi: null
  arxiv_id: null
- title: "Consistency Analysis for Binary Classification Revisited"
  authors: ["Dembczyński, K.", "Kotłowski, W.", "Koyejo, O.", "Natarajan, N."]
  year: "2017"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. Trên bao nhiêu phần trăm clip thì decoder tham lam thật (K = 12, M = 6) cho R̂ thấp hơn R̂ của mẫu mà MBR chọn? Con số này cho biết mệnh đề ở §3.3 áp dụng được đến đâu cho decoder đã cài.
2. Số từ (và số nhóm wheel 1) trung bình trên mỗi mẫu của crowd là bao nhiêu trên từng tập? Nó có thay đổi theo benchmark không, hay cố định trong khi độ dày tham chiếu đi từ 1,31 đến 6,23?
3. Câu ở §2 rằng instance-wise và corpus-level F chỉ trùng nhau trong trường hợp đặc biệt được dẫn Dembczyński et al. (2011). Các tác giả có thể chỉ ra mục cụ thể trong bài đó không? Theo hiểu biết của tôi, phân biệt này được phân tích trực tiếp hơn trong dòng population-utility (xem các search lead ở trên).
4. Một luật tuyến tính hóa với trọng số P/R ước lượng từ 20 clip có nhãn của tập đích có cho kết quả khác với hiệu chỉnh β (H4) không? Về lý thuyết, nó chỉ cần ước lượng P̄/R̄, một đại lượng có phương sai thấp hơn β tối ưu.

### Minor Issues
- §3.3: "with equality if and only if some sample attains the maximum": nên nói rõ "the maximum over D_con" và "of R̂", để tránh hiểu là cực đại của EW-F.
- §3.4 "Constants": nên đưa β = 1 vào danh sách hằng số cùng N, K, M.
- Hình 4: nên ghi chú vị trí của β = 1 (CONSTRUCT) so với β tối ưu ở mỗi độ dày, nếu tác giả chọn làm theo W3.
