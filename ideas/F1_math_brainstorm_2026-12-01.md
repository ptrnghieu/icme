# Bản chất toán học và xác suất của headroom trong OV-MER, và các hướng cải thiện (brainstorm 2026-12-01)

## 0. Sự thật làm thay đổi cách hiểu headroom [đã đọc lại 2410.01495, §2.2, Hình 2, Bảng 2]

- **GT của OV-MERD được sinh ra như sau:**
  1. Người kiểm tra manh mối âm thanh và hình qua hai vòng.
  2. GPT-3.5 gộp các manh mối thành một lời mô tả CLUE-Multi.
  3. LLM trích nhãn từ lời mô tả bằng hai nhánh ngôn ngữ (Anh, Trung).
  4. Gộp nhãn của hai nhánh, rồi người kiểm tra lại.
- Độ tương đồng giữa hai nhánh ngôn ngữ chỉ là 0,82 (Hình 2).
- **"Upper-Bound Performance" (Bảng 2):** chạy lại bước trích nhãn trên chính CLUE-Multi (lời mô tả đã sinh ra GT) chỉ cho **Fs 80,05 (nhánh Anh) / 85,16 (nhánh Trung)**.
- Lưu ý khi so sánh: số này đo trên OV-MERD (332 clip) với metric của bài năm 2024, không phải OV-MERD+ với metric của AffectGPT-RL. Chỉ dùng như số định hướng.

**Hệ quả:**
- Trần oracle 87–89 trong `explore/ovmer/t10_headroom_report_2026-12-01.md` đã nhìn thấy GT thực tế của từng clip, nên nó gộp cả phần ngẫu nhiên của chính quy trình tạo GT.
- Một bộ dự đoán chỉ dựa vào video, kể cả khi có lời mô tả hoàn hảo do người kiểm, chỉ đạt khoảng 80–85.
- Vậy **headroom thật chỉ khoảng 12–17 điểm**, không phải khoảng 20.

## 1. Mô hình hóa

**Ký hiệu:**
- x là clip. Y ⊆ V là tập nhãn GT, và là biến ngẫu nhiên khi biết x, vì sinh ra từ quy trình gán nhãn.
- Trên wheel w, ánh xạ nhóm g_w(·) cho tập nhóm G_w(Y).
- Metric:
  - P̄_w = (1/n) Σ_i |G_w(Ŷ_i) ∩ G_w(Y_i)| / |G_w(Ŷ_i)|; R̄_w tương tự, chia cho |G_w(Y_i)|.
  - EW-F = (1/5) Σ_w 2 P̄_w R̄_w / (P̄_w + R̄_w).
- Mô hình sinh N mẫu S_1..S_N ~ q(·|x).

**Phân rã khoảng cách từ bộ giải mã tới oracle:**

| Thành phần | Ý nghĩa | Bằng chứng hiện có |
|---|---|---|
| A. Ngẫu nhiên của quy trình GT (không sửa được) | Oracle nhìn thấy GT thực tế; Bayes-optimal theo p(Y|x) thì không | Trần CLUE-Multi 80–85 so với oracle 87–89 → A khoảng ≥ 4–9 điểm |
| B. Lệch giữa q và p (nhận thức, chất lượng lời mô tả) | Model mô tả clip kém hơn manh mối do người kiểm | GREEDY khoảng 60 so với CLUE-Multi 80–85 trên cùng bước trích |
| C. Sai số ước lượng do N hữu hạn | 16 mẫu ước lượng q | N 32 so với 16: +0,8 (dev, S0) |
| D. Luật quyết định chưa tối ưu | Greedy, xấp xỉ | Greedy khớp vét cạn ở 97% clip (P17); ngưỡng nhóm chung bằng CONSTRUCT-U2m3; mọi tín hiệu thêm vào chỉ +0,005 AUROC |

**Kết luận phân rã [Đánh giá]:** C và D gần như đã hết dư địa. A không sửa được. **Phần còn lại là B**, khoảng 12–17 điểm. Chất lượng mô tả của MLLM là chỗ cần cải thiện, khớp với điều HyDRA tự thừa nhận ở Phụ lục G.

## 2. Các hướng theo bản chất xác suất

