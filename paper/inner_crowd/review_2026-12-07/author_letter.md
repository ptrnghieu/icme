# Thư nhận xét

## Quyết định

Quyết định là **Sửa lớn (Major Revision)**: bản sửa phải qua một vòng review nữa. Có ba vấn đề chặn quyết định, và mọi reviewer đều xếp chúng vào loại sửa được, không phải lỗi thiết kế nghiên cứu. Thứ nhất, theo đối chứng hoán vị của chính bài, phần CONSTRUCT hơn MBR (và phần lớn phần hơn GREEDY) nằm ở phần điểm không phụ thuộc input, trong khi tiêu đề, abstract, Hình 1 và Conclusion trình bày đây là cải thiện nhận diện. Thứ hai, vị trí của bài so với văn liệu OV-MER chưa đúng: so sánh với AffectGPT-RL không cùng protocol, MER-R1 và AffectGPT-R1 vắng mặt ở Bảng 2 và Hình 1, còn các luật dựng tập đã có (Agent-MER, MultiMER) bị mô tả thành luật chọn một câu trả lời; thứ ba, baseline chọn mẫu mạnh nhất (USC-text, USC-self) và backbone thứ hai (Qwen2.5-Omni-7B) vẫn còn pending trong khi claim được phát biểu chung.

## Điểm mạnh

- Bài đăng ký trước các quyết định đọc nhãn test, chấm mỗi quyết định một lần và báo cả những quyết định trượt (sinh trực tiếp T9v, hiệu chỉnh β trên vài clip đích H4) với cùng mức chi tiết. Dự đoán H3 được ghi trước cả dấu lẫn độ lớn (khoảng −3) và đứng vững (−4,03 [−4,85; −3,19]). Các reviewer coi đây là điểm cộng rõ về độ tin cậy so với thói quen chọn checkpoint theo test trong mảng OV-MER.
- Thiết kế so sánh decoder công bằng: “All decoders use the same 16 samples and the same greedy answer.” Các decoder dùng chung extractor và bộ chấm, MBR được xét thêm câu trả lời greedy, và chi phí của CONSTRUCT bằng chi phí của MBR, nên phép so sánh tách đúng yếu tố không gian quyết định.
- Đối chứng hoán vị S − S_perm là một kiểm soát rẻ và hợp lý cho EW-F: “The permutation keeps the distribution of set sizes and labels and removes only the link to the input.” Phát hiện rằng “a fixed set of common emotions reaches 48.93 on OV-MERD+” có thể thay đổi cách cộng đồng OV-MER báo cáo kết quả, và bài dùng đối chứng này trung thực khi chỉ ra rằng decoder đã tune M tăng EW-F nhưng giảm phần phụ thuộc input.
- Bài định vị đúng với văn liệu tối ưu F-measure (Jansche; Ye et al.; Dembczyński et al.; Waegeman et al.), không trình bày quy tắc quyết định như một phát minh, và nêu rõ chỗ khác: phân phối lấy từ MLLM đông cứng, nhãn mở, utility theo nhóm cảm xúc.
- Eq. 1 và Hình 3 định nghĩa EW-F chính xác và tự đủ cho người ngoài ngành (precision và recall trung bình theo clip trên từng wheel, quy ước tập rỗng và clip bị bỏ), và bài chỉ ra chỗ lệch giữa F theo clip và F tính trên trung bình corpus, điều ít bài OV-MER nói ra.
- Thí nghiệm làm thưa tham chiếu trên dev là một can thiệp có kiểm soát lên biến độ dày: “Thinning the dev references alone reproduces the sign change”, và bài nói thẳng rằng thao tác này chỉ tái tạo chiều chứ không tái tạo độ lớn.
- Ablation thay từng thành phần một trên cùng 16 mẫu: utility theo nhóm so với theo từ, năm wheel so với wheel 1, chỉ precision hay chỉ recall, tìm kiếm chính xác so với tham lam, giới hạn ứng viên và kích thước tập, bước VF.
- Bài minh bạch về những lựa chọn bất lợi cho mình: loại decoder đã tune khỏi Bảng 1 dù nó cao hơn trên OV-MERD+, và khai báo luật chọn clip cho Hình 2 kể cả lần sửa sau khi xem clip đầu.
- Bài tổ chức theo câu hỏi nghiên cứu, tiêu đề tiểu mục viết thành kết luận (ví dụ “RQ1: The crowd agrees on groups, not on words.”), và phần chính vừa 8 trang.

