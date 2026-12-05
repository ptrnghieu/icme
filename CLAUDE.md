# CLAUDE.md: Dự án ý tưởng nghiên cứu MER / Affective Computing (ACL qua ARR; ICME 2027 cho hướng riêng)

File này là bộ nhớ dài hạn của dự án. Đọc toàn bộ file trước mọi phiên làm việc.
Ngôn ngữ trao đổi với user: **tiếng Việt** (thuật ngữ kỹ thuật giữ tiếng Anh).

---

## 1. Mục tiêu

- Tìm **khoảng trống nghiên cứu (research gap)** và **ý tưởng** trong *multimodal emotion recognition* (MER) và *affective computing*, rồi phát triển thành một regular paper. **Venue đích từ 2026-12-01: ACL (qua ARR), không ràng buộc thời gian** (user chốt); ICME 2027 chỉ dùng cho hướng user chốt riêng (§7). Phạm vi topic: affective computing, sentiment analysis, multimodality, và theme track ACL 2027 "Homogenization and knowledge collapse in LLMs".
- Sản phẩm của giai đoạn 1 là danh sách ý tưởng ứng viên **đạt đủ 8 tiêu chí ở mục 3**. Mỗi ý tưởng có một hồ sơ chứng cứ đầy đủ (mục 6).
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

## 3. Tám tiêu chí chọn ý tưởng (bắt buộc đạt cả 8; bản 2026-12-04, user duyệt)

| # | Tiêu chí | Định nghĩa vận hành | Bằng chứng bắt buộc trong hồ sơ |
|---|---|---|---|
| C1 | **Khoảng trống rõ ràng** | Phát biểu được trong 1–2 câu: cái gì đang thiếu hoặc sai, tại sao điều đó quan trọng | Trích dẫn cụ thể (paper, section, bảng) cho thấy vấn đề tồn tại: phần limitation hoặc future work của các paper, survey nêu là vấn đề mở, kết quả benchmark thất bại, hoặc thí nghiệm nhỏ do Claude tự chạy |
| C2 | **Rộng** | Không phải mẹo cho một dataset. Áp dụng được trên ≥2 dataset, hoặc ≥2 task hay tổ hợp modality | Danh sách dataset và task áp dụng được, đều đạt mức truy cập ở mục 4.4 |
| C3′ | **Loại đóng góp hợp venue** (thay C3 từ 2026-12-04) | Chốt trước một trong bốn loại: **phương pháp**, **đánh giá** (kiểm toán benchmark, protocol, metric), **phân tích** (finding tổng quát), **tài nguyên**. Bài đánh giá hoặc phân tích chỉ đạt khi finding **thay đổi cách cộng đồng làm** (protocol, metric, cách so sánh), không chỉ mô tả. Với phương pháp: cải thiện nhất quán trên ≥2 dataset so với baseline 2024–2026 có code. Venue chốt một lần khi mở hướng (ACL: area tương ứng trong danh sách Submission Topics; ICME: nghiêng về phương pháp). | Loại đóng góp và area/venue; baseline tái lập được (nếu là phương pháp); ước lượng compute và thời gian; phản biện reviewer dự kiến kèm cách đối phó |
| C4 | **Chưa có công trình khai thác** | Chưa có paper hay preprint nào làm cùng ý tưởng cốt lõi **trong MER và affective computing** (emotion, sentiment, affect, kể cả SER, FER, ERC, MSA, physiological). Nếu cơ chế đã có ở **miền khác** thì vẫn đạt, nhưng bắt buộc trích dẫn, nêu rõ khác ở đâu, và so sánh thực nghiệm khi có code. | Nhật ký kiểm tra novelty theo §4.2; ghi riêng tiền lệ trong affective computing (quyết định đạt/trượt) và tiền lệ ở miền khác (chỉ trích dẫn và so sánh) |
| C5 | **Data sẵn sàng** | Chấp nhận: (a) data mở đạt ≥ L2; (b) data gated mà user đã có (MER2023–2026); (c) data gated duyệt tự động mà user lấy được ngay, sau khi user xác nhận đã lấy; (d) nhãn hay split **dẫn xuất tự động** từ data hợp lệ, hoặc một tập đánh giá nhỏ tự gán (≤ vài trăm mẫu, ≤ 2 ngày công). **Vẫn loại:** MSP-*, data user không có (IEMOCAP, DFEW, MAFW, Aff-Wild2, K-EmoCon), data không có link tải. Riêng hướng diagnostic ICME (P21) user chấp nhận xin CASME II. | Nhật ký truy cập data ≥ L2 (§4.4); với (c) và (d) ghi rõ ai làm và thời gian |
| C6 | **Insight một câu** (mới) | Viết được câu "Cộng đồng đang tin/làm X; chúng tôi cho thấy Y" **trước** pilot quyết định. Không viết được thì không chạy. | Câu insight, kèm bằng chứng cho vế "cộng đồng đang tin/làm X" (trích dẫn) |
| C7 | **Lợi thế riêng** (mới) | Nêu vì sao nhóm làm được tốt hơn người khác, dựa trên tài sản thật: data MER2023–2026, pipeline OV-MER/F1 đã kiểm chứng, phương pháp không huấn luyện hoặc rẻ, Kaggle 2×T4 + GPU thuê (vast.ai) khi cần | Danh sách tài sản dùng tới (`ideas/assets.md`) |
| C8 | **Cược hai chiều và giá trị kỳ vọng** (mới) | Ghi **trước** pilot: xác suất premise đúng (kèm căn cứ: số đã đo, kết quả bài khác), bài nhận được gì nếu đúng (dạng mạnh nhất), còn lại gì nếu sai (dạng yếu nhất). Dạng yếu nhất bằng "không có bài" và xác suất < 30% thì không mở hướng. | Bảng cược hai chiều trong hồ sơ |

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

