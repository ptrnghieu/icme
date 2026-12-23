# Thư nhận xét

## Quyết định

Kết luận của hội đồng là sửa lớn (major revision). Quy tắc của hội đồng cho ra kết luận này khi từ hai tiêu chí bắt buộc trở lên còn điểm phải sửa; ở đây có ba: phương pháp, độ chính xác chuyên ngành và mạch lập luận. Không reviewer nào nêu lỗi khiến bài bị loại. Theo thang riêng của ARR, bản meta-review mô phỏng cho 3 điểm, tức mức Findings. Lý do chính là vài câu quan trọng nói rộng hơn bằng chứng, còn các kết quả chính vẫn đứng vững. Cả bảy điểm bắt buộc đều sửa được bằng câu chữ và bằng việc chấm lại các dự đoán đã có.

## Điểm mạnh

- Hai mệnh đề và các chứng minh đều đúng; reviewer phương pháp đã đi lại từng bước và thử bằng số.
- So sánh công bằng: mọi bộ giải mã dùng chung các câu trả lời, đối thủ có tham số được chọn giá trị tốt nhất, và có so sánh ở cùng kích thước.
- Mức hơn MBR có ý nghĩa thống kê ở cả tám trường hợp chính.
- Phân tích mật độ nhãn hữu ích cho người khác và dẫn tới lời khuyên cụ thể về cách báo cáo.
- Bằng chứng rõ rằng bỏ phiếu theo từ làm mất thông tin so với bỏ phiếu theo nhóm cảm xúc.
- Phần hạn chế và đạo đức cụ thể, nêu cả kết quả không có lợi cho phương pháp.

## Phần bắt buộc sửa

Lý do chọn trọng số bằng nhau

1. [Abstract, tr. 1; mục 1, tr. 2; mục 2, tr. 3; mục 3.4, tr. 4; Conclusion, tr. 14] Câu “weighing the two equally has the best worst-case guarantee among fixed trade-offs” thiếu điều kiện. Mệnh đề 2 cần hai giả định: nhãn chỉ khác câu trả lời ở mật độ, và khoảng của cả hai đại lượng chưa biết đều đối xứng quanh một. Tỉ số precision trên recall lại đo được mà không cần nhãn, và luôn dưới một (0,70 đến 0,93). Nêu đủ hai điều kiện ở mọi chỗ, và nói rằng với tỉ số đo được thì công thức nghiêng về mức nhỏ hơn một.
2. [Mục 5.4, tr. 14; Table 27, tr. 36; mục 4.1, tr. 5] Báo riêng ba benchmark MER và EmoS-MELD: mức 1,25 và 1,5 cao hơn trên MER, thấp hơn trên EmoS-MELD. Thêm khoảng tin cậy và mức mất lớn nhất của từng giá trị. Gọi trọng số bằng nhau là lựa chọn trung lập khi chưa biết cách gán nhãn.
3. [Mục 3.4, tr. 4; Table 6, tr. 20; Limitations, tr. 14] Mức bảo đảm in trong bảng chỉ đúng với nhãn sinh theo mô hình mật độ, mà benchmark dày nhãn vi phạm mô hình đó. In mức đạt được thật bên cạnh mức bảo đảm, và nêu điều này trong phần hạn chế.

Các câu kết quả chính

4. [Abstract, tr. 1; mục 4.2, tr. 5; Conclusion, tr. 14] Câu “the highest EW-F among label-free decoders” sai trên EmoS-MELD: nghiệm tối ưu của J, cũng không dùng nhãn, cao hơn 0,22 và 0,37 điểm. Thu hẹp câu này và thêm nghiệm đó vào Table 1, hoặc nói vì sao để riêng.
5. [Mục 4.2, tr. 5–6; mục 5.3, tr. 11; Table 24, tr. 34; Conclusion, tr. 14] Khi so ở cùng số nhóm, mức hơn Clip-F trung bình chỉ 0,01 điểm trên ba benchmark MER, và trên MER2025-FG là âm có ý nghĩa. Bài chỉ ghi trung bình 0,3. Báo theo từng benchmark, và thống nhất cách giải thích: phần lớn mức hơn đến từ việc đoán nhiều cảm xúc hơn.

