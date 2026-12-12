# F1: tái cấu trúc so sánh (hai bảng, bỏ dev) và missing modality — kế hoạch, 2026-12-10

User chốt (2026-12-10): bỏ khái niệm tập dev; tách so sánh decoder thành hai bảng; chạy CONSTRUCT ở A+T và V+T cho bảng so sánh với hệ đã công bố. Chưa rebuild PDF; triển khai sau khi hạn mức reset.

## 1. Quyết định đã chốt
- **Không còn tập dev.** MER2025-FG thành tập đánh giá thứ tư (cùng MER2026-FG, OV-MERD+, EmoS-MELD). CONSTRUCT không có tham số chọn trên dev.
- **Bảng A (không dùng nhãn):** Greedy, MBR, USC-text, USC-self, Top-k, Majority, CONSTRUCT (β = 1); 4 tập × 2 backbone. Số hiện có: CONSTRUCT đứng đầu mọi ô (7B OV-MERD+ hơn MBR +0,30, CI chứa 0).
- **Bảng B (có thông tin tập chấm, cận trên cho mọi phương pháp):** mỗi phương pháp được một tham số chọn trên chính tập chấm (max EW-F): k-of-N (k ∈ 1..16), Threshold (τ ∈ 0,05..1,00 bước 0,05), CONSTRUCT (β ∈ 0,5..3,0 bước 0,25; utility F_β, M = 6, K = 12). Ghi tham số đã chọn trong ngoặc. Đóng khung: "mirrors the leaderboard-based selection of the original systems; an upper bound for every method". Thăm dò (chưa CI):

| | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| 7B k-of-N | 67,94 (2) | 73,42 (3) | 68,20 (3) | 57,40 (4) |
| 7B Threshold | 67,84 (0,10) | 75,21 (0,25) | 68,70 (0,35) | 57,74 (0,45) |
| 7B CONSTRUCT-β | 69,11 (2,25) | 74,24 (2,0) | 70,26 (1,75) | 59,99 (1,0) |
| 3B k-of-N | 68,02 (2) | 73,01 (3) | 66,43 (2) | 56,77 (3) |
| 3B Threshold | 68,56 (0,15) | 74,80 (0,30) | 67,39 (0,35) | 57,53 (0,35) |
| 3B CONSTRUCT-β | 69,19 (2,25) | 73,64 (1,75) | 68,97 (1,75) | 59,54 (0,75) |

  CONSTRUCT-β thắng 3/4 tập ở cả hai backbone; thua Threshold trên MER2026-FG (−0,97 / −1,16).
- **Bảng C (hệ đã công bố, OV-MERD+):** giữ CONSTRUCT β = 1 (không dùng nhãn); thêm ô A+T và V+T cho Omni-3B/7B (mục 2).
- Mô tả hai bài gốc: "selected with leaderboard feedback" (MultiMER §3.3: τ = 0,28/0,30 mỗi cấu hình nộp một lần lên leaderboard test; Agent-MER §4.4: k phân tích trên OV-MERD, nộp k ∈ {3,4,5}). Không viết "tuned on the test set".
- Không thêm module adaptive (thăm dò 2026-12-10: đám đông không biết độ dày nhãn — số nhóm/câu trả lời và entropy cao nhất trên EmoS-MELD, tập thưa nhất; mọi cách a–f và E đều cần thông tin nhãn hoặc đi sai chiều).

