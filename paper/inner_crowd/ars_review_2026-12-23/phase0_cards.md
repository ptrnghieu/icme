# Field Analysis Report

## Paper Basic Information
- **Title**: Mixed Feelings: Deciding How Many Emotions to Predict in Open-Vocabulary Multimodal Emotion Recognition
- **Abstract length**: khoảng 250 từ
- **Full text length**: khoảng 19 nghìn từ nếu không tính các con số trong bảng và hình, khoảng 25 nghìn nếu tính cả số. PDF có 38 trang: thân bài đến hết Ethical Considerations ở p. 1–15, References ở p. 15–18, Appendix A–D ở p. 18–38.
- **Number of references**: 56

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Natural language processing, nhánh multimodal emotion recognition: dự đoán một tập từ cảm xúc mở từ video, audio và phụ đề bằng MLLM [§1, p. 1–2; §4.1, p. 5] |
| Secondary Disciplines | Affective computing (đo và gán nhãn cảm xúc) [§5.4, p. 12–14; App. A.1, p. 18; App. B.1, p. 22], statistical decision theory và tối ưu F-measure [§3.2–§3.4, p. 3–4; App. A.2, p. 18–21] |
| Research Paradigm | Quantitative Research, kèm phần Theoretical Analysis gồm hai proposition có chứng minh [§3.3, p. 3; §3.4, p. 4; App. A.2, p. 18–21] |
| Methodology Type | Experimental (so sánh các decoder trên cùng một tập câu trả lời được lấy mẫu) và Statistical Modeling / Machine Learning; có thêm yếu tố Comparative Study giữa bốn benchmark và hai họ model [§4.1–§4.2, p. 5–7; §5, p. 8–14] |
| Target Journal Tier | venue: ACL Rolling Review; track: regular submission, area none given; article type: long paper |
| Paper Maturity | Pre-submission. Cơ sở: cấu trúc đầy đủ từ Abstract đến Ethical Considerations, có References và Appendix A–D [p. 1–38]; trích dẫn theo một kiểu author–year thống nhất [p. 15–18]; bản in ẩn danh và có đánh số dòng [p. 1]; văn bản đã được biên tập, không thấy ghi chú dở dang. Tác giả cho biết đây là bản nháp đầy đủ chưa cắt theo giới hạn trang; độ dài nằm ngoài phạm vi review. |

## Target Journal
- Venue: ACL Rolling Review
- Track: regular submission, area none given
- Article type: long paper

Đây là target do tác giả xác nhận, chép nguyên văn. Target Criteria Brief đã có cho target này, và Card #1 làm việc với các tiêu chí trong brief đó.

## Coverage

