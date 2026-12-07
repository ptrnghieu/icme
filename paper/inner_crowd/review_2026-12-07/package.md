# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Ranh giới runtime hiện tại: gói này không được nâng cấp từ một profile ứng viên hay một profile chỉ được gọi tên trong văn bản. `PROFILE_MEASURED` chưa dùng được cho tới khi có một profile artifact đóng và một replay validator gắn các trường mục tiêu với `execution_topology_sha256` của panel đã hoàn tất. Venue đích (ACL 2027 qua ARR, bài long) không có Target Criteria Brief; cả năm card đều ghi `criteria_binding_unavailable`, nên gói này không đưa ra nhận định nào về mức khớp với tiêu chí chính thức của venue.

## Sprint-Contract Mechanical Audit (v3.6.2)

Hợp đồng: `reviewer/reviewer_full/v2` (`blind/contract.json`, SHA-256 `5346b36cf7932ee7299acb6c302f1b6885a8552aadf172aade317fb892bceca8`). Kiểm tra binding: chạy không gắn tiêu chí, và cả năm card (EIC, R1, R2, R3, DA) đều ghi `criteria_binding_unavailable`. Đây là điều kiện bắt buộc của một lượt chạy không gắn tiêu chí, không phải điểm số hay điều kiện trượt.

### Step 1: Ma trận điểm theo vai trò

Chỉ tính điểm của các ghế có tên trong `eligible_roles`. Điểm `not_assessed` của ghế không đủ điều kiện bị loại khỏi cả tử số lẫn mẫu số.

| Dimension | Priority | Eligible roles | Điểm từ các ghế đủ điều kiện | Verdict (điểm tệ nhất) | Fatal? |
|---|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | R1: warn | warn | không |
| D2 domain_accuracy | mandatory | domain | R2: block (repairable) | block | không |
| D3 argumentative_coherence | mandatory | da, methodology | DA: block (repairable); R1: warn | block | không |
| D4 cross_disciplinary_relevance | high | perspective | R3: warn | warn | không |
| D5 writing_and_structure | normal | eic | EIC: warn | warn | không |
| D6 venue_fit_and_contribution | mandatory | eic | EIC: block (repairable) | block | không |

### Step 2: Đánh giá failure conditions

| Condition | Severity | Quantifier | Expression | Đánh giá | Fired |
|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block | Không ghế nào khai `block_class: fatal` | false |
| F2 | 90 | any | any mandatory dimension scores 'block' | D2 (R2), D3 (DA), D6 (EIC) đều block | true |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse | D1 (n=1, R1 warn) đúng; D2 (n=1) đúng; D3 (n=2, cần cả hai: DA block, R1 warn) đúng; D6 (n=1) đúng → 4 ≥ 2 | true |
| F4 | 60 | any | any high-priority dimension scores 'block' | D4 chỉ là warn | false |
| F5 | 40 | any | any dimension scores 'warn' or worse | Cả sáu dimension đều ≥ warn | true |
| F0 | 10 | all | every dimension scores 'pass' | Không dimension nào pass | false |

### Step 3: Thứ tự ưu tiên và dòng kiểm toán

Trong ba điều kiện đã kích hoạt (F2, F3, F5), F2 có severity cao nhất (90), với action là major_revision. Action này được áp nguyên văn, không làm mềm. Không có DA CRITICAL nào bị REJECTED, nên không cần dòng rationale. Quyết định không phải accept, nên không phát marker DA-CRITICAL-VS-ACCEPT.

dimension_verdicts: [D1=warn, D2=block, D3=block, D4=warn, D5=warn, D6=block]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: [C1=VALIDATED]
editorial_decision=major_revision

Step 4b (kiểm tra quyết định mù bằng model khác) không chạy: lượt này không cấu hình kiểm tra chéo model (`ARS_CROSS_MODEL` không được đặt), nên quy trình không thay đổi gì.

### Criterion judgements (Schema 6 adapter, `judgement_scale: sprint_contract`)

| Seat | D1 | D2 | D3 | D4 | D5 | D6 |
|---|---|---|---|---|---|---|
| EIC | not_assessed | not_assessed | not_assessed | not_assessed | warn | block (repairable) |
| R1 (methodology) | warn | not_assessed | warn | not_assessed | not_assessed | not_assessed |
| R2 (domain) | not_assessed | block (repairable) | not_assessed | not_assessed | not_assessed | not_assessed |
| R3 (perspective) | not_assessed | not_assessed | not_assessed | warn | not_assessed | not_assessed |
| DA | not_assessed | not_assessed | block (repairable) | not_assessed | not_assessed | not_assessed |

Mọi ghế đều ở trạng thái `NOT_CALIBRATED` tại thời điểm phát hành.

---

## Part 1: Editorial Decision Letter

# Editorial Decision

## Manuscript Information
- **Title**: Wisdom of the Inner Crowd: When Constructing Label Sets Beats Selecting Answers in Open-Vocabulary Emotion Recognition
- **Manuscript ID**: panel `f1-inner-crowd-3e0d839-r1` (bản PDF build ở commit 3e0d839)
- **Submission Date**: NOT PROVIDED
- **Decision Date**: 2026-12-07
- **Review Round**: Round 1 (mô phỏng, `reviewer_full`)

Kính gửi tác giả,

Cảm ơn tác giả đã gửi bản thảo "Wisdom of the Inner Crowd: When Constructing Label Sets Beats Selecting Answers in Open-Vocabulary Emotion Recognition" (đích: ACL 2027 qua ARR, bài long). Bản thảo được năm ghế review tách vai trò đánh giá, gồm một ghế Journal-Fit Reviewer. Provenance thực thi của các ghế được báo cáo bên dưới; nó không được rút gọn thành một khẳng định "độc lập" hay "không độc lập".

## Review Panel Provenance (#540/#740)

- **Typed artifact**: `review_v2/provenance.json` (schema `review-panel-provenance/1.0`; artifact do lớp điều phối dựng và đã replay-validate)
- **Artifact SHA-256**: `3287f730d6ede608610ad8779aa96695e1aa81115046a409330b4192724161d3`
- **Panel ID**: `f1-inner-crowd-3e0d839-r1`
- **Normalized manifest SHA-256**: `1e18e9f4366c7c6f5f1a2a5d4165ef6bac6cd74b10724ace5f4ce355884f90ad`
- **Execution topology SHA-256**: `531cad8d4f49d42fc0bbf0bac6fba6ef61ed264d5c81090d90b6c4c4b8e2de17`
- **Contract SHA-256 (theo artifact)**: `d958bc2ade7d9d154954c33fd424766697a8b6ef664854800a3106d804ee7e5c`
- **Fresh-context scope**: `within_panel_attempt_only` (phạm vi này không so sánh các lần thử lại hay các vòng review trước)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | a654643f6cb27b759 | false | `unknown` (null) | anthropic | `null` |
| R1 | methodology | model | a0962c74757570db4 | false | `unknown` (null) | anthropic | `null` |
| R2 | domain | model | a25e88e679c689f28 | false | `unknown` (null) | anthropic | `null` |
| R3 | perspective | model | a578b627301581cd2 | false | `unknown` (null) | anthropic | `null` |
| DA | da | model | adbf6da59b60d2974 | false | `unknown` (null) | anthropic | `null` |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | unknown |
| Provider distinct | false |
| Human-reviewer distinct | false |

- **Binary independence claim**: Không tính (`independence_claim: not_computed_from_personas`). Việc có persona hay vai trò khác nhau chỉ chứng minh `role_separated`; không được gọi panel này là độc lập. Năm ghế dùng cùng một provider, không có người review, và chưa biết họ model. Vì vậy mọi nhãn "đồng thuận" hay "corroborated" bên dưới chỉ là phép đếm theo vai trò, không phải bằng chứng về các phán đoán có sai số độc lập.
- **Correlated-error disclosure**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.

---

## Decision *

### Major Revision

(Quyết định cơ học theo F2: có ít nhất một dimension mandatory bị block, và mọi block đều thuộc loại repairable.)

---

## Blocking Issues * (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R1 | Phần hơn MBR (và phần lớn phần hơn GREEDY) nằm ở phần điểm không phụ thuộc input (S − S_perm của CONSTRUCT ≈ MBR trong ±0,31; trên OV-MERD+ chỉ +0,37 so với GREEDY trong khi EW-F tăng +5,49), nhưng tiêu đề, abstract, Hình 1 và Conclusion lại đóng khung đây là cải thiện nhận diện | EIC, R1, DA (C1) | `text: §4.2 "Most of the gain is in the input-independent part of the score."` | REV-SC-1, REV-SC-2, REV-DA-C1 (R1, R2, R24) |
| R3 | Định vị so với văn liệu OV-MER: so sánh "kém 0,4 so với AffectGPT-RL" không cùng protocol; MER-R1 và AffectGPT-R1 bị bỏ khỏi Bảng 2 và Hình 1; các luật dựng tập đã có (Agent-MER k-of-N, MultiMER) bị mô tả thành "existing decoders select one" và không có baseline tương ứng | EIC, R1, R2, DA (M2) | `table: Table 2 caption "the systems use different backbones and training data"`; `text: Abstract "existing decoders select one"` | REV-SC-3, REV-SC-25, REV-SC-26, REV-SC-27 (R3, R15, R16, R17) |
| R4 | Baseline chọn mẫu mạnh nhất (USC-text, USC-self) và backbone thứ hai (Omni-7B) còn [pending]; dấu [pending] có cả trong abstract, danh sách đóng góp và Bảng 6, trong khi claim được phát biểu chung | EIC, R1, R2, DA (M5) | `table: Table 1, rows USC-text, USC-self and the Qwen2.5-Omni-7B block, all marked [pending]` | REV-SC-4, REV-SC-5, REV-SC-6 (R4, R5, R6) |

---

## Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|----------|------|---------------|------------|
| Journal-Fit Reviewer | Area Chair ACL 2027 (ARR), area sentiment analysis / multimodality | Major Revision (theo card: "Tín hiệu sơ bộ của tôi: Major Revision"); D5 warn, D6 block (repairable) | Không có điểm tổng; điểm theo từng finding 3–5 |
| Reviewer 1 | Nhà nghiên cứu phương pháp đánh giá NLP (paired bootstrap, đăng ký trước, so sánh decoder) | Không nêu khuyến nghị tổng; D1 warn, D3 warn ("Không có lỗi nào ở mức block") | Không có điểm tổng; điểm theo từng finding 3–5 |
| Reviewer 2 | Nhà nghiên cứu MER (MER challenge, OV-MER, AffectGPT, metric emotion wheel) | Không nêu khuyến nghị tổng; D2 block (repairable) | 4/5 (tổng); điểm theo từng finding 3–5 |
| Reviewer 3 | Nhà nghiên cứu lý thuyết học thống kê (dự đoán Bayes-optimal dạng tập dưới F-measure) | Major Revision (chỉ trong phạm vi D4); D4 warn | 4 |
| Devil's Advocate | Ghế phản biện cố định | N/A, chỉ có findings (D3 block, repairable) | N/A, chỉ có điểm theo từng finding |

Confidence chỉ là phần tự khai về mức bất định và phạm vi chuyên môn. Nó không thay đổi phép đếm đồng thuận, severity, sức nặng với quyết định hay kết quả trọng tài.

---

## Consensus Analysis *

Phép đếm dùng 4 ghế không phải DA (EIC, R1, R2, R3) và tính theo từng `sub_claim_id` (bảng kiểm kê ở Part 4). Im lặng (`not-mentioned`) không được tính là đồng ý.

### Points of Agreement (Consensus)

**[CONSENSUS-4]**: Không có.

**[CONSENSUS-3]** (3/4 ghế không phải DA đồng ý, ghế thứ tư im lặng):
1. **SC-3**: So sánh "within 0.4 of AffectGPT-RL" (abstract, Hình 1, Bảng 2) không cùng protocol: khác backbone và dữ liệu, không có khoảng tin cậy, không có S − S_perm cho hệ đối chiếu, và khoảng chênh phụ thuộc việc chọn 68,05 hay 68,39. Đồng ý: EIC W2, R1 W3, R2 W3 (R2 thêm: theo Bảng 1 của MER-R1, tái lập làm số dịch 2,6–4,3 điểm). Im lặng: R3. Hàng DA M2 nêu cùng sub-claim.
2. **SC-4**: Baseline USC-text và USC-self còn [pending] trên cả ba tập, dù chính bài gọi USC là chiến lược tổng hợp tốt nhất trong một benchmark OV-MER. Đồng ý: EIC W3, R1 W1, R2 W5. Im lặng: R3. Hàng DA M5 nêu cùng sub-claim.
3. **SC-6**: Dấu [pending] có cả trong abstract, danh sách đóng góp, Limitations và Bảng 6 (D1–D4), nên bản thảo hiện tại không nộp được. Đồng ý: EIC W3, R1 W1 (anchor "các ô [pending] trong Bảng 1, Bảng 2, Bảng 6 và abstract"), R2 W5 ("Abstract cũng ghi '[pending: 7B and USC]'"). Im lặng: R3.

### Below the Consensus Bar (#1100)

**[CORROBORATED]** (2/4 ghế không phải DA đồng ý, không ghế nào phản đối):
1. EIC, R1: **SC-1**. Phần hơn MBR nằm ở phần điểm không phụ thuộc input (S − S_perm của CONSTRUCT so với MBR: −0,31 / −0,16 / +0,05). So với GREEDY trên OV-MERD+, phần phụ thuộc input chỉ tăng +0,37 trong khi EW-F tăng +5,49. Hàng DA C1 nêu cùng sub-claim; DA không phải ghế độc lập và không làm thay đổi phép đếm.
2. EIC, R1: **SC-2**. Tiêu đề, abstract, Hình 1 và Conclusion không nêu kết quả âm này mà đóng khung lợi ích như cải thiện nhận diện. Hàng DA C1 nêu cùng sub-claim.
3. EIC, R1: **SC-5**. Toàn bộ khối Qwen2.5-Omni-7B còn [pending]; claim chung "construction beats selection" hiện chỉ dựa trên một backbone 3B. Hàng DA M5 nêu cùng sub-claim.
4. R1, R3: **SC-17**. EW-F không cộng tuyến tính theo tập con. Tỉ lệ clip novel × hiệu trên clip novel chỉ ra 1,45–1,46 / 0,83–0,84 / 0,65, so với hiệu toàn tập 1,89 / 1,08 / 0,98 (66–77%). Vì vậy câu "the whole gain sits on the novel clips" chưa được các con số hiện có chứng minh.
5. R1, R2: **SC-20**. Không báo kiểm tra trùng clip, nguồn video hay người nói giữa dev MER2025-FG và test OV-MERD+.

**[SINGLE-REVIEWER]** (1/4 ghế không phải DA nêu, không ghế nào phản đối). Ít ghế nêu không có nghĩa là ít quan trọng; tiêu chí và bằng chứng có anchor mới quyết định.
1. EIC: **SC-7**. Novelty phương pháp mỏng với người đọc ACL: CONSTRUCT là quy tắc plug-in tối đa F kỳ vọng đã biết, và QE-fusion đã dựng output mới từ nhiều giả thuyết. Đóng góp nên được xếp loại Analysis/Evaluation.
2. EIC: **SC-8**. Thực nghiệm chỉ có OV-MER và một họ metric (EW-F); bài chưa cho thấy bài học "construct vs select" đúng ngoài trường hợp này.
3. EIC: **SC-9**. Tên nội bộ và mã đăng ký trước chưa được định nghĩa (U2m3, M, VF, CD(β̂), U0; R1, H3, H4, T9v, D1–D6).
4. EIC: **SC-11**. Bảng 4 (ablation) chỉ có ước lượng điểm; quy ước in đậm ở Bảng 1 không được giải thích.
5. EIC: **SC-12**. Các khuyến nghị cho cộng đồng bị đặt ở cuối §4.4; §5 trộn ablation với phân tích (Bảng 5).
6. EIC: **SC-13**. Dải 5,2–13,3 trong abstract gộp cả tập dev (13,3 là MER2025-FG); trên hai tập test chỉ là 5,2–5,5.
7. EIC: **SC-14**. Bài chưa nêu cơ sở được phép hiển thị frame và phụ đề clip MER ở Hình 2, cũng chưa nêu vấn đề đồng thuận của người xuất hiện trong clip.
8. R1: **SC-15**. Khoảng tin cậy chỉ phản ánh phương sai do chọn clip. 16 mẫu chỉ được rút một lần (không có seed, không ước lượng nhiễu của kernel fp16).
9. R1: **SC-18**. Quyết định chính được đăng ký trước (R1) là cho M, không phải CONSTRUCT. CONSTRUCT trở thành phương pháp chính sau H3, và các so sánh CONSTRUCT − MBR không có trong danh sách quyết định, trong khi §4.1 viết "every analysis ... registered". Hàng DA M3 nêu cùng sub-claim.
10. R1: **SC-19**. S − S_perm không có khoảng tin cậy và chỉ dựa trên 20 hoán vị; hàng chục khoảng tin cậy 95% không được hiệu chỉnh đa so sánh.
11. R1: **SC-21**. Không có câu nào về khả năng clip MELD đã nằm trong dữ liệu pretraining của backbone.
12. R1: **SC-22**. Số không khớp giữa văn bản và bảng: AUROC 0,842 so với ".83" ở Bảng 5; "within 0.08" so với chênh 0,10 ở Bảng 4.
13. R1: **SC-23**. Thiếu chi tiết tái lập: greedy có nằm trong C và J của CONSTRUCT không, phiên bản vLLM, tham số extractor, độ biến thiên của phép đo chi phí, cách xử lý hòa điểm của MBR.
14. R2: **SC-25**. Khung "existing decoders select one" không đúng: Agent-MER (self-consistent voting k-of-N) và MultiMER (ngưỡng phiếu, kẹp [3, 6]) đều dựng tập nhãn.
15. R2: **SC-26**. Thiếu baseline k-of-N kiểu Agent-MER có k chỉnh trên dev và baseline ngưỡng kẹp số từ kiểu MultiMER; VOTE (k = N/2) không được gắn với Agent-MER.
16. R2: **SC-27**. Bảng 2 và Hình 1 bỏ MER-R1 (70,68, cùng họ backbone Qwen2.5-Omni) và AffectGPT-R1 (68,39), dù bài có trích dẫn MER-R1. Khoảng cách tới hệ RL tốt nhất đã công bố là 3,03, không phải 0,4.
17. R2: **SC-28**. Không ghi protocol của chính pipeline: số frame, độ phân giải, phụ đề là bản dịch tiếng Anh hay bản gốc.
18. R2: **SC-29**. Chưa chứng minh EmoS-MELD-2 là tập test OV-MER hợp lệ: chưa nêu nguồn gốc nhãn, cách chuyển nhãn streaming sang nhãn theo clip, split MELD, tỉ lệ từ nằm trong từ vựng wheel, và danh sách ID clip.
19. R2: **SC-30**. Baseline hằng số 48,93 chưa được mô tả đủ (những từ nào, chọn trên tập nào, so với bảng nào); chưa ghi công nhận xét về HIT của MER-R1.
20. R2: **SC-31**. Hai số 80,05 / 85,16 (OV-MERD, Lian et al. 2025c, Table 2) được dùng làm cận oracle cho cả ba tập, vượt phạm vi của chúng.
21. R2: **SC-32**. Chưa nêu nguồn gốc nhãn của MER2025-FG.
22. R2: **SC-33**. Không bàn rủi ro của nhận diện cảm xúc tự động, ngôn ngữ và văn hóa của dữ liệu (checklist ARR A2, B5).
23. R3: **SC-34**. Mệnh đề §3.3 (D_sel ⊆ D_con) áp cho cực đại chính xác trên 2^C, không áp cho decoder tham lam với K = 12, M = 6. Mệnh đề nói về R̂, không nói về EW-F so với tham chiếu thật.
24. R3: **SC-35**. Câu "maximising the expected emotion-wheel F-score" mô tả sai đối tượng tối ưu: EW-F không phân rã theo clip, còn Eq. 2 tối đa F kỳ vọng theo từng clip. Nên trích Lipton et al. (2014).
25. R3: **SC-36**. Giả định plug-in (mẫu có cùng phân phối với tham chiếu, kể cả kích thước tập) không được phát biểu, và bị chính dữ liệu về độ dày nhãn của bài bác bỏ. Hàng DA M6 nêu cùng sub-claim.
26. R3: **SC-37**. "Parameter-free" và câu "avoids the last problem by construction" che đi việc β = 1 được cố định, trong khi β tốt nhất là 2,5 / 1,5 / 0,9. Hàng DA M4 nêu cùng sub-claim.
27. R3: **SC-38**. Phép tương tự "inner crowd / wisdom" (Vul và Pashler 2008) được mượn mà không nêu điều kiện tạo ra "wisdom" (sai số độc lập một phần).

