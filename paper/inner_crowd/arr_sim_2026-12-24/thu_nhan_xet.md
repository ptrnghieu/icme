# Thư nhận xét

## Quyết định

Theo thang của ARR, area chair cho 3,5 điểm, tức mức ở ranh giới hội nghị chính (Borderline Conference), sau khi đọc phản hồi của tác giả và đánh giá cuối của ba reviewer. Theo quy tắc riêng của hội đồng mô phỏng, kết luận là sửa lớn (major revision), vì bốn tiêu chí bắt buộc còn điểm phải sửa. Kết quả chính không bị nghi ngờ và không có lỗi nghiêm trọng. Ba điểm bắt buộc nằm ở lời giải thích vì sao phương pháp hơn, ở nguyên nhân nêu trong abstract, và ở hai con số còn thiếu.

## Điểm mạnh

- Các chứng minh đúng; reviewer lý thuyết đã đi từng bước và thử trên 400 bài toán nhỏ.
- So sánh sạch: mọi bộ giải mã dùng chung các câu trả lời, Clip-F dùng chung cả từ ứng viên, và có khoảng tin cậy ghép cặp.
- BALANCE đứng đầu các bộ giải mã không dùng nhãn trên ba benchmark và hai họ model.
- Bài tách rõ điều metric thưởng với điều các câu trả lời còn thiếu.
- Mật độ nhãn được đo như một tính chất của benchmark, kết quả dùng lại được cho hướng nghiên cứu về bất đồng giữa người gán nhãn.
- Kết quả bất lợi được in ra.

## Phần bắt buộc sửa

Phần hơn Clip-F đến từ đâu

1. [Mục 1, tr. 2; mục 4.2, tr. 5; Conclusion, tr. 8; Phụ lục C.1, tr. 16; Table 13, tr. 19] Ba phần này chưa nói rằng mức hơn Clip-F đến từ việc dự đoán nhiều cảm xúc hơn và hai bộ giải mã gần ngang nhau khi cùng số nhóm. Nói rõ điều đó, và chuyển phép so với tham số chọn trên benchmark khác từ phụ lục lên mục 4.2.

Nguyên nhân nêu trong abstract

2. [Abstract, tr. 1; mục 5.3 và Conclusion, tr. 8; Figure 4c và 4f, tr. 7] Câu “mainly because sampled answers name fewer than human references do” hẹp hơn điều thí nghiệm cho thấy, và câu về mức đánh đổi chọn bằng nhãn trong Conclusion không đúng. Sửa nguyên nhân ở cả ba chỗ, bàn phần còn lại trong Figure 4 khi nhãn được làm thưa, và đưa vào phân tích tách số lượng với phân bổ.

Hai con số còn thiếu

3. [Table 10, tr. 17; Phụ lục B.5, tr. 16; mục 4.2, tr. 6] Báo điểm của BALANCE trên AffectGPT và với prompt trả lời ngắn, có khoảng tin cậy so với Clip-F, kể cả trên AffectGPT-RL. Chỉnh các câu về model đã huấn luyện và về chi phí theo kết quả.

## Phần nên sửa

