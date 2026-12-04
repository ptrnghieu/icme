# Đợt tìm hướng 9 theo quy trình v5 (2026-12-04)

Trạng thái: **thẻ hướng (§4.6 bước 3)**. Novelty mới ở mức nhanh: keyword grep trên full text của các bài gần nhất, chưa đọc trọn và chưa snowballing. Các số thăm dò dưới đây là thí nghiệm *thăm dò* (§4.6 bước 5): chạy trên CPU từ output đã có, không đăng ký trước, **không dùng làm kết quả trong bài**.

Script: `explore/eval_audit/` (`vocab.py`, `const.py`, `hit.py`, `fg.py`, `perm.py`, `cperm.py`, `grp.py`). Data đầu vào:
- output Omni-7B (P17) và Omni-3B (S2/X0) trên OV-MERD+, nằm ở scratchpad, không commit;
- nhãn `ovmerdplus-emotion.csv`, `mer2025ov1000-emotion.csv`, `mercaptionplus-emotion.csv` trong repo công khai `zeroQiaoba/AffectGPT` (thư mục AffectGPT-RL/dataset);
- MELD test (mở);
- nhãn MER2024 (gated, chỉ báo số tổng hợp).

---

## 1. Hạt giống đã xét

Nguồn ưu tiên theo §4.6 bước 2: (a) bất thường đo trên hệ thống của mình; (b) lỗi của chính cách đánh giá.

| # | Hạt giống | Nguồn | Quyết định |
|---|---|---|---|
| S1 | **Đánh giá OV-MER cho điểm cả phần không phụ thuộc input và chỉ chấm ở mức thô** | (a)+(b): baseline hằng số, xáo trộn, gộp level-1 (mục 2) | **Mở → thẻ R9-1** |
| S2 | Đồng nhất hóa từ vựng cảm xúc của MLLM (theme track) | (a): greedy có từ vựng hiệu dụng 46–59 so với 120 của GT | Gộp vào R9-1 làm góc theme track. Một mình nó yếu, vì greedy thu hẹp từ vựng so với lấy mẫu là hiện tượng chung của mọi LLM |
| S3 | Hiệu chỉnh prior nhãn khi giải mã | (a): model ít dự đoán happy và surprised hơn GT | Không mở. t10 (01/12) đã cho thấy hiệu chỉnh theo nhóm không chuyển được từ dev sang test |
| S4 | Giải mã tương phản với input rỗng | Cơ chế từ VLM | Không mở. Sinh từ danh sách cơ chế, chưa có bằng chứng (vi phạm §4.6 bước 2) |
| S5 | P19: độ trung thực phân phối | Đã đăng ký trước | Giữ làm hướng trung bình, chờ user chạy notebook 19 |
| S6 | Đánh giá theo bất đồng annotator cho MER (lỗi dồn vào mẫu có bất đồng: M3ED 66,8%, CH-SIMS 73%) | (a) | Dự phòng. Trùng một phần dòng LeWiDi; có thể nhập vào P19 |
| S7 | F1 nộp ICME | Bản thảo có sẵn | Tùy chọn. Xem cập nhật ở mục 4 |

---

## 2. Bằng chứng thăm dò cho S1

**[Sự thật: code chính thức, đã đọc]**
- `AffectGPT-RL/my_affectgpt/evaluation/wheel.py`, `calculate_openset_onehot_hitrate`:
  - HIT = |pred ∩ gt| sau khi ánh xạ về nhóm level-1, lấy trung bình qua 5 wheel;
  - mẫu có GT ánh xạ rỗng bị bỏ qua (`# we only calculate non-neutral label hit rate`), nên mọi mẫu neutral bị loại;
  - nhãn thừa không bị phạt.
- `ew_metric.py`, `hitrate_metric_calculation`: metric chính dùng `case3_wheel{1..5}_level1`.
- `emotion_wheel/wheel_mapping.npz`: level1 của mỗi wheel chỉ có **6–7 nhóm** (wheel1: disgusted, happy, mad, sad, scared, surprised); level2 có 36–48 nhóm.

**[Sự thật: thăm dò, script trong `explore/eval_audit/`]**

| Đo | OV-MERD+ (532) | MER2025-OV 1.000 (tập RL công khai) | MER-Caption+ (31.327) |
|---|---|---|---|
| Số loại nhãn GT → số nhóm level-1 mỗi wheel | 323 → 6–7 | 583 → 6–7 | 5.463 → 6–7 |
| Số nhóm GT mỗi clip (wheel1) | 1,63 | 2,21 | 0,91 |
| EW-F level-1 của output hằng số `worried, anxious, frustrated, angry, concerned, happy` (không nhìn input) | **48,93** (P 35,7 / R 78,6) | 55,22 | 42,97 |
| Cùng output hằng số, level-2 | 33,12 | 31,20 | — |