### Points of Disagreement

**Disagreement 1: Phép thử RQ2 có phải kiểm định thật hay gần như đúng theo định nghĩa (SC-16)**
- **R1 view** (W4a, Major, Confidence 4): R̂ chỉ phụ thuộc chữ ký nhóm trên năm wheel. Trên clip "other", tập dựng có cùng chữ ký với một mẫu, nên hiệu ±0,11 gần như là hệ quả cơ học, không phải kiểm định một dự đoán. **R3 view** (W1, Major, Confidence 4) đồng ý: tập "other" được định nghĩa bằng chính output của CONSTRUCT, nên đây là lập luận vòng. Hàng DA M1 nêu cùng sub-claim.
- **EIC view** (S4): coi RQ2 là phân tích "sạch sẽ", "kiểm định trực tiếp hệ quả của Proposition, không chỉ là ablation".
- **Disagreement type**: Existence disagreement.
- **Editor's Resolution**: Giữ quan điểm của R1 và R3. RQ2 phải được trình bày là hệ quả mô tả của mệnh đề, không phải một kiểm định có thể bác bỏ (must_fix, REV-SC-16). Giá trị mô tả mà EIC nêu được giữ lại: phép tách clip "novel" không dùng nhãn, và tỉ lệ clip novel 29–43%.
- **Resolution Rationale**: Ưu tiên bằng chứng: R1 và R3 lập luận trực tiếp từ Eq. 2 và mệnh đề §3.3, còn câu ở EIC S4 không đề cập cơ chế khiến hai decoder trùng nhau trên clip "other". Ưu tiên chuyên môn: đây là câu hỏi về thiết kế kiểm định (thuộc R1) và lý thuyết quyết định (thuộc R3). EIC tự ghi blind spot của mình là "details of the bootstrap statistics and pre-registration".

**Disagreement 2: Mức nghiêm trọng của việc Bảng 1 thiếu khoảng tin cậy cho các hiệu số (SC-10)**
- **EIC view** (W6, Minor, Confidence 4): Bảng 1 và Bảng 4 chỉ có điểm; cần thêm CI bootstrap ghép cặp cho hiệu so với MBR và nêu quy ước in đậm.
- **R1 view** (W2, Major, Confidence 4): khoảng tin cậy cho CONSTRUCT − GREEDY không được báo trong §4.2 hay Bảng 1, và đây là phần của một vấn đề lớn hơn về độ bất định.
- **Disagreement type**: Severity disagreement. Hai bên đồng ý vấn đề tồn tại và đề xuất cách sửa tương thích.
- **Editor's Resolution**: Áp mức của R1 cho các hiệu số làm nên headline ở Bảng 1 (CONSTRUCT − GREEDY, CONSTRUCT − MBR). Mục này là must_fix (REV-SC-10). Phần Bảng 4 và quy ước in đậm giữ ở mức Minor (SC-11, should_fix).
- **Resolution Rationale**: Ưu tiên chuyên môn: thống kê suy luận thuộc phạm vi R1. Các hiệu số này đỡ claim trong abstract, nên thiếu CI ảnh hưởng tới phạm vi claim chứ không chỉ tới trình bày.

**Disagreement 3: Mức nghiêm trọng của claim nhân quả về độ dày tham chiếu (SC-24)**
- **R1 view** (W11, Minor, Confidence 3): chỉ có ba điểm tự nhiên, và độ dày đồng biến với nguồn dữ liệu và quy trình gán nhãn. Cách sửa: đổi thành "co-varies with" và nói rằng làm thưa nhãn chỉ giải thích một phần độ lớn.
- **R2 view** (W4, Major, Confidence 4): kết luận RQ3 dựa trên một điểm duy nhất ở vùng thưa (EmoS-MELD-2), mà tập này chưa được chứng minh hợp lệ. Nếu được, nên thêm một tập OV gán tay thứ tư để tách độ dày khỏi quy trình gán nhãn.
- **Disagreement type**: Severity disagreement. Hai cách sửa tương thích với nhau.
- **Editor's Resolution**: Sửa cách diễn đạt và phạm vi claim ở abstract và đóng góp 3 là bắt buộc (must_fix, REV-SC-24). Mức Major của R2 về độ hợp lệ của EmoS-MELD-2 được xử lý ở SC-29 (must_fix). Việc thêm tập thứ tư để lại cho tác giả quyết định.
- **Resolution Rationale**: Ưu tiên bằng chứng: chính §4.4 thừa nhận thí nghiệm làm thưa trên dev chỉ tái tạo chiều chứ không tái tạo độ lớn (−1,31 so với −4,03), nên claim nhân quả vượt quá bằng chứng bất kể mức nghiêm trọng. R2 tự ghi tập thứ tư là "nếu được", nên việc này thuộc quyền tự quyết của tác giả.

### DA-CRITICAL adjudication

**C1 (D3): Luận điểm cốt lõi bị chính số liệu của bài phản bác. VALIDATED.**
- **Lập luận của DA**: S − S_perm của CONSTRUCT thấp hơn MBR trên dev (23,58 so với 23,89) và OV-MERD+ (34,15 so với 34,31), chỉ cao hơn 0,05 trên EmoS-MELD-2. So với GREEDY trên OV-MERD+, phần phụ thuộc input chỉ tăng +0,37 trong khi EW-F tăng +5,49. Bài dùng đúng tiêu chí này để loại M ("Its gain on OV-MERD+ is input-independent") nhưng không áp cho CONSTRUCT; abstract và kết luận không nêu điều này. Theo DA, đây là block loại repairable.
- **Ghế khác nêu cùng nội dung**: EIC W1 (Major, Confidence 4) và R1 W5 (Major, Confidence 5) nêu cùng nội dung (SC-1, SC-2). R3 S4 và R2 S3 dẫn cùng các con số của Bảng 1. R1 W5 ghi rõ hai phát biểu "không mâu thuẫn logic" mà là vấn đề nhấn mạnh có chọn lọc.
- **Đánh giá của Journal-Fit Reviewer**: EIC W1 xác định đây là vấn đề significance ở mức Major: "bằng chứng hiện có cho thấy CONSTRUCT khai thác tốt hơn thiên lệch độ phủ của EW-F, chưa cho thấy nhận diện cảm xúc tốt hơn".
- **Phán quyết**: VALIDATED, với phạm vi là khiếm khuyết về phạm vi claim và cách đóng khung, sửa được (DA cũng ghi `block_class: repairable`), không phải lỗi thiết kế chí mạng. Ba ghế khác nhau dẫn ra cùng các con số kiểm được trong Bảng 1, và bài tự nêu điều này ở §4.2. Phán quyết này không tự động phủ quyết; nó chặn Accept cho tới khi được xử lý.
- **Tác giả phải phản hồi**: hoặc đóng khung lại luận điểm (bài phân tích/đánh giá, với CONSTRUCT là quy tắc tham chiếu), hoặc chứng minh lợi ích phụ thuộc input (ví dụ một utility có trừ phần nền, hoặc baseline "MBR + bổ sung nhóm phổ biến"). Trong cả hai trường hợp, S − S_perm phải xuất hiện trong abstract và trong mọi phát biểu kết quả chính (REV-DA-C1, cùng với REV-SC-1 và REV-SC-2).

**DA MAJOR không có ghế không phải DA nào nêu cùng nội dung (để hiển thị, không phải mục roadmap):** M7. Khung "không huấn luyện" chuyển chi phí sang suy luận (16 mẫu MLLM cộng 17 lần gọi extractor 7B mỗi clip), nhưng Bảng 2 để trống chi phí suy luận và chi phí huấn luyện của AffectGPT và AffectGPT-RL; cách gọi "a frozen 3B MLLM" che đi việc pipeline phụ thuộc một LLM 7B. Một hàng DA không tạo ra sub-claim, nên M7 không thành mục roadmap. Tác giả vẫn nên trả lời nó trong thư phản hồi.

---

## Decision Rationale *

Quyết định Major Revision được xác định cơ học theo hợp đồng `reviewer/reviewer_full/v2`. Ba dimension mandatory bị block: D2 (R2: khung "existing decoders select one" bỏ qua các luật dựng tập của Agent-MER và MultiMER, và so sánh headline bỏ MER-R1), D3 (DA C1: luận điểm cốt lõi bị chính đối chứng hoán vị của bài phản bác) và D6 (EIC: significance của "construct beats select" chưa được bằng chứng xác lập). F2 (severity 90) vì vậy được kích hoạt. F3 và F5 cũng kích hoạt nhưng có severity thấp hơn. Không ghế nào khai block loại fatal, nên F1 (Reject) không kích hoạt. Điều này khớp với nội dung các card: mọi khiếm khuyết đều được mô tả là sửa được bằng kết quả còn thiếu, baseline bổ sung và đóng khung lại claim, không bằng thiết kế lại nghiên cứu.

