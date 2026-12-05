# F1 / CONSTRUCT: kế hoạch thực nghiệm tune cấu hình (Kaggle, Omni-3B), 2026-11-28

**Mục tiêu.** Với từng thành phần của pipeline, đo xem thay đổi nào làm EW-F tăng, thay đổi nào làm giảm, rồi chốt một cấu hình duy nhất. Cấu hình đó sau đó được kiểm tra chuyển giao sang 7B và chấm OV-MERD+ **đúng một lần**.

**Nguyên tắc** (theo CLAUDE.md §4.6 và §5):
- Tune chỉ trên dev **MER2025-FG** (1.000 clip, không trùng clip nào với OV-MERD+).
- Không chạm vào OV-MERD+ và EmoS-MELD-fresh cho tới bước cuối.
- Quy tắc quyết định được viết vào script chấm và commit **trước** khi có kết quả của tầng tương ứng.
- Mỗi biến thể ghi kèm cơ chế dự kiến và thống kê không dùng nhãn để kiểm tra cơ chế đó.

---

## 0. Trả lời hai câu hỏi về thiết kế hiện tại

**Vì sao 17 lần sinh.** 17 = 1 greedy + 16 mẫu. Mẫu greedy chỉ phục vụ **dòng baseline GREEDY**, tức mô hình zero-shot chạy theo đúng cách benchmark chạy.

[Sự thật, đo ngày 28/11 trên 532 clip OV-MERD+, không dùng nhãn] Mẫu greedy **không ảnh hưởng gì** tới CONSTRUCT:
- bỏ greedy khỏi đầu vào thì tập chọn đổi ở **0/532** clip;
- không clip nào có nhãn chỉ xuất hiện trong mẫu greedy;
- không clip nào phải dùng đến nhánh dự phòng.

→ Trong các lần chạy tune, chỉ sinh greedy **một lần** (ở cấu hình tham chiếu S0) để có dòng baseline. Các cấu hình khác bỏ greedy.

**Một hay nhiều lượt gọi model.** [Sự thật, `p17_describe.py` dòng 94–106] Mỗi clip có 3 lượt `generate`:
1. **Lượt 1 (greedy):** `do_sample = False`. Phải tách riêng vì khác chế độ giải mã.
2. **Lượt 2 và 3:** mỗi lượt sinh `num_return_sequences = 8` (`CHUNK = 8`). Khi hết bộ nhớ thì tự chia đôi.

Lý do gom 8 chuỗi vào một lượt:
- phần prefill đa phương thức (khoảng 1.634 token; bộ mã hóa hình và tiếng chạy một lần) được dùng chung cho cả 8 chuỗi;
- 8 chuỗi được giải mã song song trong một batch.

Tách thành 2 lượt × 8 vì bộ nhớ KV cache: 16 chuỗi × (1.634 + 512) token trên A100 40 GB.

So với các mô hình chỉ sinh 1 lần, chi phí thêm chủ yếu nằm ở phần giải mã, không ở prefill.

[Đánh giá] Có thể giảm còn 1 lần prefill bằng cách tính KV cache của prompt một lần rồi dùng lại cho mọi lượt. Đây là tối ưu kỹ thuật, không đổi kết quả.

---

## 1. Các nút cần tune (theo bản đồ bottleneck `ideas/F1_pipeline_bottlenecks_2026-11-28.md`)

