# Thư nhận xét

## Quyết định

Theo thang của ARR, area chair cho 3,5 điểm, tức mức ở ranh giới hội nghị chính (Borderline Conference), sau khi đã đọc phản hồi của tác giả. Theo quy tắc riêng của hội đồng mô phỏng, kết luận là sửa lớn (major revision), vì bốn tiêu chí bắt buộc còn điểm phải sửa. Không ai nghi ngờ kết quả chính và không có lỗi nghiêm trọng; ba điểm bắt buộc đều là chỗ bài nói rộng hơn bằng chứng đang in. Phản hồi đã đưa ra các phép so còn thiếu và nhận sửa câu chữ, nhưng bài chưa được sửa nên các điểm này vẫn còn.

## Điểm mạnh

- Các chứng minh đúng; reviewer phương pháp đã đi từng bước và thử bằng số.
- So sánh công bằng: mọi bộ giải mã dùng chung các câu trả lời, có khoảng tin cậy ghép cặp, và lợi thế giữ được trên hai benchmark không dùng để chọn cấu hình.
- Cách đọc metric có ích cho cả lĩnh vực: điểm tính trên toàn bộ tập đòi hỏi một mức đánh đổi chung cho mọi clip.
- Tác giả tự kiểm tra lời giải thích của mình và báo cả kết quả bất lợi.
- Chi phí được tách theo từng giai đoạn, và bài nói rõ khi nào không đáng lấy nhiều câu trả lời.
- Phần hạn chế và đạo đức cụ thể, thẳng thắn.

## Phần bắt buộc sửa

Câu trả lời cho câu hỏi ở tiêu đề

1. [Mục 5.3, tr. 11; Conclusion, tr. 13; Table 24, tr. 33] Bài kết luận “The answer is a rule rather than a number” nhưng chưa so với cách cho mọi clip cùng một số lượng dưới cùng mục tiêu. In bảng này, ở cùng số từ và cùng số nhóm, có khoảng tin cậy, và nêu trường hợp mà số lượng cố định lớn hơn lại thắng. Viết lại câu kết luận cho vừa với kết quả.

Phạm vi của phần lý thuyết

2. [Abstract, tr. 1; mục 1 và 2, tr. 2; mục 3.4, tr. 4; mục 5.4, tr. 13; Conclusion, tr. 14; Table 28, tr. 35] Cận tổn thất và chữ an toàn nhất chỉ đúng cho mục tiêu không dùng nhãn, không đúng cho EW-F đo được. Ghi điều kiện này ở cả sáu chỗ, gọi mức bằng một là trung lập, nói rõ Mệnh đề 2(b) xét lớp bài toán nào, và nói rằng mức 1,25 cho điểm không kém ở cả sáu trường hợp.

Lợi thế so với Clip-F

3. [Mục 5.4, tr. 13; Table 32, tr. 36; Abstract, tr. 1; Conclusion, tr. 14] Lợi thế so với Clip-F mới được kiểm khi nhãn dày hơn câu trả lời. In phép so với Clip-F và MBR trên nhãn đã làm thưa, có khoảng tin cậy, và chỉ nói về độ bền trong phạm vi mật độ mà kết quả cho phép.

## Phần nên sửa

