# P20: đăng ký trước. Tín hiệu dự đoán của V-JEPA 2 so với bất đồng của người (Q-a) và điểm đổi cảm xúc (Q-b), 2026-12-02

**Trạng thái:** đăng ký trước. Commit cùng `p20_probe.py`, `p20_score.py` và notebook `20_p20_vjepa.ipynb`, trước khi có output của model thật. Các số ở §5 chỉ tính từ hình ảnh (hiệu chỉnh ngưỡng cắt cảnh), từ nhãn người, hoặc từ output giả lập.

**Bối cảnh:** `ideas/jepa_check_2026-12-02.md` (vòng 4–5). User đề xuất khai thác JEPA và đặt tiêu chí: JEPA phải cho thấy một hành vi mà mô hình tái tạo (MAE) hay đối sánh (CLIP) không có. P20 kiểm hai hành vi như vậy, mỗi hành vi có cổng riêng. Đây là premise test, chưa phải phương pháp.

- **Q-a:** độ phân tán của predictor V-JEPA 2 (phương sai các dự đoán cho cùng một khối đích khi đổi ngữ cảnh) có bám theo chỗ người chấm bất đồng không?
- **Q-b:** sai số dự đoán tương lai của V-JEPA 2 có tăng ở chỗ cảm xúc do người chấm thay đổi không? Đóng khung là **phát hiện đồng thời**, không phải dự báo.

## 1. Đơn vị và nhãn người (dùng lại đúng các đơn vị của P19, `p19_data.py`)

| Câu hỏi | Đơn vị | n | Nhãn người |
|---|---|---|---|
| Q-a | Đoạn 5 giây của VEATIC (bỏ đoạn đầu mỗi video) | 1.089 / 83 video | SD giữa người chấm của V và A |
| Q-a | Clip AFFEC (stimulus CREMA-D) | 88 | SD của perceived V và A |
| Q-a | Clip CREMA-D (mẫu 2.000, seed 0) | 2.000 | entropy chuẩn hóa của phiếu AV |
| Q-b | Ranh giới giữa hai đoạn VEATIC liên tiếp (s ≥ 1) | 1.006 / 83 video | Δ = √(ΔV² + ΔA²) của rating trung bình |

## 2. Model và tín hiệu (định nghĩa đầy đủ trong docstring của `p20_probe.py`)

- **Bộ model, đều đông cứng, fp16 trên T4:**
  - V-JEPA 2 ViT-L: encoder ngữ cảnh, target encoder và predictor, lấy từ checkpoint `vitl.pt` của repo chính thức, commit `204698b`, MIT.
  - VideoMAE ViT-L, bản pretrain có decoder (`MCG-NJU/videomae-large`, CC-BY-NC-4.0): đối chứng tái tạo pixel.
  - CLIP ViT-L/14 theo từng frame: đối chứng tĩnh.
  - Cả ba đều nhận cùng 16 frame.
- **Q-a:** K = 8 mặt nạ ngữ cảnh, mỗi mặt nạ là một nửa ngẫu nhiên các token ngoài khối đích (seed k, giống nhau cho mọi đơn vị). Khối đích là vị trí thời gian 3–4.
  - `D_jepa`: phương sai qua k của output predictor.
  - `D_mae`: cùng thủ tục, áp cho pixel tái tạo của VideoMAE.
  - Đối chứng: `motion` (chênh lệch giữa các frame) và `clip_var` (biến thiên embedding CLIP).
- **Q-b:** 16 frame quanh ranh giới, nửa trước thuộc đoạn s, nửa sau thuộc đoạn s+1.
  - `e_jepa`: sai số L1 khi dự đoán nửa sau từ nửa trước.
  - `e_mae`: loss tái tạo nửa sau.
  - Đối chứng: `motion` và `clip_diff`.
  - Cắt cảnh: lấy khoảng cách histogram lớn nhất giữa hai frame gốc liên tiếp trong cửa sổ; nếu lớn hơn 0,1 thì đánh dấu là có cắt cảnh (`cut`).

## 3. Thống kê

Spearman giữa tín hiệu và đại lượng của người, CI 95% theo cluster bootstrap (B = 2000, seed 0; cluster là video VEATIC, với AFFEC và CREMA-D là từng đơn vị). Hiệu giữa hai tín hiệu dùng cùng mẫu bootstrap (paired). Ceiling của Q-a lấy từ độ tin cậy split-half của người như P19.

## 4. Quy tắc quyết định (chỉ hai cổng này là quyết định)

**Q-a PASS** khi có ít nhất 2 trong 3 nhóm (VEATIC, AFFEC-perceived, CREMA-D) có một task thỏa cả hai điều kiện:
- cận dưới CI của ρ(`D_jepa`, độ phân tán của người) > 0,15;
- với cả ba đối chứng (`D_mae`, `motion`, `clip_var`), cận dưới CI của hiệu ρ_J − ρ_đối chứng > 0.

