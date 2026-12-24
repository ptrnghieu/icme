# Rà soát phụ lục (2026-12-24)

Phụ lục từ 28 còn 8 trang (PDF từ 39 còn 19). Giữ khi phần chính dẫn tới, hoặc khi cần để tái lập; bỏ khi lặp lại số đã có trong phần chính hoặc không câu nào ở phần chính cần tới. Mọi chỉ dẫn "Appendix …" trong phần chính đều còn đích.

| Mục mới | Giữ để làm gì | Đã bỏ hoặc rút |
|---|---|---|
| A.1 Emotion-Wheel F-Score | Định nghĩa đầy đủ của EW-F (§3.1), Hình 5 | – |
| A.2 Proofs | Mệnh đề 1, 3; Bổ đề 1, 2; Bảng 3 (§3.3, §3.4) | Lớp bài toán chung, phần nhận xét, hai hàng tỉ giá trong Bảng 3 |
| A.3 Decoding | BALANCE, MBR, Clip-F, tỉ giá theo clip, ví dụ Hình 2 (§3, §3.3, §3.4, Ethics) | Hai thuật toán giả mã, công thức ước lượng, bảng tỉ giá, bảng nguồn chênh lệch với Clip-F |
| B.1–B.4 | Dataset, model, tham số, trích nhãn, baseline, prompt (§4.1, Bảng 2) | Bảng độ nhạy K, M còn một câu; Bảng 4 còn 7 hàng |
| B.5 Inference Cost | §4.2 dẫn tới | Hai hình chi phí, khối MiniCPM-o |
| C.1 Confidence Intervals | "All of these improvements are statistically significant"; "on par with the tuned voting schemes" | Bảng CI cho ablation, 3B, các cặp không gắn với câu nào |
| C.2 Smaller Backbone and Other Measures | "also ranks first with a smaller backbone and under … level 2" | Khối có chỉnh tham số của 3B; bảng F từng clip còn một câu |
| C.3 Label-Free Threshold | "outperforms a label-free threshold …" | Khối 3B |
| C.4 Number of Sampled Answers | Chọn N = 16 | Hai bảng theo N (giữ hình) |
| C.5 Trained Models | "on a single answer by 0.8 points" | Cột đa dạng và oracle |
| D.1 Agreement | §5.1 | Hình, bảng clip được giữ lại, nửa số hàng |
| D.2 Components | §5.2, Hình 3d; định nghĩa "new", "diversity", oracle | Bảng regret, bảng clip mới, hai hình |
| D.3 Size of the Predictions | §5.3 đoạn 1 | Bảng số từ, đường EW-F theo số từ, bảng cặp cảm xúc |
| D.4 Calibrated Support | §5.3 đoạn 4 | Hình chuyển tham số |
| D.5 Reference Density | §5.3 đoạn 5, Bảng 15 | 7 bảng gộp thành Bảng 14 |

Sửa thêm khi đối chiếu: AUROC khi mỗi nhóm đếm một lần là 0,74–0,81 (trước ghi 0,73, sai do làm tròn số đã làm tròn); hai chỉ dẫn trùng "Appendices C.2 and C.2" ở §4.2 còn một.

Bản đầy đủ để dùng khi rebuttal: `sec_appendix_full.tex`, `app_v1_proof_full.tex`, các bảng `app_*.tex` (commit d51d548 dựng ra bản 39 trang). Bảng rút gọn `apx_*.tex` sinh bằng `make_appendix_v8.py` từ các bảng đầy đủ; `verify_ranges.py` 0 sai lệch.
