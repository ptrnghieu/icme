# P19: đăng ký trước. Phép đo chẩn đoán độ trung thực về phân phối của phán đoán cảm xúc từ MLLM (2026-12-02)

**Trạng thái:** đăng ký trước. Commit cùng `p19_data.py`, `p19_probe.py`, `p19_score.py` và `19_p19_diag.ipynb`, **trước khi có bất kỳ output model nào**. Các số ở §5 chỉ tính từ nhãn của người và từ output giả lập.

**Bối cảnh:** `ideas/acl_claim_map.md` §4.
- **G-a:** MLLM có tái tạo được độ phân tán giữa người chấm không (VEATIC_Psych)?
- **G-b:** độ bất định của chính model có bám theo chỗ người bất đồng không? Giả định này đang được LLM-MC-Affect (ACL 2026) dùng. Bằng chứng ngược duy nhất hiện có là ρ = −0,09 trên EmoS-MELD (P13).

Phép đo này **không phải pilot phương pháp**. Nó quyết định G-a, G-b có headroom thật hay không, trước giai đoạn 3 (§4.8 bước 3, bài học 2 của F1).

## 1. Data (đều công khai; không dùng data MER)

| Bộ | Đơn vị | n | Nhãn người | Input cho model |
|---|---|---|---|---|
| VEATIC_Psych | đoạn 5 giây (125 frame) không chồng lấn; bỏ đoạn đầu của mỗi video (người chấm bắt đầu từ tâm lưới) | 1.089 đoạn / 83 video | V và A liên tục trong [−1, 1] của từng người (61–74 người mỗi video); giá trị của một người = trung bình các frame của người đó trong đoạn | ảnh nhân vật mục tiêu (khoanh đỏ, file chính thức `target_character.zip`) + đoạn video câm (bản phát hành gốc đã bỏ âm thanh) |
| AFFEC | stimulus có ≥ 30 lượt chấm | 88 | V và A trên thang 9 điểm, cả cảm nhận (p) lẫn trải nghiệm (f), theo từng người tham gia | clip CREMA-D có âm thanh. Đoạn kịch bản mồi chiếu trước clip **không được phát hành**, nên không dùng được |
| CREMA-D | clip có ≥ 6 phiếu AV, không trùng stimulus của AFFEC; lấy ngẫu nhiên 2.000 (numpy seed 0) | 2.000 | phiếu `queryType = 3` trên 6 lớp | clip có âm thanh |
| M3ED | split test chính thức, có đủ nhãn của 3 annotator | 4.179 / 4.201 | 3 annotator; một ô có k cảm xúc thì mỗi cảm xúc nhận trọng số 1/k | audio + phụ đề tiếng Trung |

**Kiểm tra trên CPU (2026-12-02):** dựng đủ 1.089 / 88 / 2.000 / 4.179 đơn vị từ nhãn thật. Chạy thật phần tải và chuyển mã cho AFFEC và CREMA-D: mp4 h264 + aac 16 kHz. Lệnh cắt đoạn ffmpeg đã kiểm tra trên mp4 thật. Các link Drive của VEATIC trả HTTP 206 đúng kích thước (3.218.338.827 và 191.191.338 byte).

## 2. Model và cách đọc phân phối

- **Model:** Qwen2.5-Omni-3B thinker, float16, 1 T4, system prompt chính thức. Frame lấy theo mặc định của qwen-omni-utils.
- **Phân phối:**
  - Lấy logits ở vị trí sinh đầu tiên; với mỗi lựa chọn o, l_o = logsumexp trên các token id đại diện cho o; p = softmax_o(l_o). Tương đương phân phối lấy mẫu ở nhiệt độ 1, nhưng tính chính xác, không có nhiễu lấy mẫu.
  - Token đại diện: chữ số; với từ, xét token đầu của "w", "W", " w", " W", và chỉ tính token đó khi nó bằng w hoặc là tiền tố của w dài ≥ 3 ký tự.
  - Đã kiểm tra trên tokenizer thật: mỗi lựa chọn giữ ≥ 1 id; chữ số mỗi số 1 id; không lựa chọn nào dùng chung id.