**Q-b PASS** khi, trên mẫu chính (các ranh giới không có cắt cảnh):
- cận dưới CI của ρ(`e_jepa`, Δ) > 0,10;
- với cả ba đối chứng (`e_mae`, `motion`, `clip_diff`), cận dưới CI của hiệu > 0.

Các phần sau chỉ để mô tả: mọi ranh giới kể cả có cắt cảnh, ΔV và ΔA riêng, lệch một đoạn (bù độ trễ phản ứng của người chấm), partial Spearman theo motion và theo độ cực đoan.

**Hệ quả đã định trước**

| Kết quả | Việc làm tiếp |
|---|---|
| Q-a PASS | Phiên ý tưởng phương pháp: head phân phối diễn giải dựng trên độ phân tán latent (theme track). Kiểm novelty đầy đủ |
| Q-b PASS | Tìm một bộ rating liên tục thứ hai (C2) trước khi đầu tư; nếu không có thì không dựng phương pháp |
| Cả hai NOT PASS | Đóng hướng JEPA. Không thử biến thể dựa trên cùng giả định (§4.6) |

## 5. Hiệu chỉnh, power, kiểm thử (trước khi có output model)

- **Ngưỡng cắt cảnh 0,1, hiệu chỉnh không dùng nhãn.** Kéo riêng video VEATIC 0 và 5 khỏi `VEATIC.zip` bằng HTTP range.
  - Khoảng cách giữa các frame thường: median 0,005–0,008, p99 0,021.
  - 8 đỉnh lớn nhất nằm trong khoảng 0,23–0,35. Ba đỉnh thấp nhất đã xem bằng mắt (`scratchpad/veatic_one/cuts.jpg`), cả ba đều là cắt cảnh thật.
  - Ngưỡng 0,4 dự kiến ban đầu sẽ bỏ sót toàn bộ cắt cảnh, nên đã sửa trước khi đăng ký.
- **Power,** từ lượt chấm giả lập trên đúng các đơn vị thật:
  - Nửa độ rộng CI của ρ khi ρ ≈ 0: VEATIC khoảng 0,06, CREMA-D 0,044, AFFEC 0,21.
  - AFFEC chỉ qua được cổng 0,15 nếu ρ̂ ≳ 0,36, đây là giới hạn đã biết.
  - Q-b: số ranh giới không cắt cảnh phụ thuộc mật độ cắt cảnh (hai video mẫu có 4 và khoảng 7 cắt cảnh trên 58 s và 103 s). Với khoảng 700 ranh giới trong 82 video, nửa độ rộng CI khoảng 0,08.
- **Kiểm thử bộ chấm** trên nhãn người thật với output giả lập:

| Kịch bản | Q-a | Q-b |
|---|---|---|
| Ngẫu nhiên | NOT PASS | NOT PASS |
| JEPA bám tín hiệu người | PASS | PASS |
| JEPA chỉ là motion (motion tương quan với người) | NOT PASS | NOT PASS |

- **Kiểm thử probe trên CPU:** model tiny ngẫu nhiên dựng từ chính mã V-JEPA 2, VideoMAE/CLIP tiny, video VEATIC giả có cắt cảnh, hai clip CREMA-D thật. Đã kiểm:
  - 22 đơn vị Q-a và 18 ranh giới Q-b chạy không lỗi;
  - phát hiện đúng điểm cắt cảnh ở giây 30;
  - chạy tiếp (resume) theo từng job.

## 6. Giới hạn đã biết trước

1. **Nhân vật mục tiêu.** Tín hiệu của JEPA ở mức toàn cảnh (crop vuông giữa khung), còn người chấm VEATIC theo dõi một nhân vật cụ thể, và nhân vật đó có thể nằm ngoài vùng crop.
2. **Bất định của tín hiệu khác bất định diễn giải.** Q-a kiểm chính khoảng cách này. Nếu NOT PASS thì đó là kết quả có nghĩa, không phải lỗi.
3. **Độ trễ của người chấm.** Người chấm liên tục có độ trễ phản ứng. Mẫu chính không dịch thời gian; mẫu lệch một đoạn chỉ để mô tả.
4. **Dữ liệu và model.** CREMA-D và AFFEC là cảm xúc diễn xuất, và model chỉ thấy hình, trong khi phiếu là AV. Chỉ một model JEPA (ViT-L), không có bản 2.1 hay cỡ lớn hơn.
5. **Độ phân tán của predictor tất định.** Độ phân tán chỉ đến từ việc đổi ngữ cảnh, không từ biến tiềm ẩn.

## 7. Thực thi

Notebook `explore/acl/20_p20_vjepa.ipynb` (Kaggle, 2 × T4, Internet On):
1. Chạy lại `p19_data.py` (idempotent).
2. Tải `vitl.pt` (5,13 GB) và clone repo vjepa2 ở commit `204698b`.
3. Chạy probe trên 2 GPU.
4. Ước lượng 2–3 giờ.

Claude chạy `python -I p20_score.py human.jsonl 'p20_gpu*.jsonl' p20_report.md` **đúng một lần**.
