# Hướng "JEPA bỏ qua chi tiết bề mặt" trên tín hiệu cảm xúc tinh tế: kiểm tra nhanh (2026-12-02)

**User chốt cho hướng này:** chấp nhận bài **diagnostic** (nới C3) và chấp nhận **bỏ công xin data** (nới C5).
**Mức đọc:** thu hoạch (abstract qua OpenAlex; arXiv API 403). Chưa đọc full text.

## Giả thuyết
JEPA dự đoán trong không gian biểu diễn nên ưu tiên feature "dự đoán được" và bỏ qua chi tiết phương sai thấp. Trong affect, chính các chi tiết đó (vi biểu cảm, động học nụ cười thật/giả, tín hiệu che giấu) lại mang thông tin, còn biến đổi lớn (góc quay, ánh sáng) là nhiễu. Câu hỏi: JEPA giữ hay mất vi tín hiệu cảm xúc so với MAE (tái tạo) và contrastive, ở cùng cỡ model?

## Tiền lệ (abstract)
| Bài | Liên quan |
|---|---|
| Littwin et al., "How JEPA Avoids Noisy Features: The Implicit Bias of Deep Linear Self Distillation Networks", NeurIPS 2024 (42 trích dẫn) | Lý thuyết: JEPA và MAE ưu tiên feature khác nhau → **mỏ neo lý thuyết**, phải đọc full text |
| "Video Joint-Embedding Predictive Architectures for Facial Expression Recognition", ACII 2025 (doi 10.1109/acii67994.2025.11771657, code lennarteingunia/vjepa-for-fer) | V-JEPA + classifier nông: SOTA trên RAVDESS, mạnh trên CREMA-D; lập luận JEPA "không giữ thông tin không liên quan". **Chỉ biểu cảm lớn, diễn xuất**, không có vi tín hiệu |
| "Behavioral Geometric Supervision Aligns Video Foundation Models with Human Social Perception", arXiv 2510.01502 | V-JEPA 2 và các model video không dự đoán được độ tương đồng xã hội mà người cảm nhận |
| TGMAE (ICME 2024), VideoMAE V2 + adapter (ACM MM 2024) cho vi biểu cảm | SSL tái tạo đã dùng cho vi biểu cảm; chưa thấy so sánh JEPA với MAE trên vi tín hiệu |
| PiLaMIM (2025): gộp MIM pixel và latent | Miền khác; gợi ý cách sửa nếu JEPA mất vi tín hiệu |

## Data
| Bộ | Nội dung | Truy cập (kiểm 2026-12-02) |
|---|---|---|
| CASME II | 255 vi biểu cảm, 26 người | Form + bản scan license đã ký (casme.psych.ac.cn, HTTP 200). License (`LicenseAgreement-CASME2.pdf`): chỉ nghiên cứu, không chuyển cho bên thứ hai, không công bố ảnh sub12 và sub22 |
| CAS(ME)³ | khoảng 1.100 vi biểu cảm, có độ sinh thái cao | Như trên; license bắt buộc ký bằng email cơ quan (sinh viên: supervisor ký); data phải ở nơi giới hạn truy cập, "never be left on any server path" người khác truy cập được → cần cân nhắc khi dùng Kaggle |
| SAMM | 159 vi biểu cảm | Trang Manchester không kết nối được (curl lỗi kết nối) → BỊ CHẶN, cần thử lại |
| UvA-NEMO Smile | nụ cười thật và giả | Trang mở được, có video mẫu; chưa thấy quy trình xin data trên trang |
| Real-life Deception (Mihalcea) | 121 video lời khai thật/giả tại tòa | Tải trực tiếp: HTTP 200, 248.760.721 byte (L2 chờ đọc license trong gói) |
| CREMA-D, RAVDESS | biểu cảm lớn (đối chứng) | Đã có (L3, L2) |

## Đánh giá (Claude, PI)
- **Novelty:** chưa thấy bài đặt câu hỏi "JEPA có mất vi tín hiệu cảm xúc không" với đối chứng khớp cỡ (abstract-level). Câu hỏi có mỏ neo lý thuyết (NeurIPS 2024) và có một kết quả ngược chiều để đối thoại (ACII 2025).
- **Venue:** bài thuần thị giác khuôn mặt **không khớp ACL** (không có ngôn ngữ, không khớp theme track). Khớp ACII, ICMI, FG, ACM MM, TAFFC, workshop ABAW. Cần user chốt.
- **Rủi ro:** n nhỏ (CASME II 255, SAMM 159; LOSO) → CI rộng; vi biểu cảm thường được tiền xử lý (căn mặt, khuếch đại chuyển động), nên phải định nghĩa rõ "giữ thông tin" ở mức nào; cược hai chiều: JEPA giữ được vi tín hiệu thì kết luận yếu hơn (bác một lo ngại).
- **Đề xuất thiết kế (P21):** đóng băng V-JEPA 2-L, VideoMAE-L, CLIP/SigLIP-L (dùng lại hạ tầng P20); (a) probe tuyến tính LOSO cho vi biểu cảm; (b) tỉ số độ nhạy = khoảng cách embedding onset→apex chia khoảng cách khi thêm nhiễu (sáng, dịch, xoay) trên cùng clip; (c) thật/giả (UvA-NEMO) và (d) biểu cảm lớn (CREMA-D/RAVDESS) làm đối chứng.