Ý nghĩa của tập dự đoán và phép thử mật độ

6. [Abstract, tr. 1; mục 1, tr. 1; mục 5.3, tr. 12; Conclusion, tr. 14] Trang 1 gợi ý rằng tập dự đoán là cảm xúc pha trộn, trong khi nó thường gồm các khả năng thay thế nhau, và độ dài của nó phản ánh mức bất đồng giữa các câu trả lời. Nói điều này ngay từ đầu, và báo tỉ lệ cặp được nhãn xác nhận cho cả BALANCE và MBR.
7. [Mục 5.4, tr. 13; Table 31, tr. 37] Câu “while the clips, the language, and the answers stay the same” không đúng ở mức ba phiếu, vì chỉ còn 913 trong 1.931 clip. Chấm cả ba mức trên cùng tập được chấm, hoặc bỏ cột ba phiếu khỏi lập luận.

## Phần nên sửa

8. [Mục 3.4, tr. 4; Phụ lục A.2, tr. 19–20] Tùy chọn: tính không cần nhãn xem mức cố định nào an toàn nhất khi chỉ mật độ là chưa biết; nhãn gộp từ nhiều câu trả lời là cách dựng có thật.
9. [Mục 4.1, tr. 5; Limitations, tr. 14; mục 5.4, tr. 14] Nói rõ 2.268 trong 5.000 clip EmoS không có cảm xúc nào đủ hai phiếu và không được chấm.
10. [Mục 4.2, tr. 6; mục 5.2, tr. 10] Thêm nguồn cho hai con số: tỉ lệ clip không có từ nào đạt đa số, và số từ của biến thể so khớp từ.
11. [Caption Figure 1, tr. 1] Ghi tên quy tắc tạo ra đường trong hình, và nói rằng với BALANCE kích thước tốt nhất thay đổi ít hơn.
12. [Mục 2, tr. 2; mục 1, tr. 2] Mô tả rõ hệ thống của Wan et al. (2026): mục tiêu gì, có cần nhãn không, vì sao không so sánh.
13. [Mục 4.4, tr. 7; Figure 3, tr. 9; Table 10, tr. 24] Báo điểm của BALANCE với prompt trả lời ngắn, vì đó là cấu hình được đo thời gian.
14. [Phụ lục B.1, tr. 22] Thêm một đoạn trong phần chính về dữ liệu và code: phát hành gì, giữ lại gì và vì sao, và cơ sở để in clip ví dụ.
15. [Mục 3.4, tr. 4; Limitations, tr. 14] Nói rằng BALANCE chỉ trả về từ có trong bảng ánh xạ của metric.
16. [Mục 1, tr. 2; mục 3.4, tr. 4] Nêu khoảng mật độ cả theo nhóm trên mỗi bánh xe (chênh 2,2 lần, không phải 4,8 lần).
17. [Caption Figure 2, tr. 4] Ghi rằng Clip-F có điểm cao nhất trên clip ví dụ.
18. [Abstract, tr. 1] Đặt chi phí cạnh câu nói ngang các hệ thống đã huấn luyện.
19. [Mục 5.3, tr. 11] Chạy Clip-F với cùng cách tính trọng số như BALANCE, hoặc nói rõ hai cách tính khác nhau.
20. [Mục 5.4, tr. 13; Table 30, tr. 37] Nói rằng làm thưa nhãn cũng làm thay đổi phần được chấm.
21. [Phụ lục C.6, tr. 26–27] Lấy mẫu lại theo hội thoại trên EmoS-MELD, hoặc nêu giả định các clip độc lập.
22. [Phụ lục B.2, tr. 22] Liệt kê các cấu hình lấy mẫu đã thử và điểm của bộ giải mã nào đã quyết định lựa chọn.
23. [Table 3, tr. 8; Limitations, tr. 15] Điền ô BALANCE còn trống của AffectGPT hoặc nêu lý do.
24. [Phụ lục B.3, tr. 23] Báo tỉ lệ clip mà USC phải lùi về câu trả lời đầu tiên.
25. [Mục 5.4, tr. 12–14] Tùy chọn: thử trên nhãn thưa nhưng tự do, để tách độ thưa khỏi bộ nhãn cố định của EmoS-MELD.
26. [Table 1, tr. 6] Tùy chọn: thêm Clip-F với một trọng số cố định chung cho mọi benchmark.
27. [Mục 5.4, tr. 13–14; Abstract, tr. 1] Nói mật độ giải thích được bao nhiêu: hơn một nửa mức thay đổi, nhưng chưa tới một phần năm mức mất trên EmoS-MELD.
28. [Mục 2, tr. 2; mục 5.1, tr. 8–10] Trích dẫn hướng semantic entropy và nói rõ điểm khác.
29. [Mục 2, tr. 2; mục 5.4, tr. 13] Trích dẫn các công trình về việc xuất bao nhiêu nhãn: dự đoán dạng tập, số nhãn trung bình, sinh keyphrase.
30. [Mục 3.5, tr. 4] Nói rằng BALANCE là giải mã MBR với một utility khác trên không gian tập rộng hơn, và khác Raina và Gales (2023) ở đâu.
31. [Mục 2, tr. 2] Kiểm tra track open-vocabulary của MER 2024, vốn có thể đã xếp hạng bằng trung bình của precision và recall.
32. [Abstract, tr. 1; mục 3.1, tr. 3] Viết về cảm xúc mà người quan sát thấy, thay cho cảm xúc mà một người có.
33. [Abstract và mục 1, tr. 1] Thêm nguồn cho tiền đề một nhãn hiếm khi đủ, và viết nhẹ hơn.
34. [Mục 5.3, tr. 12; Table 31, tr. 37] Tùy chọn: đếm bao nhiêu nhóm BALANCE thêm vào được đúng một người gán chọn.
35. [Table 1, tr. 6; mục 5.4, tr. 13] Thêm số nhóm trên mỗi dự đoán và mỗi nhãn, và nêu trường hợp EmoS-MELD đoán gấp 2,2 lần.
36. [Phụ lục B.1 và Table 9, tr. 22] Ghi ngôn ngữ của các benchmark MER và cách gán nhãn OV-MERD+.
37. [Phụ lục A.1, tr. 18; mục 1, tr. 1] Nêu tên, nguồn gốc và các nhóm của năm bánh xe cảm xúc.
38. [Mục 3.4, tr. 4; Ethical Considerations, tr. 15] Nói rằng chữ an toàn chỉ nói về điểm số, và gợi ý mức thấp hơn khi gán nhầm cảm xúc gây hại hơn.
39. [Ethical Considerations, tr. 15] Viết nhẹ câu “identifies clips on which predictions are unreliable” và nêu khoảng tương quan theo benchmark.
40. [Mục 1, 4.1, 4.2, 4.4, 5.3; Table 1; Table 10; Figure 8; Phụ lục B.1, B.2, C.4, C.6] Một số sửa nhỏ: nguồn của điểm 68,0; độ phân tán của độ trễ; loại bootstrap; cách chọn tham số theo lượt chạy; phiên bản model Qwen; câu trả lời greedy thêm vào MBR; chữ đồng nghĩa.

