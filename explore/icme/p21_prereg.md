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

## 5. Power (pilot CPU; điền sau pilot, trước lượt chạy chính)

> **Amendment 1 (2026-12-03):** các số dưới đây tính bằng bộ lấy frame có lỗi (§7), nên **không hợp lệ**. Chúng được thay bằng §5b, tính lại bằng bộ lấy frame đã sửa trên cùng 4 actor pilot, trước khi chấm lượt chạy 2.

Pilot trên CPU (2026-12-02), V-JEPA 2 và VideoMAE thật, trên clip cường độ của 4 actor pilot (1001, 1023, 1045, 1067): 20 cặp (actor, cảm xúc). Không chạy đơn vị tiêm frame vì quá chậm trên CPU. Cả 6 actor trong `PILOT_ACTORS` vẫn bị loại khỏi kiểm định chính. Các cổng ở §4 đã commit (`da02857`) **trước** khi có bất kỳ kết quả pilot nào và **không đổi** sau pilot. Script: `p21_pilot_power.py` (chỉ đọc hàng pilot).

| Đại lượng | SD theo cặp | SD của trung bình theo actor (4 actor) | MDE (80% power, α = 0,05, 85 actor) | Nửa độ rộng CI dự kiến |
|---|---|---|---|---|
| C1: I (lớp cuối) | 1,07 | 0,36 (ước lượng từ SD theo cặp / √5: 0,48) | **0,11–0,15** | 0,08–0,10 |
| C2: Δ độ dốc | 1,23 | 0,48 (từ SD theo cặp / √5: 0,55) | **0,15–0,17** | 0,10–0,12 |

- Kịch bản bi quan (cận trên 95% của SD khi chỉ có 4 actor, χ² bậc tự do 3): MDE của I là 0,32, của Δ là 0,43.
- Thang đo để đối chiếu: ở lớp cuối, khoảng chênh L(LO) − L(HI) là −0,41 (VJ) và −0,38 (VM). MDE 0,11–0,15 tương ứng khoảng 30–40% khoảng chênh đó. Đây là mức phát hiện được nếu giả thuyết đúng ở cỡ vừa; hiệu ứng nhỏ hơn sẽ bị bỏ sót.
- Kiểm định chính có 85 actor CREMA-D, còn RAVDESS chỉ có 24 actor, nên MDE trên RAVDESS lớn hơn khoảng √(85/24) ≈ 1,9 lần nếu phương sai tương đương.
- **Mô tả, không dùng để quyết định** (4 actor, không đủ để kết luận): điểm ước lượng của I là −0,03 (SE khoảng 0,18–0,24) và của Δ là +0,02. Ở lớp cuối, L của VJ cao hơn VM ở cả hai mức (+0,92 ở LO, +0,95 ở HI). Nghĩa là trên pilot, so với VideoMAE, V-JEPA 2 nhạy với cảm xúc hơn chứ không kém (tính tương đối so với nhiễu), và không thấy dấu hiệu nó kém nhạy riêng với biểu cảm yếu. Khoảng chênh LO − HI tăng theo độ sâu ở cả hai encoder (VJ −0,20 → −0,41; VM −0,18 → −0,38).

## 5b. Power, tính lại sau amendment 1 (pilot CPU, bộ lấy frame đã sửa; điền trước khi chấm lượt chạy 2)

Cùng 4 actor pilot (1001, 1023, 1045, 1067), 20 cặp; V-JEPA 2 và VideoMAE thật; script `p21_pilot_power.py` (chỉ đọc hàng pilot). Cổng ở §4 không đổi.

| Đại lượng | SD theo cặp | SD của trung bình theo actor (4 actor) | MDE (80% power, α = 0,05, 85 actor) | Nửa độ rộng CI dự kiến |
|---|---|---|---|---|
| C1: I (lớp cuối) | 0,90 | 0,29 (từ SD theo cặp / √5: 0,40) | **0,09–0,12** | 0,06–0,09 |
| C2: Δ độ dốc | 1,31 | 0,38 (từ SD theo cặp / √5: 0,58) | **0,12–0,18** | 0,08–0,12 |

- Kịch bản bi quan (cận trên 95% của SD với 4 actor, χ² bậc tự do 3): MDE của I là 0,26, của Δ là 0,34.
- Thang đo: ở lớp cuối, khoảng chênh L(LO) − L(HI) là −0,45 (VJ) và −0,55 (VM); MDE 0,09–0,12 tương ứng khoảng 20–25% khoảng chênh đó.
- RAVDESS (24 actor): MDE lớn hơn khoảng 1,9 lần nếu phương sai tương đương.
- **Mô tả, không dùng để quyết định** (4 actor): I = +0,10 (trung bình theo actor −0,04; +0,37; +0,32; −0,24); Δ = +0,29. Cả hai **ngược hướng** giả thuyết. Ở lớp cuối, L của VJ cao hơn VM ở cả hai mức (+0,84 ở LO; +0,74 ở HI).

