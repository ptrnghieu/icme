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