## Câu hỏi cho tác giả

- Trọng số bằng nhau được chốt trước hay sau khi thấy điểm EW-F trên bốn benchmark?
- Bộ giải mã nào có điểm quyết định việc chọn temperature và min-p?
- Nhãn của OV-MERD+ có dựa trên output của model cùng họ với model được thử không?
- Điểm EW-F của câu trả lời lấy từ clip khác, của một tập cố định, và của một người gán nhãn là bao nhiêu?
- Khi có nhiều người trong khung hình, các câu trả lời nói về ai?
- Có preprint nào báo điểm cao hơn trên OV-MERD+ không, và các điểm công bố trong Table 2 có cùng cách chấm không?

## Phụ lục

### Cách chạy lần chấm này

Năm vai reviewer do AI mô phỏng: người đánh giá độ phù hợp với venue, ba reviewer về phương pháp, chuyên ngành và góc nhìn khác ngành, và một người phản biện luận điểm. Mỗi vai chốt tiêu chí trước khi thấy bài, rồi một agent mới đọc PDF và viết nhận xét mà không thấy nhận xét của vai khác. Một agent thứ sáu tổng hợp. Thư này để đọc; lần chấm lại sau khi sửa sẽ dùng gói quyết định, không dùng thư này.

### Giới hạn