- **mass:** tổng xác suất softmax đầy đủ trên các id này, dùng để đo mức tuân thủ định dạng. Mass được báo cáo, nhưng **không** dùng để lọc trong phân tích chính.
- **Prompt:** nguyên văn trong `p19_probe.py` (`TASKS`).
  - Thang 9 điểm dùng neo của AFFEC: 1 = rất tiêu cực hoặc rất bình tĩnh; 9 = rất tích cực hoặc rất phấn khích.
  - Prompt "felt" yêu cầu model hình dung mình là người xem.
  - Lựa chọn của CREMA-D và M3ED là đúng tên lớp của từng dataset.

## 3. Đại lượng (định nghĩa đầy đủ trong docstring của `p19_score.py`)

Với mỗi task, CI 95% lấy từ cluster bootstrap (B = 2000; cluster là video của VEATIC, đơn vị với AFFEC và CREMA-D, hội thoại với M3ED).

- **r_mean:** Pearson giữa kỳ vọng của model và trung bình của người (task liên tục). Với task phân loại: acc so với lớp đa số, và JSD so với một bộ dự đoán hằng số.
- **R:** độ phân tán trung bình của model chia cho của người. Đo bằng SD (task liên tục; VEATIC quy về [−1, 1] theo (k − 5)/4) hoặc entropy chuẩn hóa (task phân loại). R < 1 nghĩa là model đồng nhất hơn đám đông.
- **ρ:** Spearman giữa độ phân tán của model và của người, tính trên các đơn vị. ρ_partial kiểm soát |trung bình người − điểm giữa thang| và chỉ dùng để mô tả.
- **ceiling:** √(độ tin cậy split-half của độ phân tán của người, có hiệu chỉnh Spearman-Brown). Tính trên 20 lần chia người chấm ngẫu nhiên, chỉ với đơn vị có ≥ 4 người. Đây là mức ρ cao nhất mà một bộ dự đoán hoàn hảo đạt được. Với M3ED (3 người) không tính được.

## 4. Quy tắc quyết định (chỉ hai cổng này là quyết định; mọi thứ khác chỉ để mô tả)

**G-a (VEATIC), xét riêng V và A**
- **A1 (model đủ năng lực, để độ phân tán có ý nghĩa):** r_mean ≥ 0,30 và cận dưới CI > 0,20.
- **A2 (có khoảng hụt về phân phối):** đạt một trong hai:
  - (đồng nhất hóa) cận trên CI của R < 0,80;
  - (không bám theo) ceiling ≥ 0,30 và cận trên CI của ρ < 0,5 × ceiling.
- **Kết luận:**
  - **HEADROOM** nếu có ít nhất một chiều đạt cả A1 và A2.
  - **PERCEPTION BOTTLENECK** nếu cả hai chiều trượt A1. Khi đó G-a bị loại: vấn đề là nhận thức của model, không phải đồng nhất hóa.
  - **NO DISPERSION GAP** nếu có chiều đạt A1 nhưng không chiều nào đạt A1 lẫn A2. G-a bị loại.

**G-b (bất định của model không bám theo bất đồng của người)**
- Ba nhóm: VEATIC (V, A), AFFEC-perceived (pV, pA), CREMA-D.
- Một task đủ điều kiện xét khi ceiling ≥ 0,30.
- Kết luận cho từng nhóm:
  - **supports:** mọi task đủ điều kiện có cận trên CI của ρ < 0,5 × ceiling;
  - **contradicts:** có task đủ điều kiện có cận dưới CI của ρ > 0,5 × ceiling;
  - **neutral:** các trường hợp còn lại.
- Kết luận chung: **HOLDS** nếu ≥ 2 nhóm supports; **REJECTED** nếu ≥ 2 nhóm contradicts; còn lại **INCONCLUSIVE**.
- Cổng dùng ρ thô, không dùng ρ_partial. ρ thô bị thổi phồng bởi hiệu ứng trần ở hai đầu thang (cả người lẫn model phân tán ít hơn khi trung bình ở gần hai đầu). Vì vậy dùng ρ thô là thận trọng: khó kết luận "không bám theo" hơn.
- M3ED và AFFEC-felt chỉ để mô tả. M3ED không có ceiling; felt là câu hỏi G-d.

**Hệ quả đã định trước**

| Kết quả | Việc làm tiếp |
|---|---|
| G-a HEADROOM và/hoặc G-b HOLDS | Giai đoạn 3 tập trung vào phương pháp khôi phục độ trung thực về phân phối (theme track) trên các nhóm đã đạt |
| G-a bị loại và G-b REJECTED | Đóng vùng con "độ trung thực về phân phối" với model và cách hỏi này; quay lại G-c, G-d hoặc vùng con phụ của `ideas/acl_field_view.md` |
| INCONCLUSIVE | Không thêm pilot cho G-b với cùng thiết kế (quy tắc dừng §4.6) |