## Các thay đổi bắt buộc

**Phần hơn nằm ở phần điểm không phụ thuộc input, và cách đóng khung luận điểm chính**

1. [§4.2, Bảng 1] Theo đối chứng hoán vị của chính bài, S − S_perm của CONSTRUCT gần bằng MBR (chênh −0,31 / −0,16 / +0,05 trên dev / OV-MERD+ / EmoS-MELD-2), và so với GREEDY phần phụ thuộc input chỉ tăng +4,66 / +0,37 / +2,29; §4.2 tự viết “Most of the gain is in the input-independent part of the score.” Cần chọn một trong hai hướng: chứng minh lợi ích phụ thuộc input (ví dụ một utility có trừ phần nền, hoặc so với baseline chọn một câu trả lời rồi đệm thêm các nhóm phổ biến), hoặc đóng khung CONSTRUCT là công cụ phân tích. Mọi phát biểu kết quả chính phải kèm S − S_perm, và claim về nhận diện chỉ được giữ khi có số phụ thuộc input ủng hộ.
2. [Abstract, §1, Hình 1, §6] Abstract nêu hiệu số thô (CONSTRUCT “improves over greedy decoding by 5.2 to 13.3 points and over minimum Bayes risk selection by 1.0 to 1.9 points”) mà không nêu kết quả âm về phần phụ thuộc input; Conclusion, chú thích Hình 1 và tiêu đề cũng đóng khung lợi ích như cải thiện nhận diện. Cần thêm vào abstract một mệnh đề có số về S − S_perm của CONSTRUCT so với MBR, viết lại câu tương ứng ở Conclusion và chú thích Hình 1, và bỏ mọi câu ngụ ý nhận diện tốt hơn khi chưa có bằng chứng.
3. [Abstract, §1, §4.2, §6] Devil's Advocate lập luận rằng luận điểm cốt lõi bị chính đối chứng hoán vị của bài phản bác, và hội đồng xác nhận phản biện này (ở mức khiếm khuyết về phạm vi claim và cách đóng khung, sửa được). Bài dùng tiêu chí này để loại decoder M (“Its gain on OV-MERD+ is input-independent”) nhưng không áp nó cho CONSTRUCT. Thư phản hồi cần một mục riêng trả lời trực tiếp phản biện này, dẫn tới các thay đổi ở mục 1 và 2 hoặc tới bằng chứng mới về phần phụ thuộc input; bản sửa phải áp cùng một tiêu chuẩn S − S_perm cho M và cho CONSTRUCT.

**Kết quả còn thiếu**

4. [Bảng 1] Hàng USC-text và USC-self còn pending trên cả ba tập, dù chính bài dẫn USC là chiến lược tổng hợp tốt nhất trong một benchmark OV-MER. Cần chạy theo đăng ký trước đã khóa, mô tả cấu hình USC và chỗ khác với Han et al. (2025), báo tỉ lệ thiên lệch vị trí, và báo kết quả của quyết định so với USC kể cả khi quyết định đó trượt; abstract phải nói thẳng kết quả này.
5. [Bảng 1, Bảng 6] Toàn bộ khối Qwen2.5-Omni-7B còn pending, nên claim chung hiện chỉ dựa trên một backbone 3B. Cần hoàn tất khối 7B cùng các quyết định đăng ký trước cho nó; nếu không kịp, giới hạn mọi claim vào một backbone 3B, bỏ dòng 7B, và nêu rõ phạm vi này ở abstract, danh sách đóng góp và Conclusion.
6. [Abstract, §1, Limitations, Bảng 6] Dấu pending xuất hiện trong abstract, danh sách đóng góp, Limitations và Bảng 6, nên bản thảo hiện tại chưa nộp được. Cần thay mỗi dấu bằng số hoặc xóa claim tương ứng, để bản PDF không còn dấu pending nào.

