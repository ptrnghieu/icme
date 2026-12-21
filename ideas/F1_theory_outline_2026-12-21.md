# Dàn ý bài F1 dưới dạng nghiên cứu lý thuyết quyết định cho OV-MER (đề xuất, 2026-12-21)

> **Cập nhật 2026-12-21 (user): bỏ hoàn toàn nhánh corpus-level/batch-level khỏi bài** (không làm phương pháp, không làm phân tích). Mọi nội dung về BALANCE-batch, độ nhạy theo kích thước batch và RQ3 cũ trong file này không còn hiệu lực. RQ còn lại: RQ1 (quy tắc tối ưu, định lý), RQ2 (bảng 2×2), RQ3 (điểm hoạt động và độ dày nhãn: λ thật so với λ plug-in so với λ\*). Số liệu batch giữ trong `explore/ovmer/v44_report_batch_theory_2026-12-21.md` làm hồ sơ nội bộ.

Số liệu: `explore/ovmer/v40_report_balance_paper_2026-12-21.md`, `v43_report_seed_tables_2026-12-21.md`, `v44_report_batch_theory_2026-12-21.md`.

## Câu chuyện trong 5 câu

1. Metric của OV-MER (EW-F) tính F từ precision và recall trung bình trên cả benchmark, nên quyết định ở các clip ràng buộc lẫn nhau. Các decoder hiện có lại tối ưu một câu trả lời hoặc F của từng clip.
2. Định lý: mỗi clip chỉ làm điểm hoạt động dịch 1/n. Do đó quyết định tối ưu của một clip là cực đại a·E[P] + b·E[R], với (a, b) là gradient của F tại điểm hoạt động và dùng chung cho mọi clip. Sai số O(1/n²) mỗi clip.
3. Từ định lý ra hai bộ giải mã, khác nhau ở cách biết điểm hoạt động:
   - **clip-level (BALANCE):** không biết gì về tập, nên đặt tại điểm cân bằng, a = b;
   - **batch-level:** ước lượng điểm hoạt động từ đám đông của cả batch.
4. Thực nghiệm:
   - BALANCE là decoder không dùng nhãn tốt nhất.
   - Lợi ích cần cả hai yếu tố, dựng tập và mục tiêu đúng: chỉ đổi mục tiêu mà vẫn chọn một câu trả lời gần như không giúp.
   - Bản batch không nhạy với kích thước batch.
5. Phần còn thiếu tới λ tốt nhất không phải lỗi quyết định mà là lỗi plug-in:
   - λ đúng theo lý thuyết, tính tại điểm hoạt động thật, đổi theo độ dày tham chiếu (0,29–1,29);
   - λ ước lượng từ đám đông gần như không đổi (0,53–0,83);
   - nên không decoder nào chỉ nhìn câu trả lời mà biết được độ dày.

## Câu hỏi nghiên cứu

- **RQ1. Quy tắc quyết định tối ưu cho EW-F là gì?** Trả lời bằng định lý (§3), và xếp MBR, Clip-F, BALANCE, bản batch vào cùng một khung.
- **RQ2. Lợi ích đến từ đâu?** Bảng 2×2: không gian quyết định (chọn/dựng) × mục tiêu (F từng clip/khớp benchmark).
- **RQ3. Bản batch có cần batch lớn không?** Độ nhạy theo B.
- **RQ4. Điều gì giới hạn bộ giải mã không dùng nhãn?** Điểm hoạt động thật so với điểm plug-in, độ dày tham chiếu, thí nghiệm làm thưa nhãn, chuyển tham số giữa các benchmark.

## Bố cục 8 trang

1. **Giới thiệu** (1 trang): vấn đề → định lý → hai bộ giải mã → bốn phát hiện.
2. **Related work** (0,5 trang): OV-MER; MBR và tổng hợp nhiều mẫu; tối ưu metric non-decomposable (Tromble 2008, Koyejo 2015, Schultheis 2023/2024).
3. **Lý thuyết** (1,5 trang):
   - 3.1 Bài toán và EW-F; inner crowd là phân phối dự đoán; mục tiêu plug-in J.
   - 3.2 Mệnh đề tách bài toán và cận sai số.
   - 3.3 Các decoder là trường hợp riêng: MBR và Clip-F (F từng clip, tức tỉ giá riêng từng clip), BALANCE (a = b), BALANCE-batch (a, b ước lượng trên batch).
   - 3.4 Phân rã sai số: sai số quyết định và sai số plug-in.
4. **Thực nghiệm** (2 trang): setup; Bảng 1 (decoder không dùng nhãn, có dòng BALANCE-batch); Bảng 2 (hệ đã công bố); chi phí trong 2–3 câu.
5. **Phân tích theo lý thuyết** (2 trang):
   - 5.1 Bảng 2×2;
   - 5.2 Độ nhạy theo kích thước batch (hình nhỏ);
   - 5.3 Điểm hoạt động và độ dày (λ thật, λ plug-in, λ*; làm thưa nhãn; chuyển tham số).
6. **Kết luận và Limitations.**

**Chuyển xuống phụ lục:** bằng chứng ở mức nhóm cảm xúc (AUROC, calibration, hình RQ1 hiện tại), hình RQ2 về clip mới, bảng chọn tham số trên tập (giữ một câu trong phần chính), đường cong theo N, bảng khoảng tin cậy, backbone 3B, mô hình đã huấn luyện, case study.

## Số chính đã có (lượt 1; Omni-7B)

| | MER25 | MER26 | OV | EmoS |
|---|---|---|---|---|
| MBR (chọn, F từng clip) | 63.03 | 70.98 | 68.21 | 59.07 |
| Chọn, mục tiêu benchmark | 63.35 | 71.47 | 68.38 | 59.24 |
| Clip-F (dựng, F từng clip) | 64.67 | 72.13 | 68.52 | 59.99 |
| BALANCE (dựng, mục tiêu benchmark) | 66.91 | 73.50 | 69.97 | 60.08 |
| BALANCE-batch, B = cả tập | 65.92 | 73.27 | 69.55 | 60.53 |
| Biên độ theo B (1 → cả tập) | 0.97 | 0.65 | 0.38 | 0.72 |
| λ tại điểm hoạt động thật | 1.29 | 1.16 | 0.91 | 0.43 |
| λ plug-in từ đám đông | 0.69 | 0.83 | 0.76 | 0.71 |
| λ* (chọn bằng nhãn) | 2.0 | 1.5 | 1.5 | 0.8 |

MiniCPM-o cho cùng mẫu hình: biên độ theo B 0.38–1.24; λ thật 1.20 / 0.98 / 0.82 / 0.29; λ plug-in 0.53–0.75.

## Điểm phải viết thẳng

- **Bản batch không hơn BALANCE trung bình.** Kết quả: −1.27 đến −0.23 trên ba tập dày, +0.38 đến +0.45 trên EmoS. Vì vậy bản batch là một ứng dụng của cùng lý thuyết, không phải bản nâng cấp. Câu "không nhạy với kích thước batch" đúng theo nghĩa: biên độ ≤ 1.24 điểm trên toàn dải B, ≤ 0.24 khi B ≥ 64.
- **Định lý chỉ đúng cho mục tiêu plug-in, không cho metric thật.** λ thật xếp đúng thứ tự theo độ dày và theo λ*, nhưng λ* lớn hơn λ thật 1,3–2,8 lần, vì câu trả lời của đám đông thưa hơn tham chiếu của người gán.
- **Tiêu đề:** có thể giữ "Wisdom of the Inner Crowd", hoặc đổi sang tên nêu rõ mảng lý thuyết quyết định. User quyết.
