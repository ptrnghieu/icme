# Các bài ACL / EMNLP 2025–2026 gần với bài F1 được viết thế nào (2026-12-06)

Mục đích: đối chiếu khung bài v2 và bảng chia main / phụ lục (`outline_v2_2026-12-06.md`) với cách các bài đã được nhận trình bày.
Nguồn: PDF tải từ ACL Anthology (HTTP 200) ngày 2026-12-06. Cấu trúc mục lấy từ font tiêu đề (`pdftohtml -xml`), vị trí bảng và hình lấy từ caption.
Đọc phần chính: 2025.emnlp-main.1616 (trang 1–9), 2025.emnlp-main.234 (trang 1–5), 2026.acl-long.655 (abstract, intro, mục 3–5). Các bài còn lại chỉ đọc cấu trúc và abstract.
Lưu ý: bản camera-ready có 9 trang nội dung; bản nộp ARR chỉ có 8.

## 1. Mẫu 10 bài
| Bài | Loại | Main kết thúc | Hình/bảng trong main | Hình/bảng ở phụ lục | Related work |
|---|---|---|---|---|---|
| 2025.acl-long.149 Source-based MBR (NMT) | Phương pháp | tr. 9 | 7 (F1 ở tr. 1) | 10 | Mục 6, trước kết luận |
| 2025.acl-long.793 Theoretical guarantees for MBR | Lý thuyết | tr. 9 | 5 | 0 | **Phụ lục A** |
| 2025.acl-long.1410 Diversity explains inference scaling laws (MBR) | Lý thuyết + thực nghiệm | tr. 9 | 3 | 20 | Không có mục riêng |
| 2025.acl-long.436 BRIGHTER (dữ liệu cảm xúc, 28 ngôn ngữ) | Tài nguyên | tr. 9 | 9 | 5 | Mục 5, trước kết luận |
| 2025.emnlp-main.1616 Structure-Conditional MBR | Phân tích + phương pháp | tr. 9 | 5 (F1 ở tr. 1) | 2 | Gộp vào mục 2 "Decision Rules" |
| 2025.emnlp-main.1617 Label set optimization (zero-shot) | Phân tích + phương pháp | tr. 8 | 6 | 9 | Mục 2 |
| 2025.emnlp-main.1661 Batched self-consistency | Phương pháp + RQ | tr. 8 | 10 | 11 | Mục 2 |
| 2025.emnlp-main.234 Wisdom of Crowds decoding | Bài ngắn | tr. 4 | 3 | 11 | Mục 4, trước kết luận |
| 2026.acl-long.655 ModeX (chọn best-of-N không cần evaluator) | Phương pháp | tr. 9 | 7 (F1 ở tr. 1) | 6 | Mục 6, trước kết luận |
| 2026.acl-long.1875 Emotion-wheel-guided MER-C | Phương pháp (affect) | tr. 9 | 14 | 0 (theo caption) | Mục 2 |