| Tầng | Nút | Biến thể | Bottleneck nhắm tới | Cơ chế dự kiến (kiểm bằng thống kê không dùng nhãn) |
|---|---|---|---|---|
| **S** (sinh, đắt) | Cách lấy mẫu | **S0** T = 1,0, top_p = 0,95, top_k = 50 (đúng như P17 đã chạy: transformers tự điền top_k = 50) · **S1** T = 0,7, top_p = 0,95, top_k = 50 · **S2** T = 1,0, min_p = 0,05, top_k = 0, top_p = 1 · **S3** T = 1,0, epsilon_cutoff = 3e-4, top_k = 0, top_p = 1 | B2 (21,1% mẫu thoái hóa ở 7B) | Giảm tỉ lệ chạy hết 512 token, giảm mẫu rỗng và mẫu chỉ có từ ngoài từ vựng; không làm sập độ đa dạng (độ khớp giữa các mẫu không được tăng lên gần 1) |
| S | Stop string ("Human:", "User:", …) | Bật cho mọi cấu hình | B3 | **Không phải nút tune:** phần văn bản trước lượt bịa có cùng phân phối, nên chỉ tiết kiệm token. Kiểm tra: tỉ lệ lượt bịa sau khi cắt bằng 0 |
| S | max_new_tokens | 256 / 384 / 512 | Chi phí | **Giả lập chính xác** bằng cách cắt hậu kỳ mô tả 512 token (cùng phân phối tiền tố), nên không cần chạy thêm |
| S | Số mẫu N | 4 / 8 / 16 / 32 | D3 | Chỉ S0 sinh 32 mẫu; các N nhỏ hơn lấy bằng tập con. Đường cong EW-F theo N |
| **X** (trích, vừa) | Cách giải mã của extractor | **X0** chính thức (T = 0,7, 1 lần) · **X1** greedy · **X2** trích K = 4 lần, mỗi lần làm một reference có trọng số 1/4 | C1 (20,6% nhiễu) | X1 và X2 giảm nhiễu riêng của extractor: độ khớp giữa hai lần trích tiến gần 1 (X1), hoặc giảm phương sai (X2) |
| X | Ánh xạ từ ngoài từ vựng | **O0** tắt · **O1** bật: bảng ánh xạ từ ngoài từ vựng sang từ trong từ vựng gần nghĩa nhất, dựng tự động (embedding e5 và ngưỡng cosine) chỉ từ danh sách từ, **không dùng GT**, đóng băng trước khi chấm | C3 | Giảm tỉ lệ mẫu chỉ có từ ngoài từ vựng (hiện 5,8%) |
| **W** (CPU) | Trọng số mẫu | **W0** đều · **W1** bỏ mẫu chạy hết max token · **W2** trọng số theo độ khớp trung bình với các mẫu khác | D2 | Giảm ảnh hưởng của mẫu rác |
| **U** (CPU) | Utility | **U0** F của từng clip (hiện tại) · **U1** tuyến tính hóa theo F của corpus (w_P ∝ R̄², w_R ∝ P̄², lặp điểm bất động dưới q, không dùng nhãn) · **U2** reference = hợp của m mẫu, m ∈ {2, 3} · *U3 F_β cross-fit (chỉ để phân tích, dùng nhãn)* | D4, D5 | Tập dự đoán dày hơn ở tập nhãn dày (MER2025-FG có 6,23 nhãn/clip) |
| **V** (prefill, vừa) | Tự kiểm chứng (P18) | **V0** tắt · **V1** P(Yes \| clip, "người này có cảm thấy X không?") cho mỗi nhãn trong kho, gộp vào R̂ theo trọng số λ (λ cross-fit trên dev) | B1/D1 | Dịch chuyển lựa chọn về phía nhãn được mô hình xác nhận |
| *Tùy chọn* | View sampling | 16 mẫu chia đều cho: đầy đủ, bỏ phụ đề, bỏ tiếng, bỏ hình | A1 | Tăng độ đa dạng giữa các góc nhìn so với trong cùng góc nhìn. Có cổng: không tăng thì dừng |

Giữ cố định (đã đo, không còn dư địa): kho 12 nhãn, tìm tham lam, trần 6 nhãn, luật cắt lượt bịa.

---

## 2. Thiết lập trên Kaggle

| Mục | Cấu hình |
|---|---|
| Model sinh | Qwen2.5-Omni-3B thinker, **fp16** (T4 không có bf16), 1 process mỗi GPU, 2 shard song song trên 2×T4 |
| Đầu vào | Giống P17 7B: phụ đề tiếng Anh (`subtitle_chieng.csv`), audio xen kẽ trong video, prompt chính thức |
| Extractor | Qwen2.5-7B-Instruct fp16, prompt chính thức. Thứ tự ưu tiên: (a) vLLM, tensor parallel 2 trên 2×T4; nếu cổng 0 thất bại thì (b) transformers fp16 chia trên 2 GPU, batch có left padding. **Không dùng bản 4-bit** (lệch protocol ở P14) |
| Dữ liệu | MER2025-FG 1.000 clip, cùng file `items.jsonl` mà `p17_prepare.py` tạo |
| Output | `desc_*.jsonl` và `labels_*.jsonl` đóng gói `.tar` (mô tả và nhãn, không có media). Claude chấm trên CPU trong container; dữ liệu chỉ nằm ở scratchpad, không commit |
| Chạy lại được | Ghi theo từng clip; resume theo key; ngân sách 10 giờ mỗi session, dừng cứng ở 10,5 giờ (như các notebook trước) |

