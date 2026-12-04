# Lưu trữ: quy trình tìm gap v2–v4 (§4.6–§4.8 cũ của CLAUDE.md)

Thay bằng §4.6 mới (quy trình v5) ngày 2026-12-04, theo đề xuất `ideas/overhaul_2026-12-04.md` (user duyệt cùng ngày). Giữ nguyên văn để tra cứu.

### 4.6. Quy trình tìm gap v2 (từ 2026-11-21, thay cách "cơ chế trước")
**Vì sao đổi** (tự đánh giá, 2026-11-21): đợt 2–3 sinh ý tưởng từ danh sách cơ chế ML; 7/8 pilot xoay quanh một bài toán (chéo corpus) sau khi P0 đã bác giả định chung; harness LR trên feature đông cứng không chứng minh được C3; quên tính power; user chỉ thấy kết quả sau nhiều pilot.

**Nguyên tắc**
1. **Gap lấy từ bằng chứng, không từ danh sách cơ chế.** Nguồn xếp theo độ tin cậy:
   - (a) chỗ baseline mạnh 2024–2026 hỏng khi tái lập trên data của mình;
   - (b) limitation, future work, kết quả âm nêu rõ trong bài 2025–2026 ở venue chính, bài tổng kết challenge, survey;
   - (c) phê bình của reviewer trên OpenReview;
   - (d) bảng benchmark có lát cắt thất bại.
   Cơ chế từ miền khác chỉ dùng để **sinh lời giải sau khi** gap đã có bằng chứng.
2. **Rẻ trước, đắt sau.** Mỗi tầng có ngân sách thời gian. Ở tầng 1–3, đọc từng phần là đủ: nội dung ghi là "thu hoạch", chưa phải "đã kiểm tra". Quy tắc full text (§4.1–4.2) và L2/L3 (§4.4) áp dụng đầy đủ từ tầng 4, và cho mọi thứ trình user như ứng viên.
3. **Song song:** luôn giữ 2–3 hướng sống; Kaggle chạy nền trong lúc làm việc bàn giấy.
4. **Claude đóng vai PI** (user yêu cầu): chấm theo rubric công khai, ghi lý do loại; user có quyền phủ quyết.

| Tầng | Việc | Ngân sách | Đầu ra |
|---|---|---|---|
| 0 | Bản đồ tài sản: dataset ở L2/L3, baseline có code chạy được trên Kaggle, compute | 0,5 ngày, cập nhật dần | `ideas/assets.md` |
| 1 | Thu hoạch gap: trích tự động đoạn limitation / future work / conclusion của bài 2025–2026 (MER, MSA, ERC, SER, FER, AVER) đã được nhận ở venue chính, bài tổng kết challenge, survey; ghi nguyên văn kèm nguồn; gom thành cụm | 1 ngày | `literature/gap_mining/gap_bank.md` |
| 2 | Sàng lọc theo rubric (dưới) | 0,5 ngày | top 5 cụm |
| 3 | Novelty nhanh (claim, 3–5 kịch bản scoop, khoảng 1 giờ mỗi cụm) và 2–3 phác thảo phương pháp; viết đóng góp ở dạng mạnh nhất và dạng yếu nhất còn lại | 0,5 ngày | 2–3 hướng |
| 4 | Tín hiệu trên baseline thật: tái lập (≥3 seed) → phương sai và MDE → đo độ lớn thất bại trong lỗi của baseline → bản tối thiểu của phương pháp | 2–3 ngày, song song | go/no-go |
| 5 | Xác minh đầy đủ cho finalist: full text, snowballing, L3, hồ sơ | 1 ngày | `ideas/<slug>.md` |

**Rubric tầng 2** (mỗi mục 0–2; giữ khi tổng ≥ 9/12 và không mục nào bằng 0):
1. Bằng chứng: số nguồn độc lập, độ mới.
2. Đánh giá được bằng tài sản hiện có (data và baseline có code).
3. Chưa bão hòa: ít bài 2025–2026 đã giải.
4. Dẫn tự nhiên tới một phương pháp, không chỉ phân tích.
5. Hiệu ứng dự kiến lớn hơn MDE của benchmark.
6. Vừa 6 trang, kịp hạn, không trùng bài COLING.

**Quy tắc dừng**
- Một thí nghiệm bác giả định chung của một nhánh → loại cả nhánh, không thử biến thể dựa trên cùng giả định. Tối đa 2 pilot mỗi nhánh.
- Trước mỗi pilot phải ước lượng phương sai (seed, bootstrap) và MDE. Nếu MDE lớn hơn hiệu ứng hợp lý thì không chạy, hoặc phải tăng n.
- Pilot chạy trên chính baseline sẽ so sánh (hoặc pipeline của nó). Chỉ dùng harness LR trên feature đông cứng khi giả định là về biểu diễn.

**Nhịp báo cáo:** báo user sau mỗi tầng bằng bảng ngắn; không đợi chạy xong nhiều pilot.

### 4.7. Quy trình tìm RQ v3: đi từ lỗi của baseline (từ 2026-11-23, bổ sung và thay tầng 1–3 của §4.6)
**Vì sao đổi** (tự đánh giá, 2026-11-23): các hướng E, peak-end, T, V đều sinh từ "cách data được sản xuất" (nhiễu X trong dataset). Hai premise test đủ power (P9, P11) cho cùng một kết quả: encoder mạnh cộng head học được đã tự hấp thụ hoặc bỏ qua nhiễu đó. V thậm chí không nhắm vào chỗ hụt lớn nhất đã đo (fusion bỏ phí modality đúng, 11,6 điểm trên MER2024). Ý tưởng "loại nhiễu X" có giá trị kỳ vọng thấp và dễ bị reviewer coi là đặc thù benchmark.