**Vị trí so với văn liệu OV-MER và các hệ đã công bố**

7. [Abstract, §1, §2, §6] Abstract viết rằng “existing decoders select one”, nhưng Agent-MER (bỏ phiếu k-of-N qua nhiều lần chạy) và MultiMER (ngưỡng phiếu, kẹp số từ trong [3, 6]) đều đã dựng tập nhãn. Cần viết lại abstract, phần mở đầu, related work và Conclusion để đối lập ba họ: chọn một câu trả lời, dựng tập theo ngưỡng tần suất, và dựng tập theo utility kỳ vọng ở cấp nhóm; đặt Agent-MER và MultiMER vào đúng họ của chúng.
8. [Bảng 1] Bài chưa cho thấy CONSTRUCT hơn cách dựng tập mạnh nhất đã có. Trên cùng 16 mẫu, cần thêm một baseline k-of-N kiểu Agent-MER với k chỉnh trên dev và một baseline ngưỡng phiếu có kẹp số từ kiểu MultiMER, ghi rõ VOTE là trường hợp k = N/2, và báo hai baseline này trên cả ba tập kèm khoảng tin cậy so với CONSTRUCT.
9. [Bảng 2, Hình 1, Abstract] Khoảng chênh 0,4 so với AffectGPT-RL là một điểm đơn lẻ, không cùng protocol (chú thích Bảng 2 tự ghi “the systems use different backbones and training data”), không có khoảng tin cậy hay S − S_perm cho hệ đối chiếu, nhỏ hơn khoảng cách giữa hai số 68,05 và 68,39 mà bài đó báo, và nhỏ hơn mức dịch 2,6–4,3 điểm khi tái lập. Cần chấm lại output hoặc checkpoint công khai bằng chính bộ chấm của bài nếu có; nếu không, diễn đạt so sánh này ở dạng định tính, ghi cả hai số kèm bảng nguồn, và bỏ khoảng chênh chính xác khỏi chú thích Hình 1 và khỏi đóng góp Performance.
10. [Bảng 2, Hình 1, Abstract] Bảng 2 và Hình 1 không có MER-R1 (70,68, cùng họ backbone Qwen2.5-Omni) và AffectGPT-R1 (68,39), dù bài có trích dẫn MER-R1; khoảng cách tới hệ RL tốt nhất đã công bố là 3,03 chứ không phải 0,4. Cần thêm hai dòng này kèm backbone và trạng thái công bố, hoặc áp một quy tắc loại preprint thống nhất cho mọi dòng và ghi quy tắc đó trong chú thích; con số headline phải phản ánh khoảng cách tới hệ RL tốt nhất được đưa vào bảng.
    - Ghi chú bối cảnh (không phải nhận xét mới): ngày 2026-12-07, tác giả đã quyết định bỏ MER-R1 khỏi hình và bảng vì đây là preprint chưa qua bình duyệt và chưa công bố code; một reviewer đề nghị đưa MER-R1 trở lại hoặc áp một quy tắc thống nhất cho mọi preprint.

**Loại và phạm vi của đóng góp**