| Part | Status |
|------|--------|
| Abstract (p. 1) | read |
| §1 Introduction (p. 1–2) | read |
| §2 Related Work (p. 2–3) | read |
| §3 Method, gồm §3.1–§3.5, Proposition 1, Proposition 2, Eq. 1–5 (p. 3–5) | read |
| §4 Experiments, gồm §4.1–§4.4 (p. 5–7) | read |
| §5 Analysis, gồm §5.1–§5.4 (p. 8–14) | read |
| §6 Conclusion (p. 14) | read |
| Limitations (p. 14–15) | read |
| Ethical Considerations (p. 15) | read |
| References, 56 mục (p. 15–18) | read |
| Table 1, EW-F của các decoder (p. 6) | read |
| Table 2, hệ thống đã công bố trên OV-MERD+ (p. 8) | read |
| Table 3, model frozen và model đã huấn luyện (p. 8) | read |
| Table 4, các biến thể của BALANCE (p. 10) | read |
| Table 5, kích thước reference và rate (p. 12) | read |
| Table 6, objective J và guaranteed share (p. 20) | read |
| Table 7, rate ngầm định của CLIP-F (p. 21) | read |
| Table 8, BALANCE so với CLIP-F (p. 22) | read |
| Table 9, thống kê bốn benchmark (p. 22) | read |
| Table 10, latency và GPU time (p. 24) | read |
| Table 11, số câu trả lời N, backbone chính (p. 25) | read |
| Table 12, số câu trả lời N, backbone nhỏ (p. 25) | read |
| Table 13, mọi decoder với backbone nhỏ (p. 26) | read |
| Table 14, độ nhạy theo K và M (p. 26) | read |
| Table 15, label-free threshold của Kotte (2026) (p. 26) | read |
| Table 16, hai cách đo khác (p. 27) | read |
| Table 17, chênh lệch theo cặp và khoảng tin cậy (p. 28) | read |
| Table 18, khoảng tin cậy cho baseline bổ sung và biến thể (p. 28) | read |
| Table 19, mức đồng thuận giữa các câu trả lời (p. 29) | read |
| Table 20, thiết lập extraction (p. 31) | read |
| Table 21, regret và kết quả theo clip (p. 31) | read |
| Table 22, clip có tập mới (p. 31) | read |
| Table 23, số từ mỗi dự đoán (p. 34) | read |
| Table 24, so sánh ở cùng kích thước (p. 34) | read |
| Table 25, các cặp group (p. 35) | read |
| Table 26, BALANCE với các rate khác nhau (p. 35) | read |
| Table 27, BALANCE với rate cố định (p. 36) | read |
| Table 28, số group mỗi wheel và các chỉ báo (p. 36) | read |
| Table 29, rate tốt nhất theo kích thước reference (p. 36) | read |
| Table 30, MER2025-FG với thinned references (p. 37) | read |
| Table 31, EmoS-MELD theo số phiếu annotator (p. 37) | read |
| Table 32, chuyển hyperparameter giữa các benchmark (p. 38) | read |
| Figure 1, tổng quan bốn panel (p. 1) | read |
| Figure 2, BALANCE trên một clip; hai ô xám ở panel (a) là hình vẽ vector, không phải ảnh raster (p. 4) | read |
| Figure 3, độ chính xác và chi phí (p. 9) | read |
| Figure 4, đồng thuận giữa các câu trả lời (p. 9) | read |
| Figure 5, chọn một câu trả lời so với kết hợp nhiều câu (p. 11) | read |
| Figure 6, số cảm xúc được dự đoán (p. 12) | read |
| Figure 7, annotation density (p. 13) | read |
| Figure 8, cách tính EW-F (p. 18) | read |
| Figure 9, đồng thuận theo từng benchmark (p. 30) | read |
| Figure 10, tập mới và mức tăng so với MBR (p. 30) | read |
| Figure 11, EW-F theo số từ mỗi dự đoán (p. 33) | read |
| Figure 12, số từ theo mức bất đồng (p. 33) | read |
| Algorithm 1, BALANCE (p. 21) | read |
| Algorithm 2, CLIP-F (p. 21) | read |
| Ảnh nhúng: một ảnh raster duy nhất, là nền màu của heat map ở Figure 7(d); số trong ô nằm ở lớp text (p. 13) | read |
| Appendix A Method Details, A.1–A.5, gồm chứng minh và Eq. 6–7 (p. 18–21) | read |
| Appendix B Experimental Details, B.1–B.5, gồm prompt (p. 22–25) | read |
| Appendix C Additional Experimental Results, C.1–C.7 (p. 25–27; bảng đến p. 28) | read |
| Appendix D Additional Analysis Results, D.1–D.7 (p. 29–32; hình và bảng đến p. 38) | read |
| Supplementary material tách rời PDF | not read |
| Footnotes | none |
| Acknowledgments | none |
| Trang scan, hoặc bảng lưu dưới dạng ảnh | none |

**Supplementary material (`not read`).** Bản thảo nhắc tới code và kết quả tổng hợp được công bố kèm bài [App. B.1, p. 22], nhưng gói review chỉ có PDF. Nếu tác giả muốn phần kiểm tra khả năng chạy lại tính cả các tệp này, xin gửi một bản đọc được. Không card nào nói gì về nội dung của chúng.

Mọi phần nằm trong PDF đều đọc được. Cả 38 trang được đọc theo hai đường: trang render để thấy bảng và hình, và lớp text. `read` nghĩa là đã đọc nội dung, không có nghĩa là số liệu đã được kiểm chứng. Với hình dạng đồ thị, tôi đọc trục, chú giải, caption và hình dạng đường, không đo lại toạ độ từng điểm.

## Reviewer Configuration Cards