## 2. Quy ước chung [Sự thật, đếm trên 10 bài]
1. **Số bảng và hình trong main:** từ 3 đến 14; 7/10 bài có từ 5 đến 10. Khung của mình có 8 (Hình 1, Algorithm 1, Bảng 1–4, Hình 2–3), nằm trong khoảng thường gặp nhưng dày cho bản 8 trang.
2. **Hình minh họa ở trang 1:** 6/10 bài. 1616 dùng thêm một ví dụ thật ở Bảng 1, đặt cạnh nhau output của MBR chuẩn và output của phương pháp. 234 đặt cả pipeline lẫn số cụ thể vào Hình 1.
3. **Vị trí related work:** 4 bài đặt cuối (trước kết luận), 3 bài đặt ở mục 2, 1 bài đưa vào phụ lục, 2 bài không có mục riêng. 1616 gộp phần nền tảng về luật quyết định (MAP, MBR) vào mục 2 và không có mục related work riêng.
4. **Tiêu đề viết thành kết luận:** 1616 đặt tên mục 4 là "Standard Utility Functions are Not Structure-Conditionally Optimal". Đoạn kết quả mở bằng câu in đậm nêu kết luận ("ModeX consistently outperforms baselines.", "More compute does not surpass Single Path performance."; 234: "WOC Performance Improves More Efficiently than Self-Consistency."). 1661 đánh số tiểu mục theo câu hỏi nghiên cứu ("5.1 RQ1: …", "5.2 RQ2: …").
5. **Đóng góp:** 655 và 1661 có danh sách đóng góp đánh số; 1616 viết một đoạn "central claim".
6. **Chi phí:** ModeX để trong main một bảng nhỏ (Bảng 2: độ phức tạp và độ trễ của từng phương pháp). 149 và 1661 đưa runtime vào phụ lục, nhưng 1661 vẫn nêu số tăng tốc trong abstract.
7. **Số mẫu N:** ModeX đưa N = 4/8/16 thành các dòng của Bảng 1 chính. 234 vẽ đường cong theo N (Hình 2). 149 đưa vào phụ lục G.
8. **Oracle:** ModeX đặt dòng "Best-of-16 (Gold Standard)" ngay trong bảng chính.
9. **Độ nhạy siêu tham số:** ModeX để trong main (mục 5.1, Hình 5). 1616 để phụ lục B (chọn siêu tham số). 1617 để phụ lục H.
10. **Lý thuyết:** định lý hay mệnh đề nằm ở main, chứng minh ở phụ lục (793, 1410, 655 §5.3). Algorithm của ModeX nằm ở **phụ lục H**; 1875 để Algorithm 1 trong main.
11. **Luôn ở phụ lục:** prompt (655, 1616, 1661, 234, 436), chi tiết dataset, model và metric (ModeX: "Details on tasks, models, reward models, and metrics are in Appendix A due to limited space"), ví dụ định tính.
12. **Kết quả âm và cơ chế chưa giải thích:** 234 dùng mục Limitations để báo một thí nghiệm bổ sung có kết quả yếu hơn (bầu cử Đức, chi tiết ở phụ lục J), và nêu cơ chế chưa giải thích được.
13. **Phân tích "vì sao chạy được" nằm ở main:** 149 có §5.3 "Why sMBR-PP works"; 1616 dành cả mục 4 để chứng minh vấn đề trước rồi mới đến phương pháp.

## 3. Bài phải trích dẫn thêm [Sự thật: đã đọc phần chính]
- **2025.emnlp-main.234 (Wisdom of Crowds decoding):** coi nhiều mẫu của một LLM là "crowd within" (Vul và Pashler, 2008) và lấy trung vị của ước lượng số. Trung vị thắng self-consistency (mode), greedy và mean trên 3 dataset ước lượng số; WOC với 5 mẫu tốt hơn self-consistency với 30 mẫu. Bài tự nhận cơ chế chưa rõ (Limitations).
  - Quan hệ với F1: cùng ẩn dụ đám đông bên trong một model và cùng thông điệp "tổng hợp hợp metric thắng vote". Khác ở chỗ đó là ước lượng số, còn F1 dựng tập nhãn dưới metric F theo nhóm.
  - [Đánh giá] Tiêu đề 2 "Wisdom of the Inner Crowd" dễ bị đọc là lặp lại ý của bài này → nên dùng tiêu đề 1 "Construct, Don't Select". Phải trích dẫn cả 234 lẫn Vul và Pashler 2008.
- **2025.emnlp-main.1616 (Structure-Conditional MBR):** MBR với utility tương đồng chuẩn (BERTScore, BLEURT) chọn được mẫu tối ưu trong cụm ở dưới một nửa số trường hợp; ba cách thích nghi utility (cut-off, chỉ chạy MBR trong cụm lớn nhất, embedding cấu trúc). Một trong ba loại cấu trúc ẩn là **cảm xúc** của phản hồi hội thoại (DailyDialog).
  - Quan hệ với F1: cùng ý "utility phải đo đồng thuận ở mức cấu trúc chứ không ở bề mặt", giống lập luận cấp nhóm so với cấp từ của F1. Khác: bài đó vẫn **chọn** một mẫu, làm sinh văn bản và học embedding có giám sát; F1 **dựng** tập nhãn, làm nhận dạng và không huấn luyện.
  - [Đánh giá] Không phải scoop. Đặt ở related work cạnh MBR, và trong mục 3 ("Words versus groups") trích dẫn làm tiền lệ ở miền sinh văn bản.