## 2. Missing modality (A+T, V+T) cho Bảng C
- **Mục tiêu:** điền ô A+T và V+T của Omni-3B/7B + CONSTRUCT trong bảng hệ đã công bố (AffectGPT, AffectGPT-RL, Light-MER, PandaGPT, EmoAgent-R1, VEENA có số A+T hoặc V+T).
- **Cần xác minh trước (đọc full text):** định nghĩa V trong MER-UniBench / AffectGPT-RL (frame thô hay ảnh mặt), T là phụ đề. Ghi khác biệt vào caption nếu có.
- **Cài đặt:** thêm cờ `--modalities {avt,at,vt}` vào `explore/ovmer/v1_vllm_omni.py` (A+T: audio + phụ đề, không frame; V+T: frame + phụ đề, không audio, `use_audio_in_video=False`). Cấu hình đóng băng khác giữ nguyên (S2, 16 mẫu, extractor X0, vLLM 0.34, seed). Greedy chạy kèm để có dòng tham chiếu (rẻ).
- **Phạm vi:** OV-MERD+ 532 clip × 2 backbone × 2 điều kiện. Ước lượng: A+T nhanh hơn (không token hình); tổng khoảng 6–8 GPU-giờ → 1–2 session Kaggle. Notebook mới `33_missing_modality.ipynb`.
- **Cổng QA (§4.6):** test nội dung input (A+T: prompt không có `<|VIDEO|>`, có `<|AUDIO|>`; V+T: ngược lại, frame khác nhau, trải đều); smoke 6 clip, Claude đọc 2–3 mô tả; số prompt token hợp lý.
- **Đăng ký:** chỉ khóa cấu hình và cách chấm (mô tả, không có quyết định thống kê; so sánh giữa các bài). Có thể chấm thêm MBR/Greedy từ cùng output (CPU) cho phụ lục.

## 3. Việc CPU (từ output đã có)
1. Bảng B: chấm lại với tham số chọn, paired bootstrap CI (2.000 lần, seed cố định) cho CONSTRUCT-β − Threshold và − k-of-N tại tham số đã chọn; ghi rõ CI không tính hiệu ứng chọn tham số.
2. Bảng A: chấm lại 4 tập không có cột dev; CI cho CONSTRUCT − MBR, − Greedy, − USC trên MER2025-FG (trước đây là dev nên chưa có CI).
3. Bảng tune chéo (phụ lục) thêm β; ghi kết quả đăng ký trước của bản tune trên MER2025-FG (D7, H7) một câu trong phụ lục.
4. Dữ liệu Hình độ dày mới (mục 4).
5. File thống kê "đám đông không biết độ dày" (tổng hợp): nhóm/tham chiếu, nhóm/câu trả lời, entropy, ρ theo clip, 4 tập × 2 backbone.

## 4. Hình cần sửa
| Hình | Thay đổi |
|---|---|
| Teaser (EW-F theo N, 7B, OV-MERD+) | Không đổi |
| Hình 2 (pipeline/case) | Không đổi |
| Emotion wheel | Không đổi |
| EW-F theo độ trễ | Không đổi |
| RQ1 (4 ô), RQ2 (4 ô), entropy (phụ lục) | Bỏ dấu † / chữ "dev" ở ô MER2025-FG |
| **Độ dày (§4.4)** | **Vẽ lại hoàn toàn.** Đề xuất: trục x = từ/tham chiếu; trục y = β* của CONSTRUCT (và τ* của Threshold, trục phụ hoặc ô thứ hai); điểm = 4 tập tự nhiên; đường = MER2025-FG làm thưa nhãn (k = 1..6, trung bình 20 lần rút). Bỏ biến thể thiên recall. |
| Bảng theo N (phụ lục C) | Bỏ k-of-N/Threshold (đang cố định k = 2, τ = 0,10 chọn trên dev) hoặc dùng tham số chọn trên từng tập; đề xuất chỉ giữ decoder không dùng nhãn |

