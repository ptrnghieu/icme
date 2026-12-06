# Đăng ký trước: chạy lại F1 bằng vLLM (tầng 7v trên test, tầng 9v trên dev), 2026-12-05

Ghi và commit **trước khi có bất kỳ output nào của lượt chạy đầy đủ**. Smoke 20 clip dev (`explore/ovmer/v1_report_2026-12-05.md`) không đọc nhãn.
User đồng ý ngày 2026-12-05. Lượt chạy này là một **thí nghiệm quyết định** theo §4.6 mục 5 của CLAUDE.md.

## 1. Lý do
- vLLM nhanh hơn transformers khoảng 9 lần trên T4. Input khớp ở 19/20 clip; clip còn lại là clip transformers phải hạ độ phân giải.
- Phân phối mẫu của hai engine không phân biệt được ở 20 clip, nhưng greedy chỉ trùng nguyên văn 26–74%. Vì vậy **mọi dòng so sánh trong bài phải chạy trên cùng một engine**.
- Lượt này tạo bộ số liệu đồng nhất trên một engine cho cả ba tập:
  - dev MER2025-FG;
  - OV-MERD+;
  - EmoS-MELD-2, tập test thứ hai còn thiếu (điểm yếu R1 trong `ideas/F1_revival_plan_2026-12-04.md`).

## 2. Thiết lập (khóa)
| Mục | Giá trị |
|---|---|
| Model | Qwen2.5-Omni-3B thinker, fp16, vLLM 0.34.0, enforce_eager, max_model_len 8192 |
| Input | Như `t1_describe.py`: frame của qwen-omni-utils mặc định, audio của video, system prompt chính thức, phụ đề tiếng Anh. Lỗi do quá dài hoặc hết bộ nhớ thì lùi độ phân giải theo PIXEL_LEVELS (ghi `max_pixels`). |
| Lấy mẫu | S2: temperature 1,0, min_p 0,05, không top-p, không top-k; mỗi clip 1 request n = 16 (seed 1000) và 1 request greedy; dừng ở `<\|im_end\|>` / `<\|endoftext\|>` |
| Prompt X | Mô tả chính thức (`PROMPT_OFFICIAL`, tối đa 512 token), sau đó extractor chính thức (`t1_extract.py`, Qwen2.5-7B-Instruct fp16, X0, tensor parallel 2) |
| Prompt D | Trực tiếp (`PROMPT_DIRECT`, tối đa 64 token), parse thẳng bằng `p13_mbr.parse` |
| Kiểm chứng P(yes) | `v2_verify.py`: câu hỏi, tập yes/no và luật chọn ứng viên giống hệt `t4_verify.py`. P(yes) tính từ top-20 log-prob của vị trí sinh đầu tiên. Nếu chỉ một phía yes/no có trong top-20 thì P(yes) = 1 hoặc 0 (đếm số ca); nếu không phía nào có thì None (nhãn đó không bao giờ bị lọc). |
| Giải mã | `t4_score.decode_all`, như tầng 7: CONSTRUCT, W0, O0, kho ứng viên từ 16 mẫu; VF bỏ nhãn có P(yes) < 0,1 |
| Code | `explore/ovmer/v1_vllm_omni.py`, `v2_verify.py`, `v2_emos_split.py`, `v2_qa.py`, `v2_score.py`; notebook `24_v2_run.ipynb` |

## 3. Tập dữ liệu
| Tập | Số clip | Vai trò |
|---|---|---|
| MER2025-FG | 1.000 | dev (phân tích tự do; tầng 9v) |
| OV-MERD+ | 532 | test 1 |
| **EmoS-MELD-2** | **1.932** | test 2 |

