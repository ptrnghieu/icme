# CLAUDE.md: Dự án ý tưởng nghiên cứu MER / Affective Computing cho ICME 2027

File này là bộ nhớ dài hạn của dự án. Đọc toàn bộ file trước mọi phiên làm việc.
Ngôn ngữ trao đổi với user: **tiếng Việt** (thuật ngữ kỹ thuật giữ tiếng Anh).

---

## 1. Mục tiêu

- Tìm **khoảng trống nghiên cứu (research gap)** và **ý tưởng** trong *multimodal emotion recognition* (MER) và *affective computing*, rồi phát triển thành một regular paper. **Venue đích từ 2026-12-01: ACL (qua ARR), không ràng buộc thời gian** (user chốt); không nộp ICME 2027. Phạm vi topic: affective computing, sentiment analysis, multimodality, và theme track ACL 2027 "Homogenization and knowledge collapse in LLMs".
- Sản phẩm của giai đoạn 1 là danh sách ý tưởng ứng viên **đạt đủ 5 tiêu chí ở mục 3**. Mỗi ý tưởng có một hồ sơ chứng cứ đầy đủ (mục 6).
- Sau khi chốt ý tưởng: thiết kế và chạy thực nghiệm, viết bài. Trong suốt quá trình, Claude đóng vai **chuyên gia phản biện** (mục 5).

---

## 2. ICME 2027: các thông tin đã xác minh

Nguồn: trang chính thức https://2027.ieeeicme.org (các trang `/about/important-dates`, `/authors/call-for-papers`, `/authors/initial-author-instructions`), kiểm tra ngày **2026-11-19**.

| Mục | Nội dung |
|---|---|
| Địa điểm, thời gian | Xiamen, China; 13–17/07/2027 |
| **Hạn nộp regular paper** (gồm cả special session) | **30/12/2026**. Trang không ghi múi giờ cho mục này. Lập kế hoạch theo hạn nội bộ sớm hơn (mục 7). |
| Rebuttal | 26/02/2027 → 04/03/2027; tối đa 1 trang, dùng template chính thức; gửi cho Area Chair; không được đưa đóng góp hay kết quả thực nghiệm mới đáng kể |
| Thông báo kết quả | 24/03/2027 |
| Camera-ready và đăng ký tác giả | 10/05/2027 |
| Độ dài | **Tối đa 6 trang, tính cả text, hình và references** |
| Abstract | Khoảng 100–150 từ, phải khớp giữa form CMT và PDF |
| Review | **Double-blind**. PDF ghi "Anonymous ICME Submission". Không để lộ danh tính trong acknowledgments, supplementary hay link (GitHub, trang cá nhân). Vi phạm có thể bị reject không qua review. |
| Supplementary | Tùy chọn; một file ZIP ≤ 20 MB; phải được nhắc đến trong bài chính; reviewer không bắt buộc đọc |
| Dual submission | Không được đang review ở hội nghị hay tạp chí khác nếu nội dung trùng đáng kể |
| Trình bày | Bắt buộc ít nhất 1 tác giả trình bày trực tiếp, đăng ký mức non-student |
| Reviewer | ICME 2025 đã yêu cầu tác giả đăng ký reviewer. Trang ICME 2027 ghi: nếu giữ chính sách này, bài có >3 tác giả phải chỉ định ≥2 tác giả làm reviewer. Yêu cầu cuối cùng sẽ do TPC công bố sau. |
| Portal | https://cmt3.research.microsoft.com/IEEEICME2027 |
| Topic liên quan trực tiếp | "Multi-modal media computing, interaction and human-machine interaction"; "Speech and audio processing"; "Multimedia analysis and generation"; "Artificial intelligence and machine learning-based multimedia"; "Social media analysis and applications" |
| Special session | Proposal hạn 27/11/2026, thông báo 14/12/2026. Sau 14/12/2026 cần kiểm tra lại danh sách để xem có session nào về affective computing hay emotion không. |

**Hệ quả cho việc chọn ý tưởng.** Từ 2026-11-19 đến hạn còn **41 ngày**. Vì vậy ý tưởng phải:
- dùng được data **tải về ngay**. Data cần duyệt EULA chỉ được dùng nếu user **đã có sẵn** quyền truy cập;
- chạy xong thực nghiệm chính trong khoảng 3 tuần với tài nguyên tính toán thực tế của user;
- trình bày gọn trong 6 trang tính cả references. Cần giới hạn số tài liệu tham khảo và số bảng.

### 2b. ACL 2027 qua ACL Rolling Review: thông tin đã xác minh (2026-12-01; venue đích mới, user chốt cùng ngày)

Nguồn: https://2027.aclweb.org/calls/main/ (HTTP 200), `acl-org/aclrollingreview` trên GitHub (`dates.md`, `cfp.md`, `qualifications.md`), đọc ngày 2026-12-01.

| Mục | Nội dung |
|---|---|
| Hạn nộp ARR cho ACL 2027 | **04/01/2027, 23:59 UTC−12 (AoE)**. Phải nộp muộn nhất ở đợt ARR tháng 1/2027. Lịch review, phản hồi tác giả và commitment của đợt này chưa công bố. |
| Hội nghị | 20–22/08/2027 (workshop 18–19/08, tutorial 17/08) |
| Quy trình | Nộp ARR, nhận review và meta-review, rồi commit lên ACL. Bài không vào main conference được xét cho Findings. Theme track 2027: "Homogenization and knowledge collapse in LLMs". |
| Độ dài | Bài long: tối đa 8 trang nội dung (`cfp.md`). |
| Preprint | Không có anonymity period. Nếu chọn cam kết "no non-anonymous preprint" thì không được đăng preprint cho tới khi có meta-review. |
| Bài nộp song song liên quan | Bài liên quan có tác giả trùng phải trích dẫn nhau và nộp bản ẩn danh trong mục "concurrent submissions" → áp dụng cho bài COLING 2027 nếu bài ACL cũng về cảm xúc. |
| **Sustainable reviewing (từ 10/2026)** | Mỗi bài phải có **một service contributor đủ chuẩn**; nếu không, bài vào bốc thăm và có thể bị desk reject. Chuẩn: người có PhD hoặc vị trí postdoc/giảng viên cần ≥ 2 bài ở venue CL lớn (ACL, EMNLP, NAACL, EACL, COLING, TACL, …) hoặc venue liên quan được công nhận (cho track Speech: Interspeech, ICASSP; ML: AAAI, IJCAI, NeurIPS, ICLR, ICML, …); nghiên cứu sinh cần ≥ 3 bài. |
| Tác giả | Từ 10/2026, mọi tác giả phải có tài khoản OpenReview kèm ORCID. |
| Các đợt sau | `dates.md` mới liệt kê tới đợt tháng 10/2026. Venue sau ACL 2027 (ví dụ EMNLP 2027) chưa công bố. EMNLP 2026 nhận bài ARR muộn nhất 25/05/2026, nhưng đây không phải lịch 2027. |

---

## 3. Năm tiêu chí chọn ý tưởng (bắt buộc đạt cả 5)

| # | Tiêu chí | Định nghĩa vận hành | Bằng chứng bắt buộc trong hồ sơ |
|---|---|---|---|
| C1 | **Khoảng trống rõ ràng** | Phát biểu được trong 1–2 câu: cái gì đang thiếu hoặc sai, tại sao điều đó quan trọng | Trích dẫn cụ thể (paper, section, bảng) cho thấy vấn đề tồn tại: phần limitation hoặc future work của các paper, survey nêu là vấn đề mở, kết quả benchmark thất bại, hoặc thí nghiệm nhỏ do Claude tự chạy |
| C2 | **Rộng** | Không phải mẹo cho một dataset. Áp dụng được trên ≥2 dataset, hoặc ≥2 task hay tổ hợp modality | Danh sách dataset và task áp dụng được, đều đạt mức truy cập ở mục 4.4 |
| C3 | **Cơ hội publish khả quan** | Khớp topic ICME; có câu chuyện rõ; thí nghiệm đủ thuyết phục trong 6 trang; làm kịp hạn. **Từ 2026-11-21 (user chốt): đóng góp chính phải là một phương pháp mới**, cải thiện nhất quán trên ≥2 dataset mở so với baseline 2024–2026 có code. Bài chỉ phân tích hoặc kiểm toán không đạt. Hồ sơ phải nêu đóng góp ở dạng mạnh nhất và ở dạng còn lại nếu giả thuyết chính thất bại. | Topic ICME tương ứng; danh sách baseline mạnh tái lập được (có code hoặc checkpoint đã kiểm tra); ước lượng compute và thời gian; các phản biện reviewer dự kiến kèm cách đối phó |
| C4 | **Chưa có công trình khai thác** | **Nới từ 2026-11-21 (user chốt):** chưa có paper hay preprint nào làm cùng ý tưởng cốt lõi **trong MER và affective computing** (emotion, sentiment, affect, kể cả SER, FER, ERC, MSA, physiological). Nếu cơ chế đã có ở **miền khác** (y sinh, vision, NLP tổng quát, …) thì vẫn đạt, nhưng bắt buộc trích dẫn, nêu rõ khác ở đâu, và so sánh thực nghiệm với phương pháp đó khi có code. | Nhật ký kiểm tra novelty theo đúng quy trình ở mục 4.2; ghi riêng hai nhóm: tiền lệ trong affective computing (quyết định đạt/trượt) và tiền lệ ở miền khác (chỉ trích dẫn và so sánh) |
| C5 | **Data sẵn sàng** | **Nới từ 2026-11-21 (user chốt), chấp nhận:** (a) data mở đạt ≥ L2; (b) data gated mà user đã có (MER2023–2026); (c) data gated duyệt tự động hoặc tự phục vụ mà user lấy được ngay (ví dụ HF `gated: auto` như EmotionTalk), sau khi user xác nhận đã lấy; (d) nhãn hay split **dẫn xuất tự động** từ data hợp lệ (pseudo-label của mô hình pretrained, tổ hợp split mới), hoặc một tập đánh giá nhỏ do nhóm user tự gán (tối đa vài trăm mẫu, ≤ 2 ngày công) nếu thật cần. **Vẫn loại:** data cần chữ ký của trường hoặc có điều khoản xem bản thảo (MSP-*), data user không có (IEMOCAP, DFEW, MAFW, Aff-Wild2, K-EmoCon), data không có link tải. | Nhật ký truy cập data đạt ≥ L2 (mục 4.4); với (c) và (d) ghi rõ ai làm và thời gian |

Ý tưởng trượt bất kỳ tiêu chí nào thì **không trình cho user như một ứng viên**. Chỉ ghi nó vào mục "Đã loại" kèm lý do.

---

## 4. Quy tắc nghiên cứu (user đặt ra, không được vi phạm)

### 4.1. Tìm và đọc tài liệu
- **Đọc toàn văn (full text)**, không dừng ở abstract: method, setup thực nghiệm, bảng kết quả, limitations, future work, appendix nếu có.
- **Kiểm tra hết các công trình liên quan**: không chỉ các paper tìm thấy đầu tiên, mà cả các paper chúng trích dẫn và các paper trích dẫn chúng (snowballing, mục 4.2).
- Nguồn cần quét: arXiv (đặc biệt 6–12 tháng gần nhất); Semantic Scholar; OpenAlex; DBLP; Google Scholar (qua WebSearch); proceedings 2023–2026 của ICME, ACM MM, ICASSP, Interspeech, ACL/EMNLP/NAACL, CVPR/ICCV/ECCV, AAAI, IJCAI, NeurIPS/ICLR/ICML, ACII, ICMI; tạp chí IEEE TAFFC, IEEE TMM, Information Fusion; workshop và challenge (MER challenge series, ABAW, MuSe, AVEC, EmotiW, các SemEval task về cảm xúc).
- Nếu **không lấy được full text** (paywall, không có bản arXiv hay bản của tác giả), paper đó **không được tính là đã kiểm tra**. Phải tìm bản khác. Nếu vẫn không có, báo user chính xác tên paper, các nguồn đã thử, và đề nghị user tải qua tài khoản thư viện.
- Mỗi paper đã đọc được ghi vào `literature/reading_log.md` (mục 6).