11. [§1, danh sách đóng góp] §2 tự nhận CONSTRUCT “is such a plug-in rule, with three differences”, nhưng đóng góp chính vẫn được gắn nhãn Method; với người đọc ACL, novelty phương pháp còn mỏng so với GFM và QE-fusion. Cần đổi đóng góp chính sang Analysis hoặc Evaluation với CONSTRUCT là quy tắc tham chiếu, hoặc lập luận rõ phần mới của phương pháp so với GFM và QE-fusion, sao cho nhãn và phần mô tả đóng góp khớp với phần mới mà §2 thừa nhận.
12. [§4, hoặc §1 và §6] Thực nghiệm chỉ có OV-MER và một họ metric (EW-F), nên bài chưa cho thấy bài học dựng tập hơn chọn mẫu đúng ngoài trường hợp này. Cần thêm kết quả trên một task tập nhãn thứ hai, hoặc giới hạn tường minh claim vào OV-MER dưới EW-F ở abstract và Conclusion.
13. [Abstract, §1 đóng góp 3, §4.4] Abstract viết rằng “decoder settings tuned on one benchmark reverse on another as the number of words per reference changes”, tức một claim nhân quả, trong khi bằng chứng là ba điểm tự nhiên mà độ dày đồng biến với nguồn dữ liệu và quy trình gán nhãn, và thí nghiệm làm thưa trên dev chỉ tái tạo chiều (−1,31 so với −4,03). Cần đổi cách diễn đạt sang quan hệ đồng biến (co-varies with) ở abstract và đóng góp 3, và nêu rằng độ dày chỉ giải thích một phần độ lớn. Việc thêm một tập OV gán tay thứ tư để tách độ dày khỏi quy trình gán nhãn do tác giả quyết định.

**Độ bất định thống kê và dòng thời gian đăng ký trước**

14. [Bảng 1] Bảng 1 không có khoảng tin cậy bootstrap ghép cặp cho CONSTRUCT − GREEDY và CONSTRUCT − MBR, hai hiệu số đỡ các claim trong abstract. Cần thêm các khoảng tin cậy này (hoặc ký hiệu cho các khoảng loại trừ 0) vào Bảng 1, để mỗi hiệu số nêu trong abstract đều có khoảng tin cậy trong bảng hoặc trong văn bản.
15. [§4.1, Bảng 1] Khoảng tin cậy hiện chỉ phản ánh phương sai do chọn clip: 16 mẫu được rút một lần, không có seed khác và không có ước lượng nhiễu của kernel fp16. Cần chạy ít nhất 3 seed hoặc dùng bootstrap hai tầng (theo clip và theo mẫu), và báo mean ± std (hoặc khoảng tin cậy hai tầng) cho CONSTRUCT, MBR và GREEDY.
16. [§4.1, Phụ lục C] Bảng 6 cho thấy quyết định chính được đăng ký trước là cho decoder M; CONSTRUCT trở thành phương pháp chính sau H3, và các so sánh CONSTRUCT − MBR không nằm trong danh sách quyết định, trong khi §4.1 viết “Every analysis that reads a test label was registered in the repository before it was run and was scored once”. Cần ghi dòng thời gian chọn phương pháp chính ở §4.1 và Phụ lục C, và phân loại từng con số trong Bảng 1 là kiểm định xác nhận hay kết quả mô tả.

**RQ2 và mệnh đề ở §3.3**

17. [§3.3, §4.3] Trên các clip không novel, tập dựng có cùng chữ ký nhóm với một mẫu, nên hiệu số ±0,11 so với MBR gần như là hệ quả của định nghĩa chứ không phải kiểm định một dự đoán có thể bác bỏ. Cần bỏ cách nói dự đoán và kiểm định ở §3.3 và §4.3, trình bày RQ2 là hệ quả mô tả của mệnh đề, và báo tỉ lệ clip không novel mà hai decoder cho cùng chữ ký nhóm; phép tách clip novel không dùng nhãn và tỉ lệ clip novel 29–43% vẫn có giá trị mô tả.
18. [Bảng 3] EW-F không cộng tuyến tính theo tập con: tỉ lệ clip novel nhân với hiệu trên clip novel chỉ giải thích 66–77% hiệu toàn tập, nên câu “the whole gain sits on the novel clips” chưa được các con số hiện có chứng minh. Cần thay bằng một phân rã cộng được, ví dụ EW-F của dự đoán lai (CONSTRUCT trên clip novel, MBR trên phần còn lại) so với MBR, hoặc đóng góp theo clip vào P̄w và R̄w, rồi sửa câu trên cho khớp.
19. [§3.3, §4.3] Bao hàm giữa không gian chọn và không gian dựng chỉ đúng cho cực đại chính xác trên mọi tập con, không đúng cho decoder tham lam đã cài với K = 12, M = 6; mệnh đề cũng chỉ nói về R̂, không nói về EW-F so với tham chiếu thật. Cần báo tỉ lệ clip mà R̂ của decoder đã cài thấp hơn R̂ của mẫu MBR chọn, và thêm một câu giới hạn phạm vi của mệnh đề.