- **2026.acl-long.655 (ModeX):** chọn mẫu đại diện cho mode bằng phân cụm phổ, không cần evaluator; có bảng độ trễ; là bộ chọn → thuộc nhóm "selection" trong mệnh đề của F1.
- **2025.acl-long.1410:** phân rã sai số của MBR thành bias và diversity. Liên quan tới phần phân rã khoảng cách của F1 (phân rã khác: độ phủ, không gian quyết định, tìm kiếm và bằng chứng). Trích dẫn ở §4.2.
- **2025.acl-long.793:** cận regret của MBR. Trích dẫn cạnh mệnh đề.

## 4. Đề xuất chỉnh khung F1 [Đánh giá; chờ user duyệt]
| # | Đề xuất | Căn cứ ở mục 2 | Tác động trang |
|---|---|---|---|
| 1 | Chuyển related work xuống cuối (trước kết luận), 0,4–0,5 trang. Phần nền MBR / USC đã có trong §4.2 | Mục 2.3 (4/10 bài; 1616 gộp nền vào phần luật quyết định) | Phương pháp bắt đầu ở trang 2; không đổi tổng |
| 2 | Hình 1 ở trang 1, có **một ví dụ thật**: 4–5 mẫu, tập MBR chọn, tập CONSTRUCT dựng, tham chiếu. Ví dụ phải lấy từ **EmoS-MELD-2** (MELD, GPL-3.0), **không** lấy từ MER2025 hay OV-MERD+ (điều khoản MER cấm đưa mẫu lên). | Mục 2.2 | Thay Hình 1 dạng sơ đồ; không đổi trang |
| 3 | Chuyển Algorithm 1 xuống phụ lục; main chỉ giữ Eq. 2 và đoạn mô tả CONSTRUCT | Mục 2.10 (ModeX) | Tiết kiệm khoảng 0,25 trang; main còn 7 bảng/hình |
| 4 | §7 đánh số theo RQ ("7.1 RQ1: …"); mỗi đoạn kết quả mở bằng một câu kết luận in đậm; đặt tên mục 8 bằng kết luận (ví dụ "Tuned decoders do not transfer across label densities") | Mục 2.4 | 0 |
| 5 | Bảng 1 thêm dòng oracle (mẫu tốt nhất) làm mốc; giữ Bảng 4 cho phần phân rã | Mục 2.8 | +1 dòng |
| 6 | Giữ Hình 2 (đường cong N) ở main, không gộp vào Bảng 1 (3 tập × 2 backbone làm bảng quá dài) | Mục 2.7 (234 dùng hình) | 0 |
| 7 | Bảng 2 (chi phí + số đã công bố) giữ ở main; nêu "≈1,9 × chi phí greedy" trong abstract | Mục 2.6 (ModeX, 1661) | 0 |
| 8 | Limitations: thêm câu về tần suất nhóm quá tự tin trên tập thưa và về H4, kèm trỏ tới phụ lục | Mục 2.12 (234) | Không tính trang |
| 9 | Chọn tiêu đề 1; trích dẫn 234, Vul và Pashler 2008, 1616, ModeX, 1410, 793 | Mục 3 | Thêm khoảng 6 mục tài liệu |

Ngân sách sau chỉnh (ước lượng): intro 0,9; mục 3–4 1,25 (bỏ Algorithm 1); setup 0,4; kết quả 1,1; phân tích 1,6; RQ3 0,9; related work 0,45; kết luận 0,2 → khoảng 6,8 / 8 trang.