## 5. Các phần cần viết lại
- **Abstract:** 4 tập đánh giá; không dùng nhãn, CONSTRUCT hơn mọi decoder không dùng nhãn trên cả 4 tập; khi mọi phương pháp được một tham số chọn bằng nhãn tập chấm, CONSTRUCT đứng đầu 3/4; 68,52 trên OV-MERD+ không cần huấn luyện; tham số tối ưu của mọi phương pháp đi theo độ dày tham chiếu, đám đông không biết độ dày.
- **Intro:** câu "one of which serves for development" bỏ; đóng góp Performance viết lại theo hai bảng.
- **§3 Method:** thêm một câu và một phương trình F_β như tổng quát hóa của utility (β = 1 mặc định); chi tiết ở phụ lục A.
- **§4.1 Setup:** bỏ dev; mô tả hai giao thức (không dùng nhãn / một tham số chọn trên tập chấm, lưới tìm kiếm); giao thức missing modality.
- **§4.2 Main results:** đoạn Bảng A; đoạn Bảng B; đoạn hệ SFT/RL (Bảng C có A+T, V+T); đoạn chi phí (giữ).
- **§4.3 RQ1/RQ2:** bỏ "development"; số MER2025-FG giữ nguyên.
- **§4.4 Độ dày:** (i) tham số tối ưu đi theo độ dày (τ* 0,10/0,25/0,35/0,45; β* 2,25/2,0/1,75/1,0 ở 7B, theo thứ tự MER2025-FG, MER2026-FG, OV-MERD+, EmoS-MELD); (ii) đám đông không biết độ dày → không decoder nào không dùng nhãn tự chỉnh được; (iii) làm thưa nhãn có kiểm soát; (iv) tham số chuyển giữa các tập thì mọi phương pháp hỏng (phụ lục). Bỏ biến thể thiên recall và câu "predicted before evaluating".
- **Conclusion, Limitations:** chỉnh theo claim mới; limitation: chỉnh theo độ dày cần thông tin về quy trình gán nhãn.
- **Phụ lục B:** bỏ biến thể thiên recall và chữ dev; thêm giao thức Bảng B và missing modality.
- **Macro/nhãn:** `\dev` và cột xám trong Bảng 1 (commit 6451b68) bỏ đi; `app_lobo.tex` cập nhật thêm β.

## 6. Thứ tự triển khai
1. Xác minh định nghĩa A+T/V+T của MER-UniBench; viết cờ modality, test QA, notebook 33; user chạy Kaggle.
2. Trong lúc chờ GPU: việc CPU mục 3.
3. Viết lại các phần mục 5, các bảng, vẽ lại Hình độ dày, bỏ dấu dev ở các hình.
4. Điền ô A+T/V+T khi có output; build PDF một lần (placeholder Hình 2), kiểm 8 trang, commit.

## 7. Brainstorm bổ sung (2026-12-10, user hỏi; chưa triển khai)

### 7a. 7B làm backbone đại diện, thêm 1–2 họ model mở cùng cỡ
- Đồng ý: một họ model duy nhất (Qwen2.5-Omni) là phản biện dễ đoán nhất. 7B làm đại diện trong mọi bảng chính; 3B chuyển xuống phụ lục thành phân tích theo cỡ model (số đã có, không tốn GPU).
- Tiêu chí chọn họ thứ hai/thứ ba (phải kiểm từng mục trước khi chọn, chưa kiểm):
  1. Nhận cả audio lẫn video trong một lượt (để A+V+T; A+T và V+T là tập con).
  2. Có trong registry của vLLM 0.34 (nếu chỉ chạy được bằng transformers thì chậm khoảng 10 lần, không khả thi cho 4 tập × 16 mẫu).
  3. Chạy fp16 trên 2 T4 (không bf16), ≤ khoảng 8B tham số.
  4. Không huấn luyện trên dữ liệu MER-series, MELD hay dữ liệu cảm xúc khác trùng tập test (đọc tài liệu dữ liệu huấn luyện). Model đã tinh chỉnh cho cảm xúc (ví dụ HumanOmni) phá câu chuyện "MLLM tổng quát đông cứng" và có rủi ro rò rỉ.
  5. License cho phép dùng nghiên cứu.
- Ứng viên cần kiểm (tên lấy từ kiến thức nền, chưa xác minh): MiniCPM-o 2.6, Baichuan-Omni-1.5, Ola-7B, VITA-1.5, video-SALMONN 2, Phi-4-multimodal, Gemma 3n.
- Chi phí ước lượng mỗi họ: 4 tập (4.461 clip) × khoảng 16 s/clip trên 2 T4 ≈ 20 GPU-giờ cho 16 mẫu + greedy, cộng USC-self/USC-text; khoảng 2–3 session Kaggle.
- Cần đăng ký trước (prereg 4): cấu hình đóng băng giống Omni (prompt mô tả chính thức, extractor, S2, 16 mẫu), quyết định: CONSTRUCT > Greedy, > MBR, > USC trên từng tập; Bảng B mô tả.