Số trang trong ngoặc vuông là số in ở chân trang. Mọi vị trí dưới đây đã được đối chiếu với PDF, nên không vị trí nào mang `[unverified]`.

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Area Chair giàu kinh nghiệm của ACL Rolling Review, phụ trách long paper thuộc regular submission (area none given, nên danh tính này không gắn với area nào). Chuyên đánh giá các bài về decoding cho multimodal LLM và các bài phân tích evaluation metric ở mức corpus. Nhiều năm điều phối review cho những bài vừa có định lý vừa có thực nghiệm trên nhiều benchmark, và quen tách riêng `Soundness`, `Excitement` và `Overall` theo review form của venue.
**Review Focus**:
  1. Đóng góp và phạm vi tuyên bố: kiểm tra từng mục trong danh sách ba contribution được trả lời ở phần nào và ở phạm vi nào; kiểm tra hai câu "the best worst-case guarantee among fixed trade-offs" và "the highest EW-F among label-free decoders across four benchmarks and two model families" có giữ cùng điều kiện giữa Abstract, danh sách contribution, bảng kết quả, Conclusion và Limitations hay không [Abstract, p. 1; §1, p. 2; Table 1, p. 6; App. C.2, p. 25; Table 13, p. 26; §6, p. 14; Limitations, p. 14–15]. Tiêu chí: `broad.claim-evidence-alignment`, `official.arr.form.soundness`.
  2. Tầm quan trọng với độc giả của venue: kiểm tra bài lập luận thế nào rằng số cảm xúc cần dự đoán là một câu hỏi đáng nghiên cứu, và người đọc không làm OV-MER có thể dùng lại điều gì từ kết quả về một trade-off chung cho mọi clip, từ kết quả về annotation density, và từ hai "practical consequences" [§1 và Figure 1, p. 1–2; §3.3, p. 3; §5.4 "Transfer across benchmarks", p. 14; App. D.7, p. 32; Limitations, đoạn 1, p. 14]. Tiêu chí: `official.arr.form.excitement`, `official.arr.form.overall`.
  3. Khai báo và khả năng truy vết: kiểm tra các khai báo về giấy phép dữ liệu và model, điều khoản sử dụng, phần được công bố và phần không được phân phối lại; kiểm tra chúng có nhất quán giữa thân bài và phụ lục, và có nêu rõ người đọc cần quyền truy cập gì để dùng lại kết quả hay không [Ethical Considerations, p. 15; App. B.1, p. 22; App. B.2, p. 22–23]. Tiêu chí: `broad.submission-traceability`, `official.arr.form.reproducibility`.
  4. Hiệu chỉnh phê bình: với mỗi điểm định ghi là weakness, kiểm tra điểm đó có thuộc danh sách H1–H17 của `official.arr.guidelines.invalid-criticisms` hay không; nếu có thì chuyển sang suggestion. Đây là kiểm tra chung, không phải nhận định về bản thảo.