Quyết định không nhẹ hơn (Minor Revision) vì các vấn đề chặn không chỉ là câu chữ. Chúng đòi hỏi thực nghiệm mới (USC, Omni-7B, baseline k-of-N và kiểu MultiMER), phân tích lại (phân rã cộng được cho RQ2, khoảng tin cậy cho headline, phương sai lấy mẫu) và viết lại đóng góp. Ba ghế không phải DA đồng ý về USC và về so sánh AffectGPT-RL (CONSENSUS-3); EIC và R1 xác nhận vấn đề phần điểm không phụ thuộc input; R1 và R3 xác nhận tính phi cộng của EW-F. Bất đồng về RQ2 được phân xử nghiêng về R1 và R3 theo bằng chứng và chuyên môn.

Đồng thời, cả năm ghế đều ghi nhận điểm mạnh thật: đăng ký trước, báo cả kết quả âm (H4, T9v), dự đoán định lượng H3 đứng vững, đối chứng hoán vị S − S_perm, baseline dùng chung 16 mẫu, và cách định vị đúng với văn liệu tối ưu F-measure. Một hướng sửa khả thi mà nhiều ghế gợi ý (EIC W4, DA "So what?") là đóng khung lại thành bài phân tích/đánh giá về set decoding dưới EW-F. Chọn hướng nào là quyền của tác giả. Bản sửa phải qua review lại.

---

## Required Revisions * (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Nêu rõ và xử lý việc phần hơn MBR/GREEDY nằm ở phần điểm không phụ thuộc input | SC-1 | major | `text: §4.2 "Most of the gain is in the input-independent part of the score."` | 4 (EIC), 5 (R1) | EIC, R1 (+DA C1) | must_fix | re_analysis: §4.2, Table 1 | claim_scope_unsupported → claim: "construct is the right use of the crowd" |
| R2 | Đưa S − S_perm vào tiêu đề/abstract/Hình 1/Conclusion; viết lại cách đóng khung | SC-2 | major | `text: Abstract "improves over greedy decoding by 5.2 to 13.3 points and over minimum Bayes risk selection by 1.0 to 1.9 points"` | 4 (EIC), 5 (R1) | EIC, R1 (+DA C1) | must_fix | section: Abstract, §1, Figure 1, §6 | claim_scope_unsupported → section: Abstract |
| R3 | So sánh với AffectGPT-RL: cùng protocol hoặc hạ xuống thành so sánh định tính, kèm cả hai số 68,05/68,39 | SC-3 | major | `table: Table 2 caption "the systems use different backbones and training data"` | 4 (EIC, R1, R2) | EIC, R1, R2 (+DA M2) | must_fix | section: Table 2, Figure 1, Abstract | claim_scope_unsupported → table: Table 2 |
| R4 | Hoàn tất USC-text, USC-self | SC-4 | major | `table: Table 1, rows USC-text, USC-self` | 5 (EIC, R1), 4 (R2) | EIC, R1, R2 (+DA M5) | must_fix | new_data: Table 1 | evidence_gap_remains → table: Table 1 |
| R5 | Hoàn tất Omni-7B hoặc giới hạn claim vào một backbone 3B | SC-5 | major | `table: Table 1, Qwen2.5-Omni-7B block [pending]` | 5 (EIC, R1) | EIC, R1 (+DA M5) | must_fix | new_data: Table 1, Table 6 | claim_scope_unsupported → claim: generality across backbones |
| R6 | Xóa mọi dấu [pending] khỏi abstract, đóng góp, Limitations, Bảng 6 | SC-6 | major | `table: Table 1, rows ... all marked [pending]` | 5 (EIC, R1), 4 (R2) | EIC, R1, R2 | must_fix | section: Abstract, §1, Limitations, Table 6 | editorial_conformance_unmet → manuscript |
| R7 | Đổi loại đóng góp chính (Method → Analysis/Evaluation) hoặc chứng minh đóng góp phương pháp vượt quy tắc plug-in đã biết | SC-7 | major | `text: §2 "is such a plug-in rule, with three differences: the distribution is the answer sets of a frozen MLLM"` | 4 | EIC | must_fix | section: §1 contributions | claim_scope_unsupported → section: §1 |
| R8 | Chứng minh bài học "construct vs select" ngoài OV-MER/EW-F, hoặc giới hạn rõ phạm vi | SC-8 | major | `text: §2 "is such a plug-in rule ..."` | 4 | EIC | must_fix | new_data: §4 (task thứ hai) hoặc sentence: §1, §6 | claim_scope_unsupported → claim: generality beyond OV-MER |
| R9 | Thêm CI bootstrap ghép cặp cho CONSTRUCT − GREEDY và CONSTRUCT − MBR ở Bảng 1 | SC-10 | minor (EIC) / major (R1), SPLIT đã phân xử | `table: Table 4 (ablations, point estimates only)`; `text: §4.1 "Differences are paired bootstrap estimates over clips"` | 4 (EIC), 4 (R1) | EIC, R1 | must_fix | re_analysis: Table 1 | reporting_requirement_unmet → table: Table 1 |
| R10 | Ước lượng phương sai do lấy mẫu (≥ 3 seed hoặc bootstrap hai tầng), báo mean ± std | SC-15 | major | `text: §4.1 "Differences are paired bootstrap estimates over clips (2,000 resamples, 95% percentile intervals)."` | 4 | R1 | must_fix | re_analysis: §4.1, Table 1 | evidence_gap_remains → claim: CONSTRUCT − GREEDY |
| R11 | Trình bày RQ2 là hệ quả mô tả của mệnh đề, không phải kiểm định | SC-16 | major | `text: §4.3 RQ2 "The gain of construction is thus a gain of the decision space, not of a different scoring of the same answers"` | 4 (R1, R3) | R1, R3 (+DA M1); SPLIT, EIC phản đối | must_fix | section: §3.3, §4.3 | interpretive_ambiguity_remains → section: §4.3 |
| R12 | Thay Bảng 3 bằng một phân rã cộng được (dự đoán lai hoặc đóng góp vào P̄w, R̄w) | SC-17 | major | `table: Table 3, row CON. − MBR, novel and CON. − MBR, other` | 4 (R1, R3) | R1, R3 | must_fix | re_analysis: Table 3 | claim_scope_unsupported → claim: "the whole gain sits on the novel clips" |
| R13 | Ghi dòng thời gian đăng ký trước (M → CONSTRUCT sau H3); phân loại confirmatory/descriptive | SC-18 | major | `table: Table 6, row R1 (OV, EmoS), column Result` | 4 | R1 (+DA M3) | must_fix | section: §4.1, Appendix C | reporting_requirement_unmet → section: §4.1 |
| R14 | Đổi claim độ dày sang "co-varies with"; nêu rằng làm thưa chỉ giải thích chiều, không giải thích độ lớn | SC-24 | minor (R1) / major (R2), SPLIT đã phân xử | `text: Abstract "decoder settings tuned on one benchmark reverse on another as the number of words per reference changes"` | 3 (R1), 4 (R2) | R1, R2 | must_fix | sentence: Abstract, §1 contribution 3, §4.4 | claim_scope_unsupported → claim: RQ3 causal wording |
| R15 | Sửa khung "existing decoders select one" thành ba họ: chọn / dựng theo ngưỡng / dựng theo utility | SC-25 | major | `text: Abstract "existing decoders select one"` | 4 | R2 | must_fix | section: Abstract, §1, §2, §6 | claim_scope_unsupported → claim: novelty framing |
| R16 | Thêm baseline k-of-N kiểu Agent-MER (k chỉnh trên dev) và baseline ngưỡng kẹp kiểu MultiMER | SC-26 | major | `text: Abstract "existing decoders select one"` | 4 | R2 | must_fix | re_analysis: Table 1 (cùng 16 mẫu) | evidence_gap_remains → table: Table 1 |
| R17 | Thêm MER-R1 (70,68) và AffectGPT-R1 (68,39) vào Bảng 2/Hình 1, hoặc áp một quy tắc loại preprint thống nhất | SC-27 | major | `table: Table 2 — published rows limited to AffectGPT 62.52 and AffectGPT-RL 68.05` | 5 | R2 | must_fix | section: Table 2, Figure 1, Abstract | claim_scope_unsupported → table: Table 2 |
| R18 | Ghi protocol của pipeline (số frame, độ phân giải, ngôn ngữ phụ đề) cho từng dòng Bảng 2 | SC-28 | major | `absence: §4.1 Model and sampling and Table 2 caption` | 4 | R2 | must_fix | section: §4.1 hoặc appendix | method_reproducibility_unresolved → section: §4.1 |
| R19 | Mô tả nguồn gốc nhãn EmoS-MELD-2, cách chuyển streaming → clip, split MELD, độ phủ từ vựng wheel, danh sách ID | SC-29 | major | `dataset: EmoS-MELD-2 — label provenance, streaming-to-clip mapping, MELD split and wheel-vocabulary coverage not reported` | 4 | R2 | must_fix | section: §4.1, Appendix B | evidence_gap_remains → dataset: EmoS-MELD-2 |
| R20 | Báo mức độ mệnh đề §3.3 áp dụng cho decoder tham lam đã cài (K = 12, M = 6) | SC-34 | major | `text: §4.3 RQ2 "The gain of construction is thus a gain of the decision space ..."` | 4 | R3 | must_fix | re_analysis: §3.3, §4.3 | interpretive_ambiguity_remains → section: §3.3 |
| R21 | Sửa "expected emotion-wheel F-score" thành "expected per-clip ..."; thêm dạng tuyến tính hóa của F(P̄, R̄) ở §3.4 | SC-35 | major | `text: Abstract "builds a new label set from the inner crowd by maximising the expected emotion-wheel F-score"` | 4 | R3 | must_fix | section: Abstract, §1, §3.4 | claim_scope_unsupported → claim: objective description |
| R22 | Phát biểu giả định plug-in và hệ quả của nó; báo số từ trung bình mỗi mẫu cho từng tập | SC-36 | major | `text: §4.4 Recommendations "A parameter-free decision rule avoids the last problem by construction."` | 4 | R3 (+DA M6) | must_fix | section: §3.2–§3.3 | claim_scope_unsupported → section: §3.2 |
| R23 | Bỏ "parameter-free"/"by construction"; nêu β = 1 là hằng số; viết lại khuyến nghị | SC-37 | major | `text: §4.4 Recommendations "A parameter-free decision rule avoids the last problem by construction."` | 4 | R3 (+DA M4) | must_fix | sentence: §3.4, §4.4 | claim_scope_unsupported → claim: transfer robustness |
| R24 | Trả lời phản biện DA C1 (đóng khung lại luận điểm hoặc chứng minh lợi ích phụ thuộc input) | — | critical (DA band) | `text: §4.2 "Most of the gain is in the input-independent part of the score."` | 5 (DA) | DA (DA-CRITICAL, VALIDATED) | must_fix | section: Abstract, §1, §4.2, §6 | claim_scope_unsupported → claim: core thesis |