4. [Table 3, tr. 13; mục 4.2, tr. 5] Báo EW-F của nghiệm tối ưu J chính xác và J của Clip-F, để thấy riêng tỉ lệ chung mang lại bao nhiêu.
5. [Abstract, tr. 1; Conclusion, tr. 8; mục 4.2, tr. 6] Thay “on par with the strongest fine-tuned systems” bằng cách nói của mục 4.2, và ghi tỉ số chi phí ở mục 4.2.
6. [Mục 5.3, Figure 4b, tr. 7] Báo mức mất khi mọi clip có cùng số lượng theo cả hai đơn vị (từ và nhóm), kèm số lượng cố định tốt nhất là bốn từ, có khoảng tin cậy.
7. [Mục 3.1, tr. 3; Table 1, tr. 5; Table 14, tr. 19] Định nghĩa đơn vị đếm, thêm số nhóm của Clip-F và MBR, và nói rằng trên OV-MERD+ BALANCE nêu nhiều nhóm hơn nhãn, nên số tốt nhất cho EW-F không nhất thiết là số người gán nêu.
8. [Mục 4.1, tr. 5; Phụ lục A.3, tr. 14] Nói Clip-F tìm kiếm tham lam, và nêu kết quả khi cả hai cùng vét cạn.
9. [Limitations và Ethical Considerations, tr. 8–9] Nói rằng dự đoán dài nhất rơi vào các clip kém nhất quán nhất, nơi chỉ 41–53% số nhóm đúng, và khuyên hiển thị mức ủng hộ cùng mỗi cảm xúc.
10. [Limitations, tr. 8] Nêu điều kiện để chuyển sang bài toán dự đoán tập khác, kèm một ví dụ.
11. [Mục 5.3, tr. 8; Phụ lục D.4, tr. 18] Giải thích vì sao 0,25 và 0,58 lệch nhẹ so với con số suy ra từ Table 1 và Table 14.
12. [Mục 4.2, tr. 6; Table 6, tr. 17] Nêu kết quả theo từng benchmark khi so với các luật bỏ phiếu được chỉnh bằng nhãn.
13. [Mục 5.3, tr. 7; Table 13, tr. 19] Thay chữ ngang nhau ở cùng số nhóm bằng số cụ thể, gồm một lần thua và một lần thắng có ý nghĩa thống kê.
14. [Mục 4.2, tr. 5] Nói khoảng tin cậy của MiniCPM-o-2.6 chỉ tính trên clip, chưa tính lượt lấy mẫu, hoặc thêm hai lượt chạy.
15. [Mục 4.2, tr. 5] Thêm trung bình trên hai benchmark không dùng để chọn cấu hình.
16. [Mục 3.4, tr. 4] Ghi khoảng đối xứng mà Mệnh đề 3 giả định.
17. [Mục 5.3, tr. 8; Phụ lục D.5, tr. 19] Thu hẹp câu nói các câu trả lời không cho biết mật độ nhãn, và thêm phép kiểm trong từng benchmark.
18. [Table 2, tr. 5] Cân nhắc chạy AffectGPT-RL trên MER2026-FG để có phép so thứ hai cùng điều kiện.
19. [Mục 4.2, tr. 6; Table 1, tr. 5] Giải thích vì sao Group Top-k thấp hơn Top-k theo từ, và ghi rằng khối dùng nhãn chưa có ngưỡng theo nhóm.
20. [Mục 4.1, tr. 4; mục 5.3, tr. 8; Abstract hoặc Conclusion] Viết cách hiểu một câu trả lời như một người quan sát thành giả thuyết, tả cách tạo nhãn trong phần chính, và gắn khoảng cách số lượng với quy trình gán nhãn.
21. [Mục 2, tr. 2; mục 4.1, tr. 4; Table 4, tr. 14] Bàn về dự đoán dạng tập khi không chắc chắn, và nói đầu ra giới hạn trong bảng ánh xạ chính thức.
22. [Mục 5.3, tr. 8; Phụ lục D] Tách các cặp cảm xúc theo việc nhãn có cả hai, có một hay không có nhóm nào, và viết lại câu “Most predicted pairs therefore represent alternatives”.
23. [Ethical Considerations, tr. 9] Nêu hai rủi ro: gợi ý làm lệch người gán nhãn, và gán nhầm cảm xúc cho người trong clip.
24. [Limitations, tr. 8; Phụ lục B.2, tr. 14] Thêm phụ đề đã dịch, từ vựng cảm xúc tiếng Anh và biểu cảm diễn xuất.
25. [Conclusion, tr. 8; Table 14, tr. 19] Thêm điều kiện cho “at a provably limited cost”: cận này giả định bằng chứng chính xác.
26. [Phụ lục C.2, tr. 16; mục 4.2 hoặc 5.3] Đưa kết quả F-score trên từng clip lên phần chính.

