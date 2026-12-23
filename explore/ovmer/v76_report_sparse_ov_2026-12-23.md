# Clip có nhãn thưa trong ba benchmark OV-MER (2026-12-23, thăm dò, lượt 1, CPU)

Câu hỏi của user: có bộ nào thay EmoS-MELD làm phép thử nhãn thưa không. Quét arXiv (4 truy vấn), OpenAlex (1 truy vấn chạy được, 1 bị hết hạn mức), WebSearch, Hugging Face và Bảng 1 của survey 10.3390/make8120445 (12/2026): các tập video + audio + lời thoại có nhãn từ tự do do người gán chỉ có họ MER (OV-MERD(+), MER2025-FG, MER2026-FG) và E³mo-Bench (3,9–4,7 nhãn/clip, không thưa). **Không có bộ thay thế.**

Thay vào đó: chia clip của ba bộ MER theo số nhóm trung bình mỗi bánh xe của nhãn người (`v76_reference_strata.py`, `v76b_sparse_clips.py`). Hiệu EW-F so với λ = 1 [CI 95%, bootstrap theo clip]:

| Nhóm/bánh xe | Clip | Omni-7B λ = 1,5 | λ = 2 | MiniCPM-o λ = 1,5 | λ = 2 |
|---|---|---|---|---|---|
| ≤ 1 (TB 0,87) | 370 (55 / 189 / 126) | −2,35 [−3,68; −0,66] | −5,10 [−6,94; −3,15] | −1,30 [−2,68; −0,11] | −3,74 [−5,63; −1,87] |
| 1–1,6 (1,41) | 751 | +0,53 [−0,17; 1,23] | −0,28 [−1,17; 0,47] | −0,40 [−1,11; 0,40] | −1,45 [−2,39; −0,52] |
| 1,6–2,2 (2,02) | 727 | +1,73 [1,15; 2,34] | +2,13 [1,34; 2,93] | +1,07 [0,40; 1,74] | +1,18 [0,36; 1,94] |
| > 2,2 (2,87) | 681 | +3,40 [2,72; 4,26] | +5,32 [4,49; 6,33] | +2,74 [2,20; 3,36] | +4,02 [3,38; 4,76] |

Từng bộ riêng, nhóm ≤ 1: λ = 1,5 âm ở 6/6 trường hợp (CI loại 0 ở 2/6); nhóm > 2: dương ở 6/6, CI đều loại 0.

Decoder trên 370 clip thưa: BALANCE 68,42 / 61,13 (Omni-7B / MiniCPM-o); − Clip-F −0,16 [−1,41; 1,21] / −0,14 [−1,46; 1,24]; − MBR +1,24 [−0,65; 3,19] / +1,01 [−0,46; 2,64]; − greedy +9,91 / +7,42 (CI loại 0). Tức là BALANCE ngang Clip-F khi nhãn thưa, giống EmoS-MELD.

Lưu ý: chia nhóm dựa trên chính nhãn, nên đây là phân tích, không phải một benchmark mới. Thưa tính theo nhóm; các clip này vẫn có trung bình 3,4 từ.