Cột `Sub-Claim(s)` mang `sub_claim_id` của Step 1b. Mục DA-CRITICAL dùng `—`.

### Required Item Details

**R1: Phần hơn nằm ở phần điểm không phụ thuộc input**
- **Problem**: S − S_perm của CONSTRUCT ≈ MBR (−0,31 / −0,16 / +0,05). So với GREEDY, phần phụ thuộc input chỉ tăng +4,66 / +0,37 / +2,29.
- **Source**: EIC W1 ("Phần hơn chọn mẫu ... nằm ở phần điểm không phụ thuộc input"); R1 W5.
- **Requirement**: Chọn một trong hai: (a) chứng minh lợi ích phụ thuộc input bằng một biến thể utility có trừ phần nền, hoặc so với baseline "chọn rồi đệm nhóm phổ biến"; (b) đóng khung CONSTRUCT là công cụ phân tích.
- **Acceptance criteria**: Mọi phát biểu kết quả chính đều kèm S − S_perm, và claim về nhận diện chỉ còn lại khi có số phụ thuộc input ủng hộ.

**R2: Đóng khung ở tiêu đề, abstract, Hình 1, Conclusion**
- **Problem**: Abstract và Conclusion nêu hiệu số thô mà không nêu kết quả âm về phần phụ thuộc input.
- **Source**: EIC W1 (Sửa a); R1 W5 ("thêm vào abstract một mệnh đề nêu rằng phần hơn MBR không làm tăng phần điểm phụ thuộc input").
- **Requirement**: Thêm mệnh đề có số vào abstract; viết lại câu ở Conclusion và chú thích Hình 1.
- **Acceptance criteria**: Abstract và Conclusion có câu nêu S − S_perm của CONSTRUCT so với MBR kèm số, và không còn câu ngụ ý cải thiện nhận diện mà không có bằng chứng.

**R3: So sánh với AffectGPT-RL**
- **Problem**: Khoảng 0,4 là một điểm đơn lẻ, không cùng protocol, nhỏ hơn biên độ giữa 68,05 và 68,39 và nhỏ hơn mức dao động khi tái lập (2,6–4,3).
- **Source**: EIC W2; R1 W3; R2 W3.
- **Requirement**: Chấm lại output hoặc checkpoint công khai bằng chính bộ chấm của bài nếu có; nếu không, diễn đạt định tính kèm cả hai số và bỏ claim này khỏi tiêu đề Hình 1 và đóng góp "Performance".
- **Acceptance criteria**: Không còn khoảng chênh chính xác với hệ đã công bố nếu không có bằng chứng cùng protocol, và cả 68,05 lẫn 68,39 đều được ghi kèm nguồn bảng.

**R4: USC-text, USC-self**
- **Problem**: Baseline chọn mẫu mạnh nhất mà chính bài trích dẫn còn [pending].
- **Source**: EIC W3; R1 W1; R2 W5.
- **Requirement**: Chạy theo đăng ký trước đã khóa; mô tả cấu hình USC và chỗ khác với Han et al. (2025); báo tỉ lệ thiên lệch vị trí; báo cả khi D2 trượt.
- **Acceptance criteria**: Hàng USC-text và USC-self có số trên cả ba tập, và abstract nói thẳng kết quả của D2.

**R5: Backbone thứ hai**
- **Problem**: Claim chung dựa trên một backbone 3B.
- **Source**: EIC W3; R1 W1.
- **Requirement**: Hoàn tất Omni-7B (D1–D4); nếu không kịp, giới hạn mọi claim vào "một backbone 3B" và bỏ dòng 7B.
- **Acceptance criteria**: Khối 7B có số đầy đủ, hoặc abstract, đóng góp và Conclusion nêu rõ phạm vi một backbone.

**R6: Dấu [pending]**
- **Problem**: Bản thảo có dấu [pending] trong abstract, đóng góp, Limitations, Bảng 6.
- **Source**: EIC W3; R1 W1; R2 W5.
- **Requirement**: Thay bằng số hoặc xóa claim tương ứng.
- **Acceptance criteria**: Bản PDF không còn chuỗi "[pending]".

**R7: Loại đóng góp**
- **Problem**: CONSTRUCT được bài tự nhận là quy tắc plug-in đã biết, nhưng vẫn được gắn nhãn "(Method)".
- **Source**: EIC W4.
- **Requirement**: Đổi đóng góp chính sang Analysis/Evaluation, với CONSTRUCT là quy tắc tham chiếu, hoặc lập luận rõ phần mới của phương pháp so với GFM và QE-fusion.
- **Acceptance criteria**: Danh sách đóng góp ở §1 có nhãn và phần mô tả khớp với phần mới mà §2 thừa nhận.

**R8: Độ rộng ngoài OV-MER**
- **Problem**: Chỉ có một task và một họ metric.
- **Source**: EIC W4.
- **Requirement**: Thêm một task tập nhãn thứ hai, hoặc giới hạn tường minh claim vào OV-MER dưới EW-F.
- **Acceptance criteria**: Có kết quả trên task thứ hai, hoặc abstract và Conclusion chỉ phát biểu cho OV-MER/EW-F.

**R9: CI cho hiệu số headline**
- **Problem**: Bảng 1 không có CI cho CONSTRUCT − GREEDY và CONSTRUCT − MBR.
- **Source**: EIC W6; R1 W2 (SPLIT, phân xử theo R1).
- **Requirement**: Thêm CI bootstrap ghép cặp, hoặc ký hiệu cho các CI loại trừ 0, vào Bảng 1.
- **Acceptance criteria**: Mỗi hiệu số được nêu trong abstract có CI trong Bảng 1 hoặc trong văn bản.

**R10: Phương sai lấy mẫu**
- **Problem**: 16 mẫu chỉ được rút một lần; CI chỉ phản ánh phương sai do chọn clip.
- **Source**: R1 W2.
- **Requirement**: Chạy ≥ 3 seed, hoặc bootstrap hai tầng (theo clip và theo mẫu); báo mean ± std cho từng decoder.
- **Acceptance criteria**: Bảng 1 hoặc phụ lục có mean ± std qua seed (hoặc CI hai tầng) cho CONSTRUCT, MBR và GREEDY.

**R11: RQ2 không phải kiểm định**
- **Problem**: Trên clip "other", hai decoder gần như buộc phải trùng nhau, nên ±0,11 là hệ quả của định nghĩa.
- **Source**: R1 W4a; R3 W1 (SPLIT, EIC S4 phản đối, phân xử theo R1 và R3).
- **Requirement**: Bỏ ngôn ngữ "predicts/test"; báo tỉ lệ clip "other" mà hai decoder cho cùng chữ ký nhóm.
- **Acceptance criteria**: §3.3 và §4.3 không còn trình bày RQ2 như dự đoán có thể bác bỏ, và tỉ lệ trùng chữ ký được báo.

**R12: Phân rã cộng được**
- **Problem**: Các số của Bảng 3 chỉ giải thích 66–77% hiệu tổng.
- **Source**: R1 W4b; R3 W1c.
- **Requirement**: Báo EW-F của dự đoán lai (CONSTRUCT trên clip novel, MBR trên phần còn lại) so với MBR, hoặc đóng góp theo clip vào P̄w và R̄w.
- **Acceptance criteria**: Bảng hoặc văn bản có một phân rã mà các thành phần cộng lại bằng hiệu toàn tập, và câu "the whole gain" được sửa theo đó.

**R13: Dòng thời gian đăng ký trước**
- **Problem**: Quyết định đăng ký là cho M; CONSTRUCT được chọn sau H3.
- **Source**: R1 W6.
- **Requirement**: Ghi dòng thời gian ở §4.1 và Appendix C; phân loại từng con số trong Bảng 1 là confirmatory hay descriptive.
- **Acceptance criteria**: §4.1 nêu thời điểm chọn CONSTRUCT, và Bảng 1 hoặc Bảng 6 phân biệt kiểm định đăng ký trước với kết quả mô tả.

**R14: Diễn đạt claim về độ dày**
- **Problem**: Claim nhân quả dựa trên ba điểm tự nhiên; thí nghiệm làm thưa chỉ tái tạo chiều.
- **Source**: R1 W11; R2 W4 (SPLIT, phân xử: bắt buộc diễn đạt lại; tập thứ tư là tùy chọn).
- **Requirement**: Đổi thành "co-varies with"; nêu rằng độ dày chỉ giải thích một phần độ lớn.
- **Acceptance criteria**: Abstract và đóng góp 3 không còn phát biểu nhân quả về số từ mỗi tham chiếu.

**R15: Khung ba họ decoder**
- **Problem**: Agent-MER và MultiMER đã dựng tập nhãn; "existing decoders select one" là overclaim novelty.
- **Source**: R2 W1.
- **Requirement**: Viết lại abstract, intro và Conclusion để đối lập chọn / dựng theo ngưỡng tần suất / dựng theo utility kỳ vọng ở cấp nhóm.
- **Acceptance criteria**: Không còn câu khẳng định mọi decoder hiện có đều chỉ chọn một câu trả lời, và Agent-MER, MultiMER được đặt đúng họ.