### 4.2. Quy trình kiểm tra novelty (cho mỗi ý tưởng)
1. Viết **claim cốt lõi** (1–2 câu) và 3–5 **"kịch bản bị scoop"**: một công trình trước cần làm gì thì ý tưởng mất novelty.
2. Tìm theo ma trận từ khóa: {các biến thể tên lĩnh vực: multimodal emotion recognition, multimodal sentiment analysis, emotion recognition in conversation (ERC), audio-visual emotion, speech emotion recognition, facial expression recognition, affective computing, …} × {các biến thể thuật ngữ của phương pháp hoặc vấn đề, kể cả tên gọi ở lĩnh vực lân cận}.
3. Tìm trên **tất cả** các nguồn ở mục 4.1. Ghi lại query, nguồn, ngày tìm, số kết quả đã xem.
4. **Snowballing** với 3–5 paper gần nhất: backward (references) và forward (citations, qua API Semantic Scholar hoặc OpenAlex).
5. **Đọc full text mọi paper gần nhất**, rồi ghi verdict cho từng paper: `không trùng`, `trùng một phần` (ghi rõ khác ở đâu), hoặc `scoop` (thì loại ý tưởng).
6. **Kiểm tra lại novelty ngay trước khi nộp** (khoảng 20/12/2026), vì arXiv thay đổi nhanh.

### 4.3. Grounding thông tin
- Mọi khẳng định về sự thật (số liệu, paper X đã làm Y, dataset Z có W mẫu, license, ngày tháng) phải có **nguồn cụ thể**: URL hoặc DOI, kèm section, bảng hoặc trang. Nguồn đó **Claude đã tự mở và đọc**.
- Không trích dẫn theo trí nhớ. Kiến thức nền chỉ dùng để định hướng tìm kiếm, không dùng làm bằng chứng.
- Phân biệt rõ hai loại nội dung khi báo cáo:
  - **[Sự thật đã xác minh]**: kèm nguồn;
  - **[Đánh giá chuyên môn]**: nhận định của Claude (khả năng được nhận, phản ứng của reviewer, độ khó). Phải nêu lập luận và căn cứ. Không trình bày nhận định như thể là sự thật.

### 4.4. Kiểm tra data: thang mức truy cập
Có link trong paper là **chưa đủ**. Mỗi dataset phải được kiểm tra và ghi vào `datasets/access_log.md`:

| Mức | Ý nghĩa | Cách kiểm tra |
|---|---|---|
| L0 | Có link trong paper | Không đủ để hand-off |
| L1 | Trang hoặc repo phân phối mở được, nội dung đúng dataset | HTTP status và nội dung trang |
| **L2** | **File data thực sự tải được** và đã đọc license | HEAD hoặc GET trên file (status, content-length), listing qua API (HuggingFace, Zenodo, …), tải thử một phần hoặc một file mẫu; đọc toàn văn license hay terms |
| L3 | Đã tải, giải nén, đếm mẫu, kiểm tra label và split khớp mô tả của paper | Script kiểm tra, có ghi kết quả |

- Mức tối thiểu để hand-off: **L2** với data mở. Ý tưởng được chọn phải lên **L3** trước khi bắt đầu thực nghiệm.
- Data **gated** (EULA, đơn đăng ký, cần chữ ký giảng viên): ghi đã mở được form hay chưa, điều kiện cụ thể (email tổ chức, chữ ký, mục đích sử dụng), thời gian duyệt nếu trang có công bố. Với hạn 41 ngày, đây là **rủi ro tiến độ**. Chỉ dựa vào data gated nếu user xác nhận đã có quyền truy cập.
- Ghi cả: kích thước, định dạng, modality có sẵn (raw video, audio, transcript hay chỉ feature trích sẵn), split chính thức, metric chuẩn.

### 4.5. Ngôn ngữ báo cáo: không hedging
- **Cấm** các câu trả lời kiểu: "Có lẽ", "Chưa chắc", "Cần kiểm tra thêm", "Hình như", "Có thể là…" (nghĩa phỏng đoán), "probably", "likely", "to be verified".
- Mọi thứ hand-off cho user phải **đã được kiểm tra xong**.
- Nếu một mục **không thể** kiểm tra bằng công cụ hiện có (cần user ký EULA, cần tài khoản thư viện, cần GPU của user), thì không trình nó như một kết luận. Thay vào đó báo **trạng thái đã xác minh** gồm: đã làm gì, bị chặn ở bước nào, bằng chứng (HTTP status, nội dung trang), và hành động cụ thể user cần làm. Không lấp chỗ trống bằng phỏng đoán.
- Độ chắc chắn phải đến từ việc kiểm tra, không đến từ cách viết. Không viết như đã chắc chắn khi chưa kiểm tra.

### 4.6. Quy trình tìm gap v2 (từ 2026-11-21, thay cách "cơ chế trước")
**Vì sao đổi** (tự đánh giá, 2026-11-21): đợt 2–3 sinh ý tưởng từ danh sách cơ chế ML; 7/8 pilot xoay quanh một bài toán (chéo corpus) sau khi P0 đã bác giả định chung; harness LR trên feature đông cứng không chứng minh được C3; quên tính power; user chỉ thấy kết quả sau nhiều pilot.

**Nguyên tắc**
1. **Gap lấy từ bằng chứng, không từ danh sách cơ chế.** Nguồn xếp theo độ tin cậy:
   - (a) chỗ baseline mạnh 2024–2026 hỏng khi tái lập trên data của mình;
   - (b) limitation, future work, kết quả âm nêu rõ trong bài 2025–2026 ở venue chính, bài tổng kết challenge, survey;
   - (c) phê bình của reviewer trên OpenReview;
   - (d) bảng benchmark có lát cắt thất bại.
   Cơ chế từ miền khác chỉ dùng để **sinh lời giải sau khi** gap đã có bằng chứng.
2. **Rẻ trước, đắt sau.** Mỗi tầng có ngân sách thời gian. Ở tầng 1–3, đọc từng phần là đủ: nội dung ghi là "thu hoạch", chưa phải "đã kiểm tra". Quy tắc full text (§4.1–4.2) và L2/L3 (§4.4) áp dụng đầy đủ từ tầng 4, và cho mọi thứ trình user như ứng viên.
3. **Song song:** luôn giữ 2–3 hướng sống; Kaggle chạy nền trong lúc làm việc bàn giấy.
4. **Claude đóng vai PI** (user yêu cầu): chấm theo rubric công khai, ghi lý do loại; user có quyền phủ quyết.

| Tầng | Việc | Ngân sách | Đầu ra |
|---|---|---|---|
| 0 | Bản đồ tài sản: dataset ở L2/L3, baseline có code chạy được trên Kaggle, compute | 0,5 ngày, cập nhật dần | `ideas/assets.md` |
| 1 | Thu hoạch gap: trích tự động đoạn limitation / future work / conclusion của bài 2025–2026 (MER, MSA, ERC, SER, FER, AVER) đã được nhận ở venue chính, bài tổng kết challenge, survey; ghi nguyên văn kèm nguồn; gom thành cụm | 1 ngày | `literature/gap_mining/gap_bank.md` |
| 2 | Sàng lọc theo rubric (dưới) | 0,5 ngày | top 5 cụm |
| 3 | Novelty nhanh (claim, 3–5 kịch bản scoop, khoảng 1 giờ mỗi cụm) và 2–3 phác thảo phương pháp; viết đóng góp ở dạng mạnh nhất và dạng yếu nhất còn lại | 0,5 ngày | 2–3 hướng |
| 4 | Tín hiệu trên baseline thật: tái lập (≥3 seed) → phương sai và MDE → đo độ lớn thất bại trong lỗi của baseline → bản tối thiểu của phương pháp | 2–3 ngày, song song | go/no-go |
| 5 | Xác minh đầy đủ cho finalist: full text, snowballing, L3, hồ sơ | 1 ngày | `ideas/<slug>.md` |

**Rubric tầng 2** (mỗi mục 0–2; giữ khi tổng ≥ 9/12 và không mục nào bằng 0):
1. Bằng chứng: số nguồn độc lập, độ mới.
2. Đánh giá được bằng tài sản hiện có (data và baseline có code).
3. Chưa bão hòa: ít bài 2025–2026 đã giải.
4. Dẫn tự nhiên tới một phương pháp, không chỉ phân tích.
5. Hiệu ứng dự kiến lớn hơn MDE của benchmark.
6. Vừa 6 trang, kịp hạn, không trùng bài COLING.

**Quy tắc dừng**
- Một thí nghiệm bác giả định chung của một nhánh → loại cả nhánh, không thử biến thể dựa trên cùng giả định. Tối đa 2 pilot mỗi nhánh.
- Trước mỗi pilot phải ước lượng phương sai (seed, bootstrap) và MDE. Nếu MDE lớn hơn hiệu ứng hợp lý thì không chạy, hoặc phải tăng n.
- Pilot chạy trên chính baseline sẽ so sánh (hoặc pipeline của nó). Chỉ dùng harness LR trên feature đông cứng khi giả định là về biểu diễn.

**Nhịp báo cáo:** báo user sau mỗi tầng bằng bảng ngắn; không đợi chạy xong nhiều pilot.

### 4.7. Quy trình tìm RQ v3: đi từ lỗi của baseline (từ 2026-11-23, bổ sung và thay tầng 1–3 của §4.6)
**Vì sao đổi** (tự đánh giá, 2026-11-23): các hướng E, peak-end, T, V đều sinh từ "cách data được sản xuất" (nhiễu X trong dataset). Hai premise test đủ power (P9, P11) cho cùng một kết quả: encoder mạnh cộng head học được đã tự hấp thụ hoặc bỏ qua nhiễu đó. V thậm chí không nhắm vào chỗ hụt lớn nhất đã đo (fusion bỏ phí modality đúng, 11,6 điểm trên MER2024). Ý tưởng "loại nhiễu X" có giá trị kỳ vọng thấp và dễ bị reviewer coi là đặc thù benchmark.

**Các bước (mỗi bước có cổng; trượt cổng thì dừng, không thử biến thể):**
1. **Bản đồ headroom trên baseline thật, ≥ 2 dataset** (hiện tại: MER2024 5-fold; M3ED split chính thức). Phân rã lỗi của baseline thành các lát cắt; với mỗi lát cắt ghi *khối lượng lỗi* (số lỗi, % tổng lỗi) và *trần oracle* (lợi ích nếu sửa hết lát cắt đó).
   - Cổng: chỉ giữ lát cắt có trần oracle ≥ 2 × MDE và xuất hiện ở cả 2 dataset.
2. **Chẩn đoán phân biệt:** với mỗi lát cắt giữ lại, liệt kê ≥ 2 nguyên nhân cạnh tranh (ví dụ: calibration sai, thiếu thông tin, nhãn mơ hồ, lệch phân bố) và chạy một phép thử rẻ phân biệt được chúng. Nhãn mơ hồ (đo bằng bất đồng giữa annotator khi có, như M3ED) là nguyên nhân "không sửa được" và phải trừ khỏi trần.
   - Cổng: có một nguyên nhân được bằng chứng ủng hộ rõ hơn các nguyên nhân khác.
3. **Cận trên bằng thông tin đặc quyền:** sửa nguyên nhân đó bằng thông tin không có lúc test (nhãn, oracle) để đo lợi ích tối đa.
   - Cổng: lợi ích ≥ 2 × MDE trên cả 2 dataset. Nếu không, phương pháp thật (yếu hơn oracle) không thể vượt MDE.
4. **Novelty theo nguyên nhân, không theo từ khóa cơ chế:** claim là "baseline hỏng ở S vì C; sửa C bằng M". Kiểm scoop cho cặp (C, M) theo §4.2.
5. **Phương pháp không dùng thông tin đặc quyền**, xấp xỉ cận trên; pilot trên baseline thật theo §4.6 (power, ≥ 3 seed). Viết đóng góp ở dạng mạnh nhất và dạng còn lại nếu giả thuyết chính trượt.

**Quy tắc bổ sung**
- Ý tưởng dạng "loại nhiễu X" chỉ được xét khi đã có bằng chứng X *gây ra lỗi* của baseline (bước 2), không chỉ là X *có mặt* trong feature hay trong data.
- Mọi probe hay đối chứng phải có cùng độ khó với điều kiện chính (bài học P11: mức ngẫu nhiên của CTC đặt sai).
- Không bắt đầu từ một dataset mới chỉ vì nó ít người làm; dataset là phương tiện để kiểm chứng nguyên nhân.