- Bộ nhãn hằng số này là 6 nhãn greedy xuất hiện nhiều nhất của Omni-7B trên OV-MERD+, lấy không dùng nhãn. Số 6 được chọn sau khi xem điểm với k = 1..6 (k = 1: 28,31). Trong bài, k phải chọn trên một tập khác.
- **So với Bảng 2 của AffectGPT** (2501.16566, ICML 2025, dòng OV-MERD+, cùng metric chính thức): **15/19 dòng MLLM thấp hơn 48,93**. Ví dụ: Chat-UniVi 48,00, mPLUG-Owl 48,18, SALMONN 45,00, PandaGPT (AV) 37,12. Chỉ 4 dòng cao hơn: AffectGPT (A) 59,98, AffectGPT (V) 61,65, Emotion-LLaMA 52,97, AffectGPT (AVT) 62,52.
- Không so với Bảng 4 của bài MER2025 (2504.19423): `mer2025ov1000` là tập dùng cho RL (README của AffectGPT-RL), chưa xác định là tập test của MER-FG.
- **HIT trên tập basic:** output hằng số liệt kê đủ các lớp không phải neutral đạt **HIT = 100** trên MELD test (2.610 câu) và trên 5.030 mẫu có nhãn của MER2024. Bảng 2 của AffectGPT: AffectGPT đạt 78,54 trên MER2023.

**Phần điểm không phụ thuộc input** (S_perm: xáo dự đoán giữa các clip, trung bình 5–10 lần xáo):

| Hệ thống (OV-MERD+) | Nhãn/clip | S | S_perm | S − S_perm |
|---|---|---|---|---|
| Omni-7B GREEDY | 2,31 | 60,46 | 28,44 | 32,02 |
| Omni-7B hợp 4 mẫu | 7,09 | **63,81** | 37,12 | **26,69** |
| Omni-7B hợp 8 mẫu | 11,67 | 62,09 | 40,28 | 21,81 |
| Omni-7B TOPK | 2,35 | 64,92 | 30,11 | 34,82 |
| Omni-7B MBR | 2,67 | 68,05 | 32,24 | 35,81 |
| Omni-7B CONSTRUCT | 2,35 | 68,91 | 32,85 | 36,06 |
| Omni-3B GREEDY / hợp 4 mẫu / CONSTRUCT | 2,18 / 6,89 / 2,29 | 59,84 / 65,40 / 67,94 | 28,33 / 36,99 / 33,03 | 31,51 / 28,41 / 34,91 |

→ 47–65% điểm EW là phần không phụ thuộc input. Làm tập dự đoán dày lên (hợp mẫu) **nâng S nhưng làm giảm S − S_perm**: thứ hạng giữa GREEDY và "hợp 4 mẫu" đảo chiều khi trừ phần không phụ thuộc input.

**Đồng nhất hóa từ vựng (S2):** trên OV-MERD+, GT có từ vựng hiệu dụng 2^H = 119,5 và top-10 nhãn chiếm 33% khối lượng. Greedy của Omni-7B / 3B: 59,4 / 46,2, top-10 chiếm 51% / 55%. Một mẫu lấy ngẫu nhiên của 7B: 126,8. Metric level-1 không thấy sự thu hẹp này vì 323 loại nhãn bị gộp về 6–7 nhóm.

---

## 3. Thẻ hướng R9-1: "Phần nào trong điểm OV-MER thật sự đến từ input?"

**C3′ (loại đóng góp, venue):** đánh giá. ACL area "Multimodality and Language Grounding" hoặc "Sentiment Analysis…"; góc theme track "Homogenization" nếu phần S2 đủ mạnh.

**C6 (insight):** cộng đồng xếp hạng MLLM cảm xúc bằng MER-UniBench và OV-MERD+, xem đây là đánh giá "fine-grained, open-vocabulary". Chúng tôi cho thấy:
- metric chính gộp hàng trăm nhãn về 6–7 nhóm thô;
- gần một nửa điểm là phần không phụ thuộc input;
- một câu trả lời hằng số vượt 15/19 MLLM đã công bố;
- chiến lược làm dày tập dự đoán (điều RL vô tình khuyến khích, và AffectGPT-R1 phải chặn bằng length penalty) tăng điểm nhưng giảm thông tin thật.

**C1 (bằng chứng gap):**
- [Sự thật] AffectGPT (2501.16566, mục 4) tự ghi: chưa có metric đánh giá nhãn sai trong HIT, "remains an important research direction for our future work".
- [Sự thật] AffectGPT-R1 (2508.01318, mục 1 và 4) và AffectGPT-RL (2605.06126) ghi nhận reward hacking bằng "redundant emotional expressions" và xử lý ở phía huấn luyện bằng length penalty. HyDRA (2603.16463) gọi hiện tượng này là "label dumping".
- [Sự thật] MER-R1 (2606.27652, mục 3.2 và 5): HIT "does not penalize over-prediction"; họ chấm lại 4 tập basic bằng F1.
- Mục 2 ở trên (thăm dò).