**R16: Baseline dựng tập theo ngưỡng**
- **Problem**: Chưa cho thấy CONSTRUCT hơn phiên bản dựng tập mạnh nhất đã có.
- **Source**: R2 W1.
- **Requirement**: Trên cùng 16 mẫu, thêm k-of-N (k chỉnh trên dev) và ngưỡng phiếu kẹp [3, 6]; ghi rõ VOTE là trường hợp k = N/2.
- **Acceptance criteria**: Bảng 1 có hai baseline này trên cả ba tập, kèm CI so với CONSTRUCT.

**R17: MER-R1 và AffectGPT-R1 trong Bảng 2 và Hình 1**
- **Problem**: Bảng 2 và Hình 1 bỏ hệ RL mạnh nhất đã công bố trên OV-MERD+.
- **Source**: R2 W2.
- **Requirement**: Thêm hai dòng kèm chú thích backbone và trạng thái công bố, hoặc áp một quy tắc loại preprint cho mọi dòng.
- **Acceptance criteria**: Bảng 2 áp một quy tắc đưa vào/loại ra thống nhất, ghi trong chú thích, và headline phản ánh khoảng cách tới hệ RL tốt nhất được đưa vào.

**R18: Protocol của pipeline**
- **Problem**: Số frame, độ phân giải và ngôn ngữ phụ đề không được ghi.
- **Source**: R2 W3.
- **Requirement**: Thêm một đoạn hoặc phụ lục ghi protocol của bài và của từng hệ trong Bảng 2.
- **Acceptance criteria**: Phụ lục có bảng protocol (frame, độ phân giải, ngôn ngữ phụ đề, extractor, bộ chấm) cho mọi dòng của Bảng 2.

**R19: Độ hợp lệ của EmoS-MELD-2**
- **Problem**: Nguồn gốc nhãn, cách chuyển streaming → clip, split, độ phủ từ vựng V và danh sách ID chưa được báo.
- **Source**: R2 W4.
- **Requirement**: Mô tả quy trình gán nhãn theo bài gốc; báo tỉ lệ từ nằm trong V và số clip bị bỏ trên mỗi wheel cho cả ba tập; công bố danh sách ID và commit đã ghim.
- **Acceptance criteria**: §4.1 hoặc Appendix B có đủ năm thông tin (a)–(d) và danh sách ID.

**R20: Phạm vi của mệnh đề**
- **Problem**: Bao hàm D_sel ⊆ D_con không đúng cho decoder tham lam với K = 12, M = 6.
- **Source**: R3 W1a/b.
- **Requirement**: Báo tỉ lệ clip mà R̂ của decoder đã cài thấp hơn R̂ của mẫu MBR chọn; nói rõ mệnh đề nói về R̂, không nói về EW-F.
- **Acceptance criteria**: §3.3 hoặc §4.3 có tỉ lệ này và câu giới hạn phạm vi của mệnh đề.

**R21: Đối tượng tối ưu**
- **Problem**: EW-F không phân rã theo clip; câu "expected EW-F" sai.
- **Source**: R3 W2.
- **Requirement**: Sửa câu ở abstract và đóng góp; thêm 3–4 dòng về dạng tuyến tính hóa ở §3.4; trích Lipton et al. (2014).
- **Acceptance criteria**: Abstract ghi "expected per-clip ... F-score", và §3.4 nêu trọng số P/R tối ưu là đại lượng của corpus.

**R22: Giả định plug-in**
- **Problem**: Giả định mẫu có cùng phân phối với tham chiếu không được nêu, và bị dữ liệu độ dày bác bỏ.
- **Source**: R3 W3.
- **Requirement**: Phát biểu giả định ở §3.2/§3.3; báo số từ trung bình mỗi mẫu cho từng tập.
- **Acceptance criteria**: §3.2/§3.3 nêu giả định và hệ quả, và có bảng hoặc câu báo số từ mỗi mẫu theo tập.

**R23: "Parameter-free"**
- **Problem**: β = 1 được cố định mà không nói; khuyến nghị "avoids ... by construction" là quá đà.
- **Source**: R3 W3.
- **Requirement**: Đổi thành "tuning-free (β = 1 fixed)"; đưa β vào danh sách hằng số; viết lại khuyến nghị.
- **Acceptance criteria**: Văn bản không còn "parameter-free" hay "by construction" cho tính chuyển giao, và §3.4 liệt kê β = 1.

**R24: Phản hồi DA C1**
- **Problem**: Luận điểm cốt lõi bị chính đối chứng hoán vị của bài phản bác (VALIDATED).
- **Source**: DA C1; được EIC W1 và R1 W5 nêu cùng nội dung.
- **Requirement**: Thư phản hồi phải trả lời trực tiếp C1, dẫn tới thay đổi ở R1/R2 hoặc tới bằng chứng mới về phần phụ thuộc input.
- **Acceptance criteria**: Thư phản hồi có mục riêng cho C1, và bản sửa không còn áp tiêu chuẩn S − S_perm cho M mà bỏ qua nó với CONSTRUCT.

---

## Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Đổi tên nội bộ sang tên mô tả; thay mã đăng ký trước bằng mô tả ngắn | SC-9 | minor | `text: §4.4 "scoring candidate sets against the union of three answers (U2m3), which favours recall"` | 4 | EIC | should_fix | section: §4.4, Table 6, Algorithm 1 | reader_traceability_reduced → section: §4.4 |
| S2 | CI cho hiệu số ở Bảng 4; nêu quy ước in đậm ở Bảng 1 | SC-11 | minor | `table: Table 4 (ablations, point estimates only)` | 4 | EIC | should_fix | re_analysis: Table 4 | reporting_requirement_unmet → table: Table 4 |
| S3 | Đưa khuyến nghị vào đóng góp và abstract; tách Bảng 5 thành tiểu mục phân tích | SC-12 | minor | `text: §4.4 "Recommendations. OV-MER results should state the number of words per reference"` | 3 | EIC | consider | section: §4.4, §5 | reader_traceability_reduced → section: §5 |
| S4 | Báo riêng mức tăng trên hai tập test trong abstract; ghi rõ dev | SC-13 | minor | `text: Abstract "with a frozen 3B MLLM and 16 sampled answers improves over greedy decoding by 5.2"` | 5 | EIC | should_fix | sentence: Abstract, §1 | claim_scope_unsupported → section: Abstract |
| S5 | Nêu điều khoản hoặc tiền lệ cho phép hiển thị frame MER, hoặc làm mờ khuôn mặt, hoặc dùng clip khác | SC-14 | minor | `text: Limitations "The clip shown in Figure 2 is used with the frames and words needed to illustrate the method."` | 3 | EIC | should_fix | section: Figure 2, Limitations | editorial_conformance_unmet → figure: Figure 2 |
| S6 | CI bootstrap cho S − S_perm (lồng hoán vị); thêm hoán vị; nêu họ kiểm định confirmatory | SC-19 | minor | `text: §4.1 Evaluation "(mean of 20 permutations)"` | 3 | R1 | should_fix | re_analysis: §4.1, Table 1 | reporting_requirement_unmet → claim: "equal within 0.31" |
| S7 | Báo số clip trùng (theo ID, video nguồn, hash frame) giữa dev và hai tập test | SC-20 | minor | `absence: §4.1 Datasets and Appendix B — expected a clip-level overlap check` | 3 (R1, R2) | R1, R2 | should_fix | re_analysis: Appendix B | evidence_gap_remains → dataset: MER2025-FG / OV-MERD+ |
| S8 | Thêm một câu về khả năng phơi nhiễm MELD trong pretraining | SC-21 | minor | `absence: §4.1 Datasets and Appendix B — ... statement on MELD exposure` | 3 | R1 | should_fix | sentence: Limitations | evidence_gap_remains → dataset: EmoS-MELD-2 |
| S9 | Thống nhất số giữa văn bản và bảng (AUROC 0,842/.83; 0,08/0,10) | SC-22 | minor | `table: Table 5, row crowd frequency, column EmoS` | 4 | R1 | should_fix | sentence: §4.3, §5 | editorial_conformance_unmet → table: Table 5 |
| S10 | Bổ sung chi tiết tái lập (greedy trong C/J, vLLM, extractor, đo chi phí, hòa điểm MBR, prompt USC) | SC-23 | minor | `text: §3.3 "In our experiments MBR also considers the greedy answer; ..."` | 3 | R1 | should_fix | section: Appendix | method_reproducibility_unresolved → section: Appendix A |
| S11 | Mô tả tập hằng số 48,93 (từ, cách chọn, bảng nguồn); ghi công nhận xét HIT của MER-R1 | SC-30 | minor | `text: §4.1 "a fixed set of common emotions reaches 48.93 on OV-MERD+"` | 4 | R2 | should_fix | sentence: §4.1 | reader_traceability_reduced → claim: constant baseline |
| S12 | Ghi phạm vi của 80,05/85,16 (OV-MERD, nhánh, metric) | SC-31 | minor | `text: §5 "re-extracting labels from the same annotated cues reaches only 80.05 and 85.16"` | 3 | R2 | should_fix | sentence: §5 | claim_scope_unsupported → table: Table 5 |
| S13 | Nêu nguồn gốc nhãn của MER2025-FG | SC-32 | minor | `absence: §4.1 Datasets and Appendix B — expected ... the label provenance of MER2025-FG` | 3 | R2 | should_fix | sentence: §4.1 | evidence_gap_remains → dataset: MER2025-FG |
| S14 | Thêm đoạn Ethics/Risks và ngôn ngữ, miền dữ liệu của từng tập | SC-33 | minor | `absence: Limitations and §6 Conclusion — expected a risk statement ...` | 4 | R2 | should_fix | section: Limitations / Ethics | reporting_requirement_unmet → section: Limitations |
| S15 | Nêu chỗ phép tương tự "inner crowd" dừng lại | SC-38 | minor | `text: §1 "Following Vul and Pashler (2008), we call these samples"` | 3 | R3 | should_fix | sentence: §1 | interpretive_ambiguity_remains → claim: inner-crowd analogy |