## 5. Quyết định của user (2026-12-06)
- Giữ tiêu đề "Wisdom of the Inner Crowd" (theo định hướng); trích dẫn 234 và Vul và Pashler 2008, nói rõ chỗ khác.
- Đề xuất 1: **không** chuyển related work; giữ ở mục 2 (trang 2), ba chủ đề: OV-MER, MBR decoding (cùng các cách tổng hợp nhiều mẫu), và một chủ đề liên quan (Claude đề xuất: dự đoán dạng tập và quyết định tối ưu F-measure).
- Đề xuất 2: Hình 1 là case study điển hình lấy từ **OV-MERD+** (benchmark chính). Tiền lệ: MER-R1 Phụ lục E, Bảng 6 (đã xem trang: 4 frame, phụ đề, GT, output).
- Đề xuất 3, 4: đồng ý (Algorithm 1 xuống phụ lục; tiêu đề theo RQ và dạng kết luận).
- Đề xuất 5: oracle ghi ở phụ lục, không thêm vào Bảng 1.
- Đề xuất 6, 7: không đổi (đường cong N giữ dạng hình; không đưa chi phí vào abstract).

## 6. Bài mẫu do user chọn: Mei et al., ACL 2026 (2026.acl-long.1471, GDWM), phân tích hình (đã xem ảnh trang 1–3)
- **Hình 1 (teaser, một cột, đầu cột phải trang 1):** biểu đồ kết quả, không phải sơ đồ. Trục x là chi phí (gradient steps 0/8/16/32), trục y là điểm. Phương pháp của họ là đường liền với điểm hình sao; baseline là đường đứt với điểm khác hình; các mốc khác là điểm rời có nhãn chữ ngay cạnh. Có dải tô nhạt "High Perf.", mũi tên cong kèm chú thích "4× fewer steps, same perf." và nhãn "Best". Font Times (serif) bằng cỡ chữ thân bài, lưới nhạt, chú giải có khung ở góc phải dưới, tiêu đề hai dòng phía trên. Thông điệp đọc được trong 3 giây: cùng điểm với chi phí ít hơn.
- **Hình 2 (tổng quan, khổ hai cột, đầu trang 2):** 4 ô giai đoạn xếp ngang, viền đứt màu xanh, tiêu đề đánh số in đậm màu xanh kèm phần trong ngoặc nhạt hơn ("1. Chunking (Chunked Parts)"). Giữa các ô là mũi tên to màu xanh nhạt. Bên trong có icon phẳng, biểu đồ cột nhỏ, hộp viền đứt nền pastel. Font sans (Ubuntu). Hình 3 (chi tiết kỹ thuật) dùng 3 ô có nền màu, cùng kiểu viền đứt.
- **Áp dụng cho bài F1:** Hình 1 = biểu đồ EW-F trên OV-MERD+ theo cỡ đám đông N (1–16), CONSTRUCT (liền, sao) so với MBR (đứt, tròn), mốc greedy, dải RL-trained, mũi tên "same score with half the answers" (`fig_teaser.py`). Hình 2 = 4 ô giai đoạn: 1. Sampling, 2. Extraction, 3. Support, 4. Decision (`fig1_tikz.tex`).
- **Khả năng đọc:** chữ trong hình tối thiểu 8 pt (template ACL có `\scriptsize` = 7 pt nên dùng cỡ riêng); Hình 2 vẽ đúng bề rộng 16,0 cm, không thu nhỏ; teaser vẽ đúng bề rộng cột 7,7 cm.
- **Mù màu:** bảng Okabe–Ito. Đã mô phỏng deuteranopia (ma trận Machado 2009): teaser vẫn tách được hai đường (xanh dương / ô liu), kèm phân biệt bằng nét và hình điểm. Ở Hình 2, nhóm *scared* chuyển thành xám nên từ không thuộc nhóm nào được đổi sang chip nền trắng, viền đứt, chữ nghiêng.