**Không tái dùng output 3B cũ trên MER2025-FG (P14′).** Các run đó dùng phụ đề tiếng Trung và extractor 4-bit, nên không cùng protocol.

---

## 3. Các tầng, ngân sách và cổng

Thời gian ước lượng [Đánh giá]:
- P13 trên Kaggle 1×T4 với Omni-3B mất khoảng 17 giây/clip (1 greedy + 16 mẫu, max 256 token; CLAUDE.md, mục 10, ngày 23/11).
- Với max 512 token, ước lượng khoảng 25–35 giây/clip cho 16 mẫu.
- **Cổng 0 sẽ đo con số thật**, và ngân sách được tính lại theo đó.

| Tầng | Việc | GPU-giờ ước lượng | Cổng / đầu ra |
|---|---|---|---|
| **0** Smoke test (20 clip) | Omni-3B fp16 với transformers 5.24 trên T4; stop string; `min_p` và `epsilon_cutoff` chạy được; extractor 7B fp16 (vLLM TP2 hoặc fallback); đo giây/clip và prompt/giây | < 1 | Mọi đường chạy hết lỗi; có số đo thời gian. Nếu 1.000 clip × S0 (N = 32) vượt 2 session thì giảm dev xuống 600 clip và tính lại MDE |
| **1** Sinh | S0 (greedy + 32 mẫu), S1, S2, S3 (16 mẫu mỗi cấu hình) trên 1.000 clip | khoảng 15 (S0) + 3 × 8 ≈ 40 | Cổng cơ chế: báo tỉ lệ thoái hóa, mẫu rỗng, mẫu chỉ có từ ngoài từ vựng và độ khớp giữa các mẫu cho từng S, **trước** khi tính điểm |
| **2** Trích | X0 cho mọi S; X1 và X2 cho S0 và cấu hình S tốt nhất | khoảng 5–10 (đo ở cổng 0) | Báo phần nhiễu của extractor (như ngày 27/11) cho X0, X1, X2 |
| **3** CPU | Lưới đầy đủ {S} × {X} × {O} × {W} × {U}, cộng đường cong N trên S0 | 0 GPU | Bảng chính và bảng tương tác |
| **4** Tự kiểm chứng | V1 trên cấu hình tốt nhất của tầng 3 | khoảng 2–4 | Đăng ký trước riêng (hướng P18) |
| **5** (tùy chọn) View sampling | 500 clip | khoảng 10 | Cổng đa dạng |
| **6** Chuyển giao 7B (vast.ai) | Cấu hình chốt so với cấu hình hiện tại, trên MER2025-FG | khoảng 13 giờ A100, khoảng 10 USD | Hướng của Δ phải giữ nguyên (Δ > 0) |
| **7** Chấm cuối (vast.ai) | OV-MERD+ (1 lần) và EmoS-MELD-fresh với cấu hình chốt, 7B | khoảng 7 + 30 giờ A100 | Kết quả cho bài |

Tổng trên Kaggle khoảng 50–65 GPU-giờ, trong khả năng 200 giờ/tuần. Thời gian thực khoảng 2–3 ngày nếu chạy 2 notebook song song.

---

## 4. Quy tắc quyết định (đóng băng vào script trước tầng 3)

