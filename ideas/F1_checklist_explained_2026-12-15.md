# Giải thích checklist CONSTRUCT (14/12/2026), từng mục

Quy ước khi triển khai (user, 15/12): làm **đúng** các thí nghiệm như checklist ghi, không sửa thiết kế; làm hết 30 mục.

## Trước hết: bài đang nói gì, bằng lời thường
Một MLLM đông cứng được hỏi 16 lần về cùng một clip. 16 câu trả lời khác nhau ("đám đông bên trong"). Câu hỏi của bài: từ 16 câu trả lời đó, nên **chọn** một câu (MBR, USC) hay **ráp** một tập nhãn mới (CONSTRUCT)? Ba câu hỏi nghiên cứu:
- **RQ1:** 16 câu trả lời chứa thông tin gì dùng được? (đồng thuận theo nhóm cảm xúc, độ bất định)
- **RQ2:** ráp tập mới được lợi bao nhiêu so với chọn, và khi nào? (khoảng trống "headroom", độ đa dạng)
- **RQ3:** vì sao cấu hình tốt trên tập này lại kém trên tập khác? (độ dày nhãn tham chiếu)

## Khối 1: thí nghiệm chính và tính hợp lệ
Mục đích chung: chứng minh lợi ích của CONSTRUCT đến từ **đúng chỗ bài claim**, không phải từ một chi tiết phụ.

- **01 Group Top-k / Group Majority.** CONSTRUCT có hai thành phần: (a) đếm đồng thuận theo **nhóm cảm xúc** thay vì theo từ, (b) **tối ưu F kỳ vọng** để quyết định giữ bao nhiêu nhãn. Baseline này giữ (a), bỏ (b): bỏ phiếu theo nhóm rồi giữ top-k hoặc quá bán. Nếu nó gần bằng CONSTRUCT thì phần (b) ít giá trị. Reviewer sẽ hỏi: "lợi ích có chỉ vì gộp từ đồng nghĩa không?"
- **02 Marginal expected-F.** Vẫn tối ưu F kỳ vọng, nhưng coi mỗi nhóm độc lập (chỉ dùng tần suất từng nhóm), không dùng cả tập mẫu làm tham chiếu. Cùng pool ứng viên, cùng utility, cùng giới hạn số từ. Trả lời: dùng **cấu trúc của cả tập** (nhãn nào đi cùng nhãn nào, mỗi câu có bao nhiêu nhãn) có giúp gì hơn không.
- **03 LLM generative fusion.** Đưa 16 mô tả cho một LLM và bảo nó **viết** một tập nhãn tổng hợp (USC chỉ bảo nó **chọn** một câu). Đây là cách "ráp tập" hiển nhiên nhất bằng LLM; reviewer sẽ đòi. Ghi rõ LLM có được sinh từ ngoài 16 câu không, và tốn thêm bao nhiêu thời gian.
- **04 Word-level CONSTRUCT.** Giữ nguyên thuật toán, nhưng đo đồng thuận bằng **từ** thay vì nhóm wheel. Tách đóng góp của việc ánh xạ sang bánh xe cảm xúc.
- **05 Agent-MER / MultiMER.** Luật bỏ phiếu của hai bài trước, chạy với cấu hình **cố định** (của bài gốc) hoặc **chỉnh trên MER2025-FG**, không dùng nhãn của tập đang chấm. Ghi rõ đây là luật tổng hợp của họ, không phải toàn bộ hệ thống của họ.
- **06 Reliability & compute.** (a) Lấy mẫu lại **những lượt độc lập** (sinh lại 16 câu trả lời mới) để xem kết quả có ổn định không, kèm CI bootstrap theo cặp. (b) Đo EW-F và độ trễ trong **cùng** prompt và cấu hình, tách ra: đọc media, prefill, decode, trích nhãn, bước dựng tập; ghi rõ chi phí cắt mặt của AffectGPT chưa được tính.

**Quy tắc chung (Protocol):** mọi phương pháp dùng cùng output và cùng bộ chấm. Baseline theo nhóm phải nói rõ cách gộp 5 wheel và cách đổi nhóm về lại một tập **từ** hợp lệ (vì bộ chấm nhận từ). Phân biệt câu trả lời **greedy** với một câu trả lời **lấy mẫu**. Tách ba chế độ: cố định không nhãn; chỉnh trên dev (MER2025-FG); chỉnh "oracle" trên chính tập chấm. Ghi rằng MER2025-FG từng là dev. Không mặc định CONSTRUCT phải thắng: kết quả quyết định claim.