**Will particularly care about**: Bài muốn được đánh giá chủ yếu như một phương pháp mới, như một phân tích về metric và annotation, hay cả hai; và mỗi loại đóng góp cần loại bằng chứng nào để đứng vững như một long paper [§1, danh sách contribution, p. 2].
**Possible blind spots**: Có thể tin phần chứng minh mà không đi từng bước, và có thể bỏ sót khác biệt nhỏ trong cách cài baseline hoặc trong quy trình gán nhãn. Card #2, Card #3 và Card #4 bù các phần này.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Nhà nghiên cứu statistical learning theory, chuyên về tối ưu F-measure và các metric không phân rã theo từng mẫu (non-decomposable metrics) trong multi-label classification. Từng làm về tuyến tính hoá metric và điều kiện fixed-point của quyết định tối ưu, về bảo đảm worst-case khi tham số chưa biết, và về paired bootstrap khi so nhiều hệ thống trên nhiều benchmark.
**Review Focus**:
  1. Phát biểu và chứng minh: kiểm tra điều kiện và phạm vi nêu trong thân bài có khớp với chứng minh hay không. Với Proposition 1, xem chiều thuận (chứng minh cho năm wheel), chiều ngược (một wheel, sai số bậc 1/n) và kết luận rằng điều kiện được thoả ở một rate duy nhất. Với Proposition 2, xem bất đẳng thức dẫn tới Eq. 6, phần chứng minh rằng không rate nào khác bảo đảm được share lớn bằng, và đoạn mở rộng sang năm wheel [§3.3, p. 3; §3.4, p. 4; App. A.2, p. 18–21].
  2. Các giả định nối lý thuyết với dữ liệu: kiểm tra bằng chứng cho từng bước. (a) Câu trả lời lấy mẫu được dùng như phân phối niềm tin: xem AUROC và ECE của group support [§3.2, p. 3; §5.1 "Calibration", p. 9; Figure 4(a) và Figure 4(b), p. 9; Table 19, p. 29]. (b) Reference chỉ khác câu trả lời ở density: xem cách đo s và κ, và cách chọn c = 1.5, d = 2 [§3.4, p. 3–4; Limitations, đoạn 2, p. 14; App. A.2 "Density ratio", p. 20; Table 6, p. 20]. (c) Objective label-free J đại diện cho EW-F trên human reference: xem so sánh λ = 1 với maximizer của J và với các rate cố định khác [§5.4 "The rate λ = 1", p. 14; App. A.2 "Remarks", p. 20–21; Table 27, p. 36].
  3. Suy luận thống kê: kiểm tra đơn vị resampling, số sampling run của từng backbone và cách phương sai giữa các run đi vào khoảng tin cậy, cách xử lý multiple comparisons, việc giữ cố định hyperparameter của decoder label-informed trong bootstrap, và phép nội suy khi so ở cùng kích thước [§4.1 "Evaluation", p. 5; App. C.6, p. 26–27; Table 17 và Table 18, p. 28; Table 24, p. 34].
  4. Chọn tham số và khả năng chạy lại: kiểm tra N, K, M và sampling settings được chọn trên dữ liệu nào, dữ liệu đó được tách khỏi phần đánh giá ra sao, và kết quả thay đổi thế nào khi các giá trị này thay đổi; kiểm tra thuật toán, seed, phiên bản model và prompt có được mô tả đủ để chạy lại hay không [§4.1 "Models and sampling", p. 5; Limitations, p. 15; Figure 3(a), p. 9; App. A.3 với Algorithm 1 và Algorithm 2, p. 21; App. B.1–B.4, p. 22–24; App. C.1 với Table 11 và Table 12, p. 25; App. C.3, p. 25; Table 14, p. 26].
  5. Thí nghiệm cô lập density: kiểm tra thinned references và ngưỡng phiếu của annotator giữ cố định những yếu tố nào, để thay đổi những yếu tố nào, và câu "Density alone is thus sufficient to change which setting is best" được đỡ ở phạm vi nào [§5.4 "Thinned references" và "Votes of the annotators", p. 13; Figure 7(c), p. 13; App. D.6, p. 32; Table 29, p. 36; Table 30 và Table 31, p. 37].