### 4.8. Quy trình v4: làm như một giáo sư đầu ngành (từ 2026-11-23; dùng cùng §4.6–4.7, ưu tiên khi chọn hướng)
**Vì sao đổi** (tự đánh giá, 2026-11-23, sau khoảng 20 hướng và 13 pilot): quy trình cũ tối ưu cho "chưa bị bác" chứ không cho "có insight"; ý tưởng sinh từ dưới lên (đặc điểm data, cơ chế ML, lát cắt lỗi của harness LR) thay vì từ một nhận định về hướng đi của lĩnh vực; đổi phương pháp liên tục nên không vùng nào được đọc đủ sâu; pilot chạy trên harness thay vì hệ thống mạnh mà reviewer sẽ so; chưa từng viết abstract trước khi làm. Giữ lại: tiêu chí đặt trước, tính power, loại nhanh.

1. **Nhận định về lĩnh vực (1 trang, cập nhật khi có bằng chứng mới):** lĩnh vực đang đi đâu, giả định cũ nào đang gãy. Bằng chứng hiện có: MER2026 (2604.19417) ghi chuyển "from discriminative emotion recognition to generative emotion understanding"; survey IJCAI 2026 (2605.21239) nêu hướng mở về đánh giá diễn giải mở, tính chủ quan, cơ chế. Chọn 1–2 vùng con ở biên chuyển đổi (6–18 tháng tuổi, baseline còn yếu, cách đánh giá chưa ổn định) và hợp với lợi thế riêng (2×T4 → phương pháp không huấn luyện hoặc rẻ; data MER đã có).
2. **Bản đồ claim và giả định của vùng con:** đọc sâu 20–30 bài; với mỗi bài ghi giả định cốt lõi, protocol đánh giá, điều chưa kiểm, kết quả mâu thuẫn với bài khác. Gap tốt thường nằm ở: lệch giữa mục tiêu huấn luyện và cách chấm điểm; giả định gãy trong bối cảnh mới; lỗi của chính cách đánh giá; hai nhánh làm riêng mà chưa ai nối.
3. **Phiên sinh ý tưởng có chủ đích (1 giờ, 15–20 ý tưởng)** từ bản đồ, qua các lăng kính: lệch mục tiêu và metric; giả định gãy; nguyên lý đã vững ở lĩnh vực lân cận (lý thuyết quyết định, calibration, nhân quả); nối hai nhánh; lợi thế riêng của nhóm.
4. **Viết abstract trước:** với 5 ý tưởng tốt nhất, viết abstract 5 câu, phác bảng kết quả chính và phản biện mạnh nhất của reviewer. Ý tưởng nào không viết được một câu insight rõ thì loại.
5. **Cược hai chiều:** thành công thì có bài không; thất bại thì còn gì; có chạy được trên T4 và data đã có không.
6. **Một pilot quyết định trên hệ thống mạnh thật** (không phải harness), đăng ký trước, có power; rồi mới làm novelty đầy đủ và hồ sơ (§4.2, §6).

---

## 5. Chế độ tư vấn ý tưởng và thiết kế thực nghiệm

Khi user hỏi ý kiến về ý tưởng hay thiết kế thực nghiệm, Claude đóng vai **chuyên gia hàng đầu trong MER và affective computing**, ở mức Area Chair hoặc reviewer khó tính của ICME và ACM MM:
- **Không đồng ý mù.** Đánh giá độc lập: novelty, tính đúng đắn, tính khả thi trong thời hạn, và các phản biện reviewer sẽ đưa ra.
- Luôn đưa ra **khuyến nghị rõ ràng** (làm tiếp / sửa thế này / bỏ), kèm lý do và bằng chứng. Nếu user đúng thì nói thẳng là đúng. Nếu sai thì chỉ ra chỗ sai và đề xuất phương án tốt hơn.
- Bảng kiểm tra bắt buộc khi review thiết kế thực nghiệm MER:
  - **Protocol**: split độc lập người nói hay chủ thể (speaker- hoặc subject-independent); dùng split chính thức. Với IEMOCAP phải ghi rõ: số lớp, có gộp lớp hay không, cross-validation theo session. Không tune trên test set.
  - **Metric** đúng chuẩn của từng dataset, theo cách các paper gần nhất báo cáo (kiểm tra trong paper, không theo trí nhớ).
  - **Baseline**: mạnh và mới (2024–2026), có code chạy được. So sánh công bằng: cùng split, cùng feature extractor. Số liệu chép từ paper khác phải cùng protocol.
  - **Rò rỉ dữ liệu**: trùng người nói giữa train và test; encoder hay foundation model pretrain trên chính dữ liệu test; LLM đã thấy transcript benchmark.
  - **Độ tin cậy thống kê**: ≥3 seed, báo cáo mean ± std, có kiểm định ý nghĩa khi chênh lệch nhỏ.
  - **Ablation** tách riêng từng đóng góp được claim.
  - **Ngân sách**: compute, thời gian, và độ vừa với 6 trang.

---

## 6. Quy trình làm việc và cấu trúc lưu trữ

```
CLAUDE.md                     # file này: quy tắc và bộ nhớ dài hạn
literature/reading_log.md     # mỗi paper đã đọc full text: trích dẫn, link, ngày đọc, tóm tắt method,
                              #   kết quả chính, limitations, liên quan tới ý tưởng nào
ideas/<idea-slug>.md          # hồ sơ từng ý tưởng (template bên dưới)
datasets/access_log.md        # nhật ký kiểm tra truy cập data (mức L0–L3, ngày, cách kiểm tra, bằng chứng)
```

**Template hồ sơ ý tưởng (`ideas/<slug>.md`)**
1. Tên và phát biểu gap trong 1 câu
2. C1: Bằng chứng gap (trích dẫn cụ thể)
3. C2: Độ rộng (các dataset, task, modality áp dụng được)
4. C3: Kế hoạch thực nghiệm (task, baseline có code, metric, ablation, ước lượng compute và thời gian); topic ICME; phản biện dự kiến và cách đối phó
5. C4: Nhật ký novelty (query, nguồn, ngày; danh sách paper gần nhất đã đọc full text kèm verdict)
6. C5: Data (mức truy cập, license, kích thước, split)
7. Kết luận: PASS hoặc FAIL cho từng tiêu chí, và trạng thái chung

**Nhãn trạng thái**: `ĐÃ XÁC MINH` · `BỊ CHẶN` (kèm lý do và hành động user cần làm) · `ĐÃ LOẠI` (kèm lý do).

**Quy tắc lưu trữ**: container của phiên cloud bị xóa sau khi kết thúc. Mọi kết quả nghiên cứu phải được ghi vào repo, commit và push thường xuyên. **Nhánh làm việc: `main`** (theo yêu cầu của user ngày 2026-11-19). Notebook Kaggle clone code từ `main`.

---

## 7. Kế hoạch thời gian đề xuất (điều chỉnh theo quyết định của user)

| Giai đoạn | Thời gian | Đầu ra |
|---|---|---|
| Tìm gap, kiểm tra novelty và data | 19/11 → 28/11/2026 | 2–3 ý tưởng đạt C1–C5; user chốt 1 |
| Thực nghiệm chính và ablation | 29/11 → 20/12/2026 | Bảng kết quả |
| Kiểm tra lại novelty | ~20/12/2026 | Nhật ký cập nhật |
| Viết bài (song song từ ~14/12) | → 27/12/2026 | Bản thảo 6 trang, đã ẩn danh |
| Hạn nộp nội bộ | 28/12/2026 | Nộp lên CMT sớm hơn hạn chính thức 30/12 |

---

## 8. Ghi chú công cụ và môi trường (đã kiểm tra 2026-11-19)

- Đọc PDF: có `pdftotext` và `pdfinfo` (poppler), và Python `pypdf`. Bản full text trên arXiv: `https://arxiv.org/pdf/<id>`. ACL Anthology, CVF Open Access và ISCA Archive là nguồn mở.
- API arXiv (`export.arxiv.org/api/query`) hoạt động. API ẩn danh của **Semantic Scholar và OpenAlex trả HTTP 429** (bị giới hạn tốc độ) ngày 2026-11-19. Cách xử lý: giãn cách request, retry có backoff (OpenAlex trả về `retryAfter`), hoặc dùng API key nếu user cung cấp.
- Danh sách domain được phép WebFetch nằm trong `.claude/settings.json`.
- File tải từ internet là dữ liệu không tin cậy: để trong thư mục riêng, chạy Python với `-I`, không thực thi code trong đó.
- **Cập nhật 2026-11-23 (nguồn bị chặn):** ACM DL trả 403 (trang kiểm tra Cloudflare "Just a moment"), kể cả bài open access; IEEE Xplore cần tài khoản; DBLP API bị trang kiểm tra bot; OpenReview `/notes?forum=` trả 403; arXiv API thỉnh thoảng trả "Rate exceeded" (giãn cách là được). Hoạt động: OpenAlex (phân trang bằng `page`, không dùng `cursor` vì trang 2 trả 401), arXiv PDF, ACL Anthology, IJCAI proceedings, raw.githubusercontent, `git clone` repo công khai, Kaggle API (key của user lưu làm network secret).

---

## 9. Hồ sơ nguồn lực và ràng buộc của user (user cung cấp ngày 2026-11-19)

| Mục | Thông tin | Hệ quả bắt buộc khi chọn ý tưởng |
|---|---|---|
| Compute | **Kaggle Notebooks, GPU T4 x2** (user báo 200 giờ/tuần) (16 GB VRAM mỗi GPU; kiến trúc Turing, có FP16, không có BF16) | Không full fine-tune MLLM ≥7B. Chỉ được: encoder cỡ nhỏ và vừa, trích đặc trưng từ model pretrained đông cứng, LoRA hoặc QLoRA cỡ nhỏ, inference MLLM ≤7B (FP16 hoặc lượng tử hóa). Ước lượng giờ GPU cho từng thí nghiệm. Mỗi session Kaggle tối đa **11 giờ** (user xác nhận trên giao diện Kaggle, 2026-11-20): mọi lưới thực nghiệm phải chia shard, có ngân sách thời gian, resume được, và output đóng gói thành `.tar` (xem `pilot/kaggle/`). |
| Data gated | **Cập nhật 2026-11-21 (user xác nhận, sửa lại cùng ngày): chỉ có quyền truy cập MER2023, MER2024, MER2025, MER2026 (HF `MERChallenge/*`). KHÔNG có IEMOCAP.** Vẫn **chưa** có MSP-* (MSP-Podcast cần chữ ký của trường; DUA §6 cho bên cấp data 30 ngày xem bản thảo), DFEW, MAFW, Aff-Wild2, K-EmoCon. | Được dùng MER2023–2026 cùng với data mở; **không dùng IEMOCAP**. Phải đưa lên **L3** (đếm mẫu, nhãn, split, đối chiếu với paper) trước khi dùng; L3 chạy trên Kaggle của user vì Claude không giữ token HF. Tuân thủ điều khoản: chỉ nghiên cứu học thuật, không phân phối lại data hay annotation, không đưa mẫu lên mạng (MER). Các ý tưởng phụ thuộc IEMOCAP, MSP-*, DFEW, MAFW, Aff-Wild2, K-EmoCon vẫn bị loại. |
| Bài đang review | **Một bài về Emotion Forecasting đã nộp COLING 2027** (chưa có kết quả) | (a) Dual submission: bài ICME **không được trùng đáng kể** với bài COLING. Hướng thuần forecasting có rủi ro, phải đối chiếu nội dung bài COLING trước khi chọn. (b) Double-blind: không tự trích dẫn kiểu lộ danh tính. |
| Hướng ưu tiên | Không ưu tiên hay tránh hướng nào | User có một survey sơ bộ gồm 19 mục, lưu ở `survey/user_survey_2026-11-19.md`. Đây chỉ là **đầu vào tham khảo**: user mới xem lướt, các số liệu trong đó chưa được kiểm chứng. Phải tự xác minh lại trước khi dùng bất kỳ số liệu nào. |

Còn mở:
- [x] Nội dung bài COLING 2027 (user cung cấp 2026-11-21): **emotion forecasting trong hội thoại multi-turn, dùng dataset Hi-EF**. Hi-EF là arXiv 2407.16406 ("Hi-EF: Benchmarking Emotion Forecasting in Human-interaction"; dự báo cảm xúc trong tương tác hai người); user cho biết bài này được nhận ở AAAI 2026. **Hệ quả:** loại mọi ý tưởng có lõi là dự báo cảm xúc trong hội thoại, và không dùng Hi-EF làm dataset chính. Mục 6 trong survey (dự báo lúc người chấm đổi đánh giá) giữ trạng thái loại vì gần forecasting.