4. [Abstract, tr. 1; mục 1, tr. 2] Nói rõ rằng mức hơn Clip-F chủ yếu đến từ việc giữ nhiều cảm xúc hơn khi câu trả lời nhắc thiếu.
5. [Abstract, tr. 1; mục 4.3, tr. 7] Bổ sung điều kiện cho “on par with the strongest fine-tuned systems”: chi phí GPU, chỉ một benchmark, 16 câu trả lời so với một, so với hệ thống nào, và MBR đã đạt bao nhiêu.
6. [Mục 2, tr. 2] Nói hệ thống của Wan et al. (2026) tối ưu cái gì, theo clip hay toàn tập, có dùng nhãn không, và BALANCE khác ở đâu.
7. [Mục 4.4, tr. 7–8; Phụ lục B.5, tr. 23; Table 3, tr. 8] Báo điểm của BALANCE với prompt trả lời ngắn và trên câu trả lời của AffectGPT, hoặc nói vì sao không có.
8. [Mục 4.2 và 5.4; Table 5, tr. 14; Table 26, tr. 34; Table 28, tr. 35] Định nghĩa các loại mức đánh đổi ở một chỗ, giải thích vì sao các bảng cho giá trị khác nhau, và mở mỗi đoạn bằng ý chính.
9. [Phụ lục B.1, tr. 21] Ghi link ẩn danh hoặc tên file của code, và nói câu trả lời lấy mẫu có chia sẻ được không.
10. [Phụ lục D.8, Table 33, tr. 37; mục 5.4] Thêm các dòng Clip-F với tham số chọn trên benchmark khác, và bàn xem điều đó có nghĩa gì với lời giải thích về độ bền.
11. [Abstract, tr. 1; Table 26, tr. 34] Đổi câu nói hơn hai lần thành khoảng hai lần tính trung bình theo EW-F, hoặc thêm khoảng tin cậy.
12. [Mục 4.2, tr. 6; Table 4, tr. 10; Eq. 7, tr. 20] Báo phép so với Clip-F khi hai bên dùng cùng trọng số cho các bánh xe.
13. [Mục 4.1, tr. 5; Phụ lục B.2, tr. 21; Phụ lục C.4 và C.6, tr. 24] Mô tả các cấu hình đã thử, tiêu chí chọn, và các mức đánh đổi có được so trước khi chọn mức một hay không. Thêm công thức của ngưỡng không nhãn và loại khoảng tin cậy bootstrap.
14. [Abstract, tr. 1; mục 5.4, tr. 13; Conclusion, tr. 14; Phụ lục B.4, tr. 22; Table 31, tr. 36] Viết khoảng cách mật độ như một tính chất của nhãn gộp từ nhiều người, bàn về cách hỏi số ít trong prompt mô tả, và báo số nhóm mỗi câu trả lời với prompt ngắn.
15. [Mục 4.1, tr. 5; Phụ lục B.1, tr. 21] Ghi ngôn ngữ nói trong clip và quy trình gán nhãn của OV-MERD+.
16. [Mục 4.1, tr. 5; mục 4.2, tr. 6; Table 9, tr. 21; Table 16, tr. 26] Nói trong phần chính rằng khoảng một phần tư số từ của nhãn ở hai benchmark không được chấm, giải thích 583 so với 193 từ khác nhau, và nêu bật hơn kết quả ở mức 2.
17. [Mục 4.3, tr. 7; Table 2, tr. 8] Đưa hệ thống đối chiếu cho MER2025-FG và MER2026-FG, hoặc nói vì sao không có.
18. [Abstract và mục 1, tr. 1; mục 2, tr. 2; Ethical Considerations, tr. 15] Trích dẫn nghiên cứu về cảm xúc lẫn lộn và về bất đồng giữa người gán nhãn, và nói sớm rằng phương pháp xử lý sự không chắc chắn về nhãn nhiều hơn là cảm xúc pha trộn.
19. [Algorithm 1, tr. 20; Limitations, tr. 14; Table 25, tr. 33] Trả kèm mức ủng hộ của từng từ, đánh dấu các cặp chưa từng được nhắc cùng nhau, và in precision theo mức bất đồng.
20. [Ethical Considerations, tr. 15; mục 5.1, tr. 9; Table 19, tr. 28] Viết nhẹ câu “identifies clips on which predictions are unreliable” và thêm khoảng giá trị của MiniCPM-o-2.6.
21. [Mục 5.2, tr. 11; Figure 10, tr. 29; Table 22, tr. 31] Báo phép so các bộ giải mã trên những clip còn lại sau khi bỏ clip không chắc chắn.
22. [Mục 4.4, tr. 7; Figure 3b, tr. 9; Table 10, tr. 23] Sửa câu nói MBR cần gọi thêm LLM: phần chậm hơn đến từ câu trả lời greedy được thêm vào.
23. [Mục 3.4, tr. 3; mục 5.4, tr. 13; Ethical Considerations, tr. 15] Nói rằng mức đánh đổi nên phản ánh cái giá của việc gán nhầm cảm xúc cho một người, và nêu ai được lợi.
24. [Caption Figure 1, tr. 1] Giải thích nhóm và bánh xe cảm xúc.
25. [Mục 1, tr. 2; mục 4.1, tr. 5; caption Figure 2, tr. 4; mục 5.2, tr. 10–11] Các sửa nhỏ: tên backbone nhỏ, hai nghĩa của cận trên, nguồn gốc của Mệnh đề 1, Clip-F có điểm cao hơn trên clip ví dụ, và chuyển hệ số tương quan từ phụ lục lên. Tùy chọn: một mốc dự đoán không nhìn clip, một câu về từ vựng đầu ra bị giới hạn, và so ngắn với conformal prediction.

## Câu hỏi cho tác giả

- Mức đánh đổi bằng một được chọn trước hay sau khi thấy điểm EW-F?
- Khi tính đúng theo từ thay vì theo nhóm, mức ủng hộ theo từ và theo nhóm so với nhau thế nào?
- Bộ giải mã trả về gì khi không từ nào trong các câu trả lời có trong bảng ánh xạ?
- MER-R1 trong Table 2 đã được bình duyệt chưa?
- Phân tích này có chuyển được sang một bài toán dự đoán tập chỉ dùng văn bản không? (gợi ý, không bắt buộc)

## Phụ lục

### Cách chạy lượt chấm này

Năm vai reviewer do AI đóng, cùng một nhà cung cấp: phù hợp với hội nghị, phương pháp, chuyên ngành, góc nhìn liên ngành và Devil's Advocate. Mỗi vai chốt tiêu chí trước khi thấy bài, chỉ được đọc PDF, và không thấy nhận xét của nhau. Sau đó một area chair, cũng do AI đóng, đọc các nhận xét, phản hồi của tác giả và bài. Ba reviewer phương pháp, chuyên ngành và liên ngành là ba bản review ARR; hai vai còn lại chỉ góp ý cho area chair. Thư này để đọc; lượt chấm lại hoặc phần hướng dẫn sửa dùng gói quyết định, không dùng thư này.

### Giới hạn

Đây là mô phỏng bằng AI, chưa được hiệu chỉnh với reviewer người thật. Các vai có thể mắc cùng một loại lỗi. Toàn bộ bài đã được đọc. Các số mới trong phản hồi không có trong PDF nên hội đồng không kiểm được.

### Tóm tắt từng reviewer

- Phù hợp hội nghị: kết quả chính vững, nhưng abstract và kết luận nói rộng hơn thân bài.
- Phương pháp: chứng minh và phép so chính đúng; giá trị của số lượng riêng cho từng clip chưa được tách ra.
- Chuyên ngành: mô tả metric chính xác; lợi thế so với Clip-F mới được kiểm trên nhãn dày.
- Liên ngành: không có điểm lớn; bài nên nói rõ nhãn gộp đếm cái gì, danh sách dài nghĩa là gì, và chi phí bao nhiêu.
- Devil's Advocate: không có lỗi nghiêm trọng; ba điểm lớn nhắm vào các chữ an toàn, có cận và bền.

### Các kiểm tra phụ

- Tài liệu gợi ý: cả 9 mục đều có trong chỉ mục.
- Lời phê đối chiếu với bài: 31 lời, không lời nào bị bài phản bác.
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