**Đối tượng tối ưu và các giả định của quy tắc**

20. [Abstract, §1, §3.4] Abstract mô tả CONSTRUCT là “maximising the expected emotion-wheel F-score”, nhưng EW-F không phân rã theo clip, còn Eq. 2 tối đa F kỳ vọng theo từng clip. Cần sửa thành F kỳ vọng theo clip (expected per-clip F-score) ở abstract và danh sách đóng góp, thêm 3–4 dòng ở §3.4 về dạng tuyến tính hóa của F(P̄, R̄) để nêu rằng trọng số P/R tối ưu là một đại lượng của corpus, và trích dẫn Lipton et al. (2014).
21. [§3.2–§3.3] Giả định plug-in (các mẫu của đám đông có cùng phân phối với tham chiếu, kể cả kích thước tập) không được phát biểu, và chính dữ liệu về độ dày nhãn của bài cho thấy giả định này không đúng. Cần phát biểu giả định và hệ quả của nó ở §3.2–§3.3, và báo số từ trung bình mỗi mẫu cho từng tập.
22. [§3.4, §4.4] Câu “A parameter-free decision rule avoids the last problem by construction.” che đi việc β = 1 được cố định, trong khi β tốt nhất trên ba tập là 2,5 / 1,5 / 0,9. Cần thay cách gọi không tham số bằng không cần tune với β = 1 cố định, đưa β vào danh sách hằng số ở §3.4, và viết lại khuyến nghị ở §4.4 để không còn claim rằng tính chuyển giao được bảo đảm theo cấu trúc.

**Protocol của pipeline và dữ liệu**

23. [§4.1 hoặc phụ lục] Số frame, độ phân giải và ngôn ngữ phụ đề (bản gốc hay bản dịch tiếng Anh) của pipeline không được ghi, cho cả bài lẫn các hệ trong Bảng 2. Cần thêm một bảng protocol ở phụ lục (frame, độ phân giải, ngôn ngữ phụ đề, extractor, bộ chấm) cho mọi dòng của Bảng 2.
24. [§4.1, Phụ lục B] Chưa chứng minh EmoS-MELD-2 là một tập test OV-MER hợp lệ: nguồn gốc nhãn, cách chuyển nhãn streaming sang nhãn theo clip, split MELD, độ phủ từ vựng wheel và danh sách ID clip đều chưa được báo. Cần mô tả quy trình gán nhãn theo bài gốc, báo tỉ lệ từ tham chiếu nằm trong từ vựng wheel và số clip bị bỏ trên mỗi wheel cho cả ba tập, và công bố danh sách ID cùng commit đã ghim.

## Các thay đổi đề xuất