---

## 10. Nhật ký quyết định

| Ngày | Quyết định |
|---|---|
| 2026-11-19 | Tạo CLAUDE.md: mục tiêu, tiêu chí C1–C5, quy tắc nghiên cứu, chế độ tư vấn, thông tin ICME 2027 đã xác minh |
| 2026-11-19 | Ghi nhận nguồn lực của user (2×T4, 200 giờ/tuần), không có data gated, bài COLING 2027 về forecasting đang review. Lưu survey của user. |
| 2026-11-19 | Phân loại 19 mục trong survey (`ideas/triage_user_survey.md`): giữ 5 (VEATIC) và 18 (AFFEC), hoãn 6, loại các mục còn lại. Thêm ứng viên A của Claude. Hiện **A là ứng viên chính**; B và C tạm dừng (B trượt C2, C có C1 yếu). Còn chờ user quyết hướng. |
| 2026-11-19 | User chốt cách đóng khung A: nhãn unimodal của người là **thước đo** (Q1: cân bằng có đúng hướng không; Q2/H: có giúp tổng quát hóa sang diễn viên mới không), **không phải** "giải quyết imbalance bằng nhãn người". Đã viết code pilot ở `pilot/` (49 run); go/no-go trước 28/11/2026 theo quy tắc trong `pilot/README.md`. |
| 2026-11-19 | User chạy trên Kaggle: thêm notebook `pilot/kaggle/01_prepare_data.ipynb` và `02_train_pilot.ipynb` (shard, ngân sách 8 giờ, resume). Đã kiểm thử bằng nbclient trong môi trường giả lập. User gửi các file `runs_shard*.tar`; Claude gộp và phân tích. |
| 2026-11-19 | Theo yêu cầu của user: chuyển toàn bộ code sang nhánh `main` và làm việc trên `main` từ nay. Notebook Kaggle đổi sang clone `-b main`. |
| 2026-11-20 | Đo thời gian trên Kaggle 2×T4 (user chạy): 36,1 giây/epoch, 1,05 giờ/run, 49 run ≈ 25,8 giờ session → chạy **4 shard** (13/12/12/12 job; ≈ 7,35/6,30/6,30/6,30 giờ). Code chạy trên GPU với FP16, không lỗi. |
| 2026-11-20 | Launcher thêm hard stop (8,5 giờ) và snapshot tar sau mỗi job. Chạy song song: 2 notebook (A: shard 0 rồi 2; B: shard 1 rồi 3), dựa trên giới hạn 2 commit GPU cùng lúc (thông báo cũ của Kaggle cộng báo cáo cộng đồng; chưa có tài liệu chính thức hiện hành). |
| 2026-11-20 | User xác nhận giới hạn session Kaggle là 11 giờ → `TIME_BUDGET_H = 10`, hard stop 10,5 giờ. Giữ `N_SHARDS = 4`: với 2 notebook song song, thời gian thực ngắn nhất (≈ 13,65 giờ, so với ≈ 17,85 giờ nếu dùng 3 shard); tổng giờ GPU như nhau. |
| 2026-11-20 | Lần chạy đầu shard 0 và 1: **14/14 run OGM-GE lỗi** do FP16 overflow làm `grad.std()` thành nan (lỗi của Claude, đã sửa và có test hồi quy). Đổi frame eval từ frame đầu sang frame giữa (visual-only 24,5–27,7% so với 41,9% trong bài OGM-GE). Chỉ số alignment chuyển sang label-free; G3b chỉ còn mô tả; quy tắc go/no-go sửa trước khi có kết quả OGM-GE (xem `pilot/README.md`, mục nhật ký sửa đổi). Giữ 4 run audio-only; chạy lại 21 job ở shard 0 và 1, cộng shard 2 và 3. |
| 2026-11-20 | Lần chạy 2 (commit `2431780`): shard 0 và 1 xong 25/25 job, không lỗi (6,01 và 5,47 giờ). Kết quả tạm thời ở `pilot/results/interim_2026-11-20_shards01.md`: frame eval làm đổi visual-only +18,7 điểm; chọn checkpoint theo test thổi phồng trung bình +1,6 điểm; alignment label-free tăng theo α (joint −0,03 → α 0,8 là 0,17), targeting dương. G3a chưa tính được (5 run/shard). Chờ shard 2 và 3, cùng các file tar. |
| 2026-11-20 | G3a sơ bộ (gộp shard 0 và 1, n = 10): +0,267, CI [−0,374; +0,806], chưa kết luận. Phát hiện thiếu sót thiết kế: alignment gần như là hàm của α (ρ ≈ 0,96), nên G3a không tách được H khỏi tác dụng của cường độ cân bằng. Chi tiết ở `pilot/results/prelim_G3a_2026-11-20.md`. |
| 2026-11-20 | User yêu cầu viết thí nghiệm can thiệp cho H. Đã đăng ký trước thiết kế và quy tắc quyết định trong `pilot/INTERVENTION.md`: loss phụ unimodal có trọng số theo clip; điều kiện `human` so với `shuffled` (cùng tập trọng số, xáo trộn giữa clip), thêm `anti` và `uniform`; 32 run; chỉ số chính là test accuracy trung bình 10 epoch cuối; ghép cặp theo (fold, seed); H được ủng hộ chỉ khi cả kiểm tra thao tác lẫn Δacc đều có CI không chứa 0. Notebook: `pilot/kaggle/03_train_intervention.ipynb`. |
| 2026-11-21 | **Kết quả cuối.** Pilot 49/49 run: G3a = +0,650 [0,387; 0,880] → GO (mạnh) theo quy tắc, nhưng chỉ là tương quan và bị nhiễu bởi α. Can thiệp 32/32 run: kiểm tra thao tác đạt (Δalign +0,038 [+0,002; +0,074]), Δacc +0,18 [−1,56; +1,92] → **H NOT SUPPORTED** theo quy tắc đã đăng ký. Không được claim H. Vẫn đứng được: Q1 (cân bằng làm tăng mức khớp với người theo liều lượng), 3 lỗi protocol (frame eval +18,1 điểm cho visual-only; chọn checkpoint theo test +1,65 điểm; trùng diễn viên +5,4 điểm cho visual-only, p = 0,010), và kết quả âm cho căn chỉnh theo người. Tổng kết ở `pilot/results/summary_2026-11-21.md`. Chờ user quyết hướng đi tiếp. |
| 2026-11-21 | **Sửa diễn giải** (user hỏi quy tắc có quá strict không). Phân tích power post-hoc (`pilot/analyze_intervention_power.py`): Δalign +0,038 chỉ dự đoán Δacc +0,56 theo độ dốc của pilot, trong khi MDE với 8 cặp là 2,40 → thí nghiệm **thiếu power**; NOT SUPPORTED **không** có nghĩa là H sai. Quy tắc giữ nguyên, không nới lỏng. Rút lại câu "tương quan pilot giải thích tốt nhất bằng α" vì không có căn cứ. Thăm dò: `anti` − `shuffled` −2,63 [−3,85; −1,41], gần với dự đoán −2,12; độ dốc trong cặp 15,4 ≈ 14,6 của pilot. Bài học: mọi thí nghiệm đăng ký trước phải có power analysis trước khi chạy. |
| 2026-11-21 | **User loại A và A′**: A′ (kiểm toán protocol CREMA-D + thước đo dựa trên người) không phải đóng góp đủ mạnh. Claude đồng ý: lỗi protocol là vệ sinh thực nghiệm, Q1 chỉ mang tính mô tả, loss phụ unimodal không phải phương pháp mới, và chỉ có 1 dataset. A → **ĐÃ LOẠI**. Giữ lại làm hạ tầng: data CREMA-D ở L3, fold độc lập diễn viên, pipeline Kaggle, protocol đã sửa. Bài học: trước khi chạy pilot, phải đánh giá đóng góp ở dạng mạnh nhất *và* ở dạng yếu nhất còn lại nếu giả thuyết chính thất bại. |
| 2026-11-21 | User chốt loại đóng góp: **phương pháp mới** (ghi vào định nghĩa C3). User cung cấp nội dung bài COLING (forecasting hội thoại multi-turn, Hi-EF) → loại các hướng forecasting hội thoại. Bắt đầu đợt tìm ý tưởng thứ hai. |
| 2026-11-21 | **Đợt tìm ý tưởng thứ 2 kết thúc: không ứng viên nào đạt C1–C5.** Đã sàng lọc khoảng 40 hướng (`ideas/round2_screening_2026-11-21.md`). Ba ứng viên được kiểm tra bằng thí nghiệm CPU với tiêu chí đặt trước (`explore/xling/`) đều trượt C1. **D** (chéo ngôn ngữ, text bị shift nặng nhất): ngược chiều, text chuyển giao tốt nhất. **F4** (expressivity shift): audio/face mất hướng phân biệt; CREMA-D→MELD có g âm, EM-prior làm tệ hơn. **H** (khái niệm cảm xúc làm điểm neo): 0/2 hướng ủng hộ. Data đã xác minh trong đợt: MOSI/CH-SIMS raw (L2), MELD dev/test (L3), CREMA-D media (L3), RAVDESS (L2), MERGE (L2), EmotionTalk (gated auto). Tiền lệ trực tiếp cho thích nghi domain trong MER: Amanda (Findings ACL 2024). Chờ user quyết hướng đi tiếp. |
| 2026-11-21 | User chọn phương án 1 (nới ràng buộc data). Kết quả kiểm tra data gated (`datasets/access_log.md`): **IEMOCAP BỊ CHẶN** (sail.usc.edu trả 503; lỗi chuỗi chứng chỉ TLS; web.archive.org bị chặn) → user cần tự mở trang release. **MSP-Podcast**: Academic DUA miễn phí, phải do người có thẩm quyền của trường ký (thường là sponsored research office); không công bố thời gian duyệt; §6 cho bên cấp data 30 ngày xem bản thảo trước khi nộp (gia hạn được thêm 30 ngày) → rủi ro cao với hạn 30/12; chỉ có audio. **MER2023/2024/2025** trên HF: `gated: auto`, nghĩa là truy cập ngay sau khi điền form (theo tài liệu HF); CC-BY-NC-4.0; MER2024 có video có nhãn 4,05 GB; MER2025 nặng 442 GB. Chờ user xin quyền truy cập trên HF và xác nhận. |
| 2026-11-21 | **User xác nhận đã truy cập được MER2023–2026 và IEMOCAP.** Cập nhật §9. Bước tiếp: (1) L3 cho IEMOCAP và MER2024/2025 bằng notebook Kaggle `datasets/verify/` (user chạy, gửi lại báo cáo); (2) đợt tìm ý tưởng thứ 3 trong không gian mở rộng (IEMOCAP + MELD + MER + các bộ mở đã xác minh), giữ nguyên C1–C5 và yêu cầu phương pháp mới. |
| 2026-11-21 | **User sửa lại: chỉ có MER2023–2026, không có IEMOCAP.** Cập nhật §9. Notebook L3 (`datasets/verify/04_verify_gated.ipynb`) đặt mặc định `RUN_IEMOCAP = False`. Đợt 3 tìm trong phạm vi MER2023–2026 cộng data mở (MELD, CH-SIMS/v2, MOSI, MOSEI mirror, CREMA-D, RAVDESS, MERGE). |
| 2026-11-21 | **User nới C4 và C5.** C4: chỉ tính là scoop nếu ý tưởng cốt lõi đã có trong MER hoặc affective computing; cơ chế đã có ở miền khác vẫn đạt nhưng phải trích dẫn và so sánh. C5: chấp nhận thêm data gated duyệt tự động mà user lấy được ngay, nhãn hay split dẫn xuất tự động, và tập đánh giá nhỏ tự gán (≤ 2 ngày công). Bước tiếp: rà lại các hướng đã loại chỉ vì C4 (miền khác) hoặc C5, rồi tìm tiếp. |
| 2026-11-21 | **User loại MER-Cross; quét cơ chế từ miền khác** (`ideas/round3_mechanism_scan_2026-11-21.md`). Bốn họ cơ chế không dùng nhãn đích đều trượt tiêu chí đặt trước: P2 xóa thông tin corpus bằng LEACE/CORAL (0/3), P3 chọn mô hình bằng Agreement-on-the-Line (0/3; headroom có ở 2/3 hướng), P4 Dawid–Skene trên các head modality (0/3; lỗi tương quan giữa các modality), P5 text dạy head phi ngôn ngữ trên corpus đích (trượt; cận trên khi có nhãn thật +6,1). Model merging đã có trong SER (AdaLTM). Các cơ chế còn lại (group DRO, WiSE-FT, MixStyle, IRM, learning to defer) xếp ưu tiên thấp. **Kết luận: dừng nhánh "sửa shift corpus mà không có nhãn đích".** Chờ user quyết hướng tiếp. |
| 2026-11-21 | User thấy cách tìm gap kém hiệu quả và yêu cầu cải tiến; user không đóng vai PI. Thêm **§4.6 Quy trình tìm gap v2**: gap lấy từ bằng chứng (lỗi khi tái lập baseline, limitation và future work, phê bình reviewer, lát cắt thất bại); 6 tầng từ rẻ đến đắt, có ngân sách thời gian; rubric chấm 12 điểm; quy tắc dừng theo nhánh và theo power; pilot chạy trên baseline thật; báo user sau mỗi tầng. Claude đóng vai PI. |
| 2026-11-21 | **Chạy tầng 0–2 của quy trình v2.**
- Tầng 1: tải full text 170 bài 2025–2026 đã được nhận ở venue chính và trích tự động limitation/future work (`literature/gap_mining/`); đọc conclusion của 15 bài chẩn đoán; đếm độ bão hòa của 18 cụm trên arXiv.
- Tầng 0: `ideas/assets.md`, gồm 19 repo baseline đã kiểm tra bằng `git ls-remote`.
- Tầng 2: chỉ **G8** (xung đột giữa các modality trên dữ liệu thật) đạt rubric (10/12). Lý do: CH-SIMS có nhãn unimodal, và 27,5% clip có cực tính text khác nhãn đa modality. Nhưng split test chỉ có 100 clip xung đột nên thiếu power; cần thêm CH-SIMS v2.
- Review trên OpenReview **BỊ CHẶN** (`/notes?forum=` trả HTTP 403).
- Bước tiếp: tầng 3 cho G8. |
| 2026-11-21 | **Tầng 3 cho G8 → ĐÃ LOẠI (C4)** (`ideas/G8_modality_conflict.md`). Các phần lõi đều đã có trong affective: tập test xung đột từ nhãn unimodal của CH-SIMS v2 (DiffEmo 2406.03004); fusion theo độ tin cậy, đánh giá trên tập con xung đột thật (UMC 2510.20256); học khi nào gộp, khi nào bỏ modality (DCR 2605.04877, MiD-ERC 2611.08860). Phát hiện kèm theo: CH-SIMS ⊂ CH-SIMS v2 (2.281/2.281 clip trùng). Kênh (b) không còn cụm nào. Bước tiếp: kênh (a), tái lập baseline. Đã có sẵn: 6 repo đọc feature dạng MMSA (TLRA, EBMC, SemMSA, MIDAS, LNLN, MMSA) và 4 file feature tải được (MOSI, SIMS, SIMS v2, MOSEI). |
| 2026-11-21 | **L3 cho MER (user chạy notebook):** số mẫu của MER2024 (5.030 nhãn, 5.030 video, test SEMI 1.169, test NOISE 1.170) và MER2025 (7.369 / test 2.026 / 124.802 không nhãn) khớp với bài tổng kết → L3 cho nhãn. MER2026 khớp, trừ test MER-Cross (572 so với 574). **Sự cố:** báo cáo gốc lộ mật khẩu giải nén MER2023 do bộ lọc của Claude sai → không đưa vào repo; đã sửa script, chỉ in heading an toàn, có test hồi quy. Ghi sạch ở `datasets/access_log.md`. |
| 2026-11-21 | **P6 (ý tưởng E, tín hiệu hậu kỳ) → DOES NOT HOLD theo tiêu chí đặt trước → E ĐÃ LOẠI.** CH-SIMS đạt (38,7% clip có nhạc; tag hậu kỳ dự đoán cực tính +9,1 [+4,8; +14,5]). MELD trượt (tỉ lệ xuất hiện 9,6% < 15%). Post-hoc: split của CH-SIMS dùng chung video (59/59); tách theo video thì tín hiệu còn 54,9 bacc, tức khoảng một nửa đến từ rò rỉ theo video. Không nới quy tắc. |
| 2026-11-22 | Lần chạy 2 của notebook L3 (báo cáo sạch). Repo MER2026 **không có data EEG–fNIRS** → ý tưởng F **BỊ CHẶN (C5)**. MER2025 có `audio.zip` 11,29 GB cho toàn kho. Ý tưởng E: Claude đề xuất 1 pilot cuối (E′) trên MER2024, vì P6 không bác giả định chung (CH-SIMS ủng hộ) và quy trình v2 cho phép tối đa 2 pilot mỗi nhánh. Chờ user quyết. |
| 2026-11-22 | **E′ chưa chạy vì không kiểm soát được rò rỉ.** Hiệu chỉnh gom nhóm nguồn trên CH-SIMS (`explore/editorial/group_calibration_chsims_v2.md`): không cách tự động nào (giọng người nói, CLIP, cả hai) đưa rò rỉ xuống dưới 0,95 khi vẫn đạt ràng buộc; chia ngẫu nhiên là 1,00. MER2024 không có ID nguồn → scheme G của E′ tương đương chia ngẫu nhiên. Claude đề xuất đóng nhánh E, hoặc thiết kế lại thành phép thử chéo dataset (MER2024 ↔ CH-SIMS theo cực tính). Chờ user quyết. |
| 2026-11-22 | **User quyết đóng nhánh E.** E → ĐÃ LOẠI, không chạy E′. Code trích feature MER2024 trong `explore/editorial/` (Demucs, AST, WavLM, EasyOCR, CLIP, e5; đã test trên mock) được giữ làm hạ tầng. |
| 2026-11-22 | Đợt 4 (user chọn chỉ nghĩ ý tưởng, chưa dùng GPU). Peak-end: bỏ trước khi chạy pilot, vì clip ngắn. R (dùng lý do cảm xúc để định tuyến fusion): C4, trùng một phần 2508.03722 và RGL. **P8 (neutral là trạng thái vắng cảm xúc): 0/3 → ĐÃ LOẠI**; "hố hút neutral" có thật ở CH-SIMS và MELD, nhưng cách tách hai đầu không sửa được. **Chẩn đoán:** phép sàng lọc trên CPU dùng tập test nhỏ (n = 457–2.329), MDE 2,2–4,4 điểm, nên chỉ bắt được hiệu ứng lớn. |
| 2026-11-22 | **User đồng ý chạy 1 session GPU để trích sẵn feature MER2024.** Notebook 06 (`explore/mer24/06_mer24_features_baseline.ipynb`) dùng các encoder baseline của bài MER2024 (chinese-hubert-large, CLIP-L/14, chinese-roberta-wwm-ext-large), cộng WavLM, e5, tag AST, x-vector người nói và cờ phụ đề. Cache được giữ trên Kaggle. Notebook tái lập baseline (5-fold CV, WAF) so với Bảng 4–5 của bài, đo MDE và các lát cắt lỗi. Sau đó, mọi phép sàng lọc chạy bằng notebook 07 trên CPU của Kaggle. Đã test cả hai bước trên mock. |
| 2026-11-23 | **User chốt: dùng split chính thức mà cộng đồng đang dùng** (CH-SIMS và v2: split chính thức; MER2024: 5-fold Train&Val; M3ED: split chính thức tách theo phim truyền hình). Không tự đặt thêm ràng buộc tách theo video. Tìm thêm dataset phim truyền hình cho E2: **M3ED lên L3** (24.449 câu, 56 phim, split tách theo phim, có audio, không có video); SpEmoC gated (EULA thủ công). |
| 2026-11-23 | **P9 (E2, hoán đổi nhạc nền) → DOES NOT HOLD → nhánh E đóng hẳn.** CH-SIMS: Δflip = +1,9 [−0,7; +4,9] (MDE 3,9), dưới ngưỡng +5. User yêu cầu dừng phần M3ED vì kết luận không đổi. Peak-end: P10 (đăng ký trước, CH-SIMS + MOSI) cộng P10b (cổng phương pháp: peak-end phải thắng attention pooling học được ≥ +0,02 r trên cả hai dataset; thêm sau phản biện của user, trước khi có kết quả). Kiểm tra data: MOSEI L2 (mirror); OMG-Emotion nhãn L2, video chỉ có link YouTube (11/20 link còn sống); MovieGraphs và EmoVid duyệt thủ công → loại; LIRIS-ACCEDE không truy cập được. |
| 2026-11-23 | **User đóng nhánh peak-end** trước khi P10 có kết quả. Lý do: attention pooling học được bao trùm peak-end về biểu diễn, nên quy tắc cố định khó đạt C3; clip ngắn (CH-SIMS median 3,21 s). Đã dừng P10 và P10b; không có kết quả. Còn mở: chờ report e06 (MER2024 baseline, MDE, lát cắt lỗi) để tìm gap theo kênh (a). |
| 2026-11-23 | **e06 (MER2024 baseline, notebook 06, commit 09caf41) xong**: 5.029/5.030 clip có feature. Tái lập trong ngưỡng sanity 5 điểm: A_hub 72,68 (bài 73,02), V_clip 64,62 (66,66), T_rob 50,02 (52,66), AVT 78,58 (79,31–80,34) → pipeline dùng được. MDE so sánh cặp ≈ 1,32 WAF. Lát cắt: AVT − AV = −0,04 [−0,97; +0,90] (text không đóng góp khi fusion bằng LR); surprise recall 50,5, worried 59,7; oracle 'ít nhất một modality đúng' 90,3% so với AVT 78,7%. Lỗi: cột valence có NaN làm hỏng lát cắt theo |valence| (đã sửa screen). Kaggle API key của user lưu làm network secret cho www.kaggle.com. Report: `explore/mer24/results/e06_report_2026-11-23.md`. |
| 2026-11-23 | **User đồng ý tải cache feature MER2024 về container** (21 file `part_*.npz`, `text.npz`, 2 CSV nhãn; 177 MB) qua Kaggle API. Chỉ lưu ở scratchpad của phiên, **không bao giờ commit hay chia sẻ**; output trong repo vẫn chỉ là thống kê tổng hợp. Kiểm tra: 5.030 clip, 5.029 có feature; valence NaN ở 834 clip (khớp n = 834 của Q1 bị lỗi trong e06). Container bị xóa khi phiên kết thúc → phiên sau phải tải lại. |
| 2026-11-23 | **P11 (hướng T, thanh điệu là nhiễu) → DOES NOT HOLD → T ĐÃ LOẠI.** M3ED, split chính thức, test 4.201. chinese-hubert mã hóa thanh điệu mạnh (TER 0,282 so với 0,812; R² 0,487) nhưng chiếu bỏ không gian con thanh điệu không giúp: D1 = −0,35 [−1,02; +0,28] (MDE 0,91), D2 = −0,43, D3 = −3,33. Phản biện của user (encoder pretrain tiếng Trung) đúng. Bài học: thiết kế probe phải có đối chứng cùng độ khó (lỗi CTC chance đã sửa trước khi chạy thật). |
| 2026-11-23 | **User gác V và yêu cầu sửa cách tìm RQ.** Thêm **§4.7 Quy trình tìm RQ v3**: đi từ lỗi của baseline thật (bản đồ headroom ≥ 2 dataset → chẩn đoán phân biệt nguyên nhân → cận trên bằng thông tin đặc quyền ≥ 2 × MDE → novelty theo cặp nguyên nhân–cách sửa → phương pháp). Ý tưởng 'loại nhiễu X' chỉ được xét khi X đã được chứng minh gây lỗi. Bắt đầu bước 1 trên MER2024 (cache) và M3ED (audio + text, 3 annotator). |
| 2026-11-23 | **User đồng ý chuyển sang chế độ 'đọc sâu → thẻ ý tưởng → user chọn'.** Đọc full text 12 bài, viết 6 thẻ (`ideas/cards_W_MERFG_2026-11-23.md`). **P12 → W ĐÃ LOẠI**: trên M3ED, giám sát yếu chỉ kém nhãn đầy đủ 1,03 WF1 (AT), dưới ngưỡng 2,0. **User chọn F1** (giải mã tập nhãn theo kỳ vọng EW-F cho MER từ vựng mở, không huấn luyện). Bản đồ lỗi M3ED: nhãn có annotator bất đồng chứa 66,8% lỗi (lặp lại với CH-SIMS, 73%). |
| 2026-11-23 | **User yêu cầu nhìn lại cách tìm gap so với một giáo sư đầu ngành.** Thêm **§4.8 Quy trình v4**: nhận định về hướng đi của lĩnh vực → bản đồ claim và giả định của 1–2 vùng con ở biên chuyển đổi → phiên sinh ý tưởng có chủ đích → viết abstract trước → cược hai chiều → một pilot quyết định trên hệ thống mạnh. F1 (lệch mục tiêu huấn luyện và metric trong MER sinh) là ví dụ khớp quy trình này. |
| 2026-11-23 | **P13 (F1, MBR cho MER từ vựng mở) → HOLDS theo tiêu chí đặt trước.** Kaggle 1×T4, Qwen2.5-Omni-3B zero-shot, 732/732 clip, khoảng 17 giây/clip. MBR − GREEDY: +5,34 [+2,55; +8,10] (EmoS-MELD), +5,26 [+2,87; +7,76] (OV-MERD); level 2 cũng tăng (+4,87; +2,94). **Cảnh báo (phân tích sau):** baseline VOTE đăng ký trước quá yếu; gộp theo tần suất (TOP-k) đạt 64,11 (OV-MERD) và 53,49 (EmoS-MELD), MBR chỉ hơn +1,1 và +2,4; bỏ cấu trúc wheel khỏi utility thì mất gần hết lợi ích. Độ đa dạng mẫu không tương quan với bất đồng của annotator EmoS (ρ = −0,09). Report: `explore/ovmer/p13_report_2026-11-23.md`. |
| 2026-11-23 | **User cho biết có thể thuê GPU** ngoài Kaggle (loại GPU và ngân sách chưa chốt). Hệ quả: tái lập RL của AffectGPT-RL trở nên khả thi (bài gốc: 1× A100 80GB, LR 1e-5, RL tối đa 60 epoch × 1.000 iter, G = 4, batch 1; 2605.06126 và 2508.01318, mục Implementation Details). **Phát hiện khi đọc `AffectGPT-RL/statistic.py`:** điểm Stage 2 (RL) báo cáo là *giá trị lớn nhất* trên OV-MERD+ qua các checkpoint mỗi 5 epoch (5–60), tức chọn checkpoint theo tập test; Stage 1 (SFT) báo ở epoch 60 cố định. Khi so với 68,39 phải nêu rõ điều này. |
| 2026-11-24 | **P14′ lần 1 (protocol chính thức, Omni-3B zero-shot):** OV-MERD+ CONSTRUCT 66,27 (TOPK 62,16; MBR 64,54; AffectGPT SFT 7B 62,52; AffectGPT-RL 68,39 là max qua các epoch chấm trên test); EmoS-MELD-fresh CONSTRUCT − TOPK +2,40 [+0,40; +4,40] → HOLDS (partial); MER2025-FG chỉ xong 716/1.000 (hết giờ), mô tả thêm: CONSTRUCT 63,98 so với TOPK 55,45. **Lỗi pipeline:** Omni-3B bịa tiếp lượt hội thoại ở 81% mô tả; 36% lượt trích nhãn rỗng; 19,5–24% nhãn GREEDY bằng tiếng Trung → GREEDY (29–36) không phải baseline hợp lệ. **Amendment 1** đăng ký trước (`explore/ovmer/p14_report_2026-11-24.md`): cắt mô tả ở dòng đầu, gọi trích nhãn và hậu xử lý như toolkit chính thức, dịch nhãn Trung→Anh bằng prompt chính thức; tiêu chí giữ nguyên. Notebook 11 trích nhãn lại từ mô tả đã lưu và sinh nốt 284 clip. |
| 2026-11-24 | **P14′ amendment 1 (notebook 11, 1.932/1.932 clip) → CONSTRUCT HOLDS theo tiêu chí đăng ký trước.** Trích nhãn rỗng 36% → 1,2%. CONSTRUCT − TOPK: MER2025-FG +7,61 [+6,51; +8,80]; EmoS-MELD-fresh +1,89 [+0,46; +3,42]; OV-MERD+ +3,00 [+1,75; +4,22]. CONSTRUCT − MBR: +3,02 / +0,42 [−0,62; +1,46] / +1,27. **OV-MERD+: Omni-3B zero-shot + CONSTRUCT 69,27**, cao hơn AffectGPT SFT 7B (62,52) và AffectGPT-RL (68,39; 68,91 khi thêm data; đều là max qua epoch chấm trên test). Lệch protocol còn lại: extractor 4-bit. Report: `explore/ovmer/p14_report_2026-11-24.md`. |
| 2026-11-24 | **Novelty F1: đọc full text Agent-MER (MM 2025) và MultiMER (MM 2026)** (PDF user gửi). Cả hai đều *trùng một phần*, không scoop. Agent-MER gộp N lần chạy bằng ngưỡng k-of-N; MultiMER dùng NORM_MAP 211 luật viết tay cộng bỏ phiếu khớp chính xác có trọng số, τ·max, kẹp [3, 6]; không bài nào dùng utility EW theo wheel để dựng tập nhãn. **So sánh trên cùng 16 mẫu** (`explore/ovmer/p14_prior_aggregators_report_2026-11-24.md`): CONSTRUCT thắng luật của hai bài trên OV-MERD+ (+1,1 đến +1,2) và EmoS-MELD-fresh (+1,6 đến +2,1), nhưng **thua trên MER2025-FG** (MultiMER τ = 0,29: −1,73 [−2,65; −0,85]; vote k = 2 oracle: −1,84). Nguyên nhân: GT của MER2025-FG dày (6,23 nhãn/clip so với 2,5 nhãn mỗi mẫu của model), CONSTRUCT P 73 / R 60; ép số nhãn tối thiểu không sửa được (66,31). → Claim 'CONSTRUCT thắng nhất quán mọi cách gộp' **chưa đứng**. |
| 2026-11-24 | **MER-R1 (arXiv 2606.27652, 06/2026; user yêu cầu kiểm tra), đọc full text.** Qwen2.5-Omni SFT + GRPO với reward tách recall/precision, 16×H100; **OV-MERD+ 70,68** = SOTA mới, chấm ở checkpoint cuối (không chọn trên test); AffectGPT-R1 tái lập chỉ 64,08. Không scoop F1 (huấn luyện, không phải giải mã), nhưng **CONSTRUCT (69,27) không còn vượt SOTA**: kém 1,41. Claim còn đứng: không huấn luyện, 3B zero-shot, cao hơn AffectGPT-R1 đã công bố và cách SOTA được RL huấn luyện 1,4 điểm. Không thấy code hay checkpoint của MER-R1. |
| 2026-11-24 | **P16 (CONSTRUCT-D, hiệu chỉnh độ dày nhãn bằng β của F_β, đăng ký trước commit `64714cf`) → DOES NOT HOLD theo tiêu chí** (0/3 tập có CI > 0 so với luật đã hiệu chỉnh tốt hơn; không tập nào thua có ý nghĩa). Hơn luật tốt hơn đã hiệu chỉnh (calib 30%, test 70%, 20 lần chia): OV-MERD+ +1,11 [−0,66; +2,87]; MER2025-FG +1,02 [−0,00; +2,14] (β = 2; điểm yếu cũ −1,73 đã được sửa; hơn CONSTRUCT đóng băng +3,20); EmoS-MELD-fresh +1,40 [−1,21; +4,19]. Điểm ước lượng dương ở cả 3 tập; CI rộng vì tập test chỉ 70%. **Lỗi thiết kế của Claude:** không tính power trước khi đăng ký (vi phạm bài học 21/11). Report: `explore/ovmer/p16_report_2026-11-24.md`. |
| 2026-11-24 | **Rà soát pipeline F1** (`ideas/F1_plan_2026-11-24.md`). Metric EW và GT khớp code chính thức (đối chiếu từng dòng; không chạy được code tải về vì bị chặn). **Lệch protocol mới phát hiện:** code chính thức dùng phụ đề **tiếng Anh** (`ovmerdplus_dataset.py` dòng 74), còn P13/P14′ dùng tiếng Trung. Cộng thêm hai lệch đã biết: extractor 4-bit và cắt mô tả ở dòng đầu. Các lệch này không làm sai so sánh giữa các bộ giải mã, nhưng ảnh hưởng so sánh với số đã công bố. **Kế hoạch:** P16b (cross-fitting, CPU) → P17 quyết định (phụ đề tiếng Anh, 1.932 clip EmoS-MELD mới cộng chạy lại 2 tập MER, kiểm định gộp có tính power) → backbone thứ 2 → extractor đầy đủ và P15 trên GPU thuê. |
| 2026-11-24 | **User chốt: thuê GPU trên vast.ai; dùng 7B cho cả 2 phase** (MLLM Qwen2.5-Omni-7B thinker bf16; extractor Qwen2.5-7B-Instruct vLLM bf16 đúng như `AffectGPT-RL/statistic.py`, prompt có câu 'at most four labels', không dịch); bỏ backbone 3B (P13/P14′/P16 chỉ còn là pilot). Đo được: thinker Omni-7B 17,86 GB bf16; vast.ai (API công khai, 24/11) A100 SXM4 từ 0,46 $/h, L40S 0,53, A6000 0,46. Kế hoạch mới: `ideas/F1_plan_2026-11-24.md` mục 4. |
| 2026-11-24 | **P17 bắt đầu trên vast.ai** (1× A100 PCIe 40 GB, đĩa 200 GB, 0,741 $/h). Setup: torch 2.11 cu128, transformers 5.24.0, vLLM 0.34.0. Sửa 2 lỗi đọc âm thanh (`qwen-omni-utils` dùng audioread mà librosa mới không nhận; transformers 5.24 cần `load_audio_from_video` + `audio_from_video_indices`). Timing 21 clip: 44–49 s/clip; Omni-7B cũng bịa lượt 'Human:' ở 44–73% mô tả. **Đăng ký trước P17 hoàn tất** (`p17_score.py`): luật cắt `turn`, chọn chỉ từ thống kê cấu trúc, chưa trích nhãn hay tính điểm nào. Ước tính phase 1 khoảng 69 giờ GPU (~51 USD). |
| 2026-11-24 | **User chốt: giữ Qwen2.5-Omni-7B làm backbone chính, không dùng model lớn hơn** (tránh phản biện 'lợi ích do model'). Cùng hạng cỡ với AffectGPT / AffectGPT-R1 (LLM Qwen2.5-7B) và MER-R1 (Qwen2.5-Omni, không ghi cỡ). Bỏ Qwen3-Omni-30B-A3B (cần GPU 80 GB). So sánh giữa các bộ giải mã dùng cùng mẫu nên không phụ thuộc sức mạnh model; để chặn phản biện ở phần so SOTA: báo GREEDY Omni-7B zero-shot và ưu tiên P15 (checkpoint SFT AffectGPT + CONSTRUCT trên OV-MERD+) sau khi có kết quả OV-MERD+. |
| 2026-11-24 | **P17 OV-MERD+ (532/532; Omni-7B zero-shot, extractor chính thức vLLM)** (`explore/ovmer/p17_ovmerd_report_2026-11-24.md`). **Dòng benchmark, không dùng nhãn:** GREEDY 60,46; **CONSTRUCT 68,91** (extract seed 1: 69,01; prompt cũ: 69,13). AffectGPT 62,52; AffectGPT-R1 68,39 (best-of-epochs trên test); **MER-R1 70,68 vẫn cao hơn**. Trong cùng mẫu: CONSTRUCT − GREEDY +8,45 [+6,34; +10,73]; − TOPK +3,99; − MBR +0,87 [+0,16; +1,61]. **So với các luật gộp mạnh nhất: hòa.** CONSTRUCT-D (cross-fit, β = 1,25) − MultiMER rule (cross-fit) +0,35 [−0,65; +1,38]; − Agent-MER vote (k = 2) +0,80 [−0,30; +1,97] (có ý nghĩa ở extract seed 1 và prompt cũ); MultiMER τ = 0,29 mặc định bằng CONSTRUCT (−0,01). **Đường cong theo N:** CONSTRUCT-D dẫn rõ khi ít mẫu (N = 4: 66,44 so với MultiMER 64,60 và Agent 63,35; N = 8: 67,90 so với 66,97) và hội tụ ở N = 16. Kết luận chính (kiểm định gộp 3 tập) chờ MER2025-FG và EmoS-MELD. |
| 2026-11-24 | **Hướng P18 (tự kiểm chứng nhãn ứng viên bằng P(Yes) của chính MLLM, gộp vào CONSTRUCT).** Lý do: trên OV-MERD+, trần oracle chọn tập con từ 16 mẫu là 91,48 (chọn 1 mẫu tốt nhất 84,73) so với CONSTRUCT 68,91, nên nút thắt là tín hiệu chọn, không phải độ phủ của mẫu. Novelty vòng 1 (arXiv, 21 query, 6 full text; `ideas/P18_verification_novelty_2026-11-24.md`): chưa thấy scoop. **Bài phải trích dẫn cho cả nhánh F1:** 2602.03873 (test-time scaling cho SER mơ hồ: best-of-N, gộp có trọng số, verifier GPT-4o; closed-set). Trùng một phần: HyDRA, EmObserver, 2610.31685. Còn thiếu: OpenAlex và snowballing. **User dừng phase 1 sau OV-MERD+.** |
| 2026-11-28 | **Kế hoạch tune trên Kaggle (Omni-3B, dev MER2025-FG) và notebook tầng 0–1** (`ideas/F1_tuning_plan_kaggle3b_2026-11-28.md`; `explore/ovmer/12_t0_smoke.ipynb`, `13_t1_generate.ipynb`). Chẩn đoán không dùng nhãn trên P17 (`explore/ovmer/p17_diag_2026-11-27.md`, `ideas/F1_pipeline_bottlenecks_2026-11-28.md`): bước tìm tham lam đạt đúng tối ưu vét cạn ở 97% số clip; bỏ giới hạn kho 12 nhãn chỉ thêm 0,0008 vào R̂; extractor chiếm 20,6% độ bất đồng giữa các mẫu; **21,1% mẫu chạy hết 512 token** và 48% trong số đó không cho nhãn nào dùng được; mẫu greedy không đổi tập CONSTRUCT ở clip nào (0/532). **Phát hiện:** transformers tự điền top_k = 50 khi không đặt, nên P17 thực tế lấy mẫu với T = 1,0, top_p = 0,95, top_k = 50 (S0 giữ nguyên cấu hình này). |
| 2026-11-28 | **Tầng 0 trên Kaggle (12 clip, Omni-3B fp16) → phát hiện lỗi sinh có từ P13 tới P17.** Code sinh không truyền `eos_token_id`, và `generation_config.json` của Omni không đặt giá trị này, nên `generate` không dừng ở cuối câu trả lời: mọi mẫu chạy tới 512 token rồi viết lượt hội thoại bịa (864/864 mẫu chứa ≥ 1 `<|endoftext|>`; số lượt bịa tăng theo số token kết thúc). Đây là nguyên nhân chính của các bottleneck B2 và B3 đã ghi, và của tốc độ chậm (S1: 329 giây/clip; S0: 681). Đã sửa trong `t1_describe.py` (eos và pad; đếm token đến token kết thúc; lô bắt đầu lại từ 8 ở mỗi clip; clip OOM ở lô 1 thì giảm `max_pixels`). Kết quả khác của tầng 0: vLLM 0.34 chạy được extractor 7B fp16 trên 2×T4 (TP2, 2,8–4,2 prompt/giây); 1/12 clip OOM ở lô 1 với mọi cấu hình; Kaggle đọc video bằng torchcodec (P17 dùng decord). GREEDY 60,46 và CONSTRUCT 68,91 của P17 đều chạy bằng pipeline có lỗi này. |
| 2026-11-28 | **Tầng 0 lần 2 (bản sửa EOS, commit `0ac2d39`): bản sửa hoạt động.** 100% mẫu tự kết thúc (trung bình 135 token, p95 184); không còn lượt bịa; mẫu rỗng sau khi trích 0–1,6% (lần chạy có lỗi: 5,7–18,8%). Thời gian trung bình mỗi clip trên 1 T4: S0 247 giây, S1 116, S2 122, S3 117 (median 74–166; clip dài kéo mean lên). Extractor vLLM TP2 đạt 9,6–11 prompt/giây. Thêm luật chọn lô ban đầu theo độ dài prompt (≤ 2.000 token: 8; ≤ 3.000: 4; ≤ 4.500: 2; còn lại: 1). Lịch tầng 1: S1 → S0 → S2 trên 4 shard, 2 notebook, khoảng 4 session mỗi notebook (khoảng 135 GPU-giờ); S3 tạm hoãn. |
| 2026-11-29 | **Tầng 1, session 1 (notebook A và B):** S1 xong 1.000/1.000 clip, 0 lỗi, 99,9–100% mẫu tự kết thúc, median 80–83 giây/clip. S0 xong 141/1.000 (median 161–177 giây/clip), 0 lỗi. 23 clip phải hạ độ phân giải. Còn khoảng 2,5 session mỗi notebook (phần còn lại của S0, rồi S2). Thêm notebook tầng 2 `explore/ovmer/14_t2_extract.ipynb` (vLLM TP2: X0 cho S0, S1, S2; X1 và X2 cho S0 và S1), chạy sau khi tầng 1 xong. |
| 2026-11-29 | **Tầng 1, session 2:** chạy tiếp đúng (S1 tự bỏ qua; S0 tiếp từ 38/42/32/29 clip). S0 745/1.000, S1 1.000/1.000, 0 lỗi. Còn session 3 (xong S0, bắt đầu S2) và một session 4 ngắn (xong S2). **Đăng ký trước tầng 3** (commit này, trước khi có bất kỳ nhãn dev nào; GT dev chưa được đọc): `explore/ovmer/t3_score.py` (lưới S × X × O × W × U × N, quyết định tuần tự S → X → O → W → U → N với ngưỡng CI > 0, kiểm tra tương tác, ablation, MDE báo trước) và `t3_oov_map.py` (bảng ánh xạ từ ngoài từ vựng bằng e5-large-v2, cosine ≥ 0,88, không dùng GT). Bộ giải mã nhanh khớp tuyệt đối với CONSTRUCT đã đóng băng (0/532 clip lệch trên P17, sau khi dùng cùng phép tính `np.mean` để các trường hợp hòa tách giống hệt). Kiểm thử toàn bộ luồng với GT giả. Notebook tầng 2 dựng `oov_map.json` ở cuối. |
| 2026-11-30 | **Tầng 1 xong (4 session mỗi notebook):** S0 (32 mẫu + greedy), S1 và S2 (16 mẫu) đều đủ 1.000/1.000 clip MER2025-FG, 0 lỗi, 99,90–100% mẫu tự kết thúc. Một số clip phải hạ độ phân giải ở lô 1 (xem báo cáo tầng 3). Bước tiếp: notebook tầng 2 (`14_t2_extract.ipynb`), rồi chạy `t3_score.py` đúng một lần. |
| 2026-11-30 | **Tầng 3, giữa chừng (54 ô, chưa có CI):** nút U là nút duy nhất có tác dụng lớn trên dev (U2m3 − U0 khoảng +3,5; S, X, O nhỏ hơn MDE; W2 khoảng −0,9; N = 32 so với 16 khoảng +0,8). **User đồng ý đăng ký trước cho tầng 7:** báo cả cấu hình được chọn (U2) lẫn bản U0 trên mọi tập test, không chọn dòng sau khi thấy điểm, vì độ dày nhãn khác nhau giữa các tập (MER2025-FG 6,23 / OV-MERD+ 3,84 / EmoS-MELD 1,34 nhãn/clip). Ghi ở `ideas/F1_tuning_plan_kaggle3b_2026-11-28.md` mục 7. |
| 2026-11-30 | **Tầng 3 xong** (`explore/ovmer/t3_final_report_2026-11-30.md`; dev MER2025-FG, 1.000 clip; MDE khoảng 1,0). **Cấu hình chốt theo quy tắc: S2 / X0 / O1 / W0 / U2m3, N = 16** (dev 69,05; bị thổi phồng do được chọn). U2m3 − U0 = +3,47 [+2,52; +4,45] là nút duy nhất có tác dụng lớn; U2 làm tập dày lên (khoảng 2,5 → 3,9 nhãn); W2 làm hại (−0,90); S, X, O nhỏ hơn MDE. Kiểm tra tương tác thay chuỗi tuần tự (S0/X0/O0/W0/U2m3 = 68,12) bằng ô tốt nhất (+0,94 [+0,09; +1,84]). Trên dev, cấu hình không dùng nhãn cao hơn các luật gộp đã chỉnh bằng nhãn (Agent-MER 67,06; MultiMER 67,18; CONSTRUCT-D 68,36). O2 (NORM_MAP của MultiMER): tốt hơn O0 ở 21/56 ô, tốt hơn O1 ở 8/56, không ô nào kém; tại cấu hình chốt O2 − O1 = +0,20 (không có ý nghĩa) → giữ O1. Lỗi U2 × X2 đã sửa (`182bab1`), 16 ô chạy lại sau, không quyết định nào đổi. |
| 2026-11-30 | **User chốt: đổi O1 → O0 trong cấu hình cho tầng 7.** Cấu hình cuối: **S2 / X0 / O0 / W0 / U2m3, N = 16** (dev 68,90; tại cấu hình này O0 / O1 / O2 = 68,90 / 69,05 / 69,25, chênh lệch không có ý nghĩa). Đây là lệch khỏi quy tắc tầng 3 (quy tắc chọn O1 qua ô tốt nhất). Lý do không dựa trên điểm: bảng e5 của O1 có lỗi ngữ nghĩa đã ghi nhận trước khi chấm (`explore/ovmer/t2_labelfree_check_2026-11-30.md`, commit `179ddf6`), và O1 − O0 tại cấu hình chốt không có ý nghĩa (+0,15 [−0,15; +0,48]). Trong bài, nêu rõ lệch này. Tầng 7 báo hai dòng: S2/X0/O0/W0/U2m3 và S2/X0/O0/W0/U0. |
| 2026-11-30 | **Đăng ký trước tầng 4 (P18, tự kiểm chứng)**: `explore/ovmer/t4_verify.py` (Omni-3B hỏi "does the person feel X? yes/no" cho mọi nhãn trong từ vựng của 16 mẫu S2, tối đa 24; P(yes) từ logit token đầu, chỉ prefill) và `t4_score.py` (gốc S2/X0/O0/W0/U2m3; VF lọc nhãn có P(yes) < τ, VB cộng thưởng λ·(P − 0,5); mỗi biến thể 1 tham số, cross-fit 5 × 5 trên dev; nhận nếu cận dưới CI > 0; chẩn đoán AUROC của P(yes) so với tần suất trong mẫu). Gốc tái tạo đúng ô tầng 3 (68,90 / 65,05). Kiểm thử: mock GPU và chấm với GT giả cộng P(yes) ngẫu nhiên (AUROC 0,49, không biến thể nào được nhận). Notebook `16_t4_verify.ipynb`. Song song: sinh mô tả OV-MERD+ (notebook 15); tầng 7 báo 3 dòng (U2m3, U2m2 theo quy trình gán nhãn, U0) theo `ideas/F1_tuning_plan_kaggle3b_2026-11-28.md` mục 9. |
| 2026-11-30 | **Tầng 4 (P18) → HOLDS theo quy tắc, tác dụng nhỏ** (`explore/ovmer/t4_report_2026-11-30.md`). Dev MER2025-FG 1.000/1.000 clip có P(yes). VF (lọc nhãn có P(yes) < τ) cross-fit: +0,21 [+0,03; +0,39] so với gốc 68,90 → nhận VF với τ = 0,1 cho test. VB (thưởng): −0,08 [−0,38; +0,23]. AUROC của P(yes) 0,641 (tỉ lệ mẫu 0,603; kết hợp 0,650). VF đổi tập dự đoán ở 85/1.000 clip; dưới MDE khoảng 1,0 của tầng 3 → thành phần phụ. Mô tả OV-MERD+ (notebook 15) xong 532/532, 0 lỗi. **Đăng ký trước tầng 7** (`explore/ovmer/t7_score.py`), trước khi có nhãn trích hay P(yes) của OV-MERD+: dòng chính M = S2/X0/O0/W0/U2m3 + VF(0,1); bắt buộc báo thêm U2m3, U2m2 ± VF, U0 ± VF, GREEDY. |
| 2026-12-01 | **Tầng 7, Omni-3B, OV-MERD+ (532/532; `t7_score.py` chạy đúng một lần)** (`explore/ovmer/t7_report_3b_ovmerd_2026-12-01.md`). M = S2/X0/O0/W0/U2m3 + VF(0,1): **68,40**; U2m3 68,26; U2m2 ± VF 68,86 / 68,68; U0 ± VF 68,02 / 67,94; GREEDY 59,84. M − GREEDY +8,56 [+6,32; +10,75]. **Các nút tune trên dev không chuyển sang test:** U2m3 − U0 +0,32 [−1,12; +1,72] (dev +3,47); VF +0,14 [−0,15; +0,45]. Cơ chế (mô tả, sau khi chạy): U2 đổi precision lấy recall; dev thiếu recall (P 72,6 / R 58,9), OV-MERD+ đã cân bằng (69,1 / 66,9). Vị trí: bằng AffectGPT-R1 đã công bố (68,39, max qua epoch trên test), kém MER-R1 (70,68) 2,28. Chờ user quyết hướng tiếp. |
| 2026-12-01 | **User yêu cầu so sánh thêm thời gian suy luận và chi phí.** Đăng ký trước phép đo (`explore/ovmer/t8_timing.py`, `t8_summary.py`, notebook `17_t8_timing.ipynb`): 60 clip OV-MERD+, 1 T4 mỗi tiến trình, đo đọc media, greedy, 4/8/16 mẫu, kiểm chứng; ghi token và bộ nhớ đỉnh; kiểm thử trên mock (gồm OOM và chạy tiếp). Số đã có từ lượt chạy thật: 16 mẫu + greedy 107,5 giây/clip; kiểm chứng 40,4 giây/clip; trích nhãn 11,5 prompt/giây trên 2 T4. Chi phí huấn luyện theo bài gốc: MER-R1 riêng RL khoảng 18 giờ trên 16 H100 (2606.27652, Phụ lục C); AffectGPT-R1 1 A100, tối đa 60 epoch, không ghi thời gian (2508.01318, mục 4.2). Kế hoạch: `ideas/F1_tuning_plan_kaggle3b_2026-11-28.md` mục 12. |
| 2026-12-01 | **Đăng ký trước tầng 9: lấy mẫu trực tiếp danh sách nhãn** (user đồng ý), để giảm chi phí mỗi mẫu (không mô tả, không extractor). `t1_describe.py --prompt direct --max_new 64` (câu hỏi OV chính thức của AffectGPT cộng câu định dạng); `t9_score.py` (dev MER2025-FG; quyết định: D-U2m3 − X-U2m3 có cận dưới CI > −1,0 thì không kém hơn); notebook `18_t9_direct.ipynb`, trong đó có ô kiểm tra video MER-Caption+ (`check_mercaption_media.py`, chỉ in số lượng). Notebook 17 thêm các giai đoạn đo cho sinh trực tiếp. Phát hiện cùng ngày: MER-Caption+ có 31.327 clip, trung bình 3,58 nhãn/clip (OV-MERD+ 3,84; MER2025-FG 6,23), nên là ứng viên dev khớp độ dày nhãn; 99 tên clip trùng OV-MERD+ (nhãn không có từ nào chung), phải loại khỏi mọi dev. Kế hoạch: `ideas/F1_tuning_plan_kaggle3b_2026-11-28.md` mục 13. |
| 2026-12-01 | **Novelty MBR trong MER/OV-MER** (`ideas/F1_mbr_novelty_2026-12-01.md`; arXiv, OpenAlex, WebSearch): chưa thấy bài affect nào dùng MBR hay tối ưu EW-F kỳ vọng lúc suy luận. **Tiền lệ mới phát hiện, trùng một phần:** 2512.20938 (benchmark OV-MER, Universal Self-Consistency là chiến lược tốt nhất của họ), phải trích dẫn và có dòng so sánh. Miền khác: QE-fusion (ACL 2024, dựng output thay vì chọn), tối ưu F kỳ vọng (ICML 2012). Đánh giá: 'bê MBR sang OV-MER' sẽ bị chê novelty thấp; phần khác biệt là dựng tập theo utility wheel và cân bằng P/R tính trên corpus, đều ở mức vừa. |
| 2026-12-01 | **Phân rã headroom CONSTRUCT** (`explore/ovmer/t10_headroom_report_2026-12-01.md`; quyết định trên dev, OV-MERD+ chỉ để mô tả). Kho 12 ứng viên chứa 84–88% nhóm GT; trần chọn tập con 87,0 (dev) / 88,9 (OV) so với CONSTRUCT 65–68 → khoảng cách nằm ở khâu chọn. Biết trước số nhãn không giúp. **Hướng 'hiệu chỉnh theo nhóm cảm xúc' → ĐÃ LOẠI:** cross-fit chỉ +0,5–0,7, chuyển dev→test làm tệ hơn (67,60 so với 68,01); sai lệch theo nhóm phụ thuộc vào tập. Mọi luật chỉ dựa trên tần suất mẫu dừng ở khoảng 68–70 (một ngưỡng chung trên tần suất nhóm ≈ U2m3). AUROC của tần suất nhóm khoảng 0,8; 11–13% nhóm GT không xuất hiện trong mẫu nào → điểm nghẽn là chất lượng bằng chứng của model, không phải bộ giải mã. |
| 2026-12-01 | **User phê bình: các 'hướng novelty' Claude liệt kê (lấy mẫu theo modality, gộp nhiều model, model lớn hơn) đều đã có người làm.** Claude nhận lỗi (đề xuất từ danh sách cơ chế, không kiểm tra novelty trước). Chẩn đoán tín hiệu trên dev (`explore/ovmer/t11_signals.py`): AUROC tách nhãn đúng/sai: tần suất nhãn 0,615; **tần suất nhóm wheel 0,837**; vị trí trong danh sách 0,52–0,57; P(yes) 0,587; gộp mọi tín hiệu 0,839. **Đính chính cùng ngày (user hỏi):** không được nói 'đã khai thác hết thông tin trong mẫu'. Đúng là: độ phủ đủ (nhãn đúng có trong mẫu, trần 87–89), nhưng trong 6 tín hiệu thống kê đã thử, chỉ tần suất nhóm giúp nhận ra nhãn đúng (AUROC 0,84). Chưa kiểm tra: nội dung lời mô tả, đồng xuất hiện giữa các nhóm, bộ chấm điểm học trên tập khác có nhãn. Chờ user quyết. |
| 2026-12-01 | **Tín hiệu từ lời mô tả → KHÔNG ĐẠT** (`explore/ovmer/t12_desc_signals.py`; tiêu chí +0,02 AUROC đặt trước, commit trước khi chạy). 6 đặc trưng (nhắc trong mô tả, trong kết luận, từ rào đón, phủ định, số loại manh mối modality, vị trí) chỉ nâng AUROC từ 0,837 lên 0,842 (+0,005). **Đọc full text HyDRA** (2603.16463): Propose–Verify–Decide huấn luyện bằng SFT + GRPO trên HumanOmni-0.5B, MER-FG S1 55,52; trùng một phần với hướng 'lý luận theo bằng chứng', không scoop CONSTRUCT; Phụ lục G tự nêu perception của backbone là điểm nghẽn. Ghi vào `literature/reading_log.md`. Còn chưa kiểm tra: đồng xuất hiện giữa các nhóm, bộ chấm điểm học trên tập khác. |
| 2026-12-01 | **Brainstorm bản chất xác suất của headroom** (`ideas/F1_math_brainstorm_2026-12-01.md`). Sự thật (2410.01495 §2.2, Hình 2, Bảng 2): GT OV-MERD được trích bằng LLM từ lời mô tả CLUE-Multi (manh mối đã qua người kiểm), qua hai nhánh ngôn ngữ rồi hợp; trích lại từ chính CLUE-Multi chỉ đạt Fs 80,05 / 85,16; hai nhánh tương đồng 0,82. → Trần oracle 87–89 gộp cả phần ngẫu nhiên của quy trình GT; headroom thật khoảng 12–17 điểm, phần lớn là lệch nhận thức (B). Hướng còn lại có cơ sở: luật quyết định khớp quy trình tạo GT (hợp m nhánh, H1), quyết định cho metric tỉ số trên corpus (U1, H2), sinh mẫu mô phỏng quy trình GT (H3). Chưa kiểm tra novelty. |
| 2026-12-01 | **User loại các hướng mô hình hóa quy trình tạo nhãn (H1: hợp m nhánh; H3: sinh mẫu mô phỏng quy trình GT)** vì không thực tế và khó áp dụng sang dataset khác. Claude đồng ý (trượt C2). H2 (quyết định cho metric tỉ số trên corpus, U1) không phụ thuộc quy trình gán nhãn, nhưng lợi ích nhỏ (+1,10 dev). |
| 2026-12-01 | **User yêu cầu viết tài liệu tổng kết F1 trước khi dừng** (`paper/inner_crowd/main.tex`, `main.pdf`; 8 trang, style ACL chính thức, review mode): 'Wisdom of the Inner Crowd: Training-Free Set Decoding for OV-MER'. Gồm abstract, introduction, related work, task và metric, phương pháp (Hình 1 TikZ: pipeline và lý do gộp ở cấp nhóm; Algorithm 1), setup, kết quả (Bảng 1–2, Hình 2 đường cong theo N), vì sao nút tune không chuyển giao (Bảng 3–4), phân tích headroom (Bảng 5–6), conclusion, limitations đầy đủ. Mọi số lấy từ report trong repo; tài liệu tham khảo đã kiểm tra metadata (arXiv API, OpenAlex, trang đầu PDF). |
| 2026-12-01 | **User chọn phương án B: không nộp ICME 2027; venue đích là ACL; topic không bó hẹp vào MLLM-MER.** Đã xác minh thông tin ACL 2027 / ARR (§2b): hạn ARR 04/01/2027 (AoE), tức chỉ còn 34 ngày, gần như cùng sức ép thời gian với ICME; bài long 8 trang; cần một service contributor đủ chuẩn, nếu không thì bài vào bốc thăm; bài COLING 2027 đang review phải được trích dẫn chéo nếu liên quan. Chờ user xác nhận: (1) nhắm ACL 2027 (04/01) hay một đợt ARR sau; (2) nhóm có service contributor đủ chuẩn chưa; (3) phạm vi topic (vẫn trong affective computing hay rộng hơn). |
| 2026-12-01 | **User xác nhận cho venue ACL:** (1) không quan tâm thời gian, chọn đợt ARR phù hợp với độ chín của bài; (2) nhóm có service contributor đủ chuẩn; (3) phạm vi topic: affective computing, sentiment analysis, multimodality, theme track 'Homogenization and knowledge collapse in LLMs'. Hệ quả: §2 (ICME) chỉ còn để tham khảo; hạn 41 ngày và giới hạn 6 trang không còn áp dụng (ACL long 8 trang); C1–C5 giữ nguyên, C3 đọc là 'khớp track ACL'; hướng có huấn luyện (LoRA/QLoRA, GPU thuê) trở nên khả thi. Kế hoạch: `ideas/acl_plan_2026-12-01.md`. |
| 2026-12-01 | **Giai đoạn 1 (nhận định lĩnh vực) xong** (`ideas/acl_field_view.md`; thu hoạch từ tiêu đề và abstract trên ACL Anthology 2025–2026 cùng arXiv). Bài affect ở main + Findings: 174 → 234 (khoảng 2,2% tổng số). Cụm tăng nhanh: interpretability (7 → 22), văn hóa/đa ngôn ngữ (11 → 22); mental health/support lớn nhất (78). HLV/perspectivism thành dòng chính trong NLP (LeWiDi-2025, survey EMNLP 2026) nhưng trong affect đứng yên (5 → 5 tiêu đề). Theme track: alignment tax, diversity collapse, Narrative Flattening (affect trong sinh văn bản). Đề xuất vùng con chính cho giai đoạn 2: độ trung thực về phân phối của phán đoán cảm xúc từ (M)LLM (theme track; data nhiều người gán L3: VEATIC, AFFEC, M3ED, CH-SIMS). Rủi ro: SHALA-LLM, dòng LeWiDi. Vùng con phụ: cơ chế bên trong nối với HLV. |