## 6. Giới hạn đã biết trước

1. **Cặp video không khớp data.** VideoMAE học trên K400, V-JEPA 2 học trên khoảng 1 triệu giờ video. Cặp ảnh I-JEPA/MAE chỉ kiểm được trục cường độ, không kiểm được trục thời lượng.
2. **CREMA-D và RAVDESS là cảm xúc diễn xuất.** "Yếu" ở đây là cường độ do đạo diễn yêu cầu, không phải vi biểu cảm tự nhiên. CASME II sẽ được thêm nếu kịp.
3. **Tiêm frame tạo ra điểm nối nhân tạo.** Điều kiện `ctl` có điểm nối tương tự nhưng không mang cảm xúc, nên kiểm soát phần này.
4. **Crop giữa** có thể cắt mất một phần khuôn mặt nếu clip có khung rộng (RAVDESS).
5. **Khoảng cách cosine của feature trung bình** chỉ là một cách đo độ nhạy. Probe ở C3 bổ sung góc nhìn có giám sát.

## 7. Amendment 1 (2026-12-03): lỗi lấy frame, lượt chạy 1 không hợp lệ

**Lỗi (của Claude).**
- Hàm `frames16` trong `p21_extract.py` gọi `decode(path, set(range(10**6)))`. Hàm `decode` (chung với P20) điền mọi chỉ số yêu cầu vượt quá cuối clip bằng frame cuối, nên `len(fr)` = 10^6.
- `frames16` lại dùng `n = len(fr)` để chọn 16 chỉ số đều. Vì vậy input thật của mọi model là [frame 0] + 15 × [frame cuối], chứ không phải 16 frame trải đều trên clip.
- Phạm vi ảnh hưởng: toàn bộ lượt chạy 1 trên Kaggle (C1, C1b, C2, C3) và pilot power ở §5.
- **P20 không bị ảnh hưởng:** P20 dùng số frame thật do `decode` trả về; trung vị 76 frame mỗi clip CREMA-D, đã kiểm trong output P20.

**Cách phát hiện.**
- Khi chấm lượt chạy 1, L trên CREMA-D ra ±∞ ở đúng một cặp (1047_FEA, mức LO): khoảng cách do nhiễu bằng 0 ở mọi encoder.
- Tải lại clip gốc thì thấy frame 0–6 và 62–75 là frame đen thuần. Với lỗi trên, cả 16 frame input đều là frame đen.
- Ở các clip khác, 15/16 frame input có độ sáng trung bình giống hệt nhau, khớp đúng với lỗi.

**Đã xem gì từ lượt chạy 1** (ghi để minh bạch; input sai nên không mang thông tin về giả thuyết):
- Bộ chấm chạy một lần, cho C1 FAIL, C1b NOT SUPPORTED, C2 FAIL, C3 FAIL.
- Trên RAVDESS (không có giá trị vô cực): I = +0,108 [0,003; 0,205]; Δ của C2 = +0,146 [0,032; 0,255].
- File: `p21_report_INVALID_run1_2026-12-03.md`.

**Thay đổi (cơ học, không đổi quy tắc quyết định ở §4, không đổi đơn vị hay đại lượng):**
1. `frames16` chọn 16 frame đều trên các frame thật của clip. Frame đen thuần (độ sáng trung bình < 2) bị bỏ trước khi chọn. Đây là lỗi data hiếm: 0/60 clip lấy mẫu ngẫu nhiên có frame đen; chỉ 1047_IEO_FEA_LO được biết là có.
2. Test hồi quy `tests/test_p21_frames.py`: video tổng hợp, mỗi frame mã hóa số thứ tự của nó, có frame đen ở đầu và cuối. Test yêu cầu 16 frame khác nhau, đúng thứ tự, trải hết clip và không có frame đen. Code cũ trượt test (16 frame đen). Notebook chạy test này trước mọi bước khác và dừng nếu trượt.
3. `p21_score.py` bỏ các hàng có L hoặc R không hữu hạn và báo số hàng bị bỏ.
4. Notebook ghi feature vào `feats_a1`, nên không bao giờ dùng lại feature của lượt chạy 1, kể cả khi output cũ được gắn làm input.
5. Power (§5b) tính lại bằng bộ lấy frame đã sửa, trước khi chấm lượt chạy 2.

Lượt chạy 2 dùng đúng notebook `21_p21_icme.ipynb` ở commit chứa amendment này. `p21_score.py` chạy **một lần** trên output của lượt chạy 2.