Metadata được chuyển nguyên trên mọi hàng (severity, evidence anchor, confidence lấy từ card). Không hàng nào phải dùng `[SEVERITY-SOURCE: letter-fallback]`. Những ô confidence ghi theo cả mức báo cáo và mức finding là vì ghế đó có cả hai; giá trị dùng ở đây là confidence theo từng finding.

---

## Revision Roadmap *

### Source-traceability checklist

> Giữ đúng thứ tự nguồn bất biến (EIC → R1 → R2 → R3 → DA, rồi theo số thứ tự finding). Đây không phải thứ tự công việc. Tác giả chọn `will_address`, `wont_address` hoặc `not_on_point` ở bước author-adjudication riêng.

- [ ] R1 — obligation `must_fix`: Xử lý phần hơn không phụ thuộc input (SC-1)
- [ ] R2 — obligation `must_fix`: Đưa S − S_perm vào tiêu đề, abstract, Hình 1, Conclusion (SC-2)
- [ ] R3 — obligation `must_fix`: So sánh AffectGPT-RL cùng protocol hoặc định tính (SC-3)
- [ ] R4 — obligation `must_fix`: USC-text, USC-self (SC-4)
- [ ] R5 — obligation `must_fix`: Omni-7B hoặc giới hạn claim (SC-5)
- [ ] R6 — obligation `must_fix`: Xóa [pending] (SC-6)
- [ ] R7 — obligation `must_fix`: Loại đóng góp (SC-7)
- [ ] R8 — obligation `must_fix`: Độ rộng ngoài OV-MER hoặc giới hạn phạm vi (SC-8)
- [ ] S1 — obligation `should_fix`: Tên nội bộ (SC-9)
- [ ] R9 — obligation `must_fix`: CI cho hiệu số headline ở Bảng 1 (SC-10)
- [ ] S2 — obligation `should_fix`: CI ở Bảng 4, quy ước in đậm (SC-11)
- [ ] S3 — obligation `consider`: Vị trí của khuyến nghị; tách §5 (SC-12)
- [ ] S4 — obligation `should_fix`: Dải số trong abstract (SC-13)
- [ ] S5 — obligation `should_fix`: Cơ sở hiển thị frame ở Hình 2 (SC-14)
- [ ] R10 — obligation `must_fix`: Phương sai lấy mẫu (SC-15)
- [ ] R11 — obligation `must_fix`: RQ2 là hệ quả mô tả (SC-16)
- [ ] R12 — obligation `must_fix`: Phân rã cộng được (SC-17)
- [ ] R13 — obligation `must_fix`: Dòng thời gian đăng ký trước (SC-18)
- [ ] S6 — obligation `should_fix`: CI cho S − S_perm (SC-19)
- [ ] S7 — obligation `should_fix`: Kiểm tra trùng dev–test (SC-20)
- [ ] S8 — obligation `should_fix`: Phơi nhiễm MELD (SC-21)
- [ ] S9 — obligation `should_fix`: Thống nhất số (SC-22)
- [ ] S10 — obligation `should_fix`: Chi tiết tái lập (SC-23)
- [ ] R14 — obligation `must_fix`: Diễn đạt claim độ dày (SC-24)
- [ ] R15 — obligation `must_fix`: Khung ba họ decoder (SC-25)
- [ ] R16 — obligation `must_fix`: Baseline k-of-N và MultiMER (SC-26)
- [ ] R17 — obligation `must_fix`: MER-R1, AffectGPT-R1 trong Bảng 2 và Hình 1 (SC-27)
- [ ] R18 — obligation `must_fix`: Protocol của pipeline (SC-28)
- [ ] R19 — obligation `must_fix`: Độ hợp lệ của EmoS-MELD-2 (SC-29)
- [ ] S11 — obligation `should_fix`: Baseline hằng số, ghi công HIT (SC-30)
- [ ] S12 — obligation `should_fix`: Phạm vi số oracle (SC-31)
- [ ] S13 — obligation `should_fix`: Nguồn gốc nhãn MER2025-FG (SC-32)
- [ ] S14 — obligation `should_fix`: Ethics/Risks, ngôn ngữ dữ liệu (SC-33)
- [ ] R20 — obligation `must_fix`: Phạm vi mệnh đề so với decoder đã cài (SC-34)
- [ ] R21 — obligation `must_fix`: Đối tượng tối ưu: F theo clip (SC-35)
- [ ] R22 — obligation `must_fix`: Giả định plug-in (SC-36)
- [ ] R23 — obligation `must_fix`: Bỏ "parameter-free" (SC-37)
- [ ] S15 — obligation `should_fix`: Giới hạn của phép tương tự inner crowd (SC-38)
- [ ] R24 — obligation `must_fix`: Phản hồi DA C1 (DA-CRITICAL)

Tổng: 39 mục (must_fix 24, should_fix 14, consider 1).

**Ghi chú về machine artifact.** Core `revision-roadmap/1.1` (JSON) cần `base_draft_sha256`, `block_manifest_sha256` và `proposed_targets[]` theo block id của một block manifest đã bind. Lượt này không có manifest nào được bind, nên gói này chỉ ghi locator theo mục, bảng và hình (cột Cost scope). Lớp điều phối phải phát core JSON sau khi có manifest. Gói này không tự tạo block id.

---

## Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: NOT PROVIDED
- Không suy ra hạn chót, thời lượng hay ước lượng công việc.

---

## Response Letter Instructions

Vui lòng dùng định dạng trong `templates/revision_response_template.md` để trả lời từng ý kiến review.

**Phải có**:
1. Phản hồi và mô tả chỉnh sửa cho từng Required Revision (R1–R24), kể cả mục riêng cho DA C1.
2. Phản hồi cho từng Suggested Revision (S1–S15): đã áp dụng, hoặc lý do không áp dụng.
3. Đánh dấu thay đổi (màu hoặc track changes) trong bản sửa.
4. Bảng đối chiếu số trang và đoạn mới.
5. Phản hồi cho DA M7 (chi phí của các hệ đã huấn luyện), dù đây không phải mục roadmap.

---

## Closing

Chúng tôi khuyến khích tác giả cân nhắc kỹ các ý kiến review và nộp một bản sửa đáng kể. Bản sửa sẽ qua một vòng review nữa.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: Major Revision (D5 warn, D6 block repairable) | Confidence: theo từng finding 3–5
- Key Point: Đăng ký trước và đối chứng S − S_perm là điểm cộng rõ, nhưng significance của "construct beats select" chưa được xác lập: phần hơn MBR không phụ thuộc input, so sánh AffectGPT-RL không cùng protocol, USC và 7B còn [pending], và CONSTRUCT là quy tắc plug-in đã biết.

### Reviewer 1 (Methodology) Summary
- Recommendation: không nêu khuyến nghị tổng (D1 warn, D3 warn; "Không có lỗi nào ở mức block") | Confidence: theo từng finding 3–5
- Key Point: Thiết kế so sánh decoder sạch (cùng 16 mẫu, bootstrap ghép cặp, đăng ký trước, tập test mới), nhưng thiếu USC và 7B, độ bất định bỏ qua nhiễu lấy mẫu, RQ2 gần như đúng theo định nghĩa với phân rã không cộng được, và abstract bỏ qua kết quả âm về S − S_perm.

### Reviewer 2 (Domain) Summary
- Recommendation: không nêu khuyến nghị tổng (D2 block repairable) | Confidence: 4
- Key Point: Metric EW-F được mô tả chính xác, nhưng khung "existing decoders select one" bỏ qua các luật dựng tập của Agent-MER và MultiMER, Bảng 2 bỏ MER-R1, protocol so sánh và độ hợp lệ của EmoS-MELD-2 chưa được ghi.

### Reviewer 3 (Perspective) Summary
- Recommendation: Major Revision (trong phạm vi D4; D4 warn) | Confidence: 4
- Key Point: Bài định vị đúng với lý thuyết tối ưu F-measure, nhưng RQ2 là lập luận vòng, "expected EW-F" mô tả sai đối tượng (EW-F không phân rã theo clip), còn "parameter-free" che đi β = 1 cố định và một giả định plug-in không được nêu.

### Devil's Advocate Summary
- Recommendation: N/A, chỉ có findings (D3 block repairable)
- Key Challenge: C1 (VALIDATED): theo chính chẩn đoán S − S_perm mà bài khuyến nghị cộng đồng dùng, CONSTRUCT không nhận diện tốt hơn MBR. Bài dùng tiêu chí này để loại M nhưng không áp nó cho chính phương pháp của mình.

---

## Part 4: Step 1b Weakness Sub-Claim Inventory (working record)