Cách lập EmoS-MELD-2 (`v2_emos_split.py`, repo EmoS ghim ở commit `4fd2d8c`, notebook kiểm tra commit):
- Lấy mọi câu MELD trong EmoS có GT khác rỗng: nhãn GoEmotions có tỉ lệ người gán ≥ 0,5, bỏ neutral/unsure. Có 2.732 câu.
- Bỏ mẫu 400 câu của P13 (default_rng(0)) và mẫu 400 câu "fresh" của P14 (default_rng(1)), lấy đúng theo `p13_prepare.emos_meld`.
- Còn lại 1.932 câu. Chưa lượt chạy nào chấm các câu này.

Điều khoản [Sự thật]:
- README của EmoS (mục "Copyright and Usage") cho phép dùng học thuật, phi thương mại, kèm điều khoản của MELD. Repo không có file LICENSE riêng (HTTP 404).
- MELD: HF card `declare-lab/MELD` ghi GPL-3.0.
- Repo này chỉ chứa số tổng hợp.

## 4. Cổng QA (trước lượt chạy đầy đủ, trong cùng notebook)
- Trên 6 clip đầu của tập: sinh cả hai prompt, trích nhãn, rồi tính P(yes) bằng cả vLLM và transformers (`t4_verify.py`) trên cùng ứng viên.
- **Cổng P(yes):** Pearson r ≥ 0,95 **và** quyết định VF (P < 0,1) trùng ≥ 95%.
- **Nếu cổng P(yes) trượt:** không chạy kiểm chứng đầy đủ. Các dòng có VF trùng với dòng không VF, và R1 đọc trên A1 (U2m3) thay vì M.
- Sinh mẫu phải thành công 6/6 clip, nếu không notebook dừng.

## 5. Các dòng báo cáo (bắt buộc hết; không chọn dòng nào sau khi thấy điểm)
`v2_score.py`, mỗi tập chạy **đúng một lần** sau khi output của tập đó về đủ:
- M = X-U2m3 + VF (phương pháp, chốt trên dev 30/11); A1 = X-U2m3; A4 = X-U0 + VF; A5 = X-U0; GREEDY = greedy của X.
- A2 = X-U2m2 + VF, A3 = X-U2m2: chỉ có ở OV-MERD+ (m theo quy trình gán nhãn, đăng ký 30/11). Ở EmoS-MELD m = 1, tức U0.
- D-U0, D-U2m3, D-GREEDY (sinh trực tiếp).
- Mỗi dòng báo: EW-F level 1 (metric corpus chính thức), P, R, số nhãn trung bình mỗi tập, **S − S_perm** (S_perm là điểm trung bình qua 20 hoán vị dự đoán giữa các clip, seed 11).
- Bootstrap ghép cặp theo clip, 2.000 lượt, seed 7.
- Clip phải có đủ 16 mẫu ở cả X và D thì mới được chấm. Báo số clip được chấm trên tổng số.

## 6. Quyết định đăng ký trước, kèm power
SE lấy từ các lượt chạy trước; MDE tính ở power 80%, α = 0,05 hai phía (MDE ≈ 2,8 × SE).

| Mã | Tập | Giả thuyết | Quy tắc | SE ước lượng → MDE | Hiệu ứng kỳ vọng |
|---|---|---|---|---|---|
| R1 | OV-MERD+ | Tái lập: M > GREEDY | cận dưới CI của M − GREEDY > 0 | 1,13 (tầng 7) → 3,2 | +8,56 (tầng 7, transformers) |
| R1 | EmoS-MELD-2 | M > GREEDY | như trên | 1,42 ở n = 400 (P13), co về n = 1.932: 0,64 → 1,8 | +5,34 (P13, pipeline cũ, MBR − GREEDY) |
| **H3** | EmoS-MELD-2 | **Dự đoán RQ3:** U2m3 − U0 < 0 | cận trên CI của A1 − A5 < 0 | 0,72 ở OV-MERD+ (tầng 7), co về n = 1.932: 0,38 → 1,1 | **khoảng −3,0** (bên dưới) |
| T9v | dev | D-U2m3 không kém X-U2m3 | cận dưới CI của (D-U2m3) − (X-U2m3) > −1,0 | MDE tầng 3 khoảng 1,0 | không có dự đoán hướng |

