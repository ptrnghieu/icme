# Kiểm bản sửa của supervisor (`main_van.tex`, 26/12/2026)

Biên dịch không lỗi, 23 trang. Abstract 189 từ. Chưa sửa gì trong bản này.

**Đã kiểm, đúng:** mọi ô của Bảng 1; số trong các bảng khác đều có trong nguồn của mình; các khoảng số trong phần chính và phụ lục; Mệnh đề 1, 2 và ví dụ 11/5 (Mệnh đề 2: 4.000 bài toán ngẫu nhiên, 0 vi phạm; λ = 1 đúng là mức cho cận lớn nhất).

## Phải sửa trước khi nộp

1. **Dài hơn giới hạn đúng một trang:** Conclusion hết ở cuối trang 9 (giới hạn 8 trang nội dung).
2. **Trích dẫn hỏng ở §4.1:** thiếu mục `demszky2020goemotions` trong `refs.bib`, PDF in "(?)". Mục đúng: ACL 2020, 2020.acl-main.372, trang 4040–4054.
3. **Hình 2 đang dùng file cũ:** `main_van.tex` gọi `fig_method.pdf` (bản cũ), còn chú thích ("filled groups indicate predicted groups") và số mục khớp với `fig_van/fig_method.pdf`. Cả hai file đều chưa có frame thật (bản mới cần ba frame).
4. **Kotte được ghi là ICLR 2027, chưa xác nhận được:** bản arXiv 2612.13423 (08/12/2026) ghi "Preprint"; trên OpenReview có bài nộp ICLR 2027 tên gần giống (forum c078KIQwro) nhưng nhãn vẫn là "Submission".

## Câu cần thu hẹp hoặc sửa chỗ dẫn

5. §5.2, "Even the best common size in hindsight remains below BALANCE (Figure 5b)": chỉ đúng khi lấy trung bình. Trên MER2025-FG với Qwen2.5-Omni-7B, giữ cố định 4–6 từ hơn BALANCE 0,8–1,3 điểm, khoảng tin cậy đều loại 0. Sửa tối thiểu: "On average, even the best common size …".
6. §4.3, "maximizing J directly improves it by only 0.06–0.33": chỉ đúng cho ba bộ OV-MER. EmoS-MELD là 0,20 và 0,74. Thêm "on OV-MER".
7. §4.2, mức 0.85 [0.35, 1.32] dẫn về Bảng 16, nhưng bảng đó chỉ có EW-F. Số này nằm ở chữ của Phụ lục A.3.6 (`app:emos`).
8. §5 không còn nói các số lấy từ lượt lấy mẫu thứ nhất (câu này đang bị comment ở đầu §5). Bảng 5b ghi "three runs", nhưng hàng "Best rate" là của lượt 1; theo trung bình ba lượt thì OV-MERD+ là 1,75 và EmoS-MELD là 0,7.

## Khác biệt lớn so với `main.tex`

- Thêm EmoS-MELD làm benchmark thứ tư (nhãn thưa), có trong abstract, Bảng 1, §5.3, Conclusion.
- §3.4 mới (lợi ích biên của việc thêm một cảm xúc); Mệnh đề 2 mới (cận khi chưa biết mật độ nhãn).
- Mọi hình vẽ lại; chi phí suy luận và so với MER-R1 được đưa vào §4.2.
- Bỏ 15 tài liệu, trong đó có Wan et al. (2026) và Thirukovalluru et al. (2024, Atomic Self-Consistency).
- Chữ trong Bảng 2–5 còn khoảng 6,5–7 pt.