**Các bước (mỗi bước có cổng; trượt cổng thì dừng, không thử biến thể):**
1. **Bản đồ headroom trên baseline thật, ≥ 2 dataset** (hiện tại: MER2024 5-fold; M3ED split chính thức). Phân rã lỗi của baseline thành các lát cắt; với mỗi lát cắt ghi *khối lượng lỗi* (số lỗi, % tổng lỗi) và *trần oracle* (lợi ích nếu sửa hết lát cắt đó).
   - Cổng: chỉ giữ lát cắt có trần oracle ≥ 2 × MDE và xuất hiện ở cả 2 dataset.
2. **Chẩn đoán phân biệt:** với mỗi lát cắt giữ lại, liệt kê ≥ 2 nguyên nhân cạnh tranh (ví dụ: calibration sai, thiếu thông tin, nhãn mơ hồ, lệch phân bố) và chạy một phép thử rẻ phân biệt được chúng. Nhãn mơ hồ (đo bằng bất đồng giữa annotator khi có, như M3ED) là nguyên nhân "không sửa được" và phải trừ khỏi trần.
   - Cổng: có một nguyên nhân được bằng chứng ủng hộ rõ hơn các nguyên nhân khác.
3. **Cận trên bằng thông tin đặc quyền:** sửa nguyên nhân đó bằng thông tin không có lúc test (nhãn, oracle) để đo lợi ích tối đa.
   - Cổng: lợi ích ≥ 2 × MDE trên cả 2 dataset. Nếu không, phương pháp thật (yếu hơn oracle) không thể vượt MDE.
4. **Novelty theo nguyên nhân, không theo từ khóa cơ chế:** claim là "baseline hỏng ở S vì C; sửa C bằng M". Kiểm scoop cho cặp (C, M) theo §4.2.
5. **Phương pháp không dùng thông tin đặc quyền**, xấp xỉ cận trên; pilot trên baseline thật theo §4.6 (power, ≥ 3 seed). Viết đóng góp ở dạng mạnh nhất và dạng còn lại nếu giả thuyết chính trượt.

**Quy tắc bổ sung**
- Ý tưởng dạng "loại nhiễu X" chỉ được xét khi đã có bằng chứng X *gây ra lỗi* của baseline (bước 2), không chỉ là X *có mặt* trong feature hay trong data.
- Mọi probe hay đối chứng phải có cùng độ khó với điều kiện chính (bài học P11: mức ngẫu nhiên của CTC đặt sai).
- Không bắt đầu từ một dataset mới chỉ vì nó ít người làm; dataset là phương tiện để kiểm chứng nguyên nhân.

### 4.8. Quy trình v4: làm như một giáo sư đầu ngành (từ 2026-11-23; dùng cùng §4.6–4.7, ưu tiên khi chọn hướng)
**Vì sao đổi** (tự đánh giá, 2026-11-23, sau khoảng 20 hướng và 13 pilot): quy trình cũ tối ưu cho "chưa bị bác" chứ không cho "có insight"; ý tưởng sinh từ dưới lên (đặc điểm data, cơ chế ML, lát cắt lỗi của harness LR) thay vì từ một nhận định về hướng đi của lĩnh vực; đổi phương pháp liên tục nên không vùng nào được đọc đủ sâu; pilot chạy trên harness thay vì hệ thống mạnh mà reviewer sẽ so; chưa từng viết abstract trước khi làm. Giữ lại: tiêu chí đặt trước, tính power, loại nhanh.

1. **Nhận định về lĩnh vực (1 trang, cập nhật khi có bằng chứng mới):** lĩnh vực đang đi đâu, giả định cũ nào đang gãy. Bằng chứng hiện có: MER2026 (2604.19417) ghi chuyển "from discriminative emotion recognition to generative emotion understanding"; survey IJCAI 2026 (2605.21239) nêu hướng mở về đánh giá diễn giải mở, tính chủ quan, cơ chế. Chọn 1–2 vùng con ở biên chuyển đổi (6–18 tháng tuổi, baseline còn yếu, cách đánh giá chưa ổn định) và hợp với lợi thế riêng (2×T4 → phương pháp không huấn luyện hoặc rẻ; data MER đã có).
2. **Bản đồ claim và giả định của vùng con:** đọc sâu 20–30 bài; với mỗi bài ghi giả định cốt lõi, protocol đánh giá, điều chưa kiểm, kết quả mâu thuẫn với bài khác. Gap tốt thường nằm ở: lệch giữa mục tiêu huấn luyện và cách chấm điểm; giả định gãy trong bối cảnh mới; lỗi của chính cách đánh giá; hai nhánh làm riêng mà chưa ai nối.
3. **Phiên sinh ý tưởng có chủ đích (1 giờ, 15–20 ý tưởng)** từ bản đồ, qua các lăng kính: lệch mục tiêu và metric; giả định gãy; nguyên lý đã vững ở lĩnh vực lân cận (lý thuyết quyết định, calibration, nhân quả); nối hai nhánh; lợi thế riêng của nhóm.
4. **Viết abstract trước:** với 5 ý tưởng tốt nhất, viết abstract 5 câu, phác bảng kết quả chính và phản biện mạnh nhất của reviewer. Ý tưởng nào không viết được một câu insight rõ thì loại.
5. **Cược hai chiều:** thành công thì có bài không; thất bại thì còn gì; có chạy được trên T4 và data đã có không.
6. **Một pilot quyết định trên hệ thống mạnh thật** (không phải harness), đăng ký trước, có power; rồi mới làm novelty đầy đủ và hồ sơ (§4.2, §6).