**Will particularly care about**: Những chỗ dùng "optimal", "guarantee" và "guaranteed share": mỗi câu đứng trên giả định nào, và khi chuyển sang human reference thì phần nào còn là định lý, phần nào là quan sát thực nghiệm [Abstract, p. 1; §3.3–§3.4, p. 3–4; Limitations, đoạn 2, p. 14].
**Possible blind spots**: Có thể coi emotion word và group là nhãn trừu tượng nên không hỏi chúng đo điều gì; có thể không nhận ra một baseline được cài khác với bản gốc. Card #4 và Card #3 bù các phần này.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Nhà nghiên cứu NLP lâu năm về multimodal emotion recognition với MLLM, từng xây hệ thống OV-MER theo cả hai hướng: fine-tuning và reinforcement learning với reward dựa trên emotion wheel, và ensemble lúc suy luận bằng voting hoặc nhiều agent. Theo sát dòng công trình self-consistency, MBR decoding và ghép nhiều câu trả lời của LLM, và biết rõ các benchmark OV-MER được xây dựng và chấm điểm thế nào.
**Review Focus**:
  1. Vị trí so với công trình trước: kiểm tra bài ghi nhận các phần kế thừa có đúng và đủ hay không (trade-off tuyến tính dùng chung cho metric mức corpus, tối đa hoá expected F-score, ghép tập từ nhiều mẫu), đối chiếu với phần bài nêu là mới, và xem quan hệ với Raina and Gales (2023), Kotte (2026) và Wan et al. (2026) được mô tả thế nào [§2, p. 2–3; §3.3, p. 3; §3.5, p. 4; App. C.4, p. 25–26; Table 15, p. 26].
  2. Độ trung thành của baseline: kiểm tra Agent-MER, MultiMER, USC, MBR, LLM fusion và các quy tắc voting được cài thế nào so với mô tả gốc: mỗi decoder nhận những câu trả lời nào, xử lý từ đồng nghĩa và từ ngoài official mapping ra sao, và dùng lưới hyperparameter nào [§4.1 "Baselines", p. 5; Table 1, p. 6; App. B.3, p. 23; App. B.4, p. 23–24].
  3. Nguồn của phần chênh lệch so với MBR và CLIP-F: kiểm tra các phân tích tách ba yếu tố (kết hợp thay vì chọn một câu trả lời, objective, số từ được giữ) đo điều gì, và phần giải thích trong thân bài có khớp với các bảng tương ứng hay không [§4.2, p. 5–7; §5.2, p. 10–11; §5.3, p. 11–12; Table 4, p. 10; Figure 6, p. 12; Table 21 và Table 22, p. 31; Table 24, p. 34].
  4. So sánh với hệ thống đã công bố: kiểm tra backbone, đầu vào hình ảnh, dữ liệu huấn luyện, số câu trả lời, nguồn và trạng thái công bố của từng con số trong Table 2 và Table 3, rồi xét cụm "on par with the strongest systems fine-tuned for the task" theo các điều kiện đó [Abstract, p. 1; §4.3, p. 7; Table 2 và Table 3, p. 8; App. C.7, p. 27]. Với chi phí, kiểm tra phép so latency và GPU time về prompt, phần cứng, bước tiền xử lý, mẫu clip được đo, và cấu hình của điểm EW-F đi kèm [§4.4 "Inference cost", p. 7; Figure 3(b) và Figure 3(c), p. 9; App. B.5, p. 24–25; Table 10, p. 24].
  5. Benchmark, extractor và cách chấm: kiểm tra phiên bản, số clip và protocol của bốn benchmark so với bản phát hành chính thức; vai trò của LLM extractor và giới hạn bốn nhãn; và các cách chấm khác (group level 2, F-score theo clip) cho thấy điều gì khi đặt cạnh EW-F level 1 [§4.1 "Datasets" và "Evaluation", p. 5; §5.1 "The extraction limit", p. 10; App. B.1 và Table 9, p. 22; App. B.2 "Extraction and scoring", p. 23; App. C.5, p. 26; Table 16, p. 27; App. D.2, p. 29; Table 20, p. 31].