### H1. Luật quyết định khớp với quá trình sinh GT ("protocol-matched Bayes")
- GT = hợp của m lần trích từ m nhánh. Nếu mỗi nhánh đưa nhóm g vào với xác suất π_g(x), thì P(g ∈ Y | x) = 1 − (1 − π_g)^m.
- Bộ giải mã tối ưu phải dùng xác suất biên **sau khi đã qua phép hợp**, không phải π_g. U2m (reference là hợp của m mẫu) là xấp xỉ Monte Carlo đúng của điều này.
- Đây là cách đóng khung có cơ sở cho U2: **mô hình hóa tường minh quy trình tạo nhãn**, chứ không chỉ tune độ dày.
- Bằng chứng hiện có: OV-MERD+ U2m2 (m = 2 theo quy trình) đạt 68,86, cao nhất trong các dòng tầng 7 nhưng không có ý nghĩa thống kê.
- Novelty chưa kiểm tra theo §4.2.

### H2. Quyết định cho metric tỉ số trung bình trên corpus
- EW-F là F của các trung bình, nên quyết định ở các clip bị ràng buộc với nhau.
- Tại điểm tối ưu, có thể tuyến tính hóa: max Σ_i [a·E P_i + b·E R_i], với a = R̄² / (P̄ + R̄)² và b = P̄² / (P̄ + R̄)², giải theo điểm bất động.
- Đây là U1. Trên dev, U1 − U0 = +1,10 [+0,59; +1,65]. Chưa có dòng U1 trên test.
- Có thể ghép với H1 thành một luật duy nhất (U1 trên xác suất biên sau phép hợp).

### H3. Giảm sai lệch B bằng cách sinh mẫu giống quy trình tạo GT hơn
- GT đến từ manh mối riêng từng modality, rồi gộp, rồi trích nhãn hai ngôn ngữ.
- Có thể sinh theo cùng cấu trúc: manh mối hình, manh mối tiếng, phụ đề → gộp → trích nhãn Anh và Trung → hợp.
- **Đã có:** baseline CLUE-MLLM của chính OV-MER làm phần manh mối riêng từng modality rồi gộp. Phần trích hai ngôn ngữ rồi hợp thì em chưa thấy ai làm lúc suy luận. Chưa kiểm tra novelty.

### H4. Ước lượng trần thực tế (A) để báo cáo trung thực
- Nếu ước lượng được A trên OV-MERD+, bài có thêm một kết quả phân tích: "headroom thật là X, phương pháp đóng được Y%".
- Đây là phân tích, không phải phương pháp. Theo C3, nó chỉ là phần phụ.

### Đã loại hoặc không ưu tiên (kèm lý do)
- **Hiệu chỉnh theo nhóm:** không chuyển được giữa các tập (tầng 10).
- **Thêm tín hiệu thống kê hay tín hiệu từ lời mô tả:** chỉ +0,005 AUROC.
- **Dừng sớm theo từng clip:** chỉ tiết kiệm 10–22%.
- **Gộp đa model hoặc đa modality:** đã có MultiMER và EmoRouter.

## 3. Phép thử rẻ đề xuất (chưa chạy)

1. **H1 + H2 trên dev, chỉ CPU.**
   - Dev MER2025-FG: GT gộp dự đoán của các đội đứng đầu, vòng 1 lấy hợp (2504.19423 §3.1). m của tập này cần đọc lại cho chính xác.
   - So: U0, U1, U2m (m theo quy trình), U1 kết hợp U2m.
2. **H3, một session Kaggle trên dev:** sinh manh mối riêng từng modality cộng trích nhãn hai ngôn ngữ, so với 16 mẫu S2 ở cùng chi phí.

## 4. Quyết định của user (2026-12-01)

- **H1 và H3 bị loại:** mô hình hóa quy trình tạo nhãn không thực tế và khó áp dụng sang dataset khác (trượt C2; reviewer sẽ xem là khớp theo cách xây benchmark). Claude đồng ý.
- **H2 không thuộc loại này:** nó chỉ phụ thuộc vào định nghĩa của metric EW-F, mà mọi benchmark OV-MER đều dùng. Nhưng lợi ích chỉ +1,10 trên dev, chưa có số trên test, nên không đủ làm đóng góp chính.
