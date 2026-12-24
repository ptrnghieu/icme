# Lập luận chọn λ = 1: bản chốt (2026-12-24)

Kiểm lại từ đầu theo câu hỏi của user. Script: `explore/ovmer/v86_rate_argument_math.py` (vét cạn), `v86b_rate_argument_data.py` (nhãn người, 15 lượt), `v86c_unknown_density.py` (không nhãn người). **Bài chưa sửa theo bản này.**

## Chuỗi lập luận
| Bước | Nội dung | Loại bằng chứng |
|---|---|---|
| 1 | λ đúng = (P/R)², chung cho mọi clip (Mệnh đề 1) | Chứng minh; 0 vi phạm trên 12.000 bài toán vét cạn |
| 2 | Với mọi nhãn và mọi cặp dự đoán: F' − F ≤ (A' − A) + (P − R)²/(2(P + R)), A = (P + R)/2 | Chứng minh một dòng (trung bình điều hòa ≤ trung bình cộng), không cần giả định; 0 vi phạm. Số hạng thứ hai là tất cả những gì **trọng số bằng nhau** có thể làm mất: **0,03–0,28 điểm EW-F đo với nhãn người**, 15/15 lượt |
| 3 | λ > 1 thắng nhờ bù cho việc câu trả lời nhắc thiếu, không phải vì trọng số bằng nhau sai | Với thước đo (P + R)/2, nơi trọng số bằng nhau đúng theo định nghĩa, λ tốt nhất vẫn > 1 ở 15/15 lượt (1,27 trở lên) |
| 4 | Cần bù bao nhiêu phụ thuộc mật độ nhãn, và mật độ không biết được nếu không có nhãn | Nhãn dựng từ câu trả lời, không dùng nhãn người: 1,25 kém λ = 1 khoảng 1,0 điểm khi nhãn thưa, hơn 1,3–1,6 khi nhãn dày. λ cố định có mức mất lớn nhất nhỏ nhất là 0,9–1,25 tùy khoảng mật độ được xét; **đúng bằng 1 khi nhãn chứa bằng một đến hai câu trả lời** |

## Lỗ hổng của cách nói cũ
Mệnh đề 2(b) (λ = 1 có bảo đảm tốt nhất khi tỉ số lệch hai phía như nhau) đúng, nhưng **không tự dẫn tới λ = 1 cho nhãn người**: nó giả định tần suất trong câu trả lời khớp với nhãn. Nếu khớp thật thì tỉ số đo được ngay từ câu trả lời (0,80–0,91, luôn dưới 1) và công thức cho λ = 0,76–0,87. Nhãn dày hoặc thưa hơn câu trả lời nghĩa là tần suất không khớp, tức nằm ngoài giả định.

## Được viết / không được viết
- Được: "equal weights can cost at most 0.3 points of EW-F on the three benchmarks"; "rates above one compensate for understated support"; "without labels, the direction of the correction is unknown".
- Không: "λ = 1 là tối ưu", "safest", "Mệnh đề 2 cho λ = 1 khi không biết mật độ".

## Đề xuất cho bài
- §3.4: thay Mệnh đề 2 bằng bất đẳng thức ở bước 2 (ngắn hơn, đúng cho cả nhãn người); 2(b) xuống phụ lục.
- §5.4: bước 3 rồi bước 4, kèm một bảng nhỏ ở phụ lục cho các khoảng mật độ.