25. [§4.4, Bảng 6, Algorithm 1] Tên nội bộ (U2m3, M, VF, CD(β̂), U0) và các mã quyết định đăng ký trước (H3, H4, T9v, D1–D6, …) chưa được định nghĩa, ví dụ “scoring candidate sets against the union of three answers (U2m3), which favours recall”. Nên đổi sang tên mô tả và thay mã bằng mô tả ngắn.
26. [Bảng 4, Bảng 1] Bảng 4 (ablation) chỉ có ước lượng điểm, và quy ước in đậm ở Bảng 1 không được giải thích. Nên thêm khoảng tin cậy cho các hiệu số ở Bảng 4 và nêu quy ước in đậm.
27. [§4.4, §5] Các khuyến nghị cho cộng đồng nằm ở cuối §4.4 (“Recommendations. OV-MER results should state the number of words per reference”), còn §5 trộn ablation với phân tích (Bảng 5). Có thể cân nhắc đưa khuyến nghị vào danh sách đóng góp và abstract, và tách Bảng 5 thành một tiểu mục phân tích riêng.
28. [Abstract, §1] Dải 5,2–13,3 trong abstract gộp cả tập dev (13,3 là MER2025-FG); trên hai tập test, mức tăng chỉ là 5,2–5,5. Nên báo riêng mức tăng trên hai tập test và ghi rõ đâu là dev.
29. [Hình 2, Limitations] Limitations viết “The clip shown in Figure 2 is used with the frames and words needed to illustrate the method.” nhưng không nêu điều khoản hay tiền lệ cho phép hiển thị frame và phụ đề của clip MER, cũng không nêu vấn đề đồng thuận của người trong clip. Nên nêu điều khoản hoặc tiền lệ đó, hoặc làm mờ khuôn mặt, hoặc dùng một clip khác.
30. [§4.1, Bảng 1] S − S_perm không có khoảng tin cậy và chỉ dựa trên “(mean of 20 permutations)”; ngoài ra hàng chục khoảng tin cậy 95% không được hiệu chỉnh đa so sánh. Nên tính khoảng tin cậy bootstrap cho S − S_perm với hoán vị lồng bên trong, tăng số hoán vị, và nêu rõ họ kiểm định xác nhận.
31. [Phụ lục B] Bài không báo kiểm tra trùng clip, video nguồn hay người nói giữa dev MER2025-FG và hai tập test. Nên báo số clip trùng theo ID, theo video nguồn và theo hash frame.
32. [Limitations] Không có câu nào về khả năng clip MELD đã nằm trong dữ liệu pretraining của backbone. Nên thêm một câu về khả năng phơi nhiễm này.
33. [§4.3, §5, Bảng 5] Một số số liệu không khớp giữa văn bản và bảng: AUROC 0,842 trong văn bản so với 0,83 ở Bảng 5; mức lệch 0,08 nêu trong văn bản so với chênh 0,10 ở Bảng 4. Nên thống nhất các số này.
34. [Phụ lục A] Thiếu một số chi tiết tái lập: câu trả lời greedy có nằm trong tập ứng viên và tập mẫu của CONSTRUCT không (§3.3 chỉ ghi “In our experiments MBR also considers the greedy answer”), phiên bản vLLM, tham số extractor, độ biến thiên của phép đo chi phí, cách MBR xử lý hòa điểm, và prompt của USC. Nên bổ sung các chi tiết này.
35. [§4.1] Câu “a fixed set of common emotions reaches 48.93 on OV-MERD+” chưa mô tả đủ tập hằng số (gồm những từ nào, chọn trên tập nào, so với bảng nào), và chưa ghi công nhận xét tương tự trước đó của MER-R1 về metric HIT. Nên bổ sung mô tả và trích dẫn này.
36. [§5, Bảng 5] Hai số trong câu “re-extracting labels from the same annotated cues reaches only 80.05 and 85.16” đến từ OV-MERD (Lian et al. 2025c, Table 2) nhưng được dùng làm cận oracle cho cả ba tập. Nên ghi rõ phạm vi của chúng (tập dữ liệu, nhánh, metric).
37. [§4.1] Nguồn gốc nhãn của MER2025-FG chưa được nêu. Nên thêm một câu mô tả.
38. [Limitations hoặc mục Ethics] Bài không bàn rủi ro của nhận diện cảm xúc tự động, cũng như ngôn ngữ và văn hóa của dữ liệu (mục A2 và B5 trong checklist ARR). Nên thêm một đoạn Ethics/Risks và ghi ngôn ngữ, miền dữ liệu của từng tập.
39. [§1] Câu “Following Vul and Pashler (2008), we call these samples” mượn phép tương tự inner crowd mà không nêu điều kiện làm nên sự khôn ngoan của đám đông (sai số độc lập một phần). Nên nêu rõ phép tương tự dừng lại ở đâu với các mẫu của một MLLM.

## Câu hỏi cho tác giả