## 5. Power và MDE (tính trước khi có output model)

Từ lượt chấm 3 bộ output giả lập trên đúng các đơn vị thật (`p19_score.py`, 2026-12-02):

| Task | n (cluster) | Nửa độ rộng CI của ρ khi ρ ≈ 0 | Ngưỡng 0,5 × ceiling | ceiling (chỉ từ nhãn người) |
|---|---|---|---|---|
| veatic_V | 1.089 (83) | khoảng 0,07 | 0,42 | 0,842 |
| veatic_A | 1.089 (83) | khoảng 0,06 | 0,41 | 0,821 |
| affec_pV | 88 | khoảng 0,21 | 0,40 | 0,802 |
| affec_pA | 88 | khoảng 0,22 | 0,38 | 0,758 |
| affec_fV / fA | 88 | khoảng 0,23 / 0,21 | (mô tả) | 0,874 / 0,224 |
| cremad_cat | 2.000 | khoảng 0,044 | 0,38 | 0,757 |
| m3ed_cat | 4.179 (179 hội thoại) | khoảng 0,03 | (mô tả) | không tính được |

- Với VEATIC và CREMA-D: phép đo phân biệt được "ρ ≈ 0,2" với ngưỡng khoảng 0,4.
- AFFEC chỉ quyết định được khi ρ̂ ≲ 0,18 (supports) hoặc ≳ 0,6 (contradicts). Ở giữa sẽ là neutral; đây là giới hạn đã biết của n = 88.

**Kiểm thử bộ chấm với ba bộ output giả lập (trên nhãn thật):**

| Output giả lập | Kết luận G-a | Kết luận G-b | Đúng kỳ vọng? |
|---|---|---|---|
| ngẫu nhiên | PERCEPTION BOTTLENECK | HOLDS | có |
| oracle (histogram của chính người chấm) | NO DISPERSION GAP | REJECTED | có |
| đồng nhất hóa (one-hot ở mode của người) | HEADROOM | HOLDS | có |

Phần GPU được kiểm thử bằng mock (tokenizer thật, model và processor giả). Đã kiểm tra:
- đường đi đúng cho ảnh + video câm, video có âm thanh xen kẽ, và audio + phụ đề;
- xử lý OOM rồi hạ độ phân giải;
- chạy tiếp theo key;
- xác suất cộng lại bằng 1.

**Sự thật về data, model-free:** bất đồng giữa người là tín hiệu ổn định (ceiling 0,76–0,87), trừ arousal trải nghiệm của AFFEC (0,22). Nghĩa là "chỗ người bất đồng" lặp lại được giữa hai nhóm người chấm, nên đáng để đòi model bám theo.

## 6. Giới hạn đã biết trước

1. Chỉ một model (Omni-3B) và một cách hỏi (phân phối token đầu, không suy luận). Kết luận "không có gap" chỉ đúng cho cách hỏi này. Lấy mẫu lời giải thích, hay cách hỏi bằng lời ("cho phân phối"), là cách hỏi khác.
2. VEATIC: người chấm theo dõi liên tục với ngữ cảnh từ đầu video, có độ trễ phản ứng; model chỉ thấy đoạn 5 giây. Không dịch thời gian để bù độ trễ (đã định trước để tránh tune).
3. AFFEC: thiếu đoạn kịch bản mồi. CREMA-D là cảm xúc diễn xuất, và model có thể đã thấy CREMA-D lúc huấn luyện.
4. M3ED chỉ có 3 người, nên độ phân tán của người rất thô.
5. P13 đo độ đa dạng của mô tả mở; P19 đo entropy của phân phối trả lời. Hai đại lượng không giống nhau.

## 7. Thực thi

Notebook `explore/acl/19_p19_diag.ipynb` (Kaggle, 2 × T4, Internet On, không cần secret): chuẩn bị data, rồi GPU0 chạy VEATIC, GPU1 chạy M3ED, CREMA-D, AFFEC. Ước lượng 2–3 giờ. Notebook không chấm điểm. Claude chạy `python -I p19_score.py human.jsonl 'probe_gpu*.jsonl' p19_report.md` **đúng một lần**; mọi thay đổi sau đó là amendment, ghi rõ trong report.
