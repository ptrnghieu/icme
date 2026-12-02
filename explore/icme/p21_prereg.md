# P21 (ICME 2027): đăng ký trước. Dự đoán trong không gian ẩn có bỏ mất tín hiệu cảm xúc yếu và thoáng qua không? (2026-12-03)

**Trạng thái:** đăng ký trước. Commit cùng `p21_units.py`, `p21_extract.py`, `p21_dist.py`, `p21_probe.py`, `p21_score.py` và notebook `21_p21_icme.ipynb`, **trước lượt chạy chính**.
- Pilot trên CPU dùng 6 actor CREMA-D (`PILOT_ACTORS`) để ước lượng phương sai (§5).
- 6 actor này bị **loại khỏi mọi phép kiểm định chính**.

**Bối cảnh:** `ideas/surface_detail_diag_2026-12-02.md`. Venue ICME 2027, hạn 30/12/2026, 6 trang. Ba đóng góp user đã chốt:
- **C1** phát hiện;
- **C2** cơ chế theo độ sâu;
- **C3** cách sửa không cần huấn luyện.

**Giả thuyết và nguồn gốc:**
- Theo Littwin et al. (NeurIPS 2024), mục tiêu JEPA ưu tiên feature dự đoán được giữa các phần của input (hệ số hồi quy ρ cao), còn MAE ưu tiên feature có phương sai lớn (λ). Thiên kiến của JEPA tăng theo độ sâu.
- Biểu cảm yếu hoặc thoáng qua vừa có phương sai thấp vừa khó dự đoán từ các frame xung quanh.
- Vì vậy, khi so với MAE trong điều kiện khớp, JEPA được dự đoán sẽ **kém nhạy với chúng hơn, tương đối so với độ nhạy với nhiễu bề mặt**.
- Bài ACII 2025 (V-JEPA cho FER) chỉ kiểm trên biểu cảm lớn và không có đối chứng khớp.

## 1. Data và đơn vị (`p21_units.py`)

| Bộ | Đơn vị | Số lượng | Dùng cho |
|---|---|---|---|
| CREMA-D, câu IEO | 91 actor × {ANG, DIS, FEA, HAP, SAD} × {LO, MD, HI}, cộng IEO_NEU_XX mỗi actor | 1.365 + 91 clip; 455 cặp (actor, cảm xúc) | C1, C2, C3 |
| CREMA-D, tiêm frame | Clip nền IEO_NEU_XX. Thay các frame đầu vào [s, s+k) bằng frame cùng vị trí của IEO_<emo>_HI (điều kiện `emo`), hoặc của DFA_NEU_XX cùng actor (điều kiện `ctl`). k ∈ {2, 4, 8, 16} | 91 × (5 + 1) × 4 = 2.184 | C1b |
| RAVDESS, video-only speech | 24 actor, thường và mạnh; trung tính tham chiếu cùng câu và cùng lần lặp | 1.440 clip; 672 cặp | C1 (lặp lại), C3 |

Với CREMA-D, mỗi frame đầu vào ứng với khoảng 0,15 giây (16 frame lấy đều trên clip 2–2,8 giây), nên k = 2 tương đương khoảng 0,3 giây.

## 2. Encoder và đại lượng (`p21_extract.py`, `p21_dist.py`)

- **Cặp video, đại lượng chính:**
  - V-JEPA 2 ViT-L (`facebook/vjepa2-vitl-fpc64-256`, MIT);
  - VideoMAE ViT-L (`MCG-NJU/videomae-large`, K400).
- **Cặp ảnh khớp data và kiến trúc (kiểm quy nguyên nhân):**
  - I-JEPA ViT-H/14 và MAE ViT-H/14, cả hai pretrain trên ImageNet-1K.
  - Checkpoint I-JEPA trên HF được chuyển từ `IN1K-vit.h.14-300e.pth.tar["encoder"]`, theo `convert_ijepa_to_hf.py` của transformers. Model card ghi "fine-tuned", nhưng đó là bản pretrain.
  - Hai model khác nhau về số epoch: 300 so với 1.600.
- **Đối chứng tĩnh:** CLIP ViT-L/14.
- **Feature:** trung bình token ở 6 lớp chia đều theo độ sâu (1/6 … 6/6), qua LayerNorm cuối của từng model.
- **Nhiễu:** độ sáng ×0,8 và ×1,2, dịch ngang 16 px, phóng 92%.
- **Đại lượng cho mỗi cặp, mỗi encoder, mỗi lớp:** L = log(s / n).
  - s = khoảng cách cosine giữa clip cảm xúc và clip trung tính tham chiếu;
  - n = khoảng cách trung bình khi chỉ thêm nhiễu bề mặt vào clip cảm xúc.
  - L là độ nhạy với cảm xúc, tính tương đối so với độ nhạy với nhiễu, nên không phụ thuộc thang đo riêng của từng encoder.