- Bộ chấm EW-F mà bài viết lại đã được kiểm chứng chưa, bằng cách tái lập đúng một con số đã công bố từ dự đoán do nhóm tác giả gốc phát hành?
- Ở §2, phát biểu rằng F theo instance và F trên corpus chỉ trùng nhau trong trường hợp đặc biệt được dẫn Dembczyński et al. (2011): tác giả có thể chỉ ra mục cụ thể trong bài đó không? Reviewer 3 cho rằng phân biệt này được phân tích trực tiếp hơn trong dòng văn liệu về population utility.
- Một luật tuyến tính hóa với trọng số P/R ước lượng từ 20 clip có nhãn của tập đích có cho kết quả khác với hiệu chỉnh β (H4) không? Về lý thuyết, luật này chỉ cần ước lượng P̄ và R̄, đại lượng có phương sai thấp hơn β tối ưu.
- Trong RQ1, từ đúng được xác định thế nào? Nếu từ đúng được xác định qua nhóm wheel, thì việc tần suất nhóm thắng tần suất từ có một phần đến từ định nghĩa (các từ đồng nghĩa chia nhau phiếu).
- Nếu áp CONSTRUCT lên chính output của một hệ đã huấn luyện bằng RL (AffectGPT-RL hoặc MER-R1), mức tăng là bao nhiêu? Nếu mức tăng tương tự, decoding và huấn luyện bổ sung cho nhau chứ không thay thế nhau.
- Chi phí suy luận của pipeline (16 mẫu từ MLLM 3B cộng 17 lần gọi extractor 7B mỗi clip) so thế nào với chi phí huấn luyện và suy luận của AffectGPT và AffectGPT-RL, vốn đang để trống ở Bảng 2? Cách gọi một MLLM 3B đông cứng cũng chưa cho thấy pipeline phụ thuộc một LLM 7B. Điểm này không phải một mục sửa, nhưng tác giả nên trả lời nó trong thư phản hồi.

## Phụ lục

### Cách tiến hành đánh giá

- Bản thảo được đánh giá bởi một hội đồng mô phỏng bằng AI gồm năm vai trò tách biệt: Journal-Fit Reviewer (vai Area Chair ACL 2027 qua ARR, area sentiment analysis và multimodality), Reviewer 1 (phương pháp đánh giá NLP: paired bootstrap, đăng ký trước, so sánh decoder), Reviewer 2 (chuyên môn MER: MER challenge, OV-MER, AffectGPT, metric emotion wheel), Reviewer 3 (lý thuyết học thống kê về dự đoán dạng tập tối ưu dưới F-measure) và Devil's Advocate, cùng một bước tổng hợp biên tập.
- Các vai trò chạy trong ngữ cảnh riêng và không thấy output của nhau, nhưng cùng một nhà cung cấp model, không có reviewer là người, và chưa xác định được họ model; vì vậy không thể loại trừ sai số tương quan giữa các vai trò, và sự đồng thuận giữa họ không phải bằng chứng về các phán đoán độc lập.
- Quyết định được xác định theo một quy tắc cố định từ đánh giá của từng vai trò trên các chiều phương pháp, chuyên môn, tính mạch lạc của lập luận, liên ngành, trình bày, và độ hợp venue cùng đóng góp.
- Thư này để đọc. Một vòng review lại hoặc công cụ hỗ trợ sửa bài (revision coach) dùng hồ sơ quyết định biên tập, không dùng thư này.

### Giới hạn của đánh giá này

- Đây là đánh giá mô phỏng bằng AI và chưa được hiệu chỉnh so với reviewer là người.
- Toàn bộ văn bản, các bảng, Hình 1, 3, 4 và Phụ lục A–E đã được đọc. Hình 2 là ô giữ chỗ trong bản được đánh giá (nội dung thật là một clip case study, chỉ có trong PDF nộp bài), nên chỉ bố cục và chú thích của nó được xem xét.
- Các ô đánh dấu pending (USC-text, USC-self, Qwen2.5-Omni-7B) là kết quả chưa có, nên không được đánh giá.
- Venue đích (ACL 2027 qua ARR, bài long) không có bộ tiêu chí chính thức đi kèm, nên đánh giá về độ hợp venue là nhận định chuyên môn, không phải đối chiếu với tiêu chí chính thức.

### Tóm tắt của từng reviewer