### 4.6. Quy trình v5 (từ 2026-12-04, user duyệt; thay §4.6–§4.8 cũ, lưu ở `docs/process_archive_2026-12-04.md`)
**Vì sao đổi:** `ideas/overhaul_2026-12-04.md` (15 ngày, 22 pilot: ngoài F1 không pilot nào đạt; ý tưởng sinh từ danh sách cơ chế với xác suất thành công thấp; mỗi hướng khoảng 1 ngày; 4 lỗi dạng "code chạy nhưng input sai"; venue và tiêu chí đổi liên tục).

1. **Danh mục 2–3 hướng**, mức rủi ro khác nhau (một hướng an toàn gần thành bài, một hướng trung bình, tối đa một hướng mạo hiểm), cố định ≥ 2 tuần. Không mở hướng mới khi chưa đóng một hướng.
2. **Nguồn ý tưởng theo thứ tự ưu tiên:** (a) chỗ hỏng hay bất thường đã đo trên hệ thống mạnh của chính mình hoặc khi tái lập baseline; (b) mâu thuẫn giữa các bài, giả định gãy, lệch giữa mục tiêu huấn luyện và metric, lỗi của chính cách đánh giá; (c) limitation, future work, kết quả âm của bài 2025–2026 ở venue chính, review OpenReview; (d) nhận định về hướng đi của lĩnh vực (giữ trong `ideas/acl_field_view.md`). Cơ chế từ miền khác chỉ dùng để sinh lời giải **sau khi** gap có bằng chứng. Ý tưởng "loại nhiễu X" chỉ xét khi đã chứng minh X *gây ra lỗi* (bài học P9, P11).
3. **Thẻ hướng** cho mỗi ứng viên trước khi đầu tư: câu insight (C6), loại đóng góp và venue (C3′), lợi thế riêng (C7), bảng cược hai chiều (C8), bằng chứng gap (C1), novelty nhanh khoảng 1 giờ (claim cốt lõi + 3–5 kịch bản scoop), abstract 5 câu và bảng kết quả giả định, phản biện mạnh nhất của reviewer.
4. **Độ sâu tối thiểu:** mỗi hướng được mở có ít nhất 5 ngày làm việc (đọc 20–30 bài vùng con, dựng hệ thống mạnh, phân tích lỗi) trước khi loại. Ngoại lệ: một pilot quyết định đủ power, đăng ký trước, bác premise chung thì loại ngay, không thử biến thể dựa trên cùng giả định.
5. **Hai loại thí nghiệm:**
   - *Thăm dò* (CPU, hoặc ≤ 2 GPU-giờ): không cần đăng ký trước; ghi ngắn vào nhật ký thăm dò của hướng; **không dùng làm kết quả trong bài**.
   - *Quyết định*: đăng ký trước (tiêu chí, phân tích, power và MDE tính trước; nếu MDE lớn hơn hiệu ứng hợp lý thì tăng n hoặc không chạy), chấm đúng một lần, sửa đổi sau đó ghi thành amendment. Chạy trên hệ thống mạnh thật mà reviewer sẽ so, không trên harness, trừ khi giả định là về biểu diễn. Mọi đối chứng phải có cùng độ khó với điều kiện chính.
6. **Cổng QA kỹ thuật** trước mọi job GPU > 1 giờ: (a) test kiểm tra **nội dung input** (frame khác nhau và trải đều clip; token kết thúc có mặt; không NaN/∞; số mẫu và split khớp); (b) chạy thử khoảng 1% data thật, in và tự xem 3–5 cặp input/output (ảnh frame, văn bản sinh, nhãn trích); (c) ghi kết quả smoke run vào report trước khi chạy toàn bộ.
7. **Nhịp báo cáo:** báo user sau mỗi thẻ hướng và mỗi thí nghiệm quyết định bằng bảng ngắn. Claude đóng vai PI, user có quyền phủ quyết.
8. Quy tắc full text (§4.1–4.2) và L2/L3 (§4.4) áp dụng đầy đủ cho mọi thứ trình user như ứng viên; ở thẻ hướng, ghi rõ phần nào mới đọc từng phần.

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

## 7. Kế hoạch thời gian (cập nhật 2026-12-04)

- Venue chính ACL qua ARR, không ràng buộc thời gian (§2b): chọn đợt ARR theo độ chín của bài. Lịch theo từng hướng ghi trong hồ sơ hướng.
- ICME 2027 (§2; hạn 30/12/2026, 6 trang kể cả references) chỉ dùng cho hướng nào user chốt riêng (hiện có: P21 diagnostic; F1 nếu user chọn).
- Kiểm tra lại novelty ngay trước mỗi lần nộp.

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

Nhật ký 19/11 → 30/11/2026 đã chuyển sang `docs/decision_log_archive_2026-11.md` (2026-12-04). Tóm tắt những gì cần nhớ:

**Trạng thái các nhánh (2026-12-04)**
| Nhánh | Trạng thái | Lý do / kết quả chính |
|---|---|---|
| A, A′ (CREMA-D, mức khớp modality với người) | ĐÃ LOẠI | H không được ủng hộ (can thiệp thiếu power); phần còn lại là vệ sinh protocol, 1 dataset |
| D, F4, H, R2-5 (chéo ngôn ngữ, expressivity, khái niệm, kênh theo người) | ĐÃ LOẠI | P0/P0b/P0c bác premise |
| Shift corpus không có nhãn đích (P2–P5: LEACE/CORAL, ALine, Dawid–Skene, text dạy phi ngôn ngữ) | ĐÃ LOẠI | 0/3 mỗi pilot |
| G8 xung đột modality; R (lý do cảm xúc định tuyến fusion); model merging | ĐÃ LOẠI | C4 (DiffEmo, UMC, DCR, MiD-ERC; 2508.03722; AdaLTM) |
| E/E2 tín hiệu hậu kỳ, nhạc nền | ĐÃ LOẠI | P6 (MELD trượt, rò rỉ theo video), P9 |
| Peak-end; P8 neutral; T thanh điệu (P11); W giám sát yếu (P12); V | ĐÃ LOẠI / gác | Clip ngắn; 0/3; encoder tự hấp thụ thanh điệu; W kém 1,03 < 2,0 |
| F1 CONSTRUCT (giải mã tập nhãn theo utility EW, không huấn luyện, OV-MER) | **Hướng chính từ 2026-12-04 (user chốt quay lại)**; bản thảo `paper/inner_crowd/`; kế hoạch `ideas/F1_revival_plan_2026-12-04.md` | OV-MERD+ 68,40 (Omni-3B) / 68,91 (Omni-7B); bằng AffectGPT-R1 68,39 (chọn checkpoint theo test), kém MER-R1 70,68; nút tune trên dev không chuyển sang test; trùng một phần 2512.20938 (USC), Agent-MER, MultiMER |
| Mô hình hóa quy trình tạo nhãn (H1, H3) | ĐÃ LOẠI | User loại: trượt C2 |
| JEPA cho ACL (P20) | ĐÃ LOẠI | Q-a, Q-b NOT PASS |
| P19 (độ trung thực phân phối, ACL theme) | Chờ user chạy notebook 19 | |
| P21 (JEPA bỏ qua tín hiệu yếu, ICME) | Chờ lượt chạy 2 (amendment 1) | Pilot sau sửa lỗi ngược hướng giả thuyết |
| R9-1 (đánh giá OV-MER: phần điểm không phụ thuộc input) | Thẻ hướng, user chưa chọn | Hằng số đạt EW 48,93 > 15/19 MLLM; trùng một phần MER-R1 |
| Đợt 10: N1, N2, N3; R10-C (contamination benchmark TV) | ĐÃ LOẠI | N1, N2: C4; N3: C8; R10-C: thăm dò 7B không có hiệu ứng phơi nhiễm, không thuộc lòng |
| R10-D (post-training → cảm nhận dương tính hơn) | Dự phòng | Trùng thiết kế Narrative Flattening |
| R12-H (TTS đồng nhất hóa biểu đạt cảm xúc) | ĐÃ LOẠI | Thăm dò CosyVoice2: prosody đa dạng bằng người (tỉ lệ 1,03); cảm xúc khó nhận ra (37,9 so với 77,9) |
| N6 (tài nguyên tiếng Việt); đợt 11 S1–S4 (captioning, TTS, streaming, felt vs perceived) | ĐÃ LOẠI / không còn là ô trống | N6: OpenAlex có VESC, VNEMOS, ViMER-Tri, … (đính chính đợt 10); S1–S4: C4 |

**Bài học tích lũy**
- Phải tính power và MDE trước khi đăng ký trước; "không ủng hộ" khi thiếu power không có nghĩa là sai.
- Trước pilot, viết đóng góp ở dạng mạnh nhất và dạng yếu nhất còn lại.
- Encoder mạnh cộng head học được tự hấp thụ nhiều loại "nhiễu" (P9, P11): ý tưởng loại nhiễu có prior thấp.
- Mọi pipeline đọc media hoặc sinh văn bản phải có test nội dung input (lỗi fp16 OGM-GE, thiếu EOS P13–P17, NaN e06, lấy frame P21).
- Kiểm tra code đánh giá chính thức của baseline (AffectGPT-RL chọn checkpoint theo test; phụ đề tiếng Anh trong OV-MERD+).
- Không gọi là novel trước khi kiểm tra; không đề xuất từ danh sách cơ chế.
- Điều khoản MER: chỉ số tổng hợp trong repo; không commit, chia sẻ hay đưa lên mạng media, nhãn, mô tả, output theo clip; output dẫn xuất từ MER chỉ ở scratchpad; không public notebook Kaggle có output MER.