**Will particularly care about**: Phần mới dành cho OV-MER là gì khi đặt cạnh những gì đã có về decoding và tối ưu F-measure, và từng phép so sánh dùng để đỡ phần đó có cùng điều kiện hay không [§2, p. 2–3; §3.5, p. 4; §4.2, p. 5–7].
**Possible blind spots**: Có thể coi EW-F và reference của benchmark là chuẩn có sẵn nên ít hỏi về giá trị đo lường của chúng; có thể dựa vào bảng điểm mà không kiểm lại cách tính khoảng tin cậy. Card #4 và Card #2 bù các phần này.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Nhà khoa học cảm xúc (affective science) làm việc giữa tâm lý học tri giác cảm xúc và phương pháp gán nhãn. Nghiên cứu cách người quan sát ở các ngôn ngữ và nền văn hoá khác nhau gọi tên cảm xúc pha trộn, human label variation, và construct validity của các hệ phân loại như emotion wheel. Từng tư vấn về hệ quả của automatic emotion inference đối với người được quan sát và người dùng đầu ra.
**Review Focus**:
  1. Reference đo điều gì: kiểm tra bài mô tả thế nào về đối tượng được gán nhãn (cảm xúc của nhân vật do người quan sát cảm nhận) và về cách tạo danh sách từ (điểm xuất phát của annotator, ngưỡng đồng thuận, tập nhãn được dùng), rồi kiểm tra "annotation density" được diễn giải thế nào từ các quy trình khác nhau đó [§4.1 "Datasets", p. 5; §5.4 "Estimating the reference size", p. 13; App. B.1, p. 22; Ethical Considerations, p. 15].
  2. Cảm xúc pha trộn hay các khả năng thay thế: kiểm tra bài phân biệt thế nào giữa một tập cảm xúc cùng có mặt và một danh sách khả năng khi model chưa chắc, từ tiêu đề và ví dụ mở đầu đến phần phân tích cặp cảm xúc và phần giới hạn [Title và §1, p. 1; §5.3 "Pairs of emotions", p. 12; Table 25, p. 35; Limitations, p. 15; Ethical Considerations, p. 15].
  3. Emotion wheel và ngôn ngữ như công cụ đo: kiểm tra việc gộp từ vào group level 1, các từ không có trong mapping, các clip bị loại khỏi một wheel, và việc dùng phụ đề dịch có ảnh hưởng tới cách hiểu kết quả theo từng benchmark hay không, và bài nói gì về các điểm này [App. A.1 và Figure 8, p. 18; App. B.1 và Table 9, p. 22; App. B.2 "Models", p. 22; §5.4 "Thinned references", p. 13].
  4. Stakeholder: kiểm tra bản thảo giả định ai được lợi khi decoder và OV-MER hoạt động đúng như mong muốn, ai chịu chi phí, và có nhóm nào không được xét tới trong dữ liệu, phần đánh giá hoặc phần thảo luận hay không; kiểm tra mỗi giả định đó được nêu ở đâu và kèm bằng chứng hoặc giới hạn nào [§1, p. 1–2; §4.4 "Inference cost", p. 7; App. B.1, p. 22; Limitations, p. 14–15; Ethical Considerations, p. 15].
  5. Dùng mức bất đồng để gắn cờ hoặc không đưa ra dự đoán: kiểm tra bằng chứng cho đề xuất này trên từng benchmark, và người dùng đầu ra sẽ nhận được gì trong trường hợp đó, kể cả khi clip không có cảm xúc nào trong reference [§5.1 "Disagreement", p. 9; Figure 4(d), p. 9; App. D.1 và Table 19, p. 29; Figure 9, p. 30; Limitations, đoạn 1, p. 14; Ethical Considerations, p. 15].
**Will particularly care about**: Người đọc một dự đoán dài sẽ hiểu là người trong clip có nhiều cảm xúc hay là model chưa chắc, và bài dẫn dắt cách hiểu đó ở đâu [Figure 2(d), p. 4; Ethical Considerations, p. 15].
**Possible blind spots**: Có thể đánh giá thấp giá trị của một kết quả chỉ nói về metric; có thể đòi thêm thí nghiệm vượt quá điều bài tuyên bố, và synthesizer cần tách phần đó thành suggestion. Không có chuyên môn để kiểm chứng minh hoặc cách cài baseline; Card #2 và Card #3 bù các phần này.

## Stakeholder Coverage

Seat: Card #4 (Peer Reviewer 3), Review Focus item 4
Check: kiểm tra bản thảo giả định ai được lợi khi decoder và OV-MER hoạt động đúng như mong muốn, ai chịu chi phí, và có nhóm nào không được xét tới trong dữ liệu, phần đánh giá hoặc phần thảo luận hay không; kiểm tra mỗi giả định đó được nêu ở đâu và kèm bằng chứng hoặc giới hạn nào [§1, p. 1–2; §4.4 "Inference cost", p. 7; App. B.1, p. 22; Limitations, p. 14–15; Ethical Considerations, p. 15]
Competence basis: identity của Card #4 nghiên cứu tri giác cảm xúc giữa các ngôn ngữ và nền văn hoá, và từng tư vấn về hệ quả của automatic emotion inference đối với người được quan sát và người dùng đầu ra. Card #2 (lý thuyết về metric) và Card #3 (hệ thống OV-MER) không có phần chuyên môn này trong identity.