Vị trí: raised / corroborated / disputed. Các ghế không phải DA không được liệt kê là `not-mentioned`. Hàng DA chỉ để hiển thị; chúng không được đếm và không tạo ra sub-claim.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | Gain input-independent | EIC | raised | W1, text: §4.2 | major | 4 |
| SC-1 | | R1 | corroborated | W5, text: Abstract | major | 5 |
| SC-1 | | DA | raised | C1, text: §4.2 | critical (band) | 5 |
| SC-2 | Abstract/title framing omits it | EIC | raised | W1 | major | 4 |
| SC-2 | | R1 | corroborated | W5 | major | 5 |
| SC-2 | | DA | raised | C1 | critical (band) | 5 |
| SC-3 | AffectGPT-RL comparison | EIC | raised | W2, text: Table 2 caption | major | 4 |
| SC-3 | | R1 | corroborated | W3, table: Table 2 | major | 4 |
| SC-3 | | R2 | corroborated | W3, absence: §4.1/Table 2 caption | major | 4 |
| SC-3 | | DA | raised | M2 | major (band) | 4 |
| SC-4 | USC pending | EIC | raised | W3, table: Table 1 | major | 5 |
| SC-4 | | R1 | corroborated | W1, table: Table 1 | major | 5 |
| SC-4 | | R2 | corroborated | W5, table: Table 1 | major | 4 |
| SC-4 | | DA | raised | M5 | major (band) | 5 |
| SC-5 | Omni-7B pending | EIC | raised | W3 | major | 5 |
| SC-5 | | R1 | corroborated | W1 | major | 5 |
| SC-5 | | DA | raised | M5 | major (band) | 5 |
| SC-6 | [pending] in abstract/contributions/Table 6 | EIC | raised | W3 | major | 5 |
| SC-6 | | R1 | corroborated | W1 | major | 5 |
| SC-6 | | R2 | corroborated | W5 | major | 4 |
| SC-7 | Method novelty thin | EIC | raised | W4, text: §2 | major | 4 |
| SC-8 | Only OV-MER / EW-F | EIC | raised | W4 | major | 4 |
| SC-9 | Internal names | EIC | raised | W5, text: §4.4 | minor | 4 |
| SC-10 | Table 1 lacks CI for differences | EIC | raised | W6 | minor | 4 |
| SC-10 | | R1 | disputed (severity) | W2 | major | 4 |
| SC-11 | Table 4 CI, bold convention | EIC | raised | W6, table: Table 4 | minor | 4 |
| SC-12 | Recommendations buried | EIC | raised | W7, text: §4.4 | minor | 3 |
| SC-13 | Abstract range includes dev | EIC | raised | W8, text: Abstract | minor | 5 |
| SC-14 | Figure 2 MER frames basis | EIC | raised | W9, text: Limitations | minor | 3 |
| SC-15 | Sampling randomness | R1 | raised | W2, text: §4.1 | major | 4 |
| SC-16 | RQ2 near-tautological | R1 | raised | W4a, table: Table 3 | major | 4 |
| SC-16 | | R3 | corroborated | W1, text: §4.3 | major | 4 |
| SC-16 | | EIC | disputed (existence) | S4, table: Table 3 | — (strength) | — |
| SC-16 | | DA | raised | M1 | major (band) | 4 |
| SC-17 | Non-additive decomposition | R1 | raised | W4b | major | 4 |
| SC-17 | | R3 | corroborated | W1c | major | 4 |
| SC-18 | Pre-registration timeline | R1 | raised | W6, table: Table 6 | major | 4 |
| SC-18 | | DA | raised | M3 | major (band) | 4 |
| SC-19 | S − S_perm CI; multiplicity | R1 | raised | W7, text: §4.1 | minor | 3 |
| SC-20 | Dev–test overlap | R1 | raised | W8, absence: §4.1/App. B | minor | 3 |
| SC-20 | | R2 | corroborated | W8, absence: §4.1/App. B | minor | 3 |
| SC-21 | MELD pretraining exposure | R1 | raised | W8 | minor | 3 |
| SC-22 | Number inconsistencies | R1 | raised | W9, table: Table 5 | minor | 4 |
| SC-23 | Reproducibility details | R1 | raised | W10, text: §3.3 | minor | 3 |
| SC-24 | Density causal wording / one sparse point | R1 | raised | W11, text: Abstract | minor | 3 |
| SC-24 | | R2 | disputed (severity) | W4, dataset: EmoS-MELD-2 | major | 4 |
| SC-25 | "Existing decoders select one" | R2 | raised | W1, text: Abstract | major | 4 |
| SC-26 | Missing k-of-N / MultiMER baselines | R2 | raised | W1 | major | 4 |
| SC-27 | MER-R1, AffectGPT-R1 omitted | R2 | raised | W2, table: Table 2 | major | 5 |
| SC-28 | Own protocol undocumented | R2 | raised | W3, absence: §4.1 | major | 4 |
| SC-29 | EmoS-MELD-2 validity | R2 | raised | W4, dataset: EmoS-MELD-2 | major | 4 |
| SC-30 | Constant baseline; HIT credit | R2 | raised | W6, text: §4.1 | minor | 4 |
| SC-31 | Oracle bound scope | R2 | raised | W7, text: §5 | minor | 3 |
| SC-32 | MER2025-FG label provenance | R2 | raised | W8 | minor | 3 |
| SC-33 | Ethics, language/culture | R2 | raised | W9, absence: Limitations/§6 | minor | 4 |
| SC-34 | Proposition vs implemented decoder | R3 | raised | W1a/b | major | 4 |
| SC-35 | "Expected EW-F" misdescribed | R3 | raised | W2, text: Abstract | major | 4 |
| SC-36 | Plug-in assumption unstated | R3 | raised | W3, text: §4.4 | major | 4 |
| SC-36 | | DA | raised | M6 | major (band) | 4 |
| SC-37 | "Parameter-free" overclaim | R3 | raised | W3 | major | 4 |
| SC-37 | | DA | raised | M4 | major (band) | 4 |
| SC-38 | Inner-crowd analogy | R3 | raised | W4, text: §1 | minor | 3 |

**Surface-form parity (Step 1c).** Không sub-claim nào bị loại hay được tăng trọng số vì văn phong. Các sub-claim có anchor dạng `absence` (SC-20, SC-21, SC-28, SC-32, SC-33) được đánh giá theo nội dung: mỗi sub-claim ghi phạm vi đã kiểm tra, và bản thảo không chứa thông tin đó. Không sub-claim nào được đánh dấu là không đánh giá được.

**Manuscript-as-data.** Bản thảo được đọc như dữ liệu. Không thấy văn bản nào trong bản thảo nhắm vào người review hay bộ tổng hợp.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Kumar, S. et al. (2004) "Minimum Bayes-Risk Decoding for Statistical Machine Translation" | Found in an index |
| R2 | 2 | Mohammad, S. M. (2022) "Ethics Sheet for Automatic Emotion Recognition and Sentiment Analysis" doi:10.1162/coli\_a\_00433 | Found in an index |
| R2 | 3 | Han, Z. (2026) "MER-R1: Multimodal Emotion Reasoning via Slow-Fast Thinking Synergy" arXiv:2606.27652 | Found in an index |
| R2 | 4 | Lai, Z. (2025) "Agent-MER: A Cognitive Agent with Hierarchical Deliberation for Open-Vocabulary Multimodal Emotion Recognition" | Found in an index |
| R2 | 5 | Bao, Q. (2026) "MultiMER: Vocabulary-Aligned Multi-Model Ensemble for Fine-grained Emotion Recognition" | Found in an index |
| R2 | 6 | Lian, Z. (2025) "AffectGPT-R1: Leveraging Reinforcement Learning for Open-Vocabulary Multimodal Emotion Recognition" arXiv:2508.01318 | Found in an index |
| R2 | 7 | Lian, Z. (2026) "AffectGPT-RL: Revealing Roles of Reinforcement Learning in Open-Vocabulary Emotion Recognition" arXiv:2605.06126 | Found in an index |
| R2 | 8 | Lian, Z. (2025) "OV-MER: Towards Open-Vocabulary Multimodal Emotion Recognition" arXiv:2410.01495 | Found in an index |
| R2 | 9 | Han, J. (2025) "Pioneering Multimodal Emotion Recognition in the Era of Large Models: From Closed Sets to Open Vocabularies" arXiv:2512.20938 | Found in an index |
| R3 | 1 | Lipton, Z. C. et al. (2014) "Thresholding Classifiers to Maximize F1 Score" arXiv:1402.1892 | Found in an index |
| R3 | 2 | Koyejo, O. et al. (2015) "Consistent Multilabel Classification" | Found in an index |
| R3 | 3 | Narasimhan, H. et al. (2014) "On the Statistical Consistency of Plug-in Classifiers for Non-decomposable Performance Measures" | Found in an index |
| R3 | 4 | Dembczyński, K. et al. (2017) "Consistency Analysis for Binary Classification Revisited" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 41 of 41 findings from 5 reviewers: it marked 0 as contradicted, and 9 cannot be checked from the manuscript alone.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 101: SFT (the initials before its parentheses do not spell it)
- Body, line 135: USC (the initials before its parentheses do not spell it)
- Body, line 1271: VF (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 4 | Defined after first use | ACL | 3 |
| Body | 44 | Not defined | MER | 28 |
| Body | 44 | Not defined | OV | 41 |
| Body | 62 | Not defined | EW | 33 |
| Body | 62 | Not defined | MERD | 18 |
| Body | 69 | Defined again | MLLM | 14 |
| Body | 81 | Not defined | OVMERD | 2 |
| Body | 81 | Not defined | RL | 13 |
| Body | 95 | Defined after first use | MBR | 28 |
| Body | 135 | Not defined | LLM | 8 |
| Body | 221 | Not defined | OVMER | 1 |
| Body | 268 | Not defined | HyDRA | 1 |
| Body | 271 | Not defined | ZeroES | 2 |
| Body | 272 | Not defined | MAGIC | 2 |
| Body | 292 | Not defined | QE | 1 |
| Body | 591 | Not defined | LN | 3 |
| Body | 636 | Not defined | WL | 2 |
| Body | 781 | Not defined | FG | 4 |
| Body | 783 | Not defined | EmoS | 28 |
| Body | 783 | Not defined | MELD | 20 |
| Body | 793 | Not defined | vLLM | 1 |
| Body | 857 | Not defined | GREEDY | 9 |
| Body | 858 | Not defined | TOPK | 2 |
| Body | 860 | Not defined | VOTE | 3 |
| Body | 939 | Not defined | GPU | 1 |
| Body | 980 | Not defined | RQ1 | 1 |
| Body | 984 | Not defined | AUROC | 5 |
| Body | 989 | Not defined | ON | 11 |
| Body | 989 | Not defined | STRUCT | 3 |
| Body | 993 | Not defined | RQ2 | 1 |
| Body | 1727 | Not defined | ACM | 4 |
| Body | 1727 | Not defined | MM | 4 |
| Body | 1993 | Defined again | ACL | 3 |
| Body | 2079 | Not defined | MRAC | 1 |
| Body | 2097 | Defined again | ICML | 2 |
| Body | 2191 | Not defined | GPL3 | 1 |
| Body | 2249 | Not defined | CD | 2 |
