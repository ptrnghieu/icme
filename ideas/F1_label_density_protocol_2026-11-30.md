# Độ dày nhãn GT theo quy trình gán nhãn (2026-11-30)

**Mục đích:** tìm cách chọn m của U2 (hợp của m mẫu) mà **không dùng nhãn của tập đích**. Ý tưởng là suy m từ quy trình tạo GT đã công bố của từng tập.

## Sự thật đã xác minh (đọc full text)

| Tập | Quy trình tạo GT | Nguồn | Nhãn/clip |
|---|---|---|---|
| **OV-MERD** (332 clip, phần gốc của OV-MERD+) | GPT-3.5 rút nhãn từ CLUE-Multi ở **hai nhánh ngôn ngữ** (tiếng Trung rồi dịch; tiếng Anh). Nhãn hai nhánh được **gộp (merge)** rồi kiểm tra thủ công qua 2 vòng, mỗi vòng 4 người; vòng 2 nhận phần đã gộp từ 4 người của vòng 1 | OV-MER, arXiv 2410.01495: §2.2, Hình 2, Phụ lục L | 3,84 (OV-MERD+, đo ngày 24/11) |
| **OV-MERD+** (532 clip) | "Extended version" của OV-MERD. **Không mô tả** quy trình gán nhãn cho 200 clip thêm | AffectGPT, arXiv 2501.16566, Phụ lục J | 3,84 |
| **MER2025-FG** (dev) | Nhãn ứng viên = **gộp dự đoán của các đội đứng đầu**. Vòng 1 giữ **mọi nhãn ít nhất một người chọn**; vòng 2 giữ nhãn được ≥ 2 người xác nhận | MER 2025, arXiv 2504.19423, §3.1 | 6,23 |
| Test MER2026 (tham khảo) | Cùng quy trình: gộp dự đoán của các đội đứng đầu; vòng 1 hợp, vòng 2 đa số trong 3 người | MER 2026, arXiv 2604.19417, §3.1 | — |
| **EmoS-MELD** | Nhãn GoEmotions có tỉ lệ người gán ≥ 50%, theo lựa chọn của ta trên soft label của EmoS (bỏ *neutral* và *unsure*) | `explore/ovmer/p17_prepare.py`, `emos_meld()` | 1,34 |

## Đánh giá

- **Độ dày GT đi theo số nguồn được gộp:**
  - MER2025-FG: gộp nhiều hệ thống, rồi giữ hợp ở vòng 1 → dày nhất;
  - OV-MERD: gộp 2 nhánh → vừa;
  - EmoS-MELD: đa số → thưa.

  Điều này khớp với kết quả tầng 3: trên MER2025-FG, điểm tăng theo m (U0 < U2m2 < U2m3).
- **Một quy tắc chọn m không dùng nhãn:** m = số nguồn nhãn độc lập được gộp trong quy trình tạo GT.
  - OV-MERD: m = 2 (hai nhánh ngôn ngữ);
  - EmoS-MELD: m = 1 (đa số, tức U0);
  - MER2025-FG: số đội được gộp không được nêu trong bài, nên không suy được m. Trên dev, m = 3 được chọn theo dữ liệu.
- **Giới hạn:**
  1. Với OV-MERD+, quy trình chỉ được mô tả cho 332/532 clip.
  2. Reviewer có thể coi việc đọc quy trình gán nhãn để chọn m là một dạng chỉnh theo từng tập. Điểm khác với tune là quy tắc này không nhìn nhãn và được đóng băng trước khi chấm test.
  3. Lưới chỉ có m ∈ {1, 2, 3}.
- **Đề xuất cho tầng 7** (chờ user đồng ý; nếu đồng ý phải đóng băng trước khi chấm test): thêm **dòng thứ ba "U2, m theo quy trình"**. Cụ thể: OV-MERD+ dùng m = 2; EmoS-MELD dùng m = 1, trùng với dòng U0. Dòng này đi cùng hai dòng đã đăng ký (U2m3 và U0).