| Ngày | Quyết định |
|---|---|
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
| 2026-12-01 | **Giai đoạn 2 (bản đồ claim) xong ở mức thu hoạch** (`ideas/acl_claim_map.md`; 27 bài, đọc sâu method của SHALA-LLM, DSPO, Too Categorical; 8 query arXiv). Phân phối cảm xúc cho **speech và text đã đông** (SHALA-LLM, AmbER², Scaling Ambiguity, 2602.03873, ASOM; đều dùng IEMOCAP/MSP, mình không có). **Ô trống:** video với rating liên tục của từng người bằng MLLM, và perspectivist trên video (gần nhất: Beyond the Mean, SEWA/RECOLA, không dùng LLM; Video2Reaction lấy phân phối từ bình luận). Góc ứng viên: G-a (độ phân tán giữa người trên VEATIC_Psych), G-b (độ đa dạng của mẫu ≠ bất đồng của người; ρ = −0,09 ở P13, đi ngược giả định của LLM-MC-Affect); G-c, G-d để dự phòng; G-e chỉ làm phần động cơ (thuần phân tích). Đề xuất trước giai đoạn 3: một phép đo chẩn đoán rẻ trên VEATIC_Psych, AFFEC, M3ED. |
| 2026-12-02 | **Đăng ký trước P19** (phép đo chẩn đoán cho G-a và G-b; `explore/acl/p19_prereg.md`, `p19_data.py`, `p19_probe.py`, `p19_score.py`, notebook `19_p19_diag.ipynb`), commit trước khi có output model. Qwen2.5-Omni-3B, phân phối token đầu bằng một lượt prefill, trên 4 bộ data mở nhiều người gán: VEATIC_Psych (1.089 đoạn 5 giây, kèm ảnh nhân vật mục tiêu chính thức), AFFEC (88 stimulus, perceived/felt), CREMA-D (2.000 clip, phiếu AV), M3ED test (4.179 câu). Cổng: G-a cần A1 (r_mean ≥ 0,30, cận dưới CI > 0,20) và A2 (R < 0,80 hoặc ρ < 0,5 × ceiling); G-b HOLDS khi ≥ 2/3 nhóm có cận trên CI của ρ < 0,5 × ceiling. Sự thật model-free: bất đồng giữa người ổn định qua split-half (ceiling 0,76–0,87; riêng felt arousal của AFFEC 0,22). Kiểm thử: 3 bộ output giả lập cho đúng kết luận kỳ vọng; mock GPU đi đúng cả 3 loại input, OOM và resume; chạy thật phần chuẩn bị media cho AFFEC/CREMA-D (bắt và sửa lỗi thiếu thư mục mp4). Chờ user chạy notebook. |
| 2026-12-02 | **User hỏi khai thác JEPA / world model (LeCun).** Kiểm tra nhanh (`ideas/jepa_check_2026-12-02.md`; OpenAlex, abstract): 533 bài có JEPA trong tiêu đề (456 năm 2026); trong affect đã có Emotion-JEPA (IEEE Access 2026), AffectVerse (2605.19950), EmWorld và WETR (ICML 2026), Large Emotional World Model (2512.24149). Đánh giá: không mở nhánh JEPA riêng (trượt C4, world model cảm xúc chạm bài COLING về forecasting, compute pretrain vượt 2×T4); chỉ cân nhắc V-JEPA 2 đông cứng làm nhánh so sánh biểu diễn sau P19. |
| 2026-12-02 | **User đề xuất 5 gap JEPA cho affect** (chống sụp đổ trên data nhỏ/lệch; conflict-aware JEPA; distributional JEPA; affective cost module; concept-bottleneck JEPA). Kiểm nhanh (`ideas/jepa_check_2026-12-02.md` vòng 3): #2 trùng G8 đã loại và MISA (2020); #4 trùng lõi bài COLING (§9); #5 đã có CBM cho SER và affective computing (2026); #1 premise ngược với Liu et al. ICLR 2022 (SSL bền với imbalance hơn có giám sát), pretrain vượt compute; #3 là gap duy nhất còn sống, nhưng câu hỏi lõi trùng G-a/G-b → kiểm bằng P19 cộng nhánh V-JEPA 2 đông cứng (P19b). |
| 2026-12-02 | **Đăng ký trước P20** (user đồng ý; `explore/acl/p20_prereg.md`, `p20_probe.py`, `p20_score.py`, notebook `20_p20_vjepa.ipynb`), trước khi có output model thật. V-JEPA 2 ViT-L đông cứng (encoder, target encoder, predictor; repo commit 204698b, MIT) so với VideoMAE-L (tái tạo pixel), CLIP-L (tĩnh) và chênh lệch frame. **Q-a:** độ phân tán của predictor qua 8 mặt nạ ngữ cảnh ↔ độ phân tán giữa người (VEATIC 1.089 đoạn, AFFEC 88, CREMA-D 2.000); PASS khi ≥ 2/3 nhóm có cận dưới CI của ρ > 0,15 và thắng cả 3 đối chứng. **Q-b:** sai số dự đoán tương lai ↔ mức thay đổi rating ở 1.006 ranh giới VEATIC (mẫu chính: không có cắt cảnh); PASS khi cận dưới CI > 0,10 và thắng cả 3 đối chứng. Ngưỡng cắt cảnh hiệu chỉnh không dùng nhãn trên 2 video VEATIC thật kéo bằng HTTP range: cắt cảnh 0,23–0,35, frame thường p99 0,021 → ngưỡng 0,1 (ngưỡng 0,4 dự kiến ban đầu sẽ bỏ sót mọi cắt cảnh). Kiểm thử: probe tiny trên CPU (mã V-JEPA 2 thật) chạy đúng và bắt đúng cắt cảnh; bộ chấm cho đúng kết luận ở 3 kịch bản giả lập (ngẫu nhiên, bám tín hiệu, chỉ là motion). |
| 2026-12-02 | **User mở hướng 'JEPA bỏ qua chi tiết bề mặt' trên tín hiệu cảm xúc tinh tế và chốt cho hướng này: chấp nhận bài diagnostic (nới C3), chấp nhận bỏ công xin data (nới C5).** Kiểm nhanh (`ideas/surface_detail_diag_2026-12-02.md`): chưa thấy bài so JEPA với MAE trên vi tín hiệu cảm xúc; mỏ neo lý thuyết Littwin et al. (NeurIPS 2024); kết quả đối thoại: V-JEPA cho FER (ACII 2025, chỉ biểu cảm lớn). Data: CASME II (ký license cá nhân), CAS(ME)³ (ký bằng email cơ quan hoặc supervisor; điều khoản lưu trữ chặt), Real-life Deception tải trực tiếp (249 MB), SAMM không kết nối được. Lưu ý: bài thuần thị giác không khớp ACL; venue phù hợp là ACII/ICMI/FG/ACM MM/TAFFC — chờ user chốt. |
| 2026-12-02 | **User chốt cho hướng diagnostic 'JEPA bỏ qua chi tiết bề mặt': venue ICME 2027 (hạn 30/12/2026, 6 trang kể cả references; §2), user sẽ gửi đơn CASME II, CAS(ME)³ còn cân nhắc.** Hướng ACL (P19, P20) chạy song song. Đọc full text bài ACII 2025 (V-JEPA cho FER; so với số đã công bố của method MAE, không đối chứng khớp, chỉ biểu cảm lớn) và phần chính Littwin et al. NeurIPS 2024 (JEPA ưu tiên feature dự đoán được ρ, MAE ưu tiên phương sai λ). Giả thuyết làm sắc: JEPA nén tín hiệu cảm xúc yếu và thoáng qua. Data mở dùng ngay: CREMA-D IEO có thang cường độ (455 clip mỗi mức LO/MD/HI), RAVDESS video (13,36 GB, normal/strong). Power: tương tác accuracy theo cường độ có MDE khoảng 6–8 điểm → đề xuất đại lượng chính là độ nhạy embedding không dùng nhãn (T2). Kế hoạch: `ideas/surface_detail_diag_2026-12-02.md`. |
| 2026-12-03 | **Đăng ký trước P21 (ICME), bản nháp, cổng đã khóa** (`explore/icme/p21_prereg.md`, `p21_units.py`, `p21_extract.py`, `p21_dist.py`, `p21_probe.py`, `p21_score.py`, notebook `21_p21_icme.ipynb`). Ba đóng góp user chốt: C1 phát hiện (đánh đổi độ nhạy–bất biến: I = [L_VJ − L_VM](yếu) − [L_VJ − L_VM](mạnh) < 0 trên CREMA-D và RAVDESS, L = log(khoảng cách tới trung tính / khoảng cách do nhiễu)), C1b thời lượng (tiêm 2–16 frame), C2 độ sâu (độ dốc của khoảng chênh yếu−mạnh theo lớp), C3 sửa không huấn luyện (thêm lớp chọn theo chẩn đoán vào attentive probe). Cặp ảnh khớp data và kiến trúc I-JEPA-H vs MAE-H (IN-1K; checkpoint I-JEPA trên HF là bản pretrain, xác minh qua script chuyển đổi của transformers) để quy nguyên nhân cho mục tiêu học. Kiểm thử: model tiny trên clip CREMA-D thật; dữ liệu tổng hợp có hiệu ứng cài sẵn → C1, C1b, C2 PASS đúng. Power: pilot CPU trên 4 actor đang chạy (6 actor pilot loại khỏi kiểm định chính). |
| 2026-12-02 | **Power P21 (pilot CPU, 4 actor CREMA-D, V-JEPA 2 và VideoMAE thật) đã điền vào §5 của `explore/icme/p21_prereg.md`;** các cổng ở §4 không đổi. MDE (80% power, 85 actor): I của C1 là 0,11–0,15 (khoảng 30–40% khoảng chênh LO − HI ở lớp cuối, khoảng −0,4); Δ của C2 là 0,15–0,17; kịch bản bi quan 0,32 / 0,43. Mô tả (không dùng để quyết định): I = −0,03, Δ = +0,02; V-JEPA 2 có L cao hơn VideoMAE ở cả hai mức (+0,92 / +0,95), tức pilot không cho thấy dấu hiệu JEPA kém nhạy riêng với biểu cảm yếu. Notebook 21 sẵn sàng chạy. |
| 2026-12-02 | **P20 (V-JEPA 2 đông cứng; user chạy Kaggle, 0 lỗi) → Q-a NOT PASS, Q-b NOT PASS → hướng JEPA cho ACL ĐÃ ĐÓNG** theo hệ quả đăng ký trước (`explore/acl/p20_report_2026-12-02.md`). Q-a: không task nào đạt ρ > 0,15 ở cận dưới; CREMA-D 0,114 [0,070; 0,158] bằng VideoMAE (hiệu +0,004). Q-b (409 ranh giới không cắt cảnh; 59% ranh giới có cắt cảnh, nhiều hơn dự kiến): ρ = 0,024 [−0,115; 0,149], thua có ý nghĩa cả e_mae (0,257), motion (0,267), clip_diff (0,206). Kiểm tra không dùng nhãn: sai số predictor bắt cắt cảnh tốt (AUC 0,78) → pipeline đúng; predictor nhạy với thay đổi thị giác khó đoán, không phải thay đổi cảm xúc. Không ảnh hưởng P21 (P21 đo biểu diễn encoder, không đo predictor). |
| 2026-12-03 | **P21 lượt chạy 1 KHÔNG HỢP LỆ do lỗi của Claude → amendment 1.** `frames16` lấy n = `len(fr)` = 10^6 (vì `decode` điền frame cuối cho chỉ số vượt cuối clip), nên input của mọi model là [frame đầu] + 15 × [frame cuối]; pilot power ở §5 cũng hỏng. Phát hiện khi chấm: L = ±∞ ở 1 cặp CREMA-D (1047_IEO_FEA_LO có frame đầu/cuối đen). P20 không bị ảnh hưởng (dùng số frame thật, trung vị 76). Sửa: lấy 16 frame đều trên frame thật, bỏ frame đen thuần (0/60 clip mẫu có); test hồi quy bằng video tổng hợp (code cũ trượt); bộ chấm bỏ giá trị không hữu hạn; notebook ghi `feats_a1` và chạy test trước. Quy tắc quyết định §4 không đổi. Kết quả lượt 1 lưu ở `explore/icme/p21_report_INVALID_run1_2026-12-03.md`, không dùng. Pilot power chạy lại trên CPU; user chạy lại notebook 21. |
| 2026-12-03 | **Power P21 tính lại sau amendment 1** (§5b của `explore/icme/p21_prereg.md`; pilot CPU 4 actor, bộ lấy frame đã sửa). MDE (85 actor): I của C1 0,09–0,12 (khoảng 20–25% khoảng chênh LO − HI ở lớp cuối); Δ của C2 0,12–0,18; bi quan 0,26 / 0,34. Mô tả: I = +0,10, Δ = +0,29, cả hai ngược hướng giả thuyết (4 actor, không dùng để quyết định). Chờ user chạy lại notebook 21. |
| 2026-12-04 | **User đề nghị đại tu quy trình tìm gap, tiêu chí và hướng đi.** Claude viết đề xuất `ideas/overhaul_2026-12-04.md`: chẩn đoán 15 ngày (ngoài F1 không pilot nào đạt; 4 lỗi kỹ thuật dạng 'code chạy nhưng input sai'; venue và tiêu chí đổi nhiều lần; mỗi hướng khoảng 1 ngày); tiêu chí mới C3′ (loại đóng góp theo venue), C6 (insight một câu), C7 (lợi thế riêng), C8 (cược hai chiều, giá trị kỳ vọng); danh mục 2–3 hướng, độ sâu tối thiểu 5 ngày, tách thí nghiệm thăm dò và quyết định, cổng QA kỹ thuật. Hướng đề xuất: (1) bài evaluation về độ tin cậy của đánh giá OV-MER cho ACL; (2) F1 cho ICME 30/12; (3) P19. Chờ user duyệt; chưa sửa §3–§4. |
| 2026-12-04 | **User duyệt quy trình mới và yêu cầu tìm hướng mới.** §3 thành 8 tiêu chí (C3′ loại đóng góp hợp venue; C6 insight; C7 lợi thế riêng; C8 cược hai chiều); §4.6–§4.8 thay bằng §4.6 quy trình v5 (danh mục 2–3 hướng, độ sâu tối thiểu 5 ngày, thí nghiệm thăm dò và quyết định, cổng QA kỹ thuật); §7 cập nhật; nhật ký trước 01/12 chuyển sang `docs/decision_log_archive_2026-11.md`. Bắt đầu đợt tìm hướng theo quy trình v5. |
| 2026-12-04 | **Đợt 9 (quy trình v5), thẻ hướng R9-1** (`ideas/round9_v5_directions_2026-12-04.md`; thăm dò, không đăng ký trước, script `explore/eval_audit/`). Metric EW chính thức gộp 323–583 loại nhãn về 6–7 nhóm level-1; output hằng số không nhìn input đạt EW 48,93 trên OV-MERD+, cao hơn 15/19 dòng MLLM ở Bảng 2 của AffectGPT; HIT (bỏ mẫu neutral, không phạt nhãn thừa) của output hằng số = 100 trên MELD test và MER2024. 47–65% điểm EW là phần không phụ thuộc input (xáo dự đoán giữa các clip); hợp 4 mẫu nâng S (60,46 → 63,81) nhưng giảm S − S_perm (32,02 → 26,69). CONSTRUCT vẫn hơn GREEDY sau khi trừ phần này (36,06 so với 32,02). Trùng một phần: MER-R1 (HIT không phạt over-prediction), AffectGPT-R1 / HyDRA (reward hacking bằng nhãn thừa). Đề xuất danh mục: R9-1 (chính), P19 (trung bình), F1-ICME (tùy chọn). Chờ user chốt. |
| 2026-12-04 | **User: tìm hướng mới hoàn toàn (không OV-MER/F1/P19/JEPA). Đợt 10** (`ideas/round10_new_directions_2026-12-04.md`; thăm dò, script `explore/r10/`). Thu hoạch Limitations của 375/408 bài affect ACL/EMNLP/NAACL/EACL 2025–2026 (chủ yếu chung chung; contamination chỉ 6/408). Loại: N1 cảm xúc giọng nói → sycophancy/safety của speech LLM (C4, ≥ 8 bài); N2 LLM 'đánh bóng' văn bản xóa tín hiệu cảm xúc (C4, 2611.38526 …); N3 thanh điệu ↔ ngữ điệu cảm xúc trong LALM (C8, LISTEN: LALM gần như không dùng cue âm học). **Thẻ chính R10-C:** 61–81% câu test (≥ 12 từ) của MELD và EmoryNLP (Friends) có nguyên văn trong corpus pretraining OLMo (infini-gram; kèm câu thoại sau và chú thích sân khấu), DailyDialog 1–15%, GoEmotions 0%; không thấy bài affect nào về contamination; P2 (phơi nhiễm làm phồng thành tích ERC) chưa đo, OLMo-2-1B không đọc tiếp được câu thoại (prefix chung trung bình 0,17 từ). Thẻ phụ R10-D: OLMo-2-1B Base → Instruct có khối nhãn tích cực 0,32 → 0,62 (người: 0,38) trên GoEmotions, nhưng model 1B quá yếu; trùng thiết kế với Narrative Flattening. N6: chưa có benchmark cảm xúc speech/video tiếng Việt, cần nhóm gán nhãn. Dọn 27 GB cache của các nhánh đã đóng. Chờ user chọn. |
| 2026-12-04 | **User đồng ý thăm dò R10-C trên Kaggle** (≤ 2 GPU-giờ, thăm dò, không đăng ký trước): notebook `explore/r10/22_r10c_probe.ipynb` (OLMo-2-1124-7B-Instruct, ERC zero-shot với 3 điều kiện orig/anon/cue; OLMo-2-1124-7B base, probe thuộc lòng 1.004 câu); phơi nhiễm cho 2.610 câu MELD test bằng infini-gram; phân tích `r10c_analyze.py` (đã test với data giả: tìm lại hiệu ứng cài sẵn, hiệu chuẩn dưới giả thuyết không). Quy tắc go/no-go ghi trước ở `ideas/round10_new_directions_2026-12-04.md` mục 7. Chờ user chạy notebook. |
| 2026-12-04 | **Thăm dò R10-C xong (Kaggle, notebook của user, 7.830 lượt ERC + 1.004 câu thuộc lòng, 0 lỗi, fp16) → R10-C ĐÃ LOẠI** theo quy tắc go/no-go ghi trước (`explore/r10/r10c_report_2026-12-04.md`). 62,9% câu MELD test ≥ 8 từ có nguyên văn trong pretraining OLMo-2, nhưng: exposed − clean P(nhãn đúng) −1,43 [−5,30; +2,72]; hiệu chênh lệch kép khi đổi tên +0,09 [−1,37; +1,38]; OLMo-2-7B base không đọc tiếp được câu thoại (trùng ≥ 4 từ ở 0,6% câu exposed so với 0,3% câu clean). Ghi chú: model zero-shot yếu (accuracy 29,9, gần như không đoán neutral). Còn lại từ đợt 10: R10-D (dự phòng), N6 (cần user). |
| 2026-12-04 | **User: tìm hướng khác. Đợt 11** (`ideas/round11_directions_2026-12-04.md`; novelty nhanh): S1 đánh giá speech emotion captioning (C4: EmoSURA 2603.09820); S2 đánh giá cảm xúc TTS (C4: ACL 2026 Synthesized-speech SER, VoiceMOS 2026 Track 2, UTMOST); S3 streaming/video dài (C4: EmoS, LongEmo, …); S4 perceived vs felt (C4: E³mo-Bench). **Đính chính:** N6 không phải ô trống (OpenAlex: VESC, VNEMOS, ViMER-Tri, …); lỗi do đợt 10 chỉ tra arXiv và HF. Bài học: novelty nhanh phải gồm OpenAlex, không chỉ arXiv. Đề xuất user chọn chiến lược thay vì quét tiếp. |
| 2026-12-04 | **User: không chọn R9-1, tìm hướng mới. Đợt 12, thẻ R12-H** (`ideas/round12_affective_homogenization_tts_2026-12-04.md`): TTS dựa trên LLM có biểu đạt mỗi cảm xúc theo một khuôn hẹp hơn người thật không (theme track 'homogenization'). Novelty nhanh (arXiv, OpenAlex): chưa thấy bài đo độ đa dạng trong cùng cảm xúc của TTS so với người; gần nhất đo độ đúng cảm xúc (2026.acl-long.372, VoiceMOS 2026 / UTMOST). Data: CREMA-D L3 cục bộ (91 diễn viên × 12 câu × 6 cảm xúc); TTS mở CosyVoice2, IndexTTS-2, Parler (HF 200). Đề xuất thăm dò ≤ 2 GPU-giờ trên Kaggle; chờ user. |
| 2026-12-04 | **Thăm dò R12-H xong (CPU container; CosyVoice2-0.5B, 576 câu; người: 7.441 câu CREMA-D) → R12-H ĐÃ LOẠI** theo quy tắc ghi trước (commit 208aaa7; report `explore/r12/r12_report_2026-12-04.md`). (i) Độ nhận ra cảm xúc của giọng tổng hợp 37,9 so với người 77,9; (ii) tỉ lệ độ phân tán prosody tổng hợp/người 1,03 (WavLM 0,64/0,69, nhưng NEU cũng 0,75, tức là độ biến thiên âm học thấp nói chung, không riêng cảm xúc); (iii) 0/5 cảm xúc dưới phân vị 2,5% của người. Sự cố quy trình: CREMA-D cục bộ chỉ có con trỏ LFS (đã tải audio thật qua media.githubusercontent.com); script chờ không nhận ra dòng 'done' sau thanh tqdm (chạy tiếp bằng tay, không ảnh hưởng kết quả). |
| 2026-12-04 | **User quyết quay lại F1 'Wisdom of the Inner Crowd'.** Claude rà bản thảo và viết kế hoạch `ideas/F1_revival_plan_2026-12-04.md`: 5 điểm yếu (R1 chỉ một tập test và một backbone trên pipeline đã sửa, bảng so bộ giải mã và đường cong N vẫn dùng lượt 7B còn lỗi EOS; R2 so với USC/Agent-MER/MultiMER; R3 phần điểm không phụ thuộc input, thêm cột S − S_perm; R4 chi phí; R5 dưới SOTA); các bước A–H (7B pipeline đã sửa trên OV-MERD+, EmoS-MELD 3B/7B, backbone thứ hai HumanOmni-7B, đo chi phí, chấm một lần, novelty đầy đủ, viết lại). Khuyến nghị venue ACL 2027 (ARR 04/01/2027). Chờ user chốt venue và phạm vi. |
| 2026-12-05 | **Tổng hợp trạng thái F1** (`ideas/F1_status_synthesis_2026-12-05.md`; user yêu cầu trước khi chạy thêm). Phân loại: kết quả hợp lệ (pipeline đã sửa, Omni-3B) gồm test OV-MERD+ M 68,40 / U0 67,94 / GREEDY 59,84 (+8,56), nút tune không chuyển giao, so bộ giải mã trên dev, headroom, tín hiệu, phần điểm không phụ thuộc input (S − S_perm: CONSTRUCT 34,91 so với GREEDY 31,51), chi phí sơ bộ. Kết quả từ pipeline cũ (P13–P17, có lỗi EOS) chỉ để tham khảo; bản thảo đang dùng P17 (7B, pipeline cũ) cho bảng so bộ giải mã và đường cong N, cần thay. Vấn đề ưu tiên: A1 thiếu tập test và backbone thứ hai; A2 tính lại bảng và đường cong (cần đăng ký trước); A3 baseline USC; A4 cột S − S_perm; A5 đo chi phí; B novelty đầy đủ; C lệch protocol O1→O0, hạ độ phân giải, license EmoS-MELD; D đóng khung bài và yêu cầu ARR. Chờ user quyết venue, phạm vi, GPU. |
| 2026-12-05 | **User gửi định hướng F1 'Set-Valued Decision Making'** (RQ1 inner crowd = phân phối dự đoán; RQ2 dựng tập so với chọn mẫu, selection regret; RQ3 dịch chuyển độ dày tập nhãn tham chiếu; kế hoạch A–J). Claude nhận xét (`ideas/F1_RQ_review_2026-12-05.md`): đồng ý khung; sửa 3 điểm (RQ2 lý thuyết hiển nhiên, nên coi là hình thức hóa và đo độ lớn; RQ3 kiểm soát dễ hiển nhiên, cần dự đoán định lượng và hệ quả hành động là hiệu chỉnh trên vài clip của tập đích; RQ1 không nói thành bất định giống người, vì P13 ρ = −0,09). Đo không dùng nhãn (`explore/f1rq/rq2_novelty_labelfree.py`): tập CONSTRUCT không trùng mẫu nào ở cấp từ 67,8% (dev) / 54,3% (test), nhưng ở cấp chữ ký nhóm 5 wheel chỉ 40,6% / 31,6% (wheel-1: 17,2% / 10,0%). Lịch đề xuất tới ARR 04/01/2027. |
| 2026-12-05 | **User đồng ý 3 chỗ sửa khung RQ của F1 và chốt venue ACL 2027 (ARR 04/01/2027).** User hỏi có bỏ được bước trích nhãn và dùng protocol kiểu MER-R1 để rút ngắn suy luận không. Đã kiểm tra: MER-R1 (2606.27652, §3.1 và Phụ lục B) dùng prompt chỉ-trả-lời ('fast thinking'), parse thẳng các từ trong thẻ <answer>, rồi chuẩn hóa qua bánh xe cảm xúc, không dùng LLM trích nhãn; AffectGPT-R1 (2508.01318 Phụ lục E.1) chỉ dùng extractor cho reward căn chỉnh. Tầng 9 (sinh trực tiếp danh sách nhãn, max 64 token, không extractor; kiểm định không-kém-hơn trên dev, biên −1,0) đã đăng ký trước 01/12 (`t9_score.py`, notebook 18), chưa chạy. Ước lượng: trích nhãn chỉ khoảng 1,5 giây/clip so với khoảng 107–122 giây/clip của bước sinh; HF generate lặp lại prefill đa modality cho từng mẫu, nên đòn bẩy lớn hơn là vLLM (registry vLLM main có Qwen2_5OmniThinkerForConditionalGeneration) với n = 16 dùng chung prefix — cần smoke test trên T4. Đề xuất: chạy notebook 17 (đo thời gian từng giai đoạn, gồm D16) và notebook 18 (tầng 9). |
| 2026-12-05 | **Notebook smoke vLLM-Omni (thăm dò, không đăng ký trước)**: `explore/ovmer/23_v1_vllm_smoke.ipynb`, `v1_vllm_omni.py`, `v1_compare.py`. Trên 20 clip dev MER2025-FG, chạy song song GPU0 vLLM 0.34 (một request n = 16, prefill đa modality tính một lần mỗi clip, gửi 4 clip mỗi lượt) và GPU1 transformers (`t1_describe.py`), mỗi engine chạy prompt mô tả chính thức rồi prompt trực tiếp. So sánh không dùng nhãn: giây/clip, số prompt token (vLLM trừ HF), tỉ lệ mẫu tự kết thúc, lượt hội thoại tự bịa, ký tự CJK, số nhãn/mẫu và tỉ lệ nhãn nằm trong từ vựng wheel. Input dựng giống `t1_describe` (frame của qwen-omni-utils, audio qua ffmpeg); batch lỗi thì chạy lại từng clip và hạ độ phân giải theo PIXEL_LEVELS. Test CPU trên video tổng hợp: frame uint8 đúng kích thước ở cả 3 mức, prompt có đúng một `<\|VIDEO\|>`. Mẫu của vLLM khác mẫu của HF theo thiết kế (RNG khác nhau), nên chỉ so phân phối. Notebook in văn bản dẫn xuất từ MER, phải để private. |
| 2026-12-05 | **Smoke vLLM-Omni xong (user chạy Kaggle; `explore/ovmer/v1_report_2026-12-05.md`; thăm dò).** 20 clip dev, Omni-3B. Số prompt token trùng tuyệt đối với transformers ở 19/20 clip; clip còn lại HF hết bộ nhớ và hạ độ phân giải, vLLM chạy được ở độ phân giải gốc. Phân phối mẫu không phân biệt được: cosine đếm nhãn vLLM–HF 0,631 so với HF–HF 0,632 (trực tiếp), 0,689 so với 0,672 (chính thức); tỉ lệ tự kết thúc, nhãn/mẫu (3,16 so với 3,26), nhãn trong từ vựng wheel (97,7% so với 96,5%) tương đương. Greedy chỉ trùng nguyên văn 74% / 26% (kernel fp16 khác nhau) → không trộn kết quả hai engine. **Tốc độ ×9,5 (chính thức 113,2 → 11,9 giây/clip) và ×8,8 (trực tiếp 45,3 → 5,1).** Hệ quả: dev 1.000 clip khoảng 3,4 giờ trên một T4 (trước khoảng 31 giờ); mọi lượt sinh cho bài phải dùng một engine; lặp lại cấu hình đã khóa trên OV-MERD+ bằng vLLM phải đăng ký trước như lượt tái lập. Chưa kiểm tra: Omni-7B (cần tensor parallel 2 T4), chạy dài. |
| 2026-12-05 | **Đăng ký trước lượt chạy vLLM (user đồng ý; `ideas/F1_vllm_prereg_2026-12-05.md`), commit trước mọi output.** Omni-3B, vLLM, S2, 16 mẫu + greedy, hai prompt (mô tả chính thức + extractor; trực tiếp), kiểm chứng P(yes) bằng vLLM (`v2_verify.py`). Ba tập: dev MER2025-FG (1.000), OV-MERD+ (532), **EmoS-MELD-2** (1.932 clip EmoS-MELD chưa từng chấm: 2.732 trừ mẫu P13 và P14; repo EmoS ghim commit 4fd2d8c; README cho phép dùng học thuật, MELD GPL-3.0). Quyết định: **R1** M > GREEDY trên mỗi tập test (MDE 3,2 / 1,8); **H3** dự đoán RQ3 U2m3 − U0 < 0 trên EmoS-MELD-2 (ngoại suy tuyến tính theo độ dày: khoảng −3,0; MDE 1,1); **T9v** sinh trực tiếp không kém hơn trên dev (biên −1,0). Cổng QA trong notebook: P(yes) vLLM so với transformers r ≥ 0,95 và quyết định VF trùng ≥ 95%, trượt thì bỏ VF và đọc R1 trên A1. Số chính của bài lấy từ vLLM; tầng 7 transformers đưa vào phụ lục. Phân tích B, C, D, F, J trên test cần addendum trước khi chạy. Notebook `explore/ovmer/24_v2_run.ipynb` (A, B, C); test CPU bằng vLLM giả lập và dữ liệu tổng hợp đều đạt. |