## Khối 2: RQ1, đám đông chứa thông tin gì
- **07 Discrimination & calibration.** *Discrimination* (AUROC): tần suất nhóm có **phân biệt** được nhãn đúng với nhãn sai không. *Calibration* (ECE, đường reliability): nếu 70% câu trả lời nêu một nhóm, thì nhóm đó có đúng khoảng 70% số lần không. Thêm số mẫu trong mỗi bin, và tính trên **nhóm duy nhất** để từ đồng nghĩa không bị đếm lặp (đếm lặp làm AUROC đẹp giả tạo).
- **08 Coverage & uncertainty.** *Coverage*: hợp của N câu trả lời phủ bao nhiêu % từ/nhóm đúng, với N = 1, 2, 4, 8, 16. *Uncertainty–risk / risk–coverage*: nếu chỉ trả lời những clip đám đông ít bất đồng nhất, sai số giảm thế nào so với chọn clip ngẫu nhiên; nghĩa là độ bất đồng có dùng làm tín hiệu "nên tin hay không" được không. Lặp các kết quả chính trên MiniCPM-o.
- **09 MLLM vs extractor diversity.** Sự đa dạng của 16 câu trả lời đến từ **MLLM** (mô tả khác nhau) hay từ **bộ trích nhãn** (đọc cùng mô tả nhưng trích khác nhau)? So ba cấu hình: 16 mô tả + trích greedy; 1 mô tả cố định + 16 lần trích ngẫu nhiên; pipeline hiện tại.

## Khối 3: RQ2, khoảng trống khi ráp tập và độ đa dạng
- **10 Empirical regret.** Trên cùng một không gian ứng viên, tìm **tối ưu chính xác** của R̂ bằng vét cạn. *Selection regret* = tối ưu chính xác − tốt nhất khi chỉ được chọn một câu: đo cái giá của việc chỉ "chọn". *Optimization regret* = tối ưu chính xác − CONSTRUCT: đo cái giá của việc dùng tìm kiếm tham lam. Xem theo N và theo độ đa dạng.
- **11 Human-reference oracle.** Dùng **nhãn người** (chỉ để phân tích): câu trả lời tốt nhất trong 16 (oracle chọn) so với tập tốt nhất ráp được (oracle ráp). Hiệu giữa hai số là khoảng trống thật; so với phần CONSTRUCT thực sự lấy được. Xem các trường hợp hỏng.
- **12 AffectGPT-RL evaluation.** Chấm MBR và CONSTRUCT trên 48 clip đã có, rồi chạy đủ 532 clip OV-MERD+. Báo điểm trung bình một câu trả lời qua 16 mẫu, MBR, CONSTRUCT và CI theo cặp.
- **13 Training–diversity–gain.** So model đông cứng, SFT, SFT+RL theo: độ đa dạng nhóm, tỉ lệ câu trả lời trùng hệt, độ phủ, tỉ lệ tập mới, khoảng trống oracle, lợi ích thật. Trước khi nói "RL **gây** sụp đám đông", phải kiểm dòng dõi checkpoint, prompt, cách lấy mẫu và trích nhãn có giống nhau không.

**Guideline:** các U (tối ưu, chọn, CONSTRUCT) dùng cùng một R̂. Nếu giới hạn top-K và M thì các ứng viên "chọn" phải nằm trong không gian "ráp" tương ứng; câu greedy L₀ xử lý như nhau ở hai phía. Tối ưu trong pool giới hạn không phải tối ưu toàn cục. Oracle theo clip không phải cận trên chặt của EW-F cấp corpus. Lợi ích bằng 0 hoặc âm trên AffectGPT-RL vẫn có giá trị nếu giải thích được.