## Câu hỏi cho tác giả

- Với prompt trả lời ngắn và trên AffectGPT, BALANCE đạt bao nhiêu?
- Phần hơn nghiệm tối ưu J có phải do mật độ của các nhãn này, không phải do tối ưu metric tốt hơn?
- Vì sao mức đánh đổi tốt nhất trong bảng tách nguyên nhân (1,87 và 1,61) lệch với trung bình của Table 14?
- Khi chỉ sửa phân bổ, Clip-F hơn 0,58 điểm với Qwen2.5-Omni-7B. Điều này nói gì về trọng số bằng nhau?
- Mức đánh đổi tốt nhất khác nhau bao nhiêu giữa năm bánh xe?
- Ban tổ chức có cho phép in clip ví dụ ở Figure 2 không?

## Phụ lục

### Cách chạy lượt chấm này

Năm vai reviewer do AI đóng, cùng một nhà cung cấp: phù hợp hội nghị, phương pháp, chuyên ngành, góc nhìn liên ngành và Devil's Advocate. Mỗi vai chốt tiêu chí trước khi thấy bài, chỉ đọc PDF, và không thấy nhận xét của nhau. Ba reviewer ARR đọc phản hồi của tác giả rồi cập nhật đánh giá. Sau đó một area chair, cũng do AI đóng, đọc toàn bộ hồ sơ và bài. Thư này để đọc; lượt chấm lại hoặc phần hướng dẫn sửa dùng gói quyết định, không dùng thư này.

### Giới hạn

Đây là mô phỏng bằng AI, chưa được hiệu chỉnh với reviewer người thật. Các vai có thể mắc cùng một loại lỗi. Cả 19 trang đã được đọc; code và dữ liệu ngoài PDF không có trong hồ sơ nên chưa được kiểm. Các số mới trong phản hồi không có trong PDF nên hội đồng không kiểm được tận nguồn.

### Tóm tắt từng reviewer

- Phù hợp hội nghị: kết quả rộng và nhất quán, nhưng cách kể gán phần hơn cho nguyên lý metric trong khi nó đến từ số lượng dự đoán.
- Phương pháp: chứng minh và phép so chính vững; nguyên nhân nêu trong abstract chưa được tách riêng. Sau phản hồi nâng Soundness lên 4.
- Chuyên ngành: đọc metric đúng, ghi nhận công trình trước đầy đủ; thiếu điểm của BALANCE ở hai chỗ. Sau phản hồi nâng Excitement lên 3,5.
- Liên ngành: kết quả giải mã vững; các câu về cảm xúc pha trộn và người quan sát mạnh hơn điều nhãn cho phép.
- Devil's Advocate: không có lỗi nghiêm trọng; hai điểm lớn nói rằng lý do bài đưa ra yếu hơn kết quả.

### Các kiểm tra phụ

- Tài liệu gợi ý: cả 6 mục đều có trong chỉ mục.
- Lời phê đối chiếu với bài: 32 lời, không lời nào bị bài phản bác; 5 lời không kiểm được chỉ từ PDF.
- Từ viết tắt: máy liệt kê một số từ chưa định nghĩa, phần lớn là tên riêng hoặc do tách chữ từ PDF.

### Bảng đối chiếu

| Mục | Mã trong gói quyết định |
|------|------------|
| 1 | R1 |
| 2 | R2 |
| 3 | R3 |
| 4 | S1 |
| 5 | S2 |
| 6 | S3 |
| 7 | S4 |
| 8 | S5 |
| 9 | S6 |
| 10 | S7 |
| 11 | S8 |
| 12 | S9 |
| 13 | S10 |
| 14 | S11 |
| 15 | S12 |
| 16 | S13 |
| 17 | S14 |
| 18 | S15 |
| 19 | S16 |
| 20 | S17 |
| 21 | S18 |
| 22 | S19 |
| 23 | S20 |
| 24 | S21 |
| 25 | S22 |
| 26 | S23 |