### 7b. Chi phí suy luận tương ứng các bảng kết quả
- Bảng A (decoder không dùng nhãn): mọi decoder dựa trên mẫu dùng chung chi phí sinh 16 mẫu + trích nhãn; khác nhau ở phần cộng thêm: MBR cần câu trả lời greedy; USC-text thêm một lượt LLM đọc 16 mô tả; USC-self thêm một lượt backbone có video + 16 mô tả (prefill dài); Top-k/Majority/CONSTRUCT chỉ tốn ms trên CPU. Đã đo: greedy, 16 mẫu, trích nhãn, quyết định CONSTRUCT 7 ms. Chưa đo: USC-text, USC-self, MBR (CPU).
- Bảng B (một tham số chọn bằng nhãn): chi phí suy luận giống hệt Bảng A; khác biệt là chi phí chọn tham số (CPU, vài giây đến vài phút trên lưới) và lượng nhãn cần (toàn bộ tập chấm). Không đáng một bảng riêng: thêm hai cột "nhãn cần" và "thời gian chọn" vào Bảng B hoặc một câu.
- Bảng C (hệ đã công bố): chi phí huấn luyện theo bài gốc (GPU, epoch, dữ liệu; phải đọc từng bài) + độ trễ suy luận đo trên cùng 2 T4 khi có checkpoint. Đã đo AffectGPT-RL; ứng viên đo thêm (cần kiểm checkpoint công khai): AffectGPT, R1-Omni, Emotion-LLaMA.
- Ngân sách trang: không đặt 3 bảng chi phí trong phần chính. Đề xuất một bảng chi phí chính gồm ba khối khớp A/B/C (backbone 7B), hình EW-F theo độ trễ; bảng chi tiết theo decoder, theo họ model và 3B ở phụ lục.

## 8. Chọn 2 họ backbone mới (kiểm tra 2026-12-12; user chốt: 2 họ hay gặp trong research, kết quả vào Bảng 1 phần chính; một bảng chi phí ba khối)
- **Tần suất trong full text các bài OV-MER đã tải** (scratchpad `ovsweep/`, 40+ bài; đếm theo từ): Qwen2.5-Omni 11 bài; HumanOmni 8 (2601.16449 Bảng: HumanOmni-7B, HumanOmniV2-9B; R1-Omni dựng trên HumanOmni); MiniCPM-o 2 (2601.16449 dùng MiniCPM-o-2.6-8B làm backbone so sánh §ablation; Nano-EmoX 2603.02123 Bảng so sánh có MiniCPM-o-2.6, Qwen2.5-Omni-7B, Ola-Omni-7B); Ola-Omni-7B 1; Qwen3-Omni 2.
- **Registry vLLM 0.34** (`vllm/model_executor/models/registry.py` tại tag v0.34.0, HTTP 200): có `MiniCPMO` (image + video + audio, `minicpmo.py`), `Phi4MMForCausalLM` (image + audio), `Gemma3nForConditionalGeneration` (image + audio), Qwen3-Omni MoE. **Không có** Ola (`OlaQwenForCausalLM`), HumanOmni (`HumanOmniQwen2ForCausalLM`), VideoLLaMA2-AV (`Videollama2Qwen2ForCausalLM`) → chỉ chạy được bằng code riêng/transformers (ước lượng khoảng 10 lần chậm hơn, khoảng 200+ GPU-giờ cho 4 tập, không khả thi).
- **HF (API, 2026-12-12):** openbmb/MiniCPM-o-2_6 (apache-2.0, không gated, 8B, LLM Qwen2.5-7B); openbmb/MiniCPM-o-4_5 (apache-2.0, 9B, LLM Qwen3-8B); microsoft/Phi-4-multimodal-instruct (MIT, 5,6B, image + audio cùng lúc theo model card, vision/speech qua LoRA); google/gemma-3n-E4B-it (gated manual, license Gemma); THUdyh/Ola-7b (apache-2.0); StarJiaxing/HumanOmni-7B (không ghi license); DAMO-NLP-SG/VideoLLaMA2.1-7B-AV (apache-2.0).
- **Kết luận:** MiniCPM-o-2.6 là họ duy nhất vừa hay gặp trong bài OV-MER vừa chạy được trên vLLM với cả video và audio → họ thứ hai. **User chốt 2026-12-12: chỉ thêm MiniCPM-o (không có họ thứ ba).** Định nghĩa V của nhóm AffectGPT = ảnh mặt (2501.16566), của mình = frame thô → caption Bảng hệ đã công bố.
- Rủi ro chung: MiniCPM-o-2.6 báo cáo MELD emotion trong model card (đánh giá audio) → EmoS-MELD có thể trùng dữ liệu huấn luyện của backbone; rủi ro này cũng có với Qwen2.5-Omni; ghi vào Limitations cho mọi backbone. fp16 trên T4 với model huấn luyện bf16: kiểm bằng cổng QA (NaN, tự kết thúc, đọc mô tả).