**C2:** MER-UniBench (9 tập), OV-MERD+, MER-Caption+, MER2025-OV; metric được ít nhất 8 bài 2025–2026 dùng: AffectGPT, AffectGPT-R1, AffectGPT-RL, MER-R1, OPPO 2606.25325, OmniOPSD 2606.15920, AffectAgent 2604.12735, 2611.11907 (kết quả query arXiv `all:"MER-UniBench"` cộng full text). Phương pháp đo (baseline hằng số, S_perm) áp dụng được cho mọi metric tập nhãn.

**C4 (novelty nhanh; query và kết quả trong mục 5):**
- *Tiền lệ trong affect, trùng một phần:*
  - MER-R1: chỉ ra HIT không phạt over-prediction, chuyển 4 tập basic sang F1. Không đo baseline hằng số hay phần không phụ thuộc input; vẫn dùng level-1.
  - AffectGPT-R1 / AffectGPT-RL / HyDRA: phát hiện ở phía reward và sửa bằng length penalty, không sửa metric đánh giá.
  - 2512.20938: nhận xét Llama3.1 sinh danh sách dài nên precision thấp.
  - 2607.18508 ("Style over Substance"): kiểm toán shortcut của EmoPrefer (đánh giá sở thích mô tả cảm xúc), đối tượng khác.