**Cơ sở của dự đoán H3:**
- Dữ liệu: U2m3 − U0 bằng +3,47 trên dev (6,23 nhãn/clip) và +0,32 trên OV-MERD+ (3,84 nhãn/clip).
- Ngoại suy tuyến tính theo độ dày nhãn tham chiếu cho độ dốc 1,32 điểm mỗi nhãn. Ở EmoS-MELD (1,31 nhãn/clip) dự đoán là 0,32 − 1,32 × 2,53 ≈ **−3,0**.
- Đây là dự đoán định lượng thô cho RQ3. Phần hình thức hóa (ngưỡng tối ưu theo P̄, R̄ của corpus) sẽ được viết trước khi chấm EmoS-MELD-2.

SE của H3 và của R1 trên EmoS là ước lượng co giãn theo √n từ tập khác, giả định phương sai mỗi clip tương đương. Tôi ghi nguyên giả định này.

## 7. Hệ quả cho bài
- **Số chính trong bài lấy từ engine vLLM** cho cả ba tập. Tầng 7 trên transformers (68,40 / 59,84, chấm ngày 01/12) giữ nguyên là kết quả đăng ký trước đầu tiên, báo ở phụ lục cùng mức chênh giữa hai engine.
- R1 trượt ở một tập: báo thẳng. Claim "không huấn luyện mà hơn greedy" khi đó chỉ còn đúng cho tập kia.
- H3 đúng: RQ3 có một dự đoán đăng ký trước đã được xác nhận. Khi đó hiệu chỉnh độ dày trên vài clip của tập đích trở thành đề xuất chính của bài.
- H3 sai: báo là dự đoán sai và phân tích cơ chế (P, R) như mô tả.
- T9v không kém hơn: sinh trực tiếp được nêu như biến thể rẻ (khoảng 5 giây/clip so với 12 giây/clip, chưa tính extractor).

## 8. Phân tích đọc nhãn test, ngoài mục 5 (đăng ký trong một addendum, commit trước khi chạy)
- Các phân tích B (họ bộ giải mã: MBR, TOPK, vote, USC), C (regret của việc chọn mẫu; lợi ích trên nhóm clip có chữ ký nhóm mới), D (ablation utility), F (dịch chuyển độ dày tự nhiên qua ba tập), J (headroom) trên OV-MERD+ và EmoS-MELD-2 chỉ chạy sau khi có addendum.
- Addendum nêu đủ: bảng, đại lượng, cách tính CI.
- Mọi phân tích này là **mô tả**, không chọn phương pháp hay tham số trên test.
- `v2_score.py` chỉ chấm các dòng ở mục 5.

## 9. Kiểm thử trước khi commit (container CPU)
- `v2_verify.py` với vLLM giả lập:
  - P(yes) khớp tính tay (sigmoid(−0,3 + 1,5) = 0,7685);
  - ca một phía cho ra 1,0;
  - clip không có ứng viên cho ra danh sách rỗng;
  - batch lỗi thì chạy lại từng clip;
  - chạy lại thì không làm lại clip đã xong.
- `v2_score.py` với dữ liệu tổng hợp và GT giả trên cả ba tập:
  - metric chính thức khớp metric nhanh ở mọi dòng;
  - quyết định in đúng;
  - EmoS-MELD-2 lọc đúng (một khóa ngoài tập bị bỏ).
- `v2_emos_split.py` trên repo EmoS công khai: 2.732 / 400 / 400 → 1.932.
- `build()` dựng đúng input ở cả 3 mức độ phân giải (test trước đó).

## 10. Amendment 1 (2026-12-06, trước khi chấm bất kỳ tập nào; chưa đọc nhãn nào của lượt chạy)
**Trạng thái lượt 1** (3 session, code commit 3dd346c; chỉ số đếm, không điểm):