### 8a. Phương án cho họ thứ ba
| Phương án | Hay gặp trong OV-MER | vLLM | Ghi chú |
|---|---|---|---|
| Phi-4-multimodal (Microsoft, 5,6B, MIT) | không thấy trong 40+ bài | có (image + audio; video = nhiều frame) | Vision và speech là hai LoRA; cần kiểm vLLM có nhận input hình + âm cùng lúc không |
| Gemma 3n E4B (Google) | không thấy | có (image + audio) | Gated manual, user phải xin quyền; rủi ro fp16 |
| Ola-Omni-7B / HumanOmni-7B / VideoLLaMA2-AV | có (1 / 8 / vài bài) | không | Chạy bằng code riêng, khoảng 200+ GPU-giờ; HumanOmni huấn luyện trên dữ liệu người (cần kiểm dữ liệu cảm xúc, nguy cơ rò rỉ) |
| MiniCPM-o-4.5 (cùng hãng với 2.6) | không (mới, 02/2026) | có (cùng kiến trúc MiniCPMO) | Không phải họ khác so với 2.6 |

## 9. Brainstorm: đo chi phí sao cho CONSTRUCT rẻ nhất một cách bảo vệ được (2026-12-12; chưa triển khai)
Nguyên tắc: không chọn cách đo làm đối thủ chậm đi giả tạo (reviewer sẽ thấy); thắng bằng cách (i) đo đúng đại lượng của phương pháp, (ii) so trong cùng điều kiện, (iii) tính đủ chi phí của đối thủ, (iv) có điểm vận hành rẻ. Số đã đo (2 T4, B = 1): Omni-7B greedy 13,96 s; CONSTRUCT N = 4/8/16: 17,90/19,79/22,23 s (prefill 3,46, decode 15,93, trích 2,31, quyết định 0,007); AffectGPT-RL 2,29 s (không tính trích ảnh mặt OpenFace).

### 9a. Điều chỉnh cách trình bày (không cần GPU)
1. **Chi phí riêng của phương pháp = so với greedy cùng backbone:** N = 4/8/16 thêm 28% / 42% / 59% độ trễ cho +4,6 / +6,3 / +6,6 EW-F (OV-MERD+, 7B). Đây là con số chính trong text.
2. **Điểm vận hành hòa vốn:** N nhỏ nhất mà CONSTRUCT ≥ AffectGPT-RL là N = 8 (68,19 ở 19,8 s); nêu thay cho N = 16.
3. **Hai đại lượng:** độ trễ (B = 1) và throughput (GPU-giây/clip khi gửi lô, 7B 26,5 so với greedy 11,7). Ghi rõ engine của mỗi hệ (vLLM cho mình; code chính thức HF cho AffectGPT-RL).
4. **Chi phí huấn luyện:** cột "training" (AffectGPT-RL: SFT trên 31k clip MER-Caption+ rồi GRPO tối đa 60 epoch trên A100; mình: không). Không quy đổi thành GPU-giờ vì bài gốc không báo thời gian huấn luyện.
5. Không claim CONSTRUCT rẻ hơn AffectGPT-RL lúc suy luận (sai: chậm khoảng 10 lần). Claim đúng: rẻ nhất trong các decoder nhiều mẫu ở cùng mức EW-F, và là cách duy nhất đạt mức SOTA mà không huấn luyện.