## Khối 4: RQ3, độ dày nhãn tham chiếu và khả năng chuyển giao
- **14 Group-level density.** Đếm số **nhóm** (không chỉ số từ) của tham chiếu và của dự đoán trên 5 wheel, kèm phân phối. Lệch thật sự là ở mức nhóm, vì metric chấm theo nhóm.
- **15 Controlled group thinning.** Giữ nguyên clip và câu trả lời, bớt nhãn tham chiếu ở **mức nhóm** (hoặc kiểm soát số nhóm thực tế sau ánh xạ), lặp nhiều seed. Để tách "bớt mật độ" khỏi "bớt từ đồng nghĩa" (bớt một từ đồng nghĩa không làm giảm số nhóm).
- **16 Extractor cardinality ablation.** Bộ trích chính thức chỉ cho tối đa 4 nhãn. Trích lại từ các mô tả cũ với max 4, max 8 và không giới hạn; đo mật độ, độ phủ, MBR/CONSTRUCT, β tốt nhất. Có thể chính giới hạn 4 nhãn làm đám đông "thưa" hơn tham chiếu dày.
- **17 Decision landscape & P/R.** Vẽ cả đường β (không chỉ β tốt nhất) theo mật độ, kèm precision/recall và số từ dự đoán. Bảng 8 (chuyển tham số giữa các tập) thành heatmap.
- **18 Density signal in crowd.** Thống kê của đám đông (số nhóm, entropy, ...) có **đoán** được tham chiếu dày hay thưa không. Không được kết luận "không đoán được" chỉ vì số nhãn trung bình của câu trả lời giống nhau giữa các tập.

**Lưu ý:** hiệu ứng mật độ có thể đến từ cấu trúc metric, thành phần tham chiếu và bộ trích (giới hạn 4 nhãn). Thí nghiệm làm thưa là can thiệp có kiểm soát; khác biệt giữa các tập tự nhiên thì không. Không claim mật độ là nguyên nhân duy nhất.

## Khối 5: thử một mở rộng phương pháp
CONSTRUCT tối ưu F **theo từng clip**, còn EW-F tính F **trên cả corpus**. Có hai nguồn lệch: (i) lệch **mục tiêu** (per-clip so với corpus), (ii) lệch **phân phối tham chiếu** (đám đông thưa hơn hoặc dày hơn tham chiếu người).
- **19 Bảng 2 × 2:** A = đám đông gốc + mục tiêu per-clip (CONSTRUCT); B = đám đông gốc + mục tiêu corpus; C = đám đông chỉnh theo mật độ + mục tiêu per-clip; D = chỉnh mật độ + mục tiêu corpus. Chạy trên output đã lưu của 4 tập.
- **20 Go / no-go:** B − A đo lợi của việc đổi mục tiêu; C − A đo lợi của việc sửa phân phối; D − B, D − C xem hai thứ có cộng dồn không. Cách tối ưu: coordinate ascent (lần lượt sửa tập của từng clip trong khi giữ các clip khác cố định). Chỉ đổi phương pháp nếu lợi rõ và **không cần nhãn tập đích**; chỉnh theo mật độ thật chỉ là chẩn đoán.

## Khối 6: hình, bảng, viết
- **21** Hình 1 nêu **vấn đề**: từ đồng nghĩa làm vỡ đồng thuận, "chọn" bị giới hạn, quyết định phụ thuộc mật độ. Không lấy SOTA làm nội dung chính.
- **22** Hình 2 gộp phương pháp và bánh xe cảm xúc thành một ví dụ chạy suốt: lấy mẫu, trích, ánh xạ 5 wheel, utility kỳ vọng, bước tham lam và điểm dừng.
- **23** Hình 3: hiệu năng theo N và đường đánh đổi điểm–chi phí, cùng cấu hình; phân rã độ trễ nếu đủ chỗ.
- **24** Hình 4 (RQ1): phân biệt, calibration, độ phủ, bất định–rủi ro, gọn (overlay) thay cho 4 biểu đồ lặp.
- **25** Hình 5 (RQ2): đa dạng, lợi ở tập mới, regret, khoảng trống oracle, giới hạn trên model đã huấn luyện.
- **26** Hình 6 (RQ3): mật độ tham chiếu–dự đoán, P/R hoặc đường utility, làm thưa, heatmap chuyển giao.
- **27** Bảng 1 chia nhóm: chọn / theo từ / theo nhóm / sinh / theo utility; thêm baseline mạnh, cột trung bình và CI. Đưa kết quả model đã huấn luyện vào phần chính; tách oracle tuning; tách số công bố và số tái lập.
- **28** Abstract, intro, contribution theo 3 claim khoa học; không coi điểm số là đóng góp riêng; không lấy "vượt AffectGPT-RL" làm headline vì MBR cũng cạnh tranh.
- **29** Related work và lý thuyết: Task-Aware Calibration, structured MBR, tối ưu F kỳ vọng; phân biệt tối ưu chính xác với tối ưu trong không gian giới hạn; điều kiện "xác định được" mật độ.
- **30** Claim và khả năng tái lập: chữ "best" chỉ trong phạm vi baseline đã thử; phân biệt R̂, F theo clip và EW-F corpus; sửa câu chữ về "novel signature"; báo split, seed, prompt, cách chỉnh, giới hạn.