## Cập nhật 2026-12-02 (sau khi đọc full text hai bài gốc; user chốt venue ICME 2027, sẽ xin CASME II)

**Giả thuyết đã làm sắc theo Littwin et al.:** JEPA ưu tiên feature dự đoán được giữa các phần của clip (ρ cao), MAE ưu tiên feature phương sai lớn (λ cao). Biểu cảm lớn, kéo dài: λ và ρ đều cao → cả hai học được (khớp ACII 2025). Biểu cảm yếu hoặc thoáng qua (vi biểu cảm): λ thấp và, dưới mặt nạ thời gian, ρ thấp → lý thuyết dự đoán JEPA nén chúng mạnh hơn MAE. Trục cần đo: **cường độ** (yếu ↔ mạnh) và **thời lượng** (thoáng qua ↔ kéo dài).

**Data mở dùng ngay, không chờ duyệt:**
- CREMA-D câu IEO có thang cường độ: LO 455, MD 455, HI 455, XX 91 clip (91 diễn viên × 5 cảm xúc × 3 mức; đếm từ tên file 2026-12-02). Có cả phiếu chấm của người theo từng modality (`finishedResponses.csv`) → mức chính xác của người theo cường độ làm mốc.
- RAVDESS video speech: 24 file zip, 13,36 GB, CC BY-NC-SA 4.0 (Zenodo API, record 1188976): cường độ normal / strong.
- CASME II (vi biểu cảm, thời lượng ngắn): khi được duyệt.

**Thiết kế P21 (phác thảo, chưa đăng ký):** ba encoder đông cứng cỡ ViT-L (V-JEPA 2, VideoMAE, CLIP), cùng 16 frame, cùng attentive probe (bài ACII cho thấy V-JEPA cần attentive probe; probe tuyến tính sẽ thiệt cho JEPA).
- T1, cường độ: 5-fold độc lập diễn viên; đại lượng chính = tương tác (JEPA − MAE) ở mức yếu trừ ở mức mạnh. MDE ước lượng: khoảng 8 điểm accuracy với CREMA-D (455 clip mỗi mức, hiệu giữa encoder ghép cặp trên cùng clip), khoảng 6 điểm khi gộp RAVDESS → **thiếu power cho hiệu ứng vừa**.
- T2, độ nhạy không dùng nhãn: với mỗi cặp (diễn viên, cảm xúc), khoảng cách embedding giữa clip LO và HI chia cho khoảng cách khi chỉ thêm nhiễu (sáng, dịch, phóng nhẹ) trên cùng clip. 455 cặp, đại lượng liên tục → nhiều power hơn T1. Đề xuất làm đại lượng chính.
- T3, vi biểu cảm (CASME II, khi có): độ nhạy onset→apex so với nhiễu; probe LOSO.

**Lịch cho ICME (hạn 30/12, nội bộ 28/12):** 03–05/12 đăng ký trước và code; 06–08/12 chạy Kaggle (trích feature); 09–13/12 phân tích, thêm CASME II nếu kịp; 14–27/12 viết 6 trang.

## Venue (kiểm trang chính thức 2026-12-02)
| Venue | Hạn | Ghi chú |
|---|---|---|
| ICME 2027 (2027.ieeeicme.org/about/important-dates) | Regular paper **30/12/2026** (AoE); rebuttal 26/02–04/03; kết quả 24/03/2027; workshop paper 09/04/2027 | Danh sách special session công bố 14/12/2026 → kiểm xem có session affective |
| FG 2027 (fg2027.ieee-biometrics.org/dates) | Main đã đóng (30/10/2026); **workshop paper 11/01/2027** | Hội nghị 26–30/04/2027 |
| ACII 2027 (acii-conf.net/2027) | Chưa có call for papers; đề xuất workshop/challenge hạn 26/01/2027 | Khớp chủ đề nhất; hạn paper chưa công bố |
| ACM MM 2027 (2027.acmmm.org) | Trang bị chặn bởi bước kiểm tra bot → BỊ CHẶN, không đọc được ngày | |
| ICMI 2027 | `icmi.acm.org/2027/` trả 404 | |