## 3. Thống kê

Khoảng tin cậy 95% bằng cluster bootstrap theo actor (B = 2000, seed 0). Mọi kiểm định loại 6 actor pilot.

## 4. Quy tắc quyết định

| Đóng góp | Đại lượng | PASS |
|---|---|---|
| **C1** (chính) | I = trung bình theo cặp của [L_VJ(yếu) − L_VM(yếu)] − [L_VJ(mạnh) − L_VM(mạnh)], lớp cuối | Cận trên CI < 0 trên **cả** CREMA-D (LO/HI) **và** RAVDESS (thường/mạnh). Chỉ CREMA-D đạt thì là **PARTIAL**. Còn lại **FAIL** |
| C1, quy nguyên nhân | Cùng I với cặp IJ − MH trên CREMA-D | Báo cáo "cùng dấu" hay không. Nếu C1 PASS nhưng cặp ảnh ngược dấu, bài **không** được quy hiệu ứng cho mục tiêu học |
| **C1b** (thời lượng) | R_k = log(s_emo,k / s_ctl,k); I_dur = [R_VJ(2) − R_VM(2)] − [R_VJ(16) − R_VM(16)] | Cận trên CI < 0 → SUPPORTED |
| **C2** (độ sâu) | Với mỗi cặp: gap(l) = L(yếu, l) − L(mạnh, l); độ dốc OLS theo độ sâu tương đối; Δ = độ dốc_VJ − độ dốc_VM | Cận trên CI < 0 trên CREMA-D |
| **C3** (sửa) | Độ chính xác của probe VJ: `sel` − `last` ở clip yếu, và ở clip mạnh | Trên **cả hai** bộ: cận dưới CI ở mức yếu > 0 **và** cận dưới CI ở mức mạnh > −1 điểm. Một bộ đạt là PARTIAL |

**Biến thể của C3** (`p21_probe.py`):
- `last` = chỉ lớp cuối.
- `sel` = lớp cuối + lớp l*, trong đó l* là lớp có L trung bình cao nhất ở mức yếu, tính **chỉ trên các actor của fold huấn luyện**. Bước chọn dùng metadata cường độ, không dùng nhãn hay độ chính xác của tập test.
- `rand` = lớp cuối + một lớp cố định chọn ngẫu nhiên (ablation).
- Probe giống nhau cho cả hai encoder; 5 fold độc lập actor; 3 seed.

**Hệ quả đã định trước:**

| Kết quả | Hành động |
|---|---|
| C1 PASS | Viết bài ICME với C1 + C2 + C3 theo kết quả |
| C1 PARTIAL | Viết với claim giới hạn ở CREMA-D; thêm CASME II nếu được duyệt trước 13/12 |
| C1 FAIL | Không có bài "JEPA bỏ mất tín hiệu". Cân nhắc dạng còn lại: kết quả ngược của một lo ngại phổ biến, với cặp ảnh khớp làm bằng chứng. Quyết vào cổng 13/12, cùng user |

## 5. Power (từ pilot CPU trên 6 actor; điền trước khi commit)

**Đang chạy.** Pilot trên CPU dùng V-JEPA 2 và VideoMAE thật, trên clip cường độ của 4 actor pilot (1001, 1023, 1045, 1067); không chạy đơn vị tiêm frame, vì quá chậm trên CPU. Cả 6 actor trong `PILOT_ACTORS` vẫn bị loại khỏi kiểm định chính. Các cổng ở §4 được commit **trước** khi có bất kỳ kết quả pilot nào. Phần này sẽ được điền bằng: SD giữa các actor của I (C1), MDE cho 85 actor, và nửa độ rộng CI dự kiến.

## 6. Giới hạn đã biết trước

1. **Cặp video không khớp data.** VideoMAE học trên K400, V-JEPA 2 học trên khoảng 1 triệu giờ video. Cặp ảnh I-JEPA/MAE chỉ kiểm được trục cường độ, không kiểm được trục thời lượng.
2. **CREMA-D và RAVDESS là cảm xúc diễn xuất.** "Yếu" ở đây là cường độ do đạo diễn yêu cầu, không phải vi biểu cảm tự nhiên. CASME II sẽ được thêm nếu kịp.
3. **Tiêm frame tạo ra điểm nối nhân tạo.** Điều kiện `ctl` có điểm nối tương tự nhưng không mang cảm xúc, nên kiểm soát phần này.
4. **Crop giữa** có thể cắt mất một phần khuôn mặt nếu clip có khung rộng (RAVDESS).
5. **Khoảng cách cosine của feature trung bình** chỉ là một cách đo độ nhạy. Probe ở C3 bổ sung góc nhìn có giám sát.