Đây là đánh giá mô phỏng, chưa được hiệu chỉnh theo reviewer người, và cả năm vai chạy trên cùng một nhà cung cấp nên có thể mắc lỗi giống nhau. Toàn bộ 38 trang đã được đọc. Tài liệu kèm ngoài PDF không được đọc. Độ dài bài nằm ngoài phạm vi chấm.

### Tóm tắt từng reviewer

- Độ phù hợp với venue: Overall 3. Quyết định về số cảm xúc quan trọng gần bằng việc huấn luyện, nhưng hai câu chính rộng hơn bằng chứng.
- Phương pháp: Overall 3,5. Toán đúng và thực nghiệm cẩn thận; chỗ yếu là bước nối từ lý thuyết sang benchmark.
- Chuyên ngành: Overall 3. Phần kế thừa được ghi nhận đúng; lý do chọn trọng số bằng nhau dựa vào một mình EmoS-MELD.
- Góc nhìn khác ngành: Overall 3,5. Kết quả thú vị nhất là số nhãn phụ thuộc cách gán nhãn; trang 1 kể một câu chuyện khác với kết quả.
- Phản biện luận điểm: không cho điểm. Không có lỗi chí tử; bốn điểm nặng đều về phạm vi của các câu chính.

### Các phép kiểm kèm theo

- Tài liệu được gợi ý: cả 24 mục đều tìm thấy trong chỉ mục.
- Đối chiếu nhận xét với bài: 45 nhận xét, 2 có chi tiết trái với bài, 5 không kiểm được từ bài.
- Viết tắt: có danh sách các chữ viết tắt mà công cụ không thấy định nghĩa; phần lớn là tên riêng hoặc do cách tách chữ.

### Bảng đối chiếu

| Mục | Mã trong hồ sơ |
|---|---|
| 1 | R1 |
| 2 | R2 |
| 3 | R7 |
| 4 | R3 |
| 5 | R4 |
| 6 | R5 |
| 7 | R6 |
| 8 | S1 |
| 9 | S2 |
| 10 | S3 |
| 11 | S4 |
| 12 | S5 |
| 13 | S6 |
| 14 | S7 |
| 15 | S8 |
| 16 | S9 |
| 17 | S10 |
| 18 | S11 |
| 19 | S12 |
| 20 | S13 |
| 21 | S14 |
| 22 | S15 |
| 23 | S16 |
| 24 | S17 |
| 25 | S18 |
| 26 | S19 |
| 27 | S20 |
| 28 | S21 |
| 29 | S22 |
| 30 | S23 |
| 31 | S24 |
| 32 | S25 |
| 33 | S26 |
| 34 | S27 |
| 35 | S28 |
| 36 | S29 |
| 37 | S30 |
| 38 | S31 |
| 39 | S32 |
| 40 | S33 |