## Brainstorm thêm (2026-12-02; chưa kiểm novelty từng ý)
1. **Tiêm vi biểu cảm có kiểm soát (data mở, không chờ CASME II):** chèn k frame đỉnh của clip HI vào clip trung tính cùng diễn viên (k = 2…12 frame, có chuyển tiếp mềm); đối chứng: chèn k frame trung tính của câu khác (biến thiên không mang cảm xúc). Điều khiển trực tiếp "thời lượng" (ρ), có nhãn thật.
2. **Theo độ sâu (dự đoán riêng của lý thuyết):** Littwin et al. cho rằng thiên kiến của JEPA tăng theo độ sâu → độ nhạy với tín hiệu yếu phải giảm theo lớp nhanh hơn ở V-JEPA so với VideoMAE. Chỉ cần trích feature nhiều lớp.
3. **"Nhận ra nhưng bỏ đi":** predictor V-JEPA có sai số cao tại frame được tiêm (nó bị bất ngờ) trong khi biểu diễn của encoder không giữ thông tin đó → phân ly giữa phát hiện và mã hóa. Nối thẳng với P20 Q-b.
4. **Cách sửa có sẵn trong họ JEPA:** V-JEPA 2.1 (thêm mục tiêu cho feature dày đặc) so với V-JEPA 2 → nếu 2.1 giữ tín hiệu yếu tốt hơn thì có "cách sửa" mà không cần huấn luyện.
5. **Cách sửa rẻ:** gộp feature lớp nông, hoặc thêm luồng chênh lệch frame, vào probe → đo phần độ nhạy lấy lại được. Biến bài thành "chẩn đoán + sửa nhẹ", hợp ICME hơn bài thuần phân tích.
6. **Mở rộng sang audio (cùng clip CREMA-D, cùng thang cường độ):** data2vec-audio (dự đoán trong không gian ẩn, thuộc họ JEPA theo Littwin et al.) so với wav2vec 2.0 (contrastive) và HuBERT (dự đoán cụm rời rạc) → hai modality, đạt C2, hợp chủ đề multimedia của ICME.
7. **Mốc so với người:** độ chính xác của người theo cường độ (phiếu CREMA-D theo từng modality) → model mất tín hiệu yếu nhiều hơn hay ít hơn người?
8. **Theo cỡ model:** V-JEPA 2 L / H / g → thiên kiến có tăng theo cỡ không (chạy suy luận được trên T4).

**Xếp hạng (PI):** lõi = trục cường độ (T2) + (1) tiêm vi biểu cảm + (2) theo độ sâu + (5) hoặc (4) cách sửa. (6) audio đáng giá nhất cho độ rộng nhưng tốn thêm 2–3 ngày. (3), (7), (8) làm phân tích phụ nếu còn chỗ.

## Đánh giá venue (PI)
ICME khớp chủ đề "Multimedia analysis" và hạn vừa đủ, nhưng (a) **[sửa 2026-12-02, user hỏi nguồn]** câu gốc "reviewer ICME quen bài có phương pháp và bảng SOTA" là nhận định không có nguồn. Bằng chứng kiểm được: call for papers ICME 2027 không nêu tiêu chí review hay loại bài; trong các bài ICME đã nhận mà OpenAlex trả về (2024: 662 bài; 2025: 1.000 bài đầu), tiêu đề có dạng phân tích/benchmark/câu hỏi chỉ chiếm 4,1% và 3,9% (đếm bằng regex, gồm cả dương tính giả như "...Diagnosis"; bài thuần phân tích thật ít hơn, ví dụ "An Empirical Study of Parameter Efficient Fine-tuning on Vision-Language Pre-train Model", ICME 2024); bài affect có dạng phân tích: 1/27 (2024), 0/38 (2025). Số liệu này chỉ cho biết **thành phần bài được nhận**, không cho biết reviewer từ chối bài phân tích (không có data bài bị loại); (b) 6 trang kể cả references chỉ chứa được 2 trục + 1 cách sửa. Đề xuất: giữ ICME, bắt buộc có cách sửa nhẹ (ý 4 hoặc 5); **cổng 13/12/2026**: nếu đại lượng chính chưa rõ thì chuyển sang ACII 2027 (khớp chủ đề hơn, thêm thời gian cho CASME II/CAS(ME)³) hoặc workshop FG (11/01/2027).