| Lượt | Cổng QA P(yes) | Sinh mẫu ok (X / D) | Trích nhãn | P(yes) |
|---|---|---|---|---|
| A dev | r 0,998; VF trùng 100% → PASS | 996 / 997 trên 1.000 | 996 | 996 |
| B OV-MERD+ | r 0,997; 100% → PASS | 527 / 527 trên 532 | 527 | 527 |
| C EmoS-MELD-2 | r 0,995; 100% → PASS | 1.883 / 1.883 trên 1.932 | 1.883 | 1.684 (hết giờ session) |

- Tỉ lệ mẫu tự kết thúc 99,3–100%. Không clip nào phải hạ độ phân giải.
- Tốc độ: 4,8–7,9 giây/clip cho prompt chính thức; kiểm chứng 3,8–7,6 giây/clip.

**Lỗi:**
- Cả 58 clip lỗi (A 4, B 5, C 49) đều là clip có prompt dài hơn `max_model_len` 8.192 (dài nhất 9.859 token).
- Ở lần thử lại với độ phân giải thấp hơn, vLLM báo `ValueError: Video doesn't have audio track with audio_in_video=True`. Nguyên nhân của lỗi thứ hai chưa xác định.

**Sửa (áp dụng cho phần còn lại của lượt chạy):**
- `max_model_len` = 16.384 cho cả sinh mẫu và kiểm chứng. Các clip này chạy ở độ phân giải gốc, không cần bước lùi. Qwen2.5-Omni-3B hỗ trợ ngữ cảnh 32.768 token.
- Clip đã xong không chạy lại. Với prompt ≤ 8.192 token, `max_model_len` không đổi phép tính.
- Lượt C chạy tiếp phần kiểm chứng còn thiếu (199 clip).

**Không đổi:** quy tắc quyết định (mục 6), các dòng (mục 5), cổng QA.

**Lý do không chấm ngay:**
- Các clip lỗi là tập con có hệ thống (video dài), không phải ngẫu nhiên.
- Mục 5 yêu cầu chấm khi output của tập đã đủ.

**Ghi chú thêm cho amendment 1 (2026-12-06, vẫn trước khi chấm):**
- Lần chạy lại thứ nhất hoàn tất phần kiểm chứng còn thiếu của C (P(yes) 1.883/1.883).
- 58 clip dài vẫn lỗi vì notebook trên Kaggle là bản cũ, không truyền `--max_model_len` (log ghi 8.192).
- Sửa: giá trị mặc định của `--max_model_len` trong `v1_vllm_omni.py` và `v2_verify.py` đổi thành 16.384, nên notebook bản nào cũng dùng đúng giá trị này.
- Mọi điều khác không đổi.

## 11. Addendum 1: các phân tích đọc nhãn test (2026-12-06, commit trước khi `v3_analysis.py` đọc nhãn test)
**Bối cảnh, ghi trung thực:**
- Các dòng ở mục 5 đã được chấm (`explore/ovmer/v2_report_2026-12-06.md`). Vì vậy tôi đã biết: trên EmoS-MELD-2, U0 hơn M 3,65 điểm; trên OV-MERD+, M hơn U0 0,71.
- Addendum này hỏi điều **chưa biết**: **chỉ vài clip có nhãn của tập đích có đủ để chọn đúng độ dày hay không**.
- Code: `explore/ovmer/v3_analysis.py`. Đã chạy trên dev (phân tích tự do) và chạy với GT giả trên EmoS-MELD-2 để kiểm tra code.
- Mỗi tập test chạy **đúng một lần** sau commit này.