- **Journal-Fit Reviewer** (khuyến nghị Sửa lớn): đăng ký trước và đối chứng S − S_perm là điểm cộng rõ, nhưng ý nghĩa của kết luận dựng tập hơn chọn mẫu chưa được xác lập, vì phần hơn MBR không phụ thuộc input, so sánh với AffectGPT-RL không cùng protocol, USC và 7B còn pending, và CONSTRUCT là một quy tắc plug-in đã biết.
- **Reviewer 1, phương pháp** (không nêu khuyến nghị tổng): thiết kế so sánh decoder sạch (cùng 16 mẫu, bootstrap ghép cặp, đăng ký trước, tập test mới), nhưng thiếu USC và 7B, độ bất định bỏ qua nhiễu lấy mẫu, RQ2 gần như đúng theo định nghĩa với phân rã không cộng được, và abstract bỏ qua kết quả âm về S − S_perm.
- **Reviewer 2, chuyên môn MER** (không nêu khuyến nghị tổng): metric EW-F được mô tả chính xác, nhưng khung chỉ chọn một câu trả lời bỏ qua các luật dựng tập của Agent-MER và MultiMER, Bảng 2 bỏ MER-R1, và protocol so sánh cùng độ hợp lệ của EmoS-MELD-2 chưa được ghi.
- **Reviewer 3, liên ngành** (khuyến nghị Sửa lớn trong phạm vi của mình): bài định vị đúng với lý thuyết tối ưu F-measure, nhưng RQ2 là lập luận vòng, cách gọi F kỳ vọng trên EW-F mô tả sai đối tượng tối ưu, và cách gọi không tham số che đi β = 1 cố định cùng một giả định plug-in không được nêu.
- **Devil's Advocate** (chỉ nêu phản biện): theo chính chẩn đoán S − S_perm mà bài khuyến nghị cộng đồng dùng, CONSTRUCT không nhận diện tốt hơn MBR; bài dùng tiêu chí này để loại decoder đã tune nhưng không áp nó cho phương pháp của mình.

### Các kiểm tra tham khảo

Các kiểm tra tự động dưới đây chỉ để tham khảo: chúng không thay đổi quyết định, và không mục nào trong phần thân thư đến từ chúng.

- Kiểm tra tài liệu gợi ý: cả 13 tài liệu mà Reviewer 2 và Reviewer 3 gợi ý đều có bản ghi trong một chỉ mục thư mục; điều này không cho thấy tài liệu ủng hộ khuyến nghị, hay tác giả và năm đã đúng.
- Kiểm tra phát biểu của reviewer: 41 trên 41 nhận xét của năm reviewer được đối chiếu với bản thảo, không nhận xét nào bị bản thảo mâu thuẫn, và 9 nhận xét không kiểm được chỉ từ bản thảo.
- Kiểm tra từ viết tắt: chỉ phủ một phần thân bài (không gồm abstract); nhiều từ viết tắt chưa được định nghĩa hoặc được định nghĩa sau lần dùng đầu (ví dụ MER, EW, MBR), và ba mục không kiểm được (SFT, USC, VF).

### Bảng đối chiếu mục

| Mục | Mã hồ sơ |
|---|---|
| 1 | R1 |
| 2 | R2 |
| 3 | R24 |
| 4 | R4 |
| 5 | R5 |
| 6 | R6 |
| 7 | R15 |
| 8 | R16 |
| 9 | R3 |
| 10 | R17 |
| 11 | R7 |
| 12 | R8 |
| 13 | R14 |
| 14 | R9 |
| 15 | R10 |
| 16 | R13 |
| 17 | R11 |
| 18 | R12 |
| 19 | R20 |
| 20 | R21 |
| 21 | R22 |
| 22 | R23 |
| 23 | R18 |
| 24 | R19 |
| 25 | S1 |
| 26 | S2 |
| 27 | S3 |
| 28 | S4 |
| 29 | S5 |
| 30 | S6 |
| 31 | S7 |
| 32 | S8 |
| 33 | S9 |
| 34 | S10 |
| 35 | S11 |
| 36 | S12 |
| 37 | S13 |
| 38 | S14 |
| 39 | S15 |