- *Miền khác (trích dẫn, so sánh):* baseline "blind" hoặc "chỉ prior" trong VQA; chance correction (Cohen's kappa); permutation baseline.
- Chưa thấy bài nào báo baseline hằng số hay S_perm cho OV-MER. Cần làm đủ §4.2 (OpenAlex, snowballing từ MER-R1 và AffectGPT, đọc full text) trước khi trình như ứng viên chính thức.

**C5:** OV-MERD+ và nhãn MER2025-OV công khai trên GitHub (ở L3 với nhãn; media lấy qua MER2025 trên HF, user đã có quyền). MELD mở (L3). MER2023/2024 user đã có. Checkpoint AffectGPT, AffectGPT-R1 nằm trên **Baidu Pan** (README AffectGPT-RL, dòng 163–167). Container không tải được; cần user thử. Các MLLM trên HF dùng được ngay: `StarJiaxing/R1-Omni-0.5B`, `StarJiaxing/HumanOmni-7B`, `Qwen/Qwen2-Audio-7B-Instruct` (HF API trả 200 ngày 2026-12-04), cùng Qwen2.5-Omni đã dùng.

**C7 (lợi thế riêng):** đã có pipeline OV-MER chính thức đối chiếu từng dòng (extractor, metric), output nhiều mẫu của 2 backbone, và các phát hiện protocol trước đó (chọn checkpoint theo test, MER-R1 tái lập AffectGPT-R1 chỉ đạt 64,08 so với 68,39 công bố, nút tune không chuyển từ dev sang test). Phần lớn phép đo chạy trên CPU.

**C8 (cược hai chiều):**

| | Nội dung |
|---|---|
| Premise P1: phần không phụ thuộc input lớn | **Đã đo** (47–65%; hằng số vượt 15/19 dòng đã công bố). Xác suất đúng ≈ 1 |
| Premise P2: trừ phần đó thì thứ hạng của các hệ thống *đã công bố hoặc công khai* đổi | Căn cứ: đảo chiều GREEDY so với hợp 4 mẫu trên hai backbone; các bài RL ghi nhận model tự làm dày nhãn. [Đánh giá] khoảng 50–60%, vì nhiều hệ thống công khai sinh 2–3 nhãn mỗi clip, nên có thể không đảo |
| Dạng mạnh nhất | Bài đánh giá: metric hiệu chỉnh (trừ phần không phụ thuộc input, chấm ở level-2 hoặc theo embedding), xếp hạng lại 6–10 hệ thống, cho thấy một phần lợi ích của RL và gộp mẫu là do làm dày tập; kèm giao thức báo cáo (dev riêng, checkpoint cố định, P/R tách riêng, S_perm) |
| Dạng yếu nhất (P2 sai) | Bài đo lường ngắn: metric hiện tại không phân biệt được hệ thống với baseline hằng số ở phần lớn bảng đã công bố; level-1 không nhìn thấy fine-grained; đề xuất giao thức. Hợp short paper ACL hoặc Findings. Không bằng "không có bài" |
| Rủi ro reviewer | "Phát hiện hiển nhiên, chỉ một họ benchmark" → trả lời bằng độ phổ biến (≥ 8 bài 2025–2026), hệ quả lên kết luận đã công bố, và phần tổng quát hóa (S_perm cho mọi metric tập nhãn, kể cả MME-Emotion nếu áp dụng được) |

**Abstract nháp (5 câu):**
1. Open-vocabulary multimodal emotion recognition is now evaluated on MER-UniBench and OV-MERD+, whose emotion-wheel metrics are used to rank more than a dozen MLLMs and RL-trained emotion reasoners.
2. We show that the headline metric scores hundreds of fine-grained labels at only six or seven coarse wheel sectors, ignores neutral samples, and does not penalize extra labels on the basic-emotion sets.
3. As a result, an input-independent answer scores higher than 15 of 19 published MLLM results on OV-MERD+, reaches 100 hit rate on MELD and MER2024, and nearly half of a strong model's score survives shuffling its predictions across clips.
4. We propose input-dependence-corrected and fine-grained scoring and re-rank N open systems; corrected scores reverse X of Y pairwise comparisons and attribute part of the reported gains from sampling and RL to denser label sets.
5. We release a reporting protocol and scoring code.

(X, Y, N điền sau pilot.)

**Bảng kết quả giả định:**
- hàng: hằng số; prior theo tần suất; ~8 MLLM (zero-shot và đã tinh chỉnh cho cảm xúc); GREEDY / hợp mẫu / CONSTRUCT;
- cột: S level-1, S level-2, S_perm, S − S_perm, P, R, nhãn mỗi clip;
- cuối bảng: Kendall τ giữa thứ hạng theo S và theo S − S_perm.

**Pilot quyết định (đề xuất, chưa đăng ký trước):**
- Chạy 6–8 hệ thống công khai trên OV-MERD+ bằng pipeline chính thức (Qwen2.5-Omni 3B/7B, R1-Omni, HumanOmni, Qwen2-Audio, một Video-LLM; AffectGPT nếu user tải được từ Baidu).
- Giả thuyết: ít nhất một cặp hệ thống đảo thứ hạng có ý nghĩa (bootstrap theo clip) khi chuyển từ S sang S − S_perm.
- Power: MDE theo cặp khoảng 1,0–1,5 điểm trên 532 clip (tầng 3 và P17).
- Ước tính khoảng 1–2 GPU-giờ T4 mỗi hệ thống.

---

## 4. Hệ quả cho các hướng khác

- **F1:** sau khi trừ phần không phụ thuộc input, CONSTRUCT vẫn hơn GREEDY (7B: 36,06 so với 32,02; 3B: 34,91 so với 31,51) và hơn MBR, TOPK. Khoảng một nửa lợi ích thô (+8,45) là độ phủ không phụ thuộc input. Nếu nộp F1, phải báo thêm cột S − S_perm.
- **R9-1 và F1 dùng chung data và phần CONSTRUCT.** Nếu cả hai cùng được nộp, CONSTRUCT trong R9-1 chỉ là một dòng hệ thống, không phải đóng góp, để tránh trùng nội dung đáng kể.

---

## 5. Nhật ký novelty nhanh (2026-12-04)

arXiv API (sắp xếp theo ngày nộp, xem tối đa 40 kết quả mỗi query):
- `all:"MER-UniBench"` (8 kết quả);
- `all:"open-vocabulary" AND all:emotion AND all:(evaluation OR metric OR benchmark)` (12);
- `all:"OV-MER"` (5);
- `abs:emotion AND abs:"hit rate"` (3);
- `abs:emotion AND abs:(MLLM OR …) AND abs:(shortcut OR blind OR … OR input-independent)` (4);
- `abs:emotion AND abs:benchmark AND abs:(flaw OR … OR audit) AND abs:(evaluation OR metric)` (12);
- `abs:emotion AND abs:vocabulary AND abs:(LLM …) AND abs:(homogeniz* OR collapse OR diversity OR narrow)` (8);
- `ti:"emotion" AND abs:"open-vocabulary" AND abs:(precision OR "over-prediction")` (0).

Grep full text (từ khóa: constant, trivial, input-independent, redundant, over-predict, length penalty, hit rate, level-1, coarse) trên: 2512.20938, 2606.15920, 2604.12735, 2605.21980, 2606.27652, 2608.10796, 2609.16962, 2508.01318, 2605.06126, 2606.25325, 2611.11907, 2603.16463, 2607.18508. Các đoạn liên quan đã trích ở mục 3, C1 và C4.

**Chưa làm:** OpenAlex, snowballing, đọc full text MER-R1 mục 5 và Bảng 3 (đã đọc đoạn metric), proceedings ACM MM 2025 / 2026 (track MER challenge).