1. **Metric chính:** EW-F level 1 trên 1.000 clip MER2025-FG. Khoảng tin cậy 95% bằng bootstrap ghép cặp theo clip, 2.000 lần.
2. **Thứ tự quyết định:** S → X → O → W → U → N → V. Mỗi bước giữ cố định các lựa chọn đã chốt trước đó.
   - Một biến thể **tăng điểm** chỉ được nhận khi Δ so với lựa chọn hiện tại có CI > 0.
   - Biến thể **giảm chi phí** (X1, N nhỏ hơn, max token nhỏ hơn) được nhận khi không thua: cận dưới CI > −0,3.
   - Không đạt thì giữ lựa chọn đơn giản hơn.
3. **Kiểm tra tương tác:** báo luôn ô tốt nhất của cả lưới tầng 3. Nếu ô đó hơn cấu hình chọn theo thứ tự với CI > 0, chọn ô đó và ghi rõ.
4. **Kiểm tra cơ chế:** biến thể tăng điểm mà thống kê không dùng nhãn không dịch chuyển theo hướng dự kiến thì bị đánh dấu, và không được dùng làm claim cơ chế trong bài.
5. **Bảng bỏ từng thành phần** (cho bài): từ cấu hình chốt, bỏ từng thành phần một, báo Δ và CI trên dev.
6. **Power** [Đánh giá, ngoại suy]: từ sai số chuẩn ghép cặp trên OV-MERD+ (khoảng 0,37 ở 532 clip), MDE khoảng 0,8 trên 1.000 clip. Sẽ tính lại từ dữ liệu S0 trước khi đóng băng quy tắc.
7. **Đọc kết quả:** điểm dev của cấu hình chốt bị thổi phồng do chọn lọc (winner's curse), nên **không báo làm kết quả**. Kết quả cho bài chỉ lấy từ tầng 7.

---

## 5. Rủi ro

| Rủi ro | Xử lý |
|---|---|
| Cấu hình lấy mẫu tối ưu cho 3B không chuyển sang 7B (3B tự bịa lượt ở 81% mô tả, 7B ở 75,2% mẫu) | Tầng 6 kiểm tra hướng của Δ trên 7B trước khi chấm OV-MERD+. Các nút ở X, O, W, U ít phụ thuộc model hơn S |
| Extractor 7B fp16 không chạy được trên 2×T4 | Cổng 0; fallback transformers. Không dùng bản 4-bit |
| fp16 tràn số với Omni-3B | P13/P14′ đã chạy fp16 trên T4; cổng 0 kiểm tra NaN và tỉ lệ mô tả rỗng |
| Nhiều so sánh trên cùng dev | Thứ tự quyết định cố định, ngưỡng CI, kết quả cuối chỉ từ test |
| ε-sampling và min-p: tài liệu gốc chưa đọc | Đọc full text trước khi trích dẫn trong bài; không ảnh hưởng thực nghiệm |

---

## 6. Hiện thực (28/11)

| File | Vai trò |
|---|---|
| `explore/ovmer/t1_describe.py` | Sinh mô tả theo cấu hình S0–S3 (đầu vào và prompt như P17), stop string, lưu số token mỗi mẫu, resume theo block 16 mẫu |
| `explore/ovmer/t1_extract.py` | Extractor chính thức, fp16; engine vLLM (tensor parallel 2) hoặc transformers (top_k = 0 cho khớp vLLM); chế độ X0 / X1 / X2 |
| `explore/ovmer/t1_inspect.py` | Thống kê không dùng nhãn và dự báo thời gian |
| `explore/ovmer/kaggle_t1.py` | Cài đặt, kiểm tra phiên bản, chuẩn bị dữ liệu (chỉ MER2025-FG), hàng đợi job theo GPU, snapshot, resume |
| `explore/ovmer/12_t0_smoke.ipynb` | Tầng 0 |
| `explore/ovmer/13_t1_generate.ipynb` | Tầng 1 |

**Kiểm thử ngày 28/11** (container không có GPU và torch): chạy với mock torch, transformers và qwen-omni-utils.
- Script sinh mô tả: block 16 mẫu và greedy, chia đôi lô khi OOM, resume và sinh bù block thiếu, tham số đúng cho S0–S3.
- Extractor (engine transformers): 3 chế độ và resume.
- Hàng đợi job, bỏ qua job khi hết giờ, snapshot.
- Mọi stop string đều là một trường hợp của luật cắt.
- `t1_inspect` trên output thật của P17 cho lại đúng các số ngày 27/11 (12,2% mẫu rỗng, 5,8% mẫu chỉ có từ ngoài từ vựng, 1,38 nhóm/mẫu).

**Chưa chạy được ở đây** (chính là việc của tầng 0): Omni-3B fp16 thật trên T4, vLLM trên Turing, tải dữ liệu từ HF, và chạy notebook từ đầu đến cuối.

---

## 7. Đăng ký trước cho tầng 7: báo cả U2 và U0 trên test (user đồng ý 2026-11-30)

Ghi trong lúc tầng 3 vẫn đang chạy, sau khi đã xem điểm giữa chừng của 54 ô. Lúc đó U2m3 hơn U0 khoảng 3,5 điểm trên dev MER2025-FG (chưa có CI).

**Lý do:** U2 làm tăng số nhãn được chọn. Mức tối ưu của nó phụ thuộc vào độ dày nhãn của từng tập: MER2025-FG 6,23 nhãn/clip, OV-MERD+ 3,84, EmoS-MELD 1,34. Lợi ích trên dev vì vậy không chuyển nguyên sang các tập test.

**Quy tắc tầng 7** (mỗi tập test OV-MERD+ và EmoS-MELD, mỗi backbone 3B và 7B):
- Báo **hai dòng**, cả hai đều bắt buộc:
  1. cấu hình chọn ở tầng 3 (có U2 nếu tầng 3 nhận U2);
  2. cùng cấu hình đó nhưng U = U0 (CONSTRUCT gốc).
- **Không chọn dòng nào sau khi thấy điểm.** Dòng 1 là phương pháp đề xuất; dòng 2 là đối chứng về độ dày nhãn. Bài báo cả hai.
- Báo kèm số nhãn trung bình mỗi tập dự đoán, và chênh lệch giữa hai dòng với CI bootstrap ghép cặp.

**Câu hỏi phương pháp được mở ra:** chọn mức "dày" (m của U2) mà **không dùng nhãn của tập đích**. Nếu có lời giải, nó phải được đăng ký trước và kiểm tra trên dev trước tầng 7.

---

## 8. Cấu hình chốt sau tầng 3 (2026-11-30)

- Quy tắc tầng 3 chọn S2 / X0 / **O1** / W0 / U2m3, N = 16 (`explore/ovmer/t3_final_report_2026-11-30.md`).
- **User đổi O1 → O0.** Cấu hình cuối: **S2 / X0 / O0 / W0 / U2m3, N = 16** (dev 68,90).
- **Lý do:** bảng e5 có lỗi ngữ nghĩa đã ghi trước khi chấm, và O1 − O0 không có ý nghĩa (+0,15 [−0,15; +0,48]).
- Đây là lệch có chủ ý khỏi quy tắc và phải được nêu trong bài.
- Theo mục 7, tầng 7 báo hai dòng: **U2m3** và **U0**, cùng S2 / X0 / O0 / W0, N = 16.

---

## 9. Đăng ký trước: dòng thứ ba trên test, "U2 với m theo quy trình gán nhãn" (user đồng ý 2026-11-30)

Đăng ký trước khi có bất kỳ mô tả hay nhãn nào của OV-MERD+ trong pipeline 3B này. Căn cứ: `ideas/F1_label_density_protocol_2026-11-30.md`.

- **m lấy từ số nguồn nhãn độc lập được gộp khi tạo GT, theo bài gốc:**
  - **OV-MERD+: m = 2** (hai nhánh ngôn ngữ, OV-MER §2.2);
  - EmoS-MELD: m = 1, tức U0 (khi tập này được chạy).
- **Tầng 7 trên OV-MERD+ (3B; sau đó 7B) báo ba dòng, đều bắt buộc, không chọn sau khi thấy điểm:**
  1. **S2/X0/O0/W0/U2m3** (cấu hình chọn trên dev);
  2. **S2/X0/O0/W0/U2m2** (m theo quy trình);
  3. **S2/X0/O0/W0/U0** (CONSTRUCT gốc).
- Kèm theo: GREEDY (mô tả greedy của cùng mô hình), số nhãn trung bình mỗi tập, chênh lệch từng cặp với CI bootstrap ghép cặp, N = 16.
- **User chốt: EmoS-MELD hoãn; chạy OV-MERD+ trước.**

---

## 10. Kết quả tầng 4 và đăng ký trước tầng 7 (2026-11-30)

**Tầng 4 (P18, tự kiểm chứng) → HOLDS theo quy tắc** (`explore/ovmer/t4_report_2026-11-30.md`).
- VF (lọc nhãn có P(yes) < τ), cross-fit: 69,10 so với gốc 68,90; **+0,21 [+0,03; +0,39]** → nhận VF, **τ = 0,1** cho test.
- VB (cộng thưởng): −0,08 [−0,38; +0,23].
- Chẩn đoán: AUROC của P(yes) 0,641; tỉ lệ mẫu chứa nhãn 0,603; kết hợp 0,650.
- Đánh giá: tác dụng nhỏ (dưới MDE khoảng 1,0 của tầng 3; đổi tập dự đoán ở 85/1.000 clip). Đây là thành phần phụ, không phải đóng góp chính.

**Đăng ký trước tầng 7** (`explore/ovmer/t7_score.py`), trước khi có nhãn trích hay P(yes) của OV-MERD+:
- Kho ứng viên chỉ lấy từ 16 mẫu, như trên dev; mô tả greedy chỉ dùng cho dòng GREEDY.
- Báo bắt buộc 7 dòng, không chọn sau khi thấy điểm:
  - **M = U2m3 + VF(0,1)** (phương pháp, dòng chính);
  - U2m3; U2m2 + VF; U2m2; U0 + VF; U0; GREEDY.
- Báo kèm số nhãn trung bình mỗi tập, và CI bootstrap ghép cặp cho: M so với từng dòng; tác dụng của VF ở mỗi U; U2m3 − U0.
- Clip không có P(yes) thì giải mã không lọc.
- Kiểm thử bằng GT giả và P(yes) ngẫu nhiên: chạy đủ, metric chính thức khớp metric nhanh ở mọi dòng.

---

## 11. Kết quả tầng 7, Omni-3B, OV-MERD+ (2026-12-01)

`explore/ovmer/t7_report_3b_ovmerd_2026-12-01.md` (chạy `t7_score.py` đúng một lần, commit đăng ký trước `8772f52`).
- **M (U2m3 + VF) 68,40**; U2m3 68,26; U2m2 + VF 68,86; U2m2 68,68; U0 + VF 68,02; U0 67,94; GREEDY 59,84.
- M − GREEDY +8,56 [+6,32; +10,75]. Không chênh lệch nào giữa các biến thể CONSTRUCT có ý nghĩa: U2m3 − U0 +0,32 [−1,12; +1,72]; VF +0,14 [−0,15; +0,45].
- **Các nút tune trên dev không chuyển sang OV-MERD+.** Cơ chế (mô tả): U2 đổi precision lấy recall; dev thiếu recall (P 72,6 / R 58,9 ở U0), OV-MERD+ đã cân bằng (69,1 / 66,9).
- So với số đã công bố: bằng AffectGPT-R1 (68,39, max qua epoch chấm trên test), kém MER-R1 (70,68) 2,28.

---

## 12. Đăng ký trước: so sánh thời gian suy luận và chi phí (user yêu cầu 2026-12-01)

**Đo trên Kaggle** (`explore/ovmer/t8_timing.py`, `t8_summary.py`, notebook `17_t8_timing.ipynb`):
- 60 clip OV-MERD+ chọn ngẫu nhiên (seed 0), 1 T4 mỗi tiến trình, Omni-3B fp16, đúng đường sinh của pipeline. Không đọc nhãn.
- Đo từng giai đoạn: đọc media, greedy, 4/8/16 mẫu S2, kiểm chứng P(yes) mỗi ứng viên. Ghi số token sinh ra và bộ nhớ GPU đỉnh.
- Trích nhãn lấy từ lượt chạy thật: 11,5 prompt/giây trên 2 T4 (notebook 14, OV-MERD+).
- Bảng chi phí mỗi clip, tính bằng T4-giây: GREEDY; CONSTRUCT N = 4, 8, 16; CONSTRUCT 16 + VF (14,48 ứng viên/clip theo lượt chạy thật).

**Đã có từ lượt chạy thật** (1 T4, OV-MERD+, 532 clip):
- Sinh 16 mẫu + greedy: trung bình 107,5 giây/clip (median 83,7).
- Kiểm chứng: 40,4 giây/clip (2,79 giây mỗi ứng viên).

**Chi phí huấn luyện theo bài gốc** (chép lại, không đo):
- AffectGPT-R1: 1 A100 80 GB, tối đa 60 epoch; không ghi thời gian (2508.01318, mục 4.2).
- MER-R1: 16 H100; riêng giai đoạn RL khoảng 18 giờ, tức khoảng 288 H100-giờ; không ghi thời gian SFT (2606.27652, Phụ lục C).
- Phương pháp này: không huấn luyện.

**Giới hạn của phép so sánh:**
- Không đo được thời gian suy luận của MER-R1 vì không có code hay checkpoint.
- Đối chứng suy luận một lượt là GREEDY trên cùng backbone.
- Thời gian 7B đo riêng khi chạy trên vast.ai.

---

## 13. Đăng ký trước tầng 9: lấy mẫu trực tiếp danh sách nhãn (user đồng ý 2026-12-01)

**Mục đích:** giảm chi phí mỗi mẫu. Bỏ bước sinh mô tả khoảng 123 token và bỏ extractor 7B; mỗi mẫu là một danh sách nhãn tối đa 64 token.

**Prompt** (`PROMPT_DIRECT`, `explore/ovmer/t1_describe.py`): câu hỏi OV chính thức của AffectGPT ("Please recognize all possible emotional states of the character.", `base_dataset.py`) cộng một câu quy định định dạng. Cấu hình S2, 16 mẫu + 1 greedy, Omni-3B fp16.

**Chấm** (`explore/ovmer/t9_score.py`, chỉ dùng dev MER2025-FG):
- Các dòng: D-U0, D-U2m3, X-U0, X-U2m3 (X = dữ liệu mô tả của tầng 3), D-GREEDY.
- **Quyết định:** D-U2m3 − X-U2m3 có cận dưới CI > −1,0 thì sinh trực tiếp **không kém hơn**.
- Nếu không kém hơn, phép đo thời gian có kiểm soát của notebook 17 (giai đoạn D16 so với N16 + extractor) sẽ quyết định có dùng sinh trực tiếp cho lượt test kế tiếp hay không. Lượt test đó sẽ được đăng ký riêng.
- Thống kê không dùng nhãn: số nhãn mỗi mẫu, tỉ lệ rỗng, tỉ lệ ngoài từ vựng, tỉ lệ có chữ Trung, tỉ lệ chạm 64 token.

**Notebook:** `18_t9_direct.ipynb`. Ô 2 là phép kiểm tra video MER-Caption+ (`check_mercaption_media.py`, chỉ in số lượng). Notebook 17 có thêm các giai đoạn đo cho sinh trực tiếp (thêm vào trước khi notebook 17 được chạy).

**Kiểm thử:** mock GPU cho đường `--prompt direct` qua `kaggle_t1.py queue`; chấm với GT giả. Script kiểm tra video được chạy thử với HF giả lập và một file zip cục bộ.

---

## 14. Chuyển sang vLLM: tầng 7v (test) và 9v (dev) (đăng ký trước 2026-12-05)
- Đăng ký trước đầy đủ ở `ideas/F1_vllm_prereg_2026-12-05.md`; smoke ở `explore/ovmer/v1_report_2026-12-05.md`.
- Ba tập: dev MER2025-FG, OV-MERD+, EmoS-MELD-2 (1.932 clip chưa từng chấm).
- Quyết định: R1 (M > GREEDY, mỗi tập test), H3 (U2m3 − U0 < 0 trên EmoS-MELD-2, dự đoán khoảng −3,0), T9v (sinh trực tiếp không kém hơn trên dev, biên −1,0).
- Notebook `explore/ovmer/24_v2_run.ipynb` (A dev, B OV-MERD+, C EmoS-MELD-2); chấm bằng `v2_score.py`, mỗi tập đúng một lần.