## Review Strategy Recommendations
- This paper is highly cross-disciplinary; the disciplinary coverage strategy across reviewers is as follows:
  - NLP và decoding với MLLM là ngành cốt lõi, do Card #3 phụ trách [§2 "Open-Vocabulary MER" và "Inference-Time Aggregation", p. 2; §3.5, p. 4; §4, p. 5–7].
  - Lý thuyết quyết định và tối ưu F-measure do Card #2 phụ trách [§2 "F-Measure Optimization", p. 2; §3.2–§3.4, p. 3–4; App. A.2, p. 18–21].
  - Affective computing và gán nhãn cảm xúc do Card #4 phụ trách [§5.4, p. 12–14; App. A.1, p. 18; App. B.1, p. 22; Ethical Considerations, p. 15].
- Một số phần được nhiều ghế cùng đọc, nhưng mỗi ghế có câu hỏi riêng:
  - §5.4: Card #1 xem hai khuyến nghị thực hành có ý nghĩa gì với độc giả; Card #2 xem thí nghiệm có cô lập được density hay không; Card #4 xem density phản ánh quy trình gán nhãn nào.
  - App. B.1: Card #1 xem giấy phép và phần công bố; Card #2 xem dữ liệu dùng để chọn tham số; Card #3 xem phiên bản và protocol; Card #4 xem cách annotator tạo ra danh sách từ.
  - Các phép so với MBR và CLIP-F: Card #2 xem cách tính khoảng tin cậy; Card #3 xem nguồn của phần chênh lệch.
  - Các câu tuyên bố trong Abstract: Card #1 phụ trách "best worst-case guarantee" và "highest EW-F among label-free decoders" về mức nhất quán của phạm vi; Card #3 phụ trách "on par with the strongest systems fine-tuned for the task".
- Bài có hai loại bằng chứng: định lý phát biểu cho objective label-free J, và kết quả thực nghiệm đo bằng EW-F trên human reference [App. A.2 "Remarks" (iii), p. 21]. Mỗi nhận xét nên nói rõ đang bàn về loại nào. Synthesizer nên lấy Card #2 làm nguồn chính về chứng minh; ghế nào chưa tự kiểm chứng minh thì nên ghi rõ là chưa kiểm.
- Cả 10 criterion id trong Target Criteria Brief giữ nguyên hiệu lực cho cả panel. Các card không thêm, bớt, gán trọng số hay ràng buộc tiêu chí nào.
- Phần Limitations tự nêu nhiều điểm cụ thể [p. 14–15]. Trước khi ghi một điểm, reviewer nên xem tác giả đã tự nêu điểm đó chưa, và xử lý theo mục H16 trong brief.
- Độ dài nằm ngoài phạm vi theo thông báo của tác giả, nên không ghế nào lấy độ dài làm trọng tâm.
- Không thấy câu nào trong bản thảo nhắm vào reviewer hoặc panel. App. B.4 [p. 23–24] và App. B.5 [p. 24] có prompt dạng mệnh lệnh dành cho LLM, ví dụ "Please assume the role of an expert in the field of emotions". Đó là vật liệu thí nghiệm, reviewer đọc như dữ liệu.
- Một số bảng dùng chữ rất nhỏ, ví dụ Table 1 [p. 6], Table 24 [p. 34] và Table 28 [p. 36]. Khi trích số nên đối chiếu với lớp text thay vì chỉ đọc trên ảnh trang.
- Card #2 và Card #4 có thể đọc cùng một khái niệm theo hai cách: với Card #2, density là tham số s của một mô hình [§3.4, p. 3–4]; với Card #4, đó là kết quả của quy trình gán nhãn [App. B.1, p. 22]. Nếu hai ghế hiểu khác nhau về ý nghĩa của λ = 1, synthesizer nên giữ cả hai và nói rõ mỗi bên bàn về tuyên bố nào.
- Card #1 và Card #3 có thể lệch nhau, vì một bên cân nhắc ý nghĩa với độc giả rộng, một bên cân nhắc phần mới so với công trình đã có. Synthesizer nên giữ hai câu hỏi này tách biệt.
- Card #3 và Card #4 bổ sung cho nhau về benchmark: Card #3 xem việc dùng đúng protocol, Card #4 xem nhãn trong benchmark có nghĩa gì.