### 9b. Đo bổ sung (GPU, notebook đo thời gian mới, sau smoke MiniCPM-o)
1. **Khối A của bảng chi phí:** độ trễ USC-text (thêm một lượt LLM đọc 16 mô tả) và USC-self (thêm một lượt backbone có video + 16 mô tả, prefill dài); MBR = 16 mẫu + greedy gửi cùng lúc (một lô) so với tuần tự. Kỳ vọng [đánh giá]: CONSTRUCT ≤ mọi decoder nhiều mẫu, vì không cần greedy và không cần lượt chọn.
2. **Tính đủ chi phí của AffectGPT-RL:** thời gian trích ảnh mặt (OpenFace) mỗi clip, vì code chính thức cần ảnh mặt đã cắt; hiện bị loại khỏi 2,29 s. Cần kiểm OpenFace cài được trên Kaggle (CPU) trước.
3. **Điểm vận hành rẻ (notebook 32, E0–E5):** CUDA graphs (không đổi output, chỉ đo lại thời gian); giảm độ phân giải frame; AWQ 1 GPU; mỗi cái đổi output phải kiểm EW-F trên đủ tập trước khi báo.
4. **Đuôi độ dài:** độ trễ decode của 16 mẫu song song do mẫu dài nhất quyết định; đo phân phối độ dài lớn nhất trong 16 mẫu (CPU, từ output đã có) để xem giới hạn max_tokens có cắt được đuôi không. Rủi ro: prompt chính thức để kết luận cảm xúc ở cuối mô tả, cắt đuôi có thể mất kết luận → chỉ làm nếu tỉ lệ mẫu bị cắt nhỏ và EW-F không đổi.
   **Kết quả (CPU, 2026-12-12, Omni-7B, OV-MERD+, 532 clip):** trung bình 159 token/mẫu; mẫu dài nhất trong 16 mẫu có trung vị 216, p90 258 (tỉ lệ dài nhất/trung bình 1,34). Cắt ở 256 token chỉ chạm 0,8% mẫu (11,5% clip) và giữ trung bình mẫu dài nhất ở 216 → **không có lợi, bỏ**. Độ trễ decode do số bước (khoảng 216) nhân thời gian mỗi bước; đòn bẩy còn lại là làm mỗi bước nhanh hơn (CUDA graphs, lượng tử hóa).
5. **(Tùy chọn, mở rộng phạm vi)** CONSTRUCT trên 16 mẫu của chính AffectGPT-RL (câu trả lời khoảng 12 token): chi phí cộng thêm nhỏ, cho thấy phương pháp bổ sung cho mô hình đã huấn luyện. Không thuộc câu chuyện training-free; chỉ làm nếu user muốn.

### 9c. Notebook 34 (viết 2026-12-12, chưa chạy)
`explore/ovmer/34_v18_cost.ipynb` (sinh bằng `make_nb34.py`), `v11_timing_n.py` mở rộng (--family minicpmo, --joint, --usc_self; extract --usc_text, --decoders), `v18_cost_summary.py`. 48 clip OV-MERD+ như notebook 30–31, B = 1, cache xóa trước mỗi lần đo; Omni-7B và MiniCPM-o-2.6 (TP 2): N = 4/8/16, greedy, prefill, joint (greedy + 16 mẫu một lần gọi = chi phí thật của MBR), USC-self; extractor: trích nhãn theo clip, USC-text, thời gian CPU của mọi luật; cuối cùng CUDA graphs (eager 0) trên 24 clip. Bảng: độ trễ và GPU-giây của từng decoder dựng từ các phần đo (GPU-giây không tính phần CPU). Kiểm thử: vLLM giả cho cả hai họ model (đủ mọi loại bản ghi), tổng hợp trên dữ liệu giả, mô phỏng 2 session (cắt giữa chừng rồi chạy tiếp). OpenFace chưa đưa vào (chưa kiểm được việc cài trên Kaggle).