**E1. Hiệu chỉnh độ dày bằng vài clip có nhãn của tập đích (quyết định H4)**
- Họ bộ giải mã: CD(β) = CONSTRUCT với utility F_β trên mỗi wheel (`p16_density.construct_beta`: 12 ứng viên, tối đa 8 nhãn), β ∈ {0,5; 0,6; 0,7; 0,8; 0,9; 1,0; 1,25; 1,5; 2,0; 2,5; 3,0}.
- Lý do chọn F_β thay vì U2m: F_β đi được về cả hai phía (β < 1 cho tập thưa hơn U0), còn U2m chỉ làm tập dày lên.
- Quy trình, với k_cal ∈ {10, 20, 50}:
  1. 200 lượt rút ngẫu nhiên k_cal clip làm tập hiệu chỉnh (seed 100 + t).
  2. β̂ là β có EW-F corpus cao nhất trên tập hiệu chỉnh; nếu hòa, chọn β gần 1 nhất theo thang log.
  3. Chấm CD(β̂) trên các clip còn lại, so với M (cấu hình chốt trên dev) và A5 (U0) trên đúng các clip đó.
- Điểm ước lượng là trung bình qua 200 lượt rút. CI: mỗi lượt rút lấy một bootstrap ghép cặp của các clip còn lại (seed 7 + t), rồi lấy phân vị 2,5 / 97,5 của 200 hiệu. CI này gộp cả biến thiên do chia tập lẫn do lấy mẫu.
- **H4 (k_cal = 20):**
  - EmoS-MELD-2: CD(β̂) − M có cận dưới CI > 0.
  - OV-MERD+: CD(β̂) − M có cận dưới CI > −1,0 (không kém hơn).
- **Power:**
  - Trên dev, độ rộng nửa dưới của CI ở k_cal = 20 là 2,4 điểm (−0,64 [−3,06; +0,36]).
  - Hiệu ứng kỳ vọng trên EmoS-MELD-2 khoảng +3,5 (A5 − M = +3,65, trừ nhiễu do chọn β trên 20 clip).
  - MDE xấp xỉ 2,4 nếu độ biến thiên giống dev. Đây là ước lượng chuyển từ dev, tôi ghi giả định này.

**E2.** Cùng quy trình hiệu chỉnh cho luật vote của Agent-MER (giữ nhãn có trong ≥ k của 16 mẫu, k = 1..16). Báo CD(β̂) − vote(k̂). Chỉ mô tả.

**B. Họ bộ giải mã không hiệu chỉnh** (mô tả):
- Các dòng: GREEDY, TOPK, VOTE (đa số), MBR (mẫu hoặc greedy có utility kỳ vọng cao nhất), A5, M, CD(1,0).
- Mỗi dòng báo: EW-F, P, R, số nhãn/tập, S − S_perm.
- Kèm CD(β) trên toàn tập và β oracle, chỉ mô tả vì β oracle dùng mọi nhãn.
- USC (2512.20938) cần GPU, chưa có trong addendum này.

**C. RQ2** (mô tả):
- Nhóm "mới" là các clip mà chữ ký nhóm 5 wheel của tập A5 không trùng với mẫu nào. Định nghĩa này không dùng nhãn.
- Báo A5 − MBR trong từng nhóm (bootstrap 2.000, seed 7).
- Dự đoán (đã ghi trong `ideas/F1_RQ_review_2026-12-05.md` mục 2): lợi ích dồn vào nhóm "mới". Trên dev: +3,40 ở nhóm mới so với −0,02 ở nhóm còn lại.

**J. Headroom** (mô tả):
- Tỉ lệ nhóm GT wheel-1 nằm trong hợp 16 mẫu.
- Oracle chọn mẫu tốt nhất cho mỗi clip.

**Kết quả trên dev (phân tích tự do, chạy trước commit này):**
- CD(β̂) − M ở k_cal = 20: −0,64 [−3,06; +0,36]. Đúng kỳ vọng, vì M được chọn trên chính dev.
- CD(β̂) − A5: +3,33 [+1,19; +4,81].
- β oracle trên dev là 2,5.
