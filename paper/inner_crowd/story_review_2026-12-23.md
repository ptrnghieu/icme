# Rà câu chuyện và wording toàn bài (23/12/2026)

Đọc từng câu của phần chính, phụ lục và mọi caption theo khung decision-theoretic. **Đã ghép vào nguồn và `submission/main.tex`**; biên dịch 0 lỗi, 0 tràn cột, 33 trang. Phần chính kết thúc ở trang 13 (trước là trang 12). `refs.bib` không đổi.

## 1. Câu chuyện sau khi sửa
1. Đoán cảm xúc bằng từ tự do buộc hệ thống chọn **bao nhiêu** cảm xúc: ít thì thiếu, nhiều thì sai.
2. Đây là một quyết định khi chưa biết đáp án: hành động là tập dự đoán, ẩn số là nhãn, các câu trả lời lấy mẫu cho biết model nghĩ gì, và EW-F là utility (§3).
3. Vì EW-F tính trên cả benchmark, mọi clip phải dùng chung một mức đánh đổi (Mệnh đề 1). Không biết trước nhãn thì λ = 1 có bảo đảm tốt nhất (Mệnh đề 2). Đó là BALANCE.
4. §4: trên cùng bộ câu trả lời, BALANCE cao nhất trong các decoder không dùng nhãn.
5. §5 đi theo bốn phần của bài toán: câu trả lời cho biết gì (§5.1), nên chọn một hay ghép nhiều (§5.2), mục tiêu quyết định số cảm xúc ra sao (§5.3), và mức đánh đổi phụ thuộc cách gán nhãn thế nào (§5.4).

## 2. Lỗi thật đã sửa
- **§5.4 có câu không có bằng chứng:** "on which clips more of them are needed", trong khi cùng đoạn báo tương quan với số nhóm của nhãn chỉ từ −0,19 đến +0,34. Đã bỏ.
- **§5.1 khẳng định một điều nhưng đưa số đo điều khác** (đồng ý giữa các câu trả lời so với độ phủ nhãn). Đã đo trực tiếp: hai câu trả lời chung 10–21% từ, 38–53% nhóm (`explore/ovmer/v60_word_agreement.py`, `data/agreement_v60.json`; thêm hai dòng vào bảng phụ lục D.1).
- **Hình 7a, 7b không được nhắc ở đâu** (do lần viết lại §5.4 về λ). Đã nhắc.
- **Bảng 4 ghi "per-clip EW-F"**, trái với định nghĩa EW-F ở §3.1. Đổi thành "per-clip F-score".
- **Kết luận vẫn gọi là "decoding problem"**, lệch với khung mới.

## 3. Từng chỗ sửa

### 1. Abstract, câu 4 (bạn đã duyệt)
Cũ:
```latex
We address this dilemma at decoding time by combining several answers sampled from a frozen MLLM, which differ
```
Mới:
```latex
We treat this dilemma as a decision problem at decoding time and combine several answers sampled from a frozen MLLM, which differ
```

### 2. Abstract, câu 6 (bạn đã duyệt)
Cũ:
```latex
An analysis of this metric shows that every clip should follow the same trade-off between recall and precision.
```
Mới:
```latex
An analysis of the optimal decisions under this metric shows that every clip should follow the same trade-off between recall and precision.
```

### 3. Abstract, câu 7 (bạn đã duyệt)
Cũ:
```latex
a training-free decoder that weighs the two equally.
```
Mới:
```latex
a training-free decoder that weighs the two equally, the choice with the best worst-case guarantee among fixed trade-offs.
```

### 4. Introduction, đoạn 4 (bạn đã duyệt)
Cũ:
```latex
We study this decision at decoding time: a frozen MLLM is sampled several times, and its answers are combined into one set of emotions.
```
Mới:
```latex
We study this question from a decision-theoretic perspective: at decoding time, a frozen MLLM is sampled several times, and its answers are combined into one set of emotions.
```

### 5. §4.3, câu đầu (bạn đã duyệt)
Cũ:
```latex
Table~\ref{tab:published} places \balance{} next to published results on OV-MERD+.
```
Mới:
```latex
For reference, Table~\ref{tab:published} places \balance{} next to published results on OV-MERD+.
```

### 6. Introduction, đoạn 4
"This question" không rõ là câu hỏi nào, và việc lấy mẫu nhiều lần không phải là phần decision-theoretic. Câu mới nói đúng bản chất: câu trả lời thay cho nhãn chưa biết, chọn tập theo điểm kỳ vọng.

Cũ:
```latex
We study this question from a decision-theoretic perspective: at decoding time, a frozen MLLM is sampled several times, and its answers are combined into one set of emotions. Existing decoders keep frequent words
```
Mới:
```latex
We study how many emotions to predict from a decision-theoretic perspective: answers sampled from a frozen MLLM stand in for the unknown reference, and the predicted set is chosen for its expected score. Given several answers, existing decoders keep frequent words
```

### 7. Introduction, đóng góp 2
Kết quả lý thuyết mới (Mệnh đề 2) chưa có trong phần đóng góp.

Cũ:
```latex
We derive \balance{}, a decoder that requires neither training nor labels, and evaluate it on four benchmarks with two model families.
```
Mới:
```latex
We derive \balance{}, a decoder that requires neither training nor labels and whose fixed trade-off has the best worst-case guarantee, and evaluate it on four benchmarks with two model families.
```

### 8. §3, mở đầu
Nêu rõ bốn thành phần của bài toán quyết định; trước đây bài chưa nói câu này ở đâu.

Cũ:
```latex
\balance{} combines the words of several answers sampled from a frozen MLLM into one set of emotions per clip, without training or labels. Figure~\ref{fig:method} traces the steps
```
Mới:
```latex
Predicting a set of emotions is a decision under uncertainty: the predicted sets are the actions, the references are the unknown states, the sampled answers express what is known about them, and EW-F is the utility. \balance{} follows from this view. It combines the words of several answers from a frozen MLLM into one set of emotions per clip, without training or labels. Figure~\ref{fig:method} traces the steps
```

### 9. §3.2
"Answer" được dùng khắp bài nhưng chưa định nghĩa.

Cũ:
```latex
and the official extractor \citep{lian2026affectgptrl} converts the descriptions into sets of emotion words $L_{i1},\ldots,L_{iN}$. With $L$ drawn uniformly from these sets,
```
Mới:
```latex
and the official extractor \citep{lian2026affectgptrl} converts each description into a set of emotion words. These sets $L_{i1},\ldots,L_{iN}$ are the answers for clip $i$. With $L$ drawn uniformly from them,
```

### 10. §3.4, đoạn 1
Thiếu bước nối giữa tỉ lệ precision/recall và λ. Thống nhất từ: dense/sparse thay cho extensive/brief, khớp với "annotation density".

Cũ:
```latex
Which rate is right depends on the references. On a single clip, whenever prediction and reference share a group, precision divided by recall equals the number of reference groups divided by the number of predicted groups. Extensive references therefore call for a high rate and brief ones for a low rate, but
```
Mới:
```latex
Which rate is right depends on the references. Equation~\ref{eq:rule} ties it to the ratio of precision to recall, and on a clip where prediction and reference share a group, this ratio equals the number of reference groups divided by the number of predicted groups. Dense references therefore call for a high rate and sparse ones for a low rate, but
```

### 11. §3.4, đoạn cuối
Con số 0.68–0.87 đã có ở §5.4; phần Method chỉ cần nêu lý do.

Cũ:
```latex
so this rate stays between 0.68 and 0.87 on every benchmark, whether its references are extensive or brief (\S\ref{sec:density}).
```
Mới:
```latex
so this rate hardly differs between benchmarks with dense and with sparse references (\S\ref{sec:density}).
```

### 12. §4.1, Models and sampling
"They" không rõ chỉ gì.

Cũ:
```latex
They and the constants of \balance{} ($N=16$, $K=12$, $M=6$; varied in Appendix~\ref{app:sens}) are the same
```
Mới:
```latex
These settings and the constants of \balance{} ($N=16$, $K=12$, $M=6$; varied in Appendix~\ref{app:sens}) are the same
```

### 13. §4.1, Baselines
USC chưa được viết đầy đủ ở chỗ xuất hiện đầu tiên.

Cũ:
```latex
USC \citep{chen2023usc} uses either the backbone or a text-only LLM as the selector, and LLM fusion passes
```
Mới:
```latex
Universal self-consistency \citep[USC;][]{chen2023usc} lets an LLM, either the backbone or a text-only model, select the most consistent answer, and LLM fusion passes
```

### 14. §4.2, Label-free decoders
Nối kết quả chính với Mệnh đề 1, và tách một câu quá dài.

Cũ:
```latex
The comparison with \textsc{Clip-F}, which draws on the same candidate words but maximizes the expected F-score of each clip, shows the effect of the objective, which on average accounts for about half of the gain over MBR.
```
Mới:
```latex
The comparison with \textsc{Clip-F} shows the effect of the objective. Both decoders draw on the same candidate words, but \textsc{Clip-F} maximizes the expected F-score of each clip and thus trades precision for recall at a rate that varies between clips (\S\ref{sec:decoders}). On average, this difference accounts for about half of the gain over MBR.
```

### 15. §5, mở đầu
Gắn bốn phần phân tích với bốn thành phần của bài toán quyết định, để người đọc thấy một mạch.

Cũ:
```latex
This section examines what the sampled answers agree on, whether one of them is sufficient, how many emotions are kept, and how these choices depend on annotation density. Unless noted otherwise, the analyses use the first sampling run.
```
Mới:
```latex
The analysis follows the parts of the decision problem: what the sampled answers say about a clip (\S\ref{sec:agreement}), whether to return one of them or combine several (\S\ref{sec:selection}), how the objective determines the number of emotions (\S\ref{sec:number}), and how the best trade-off depends on the annotation of a benchmark (\S\ref{sec:density}). Unless noted otherwise, it uses the first sampling run.
```

### 16. §5.1, Words and groups
Câu mở đầu nói về mức đồng ý giữa các câu trả lời, nhưng số đi kèm lại đo độ phủ so với nhãn. Đã đo trực tiếp và thêm vào (cả hai model, bốn benchmark).

Cũ:
```latex
The sampled answers agree on groups of emotions far more than on words. Taken together, the 16 answers of the main backbone contain only 20--44\% of the reference words but cover 86--91\% of the reference groups (Figure~\ref{fig:evidence}c). The same contrast holds for individual candidates.
```
Mới:
```latex
The sampled answers agree on groups of emotions far more than on words: on average, two answers to the same clip share 10--21\% of their words but 38--53\% of their groups (Jaccard similarity). The same contrast holds with respect to the reference. Taken together, the 16 answers of the main backbone contain only 20--44\% of the reference words but cover 86--91\% of the reference groups (Figure~\ref{fig:evidence}c). It also holds for individual candidates.
```

### 17. §5.1, Calibration
Nói rõ vì sao calibration quan trọng với một phương pháp dựa trên điểm kỳ vọng.

Cũ:
```latex
Group support also approximates the probability that a group is correct (Figure~\ref{fig:evidence}b). With each group counted once, the expected calibration error is 0.07--0.15 across benchmarks and model families.
```
Mới:
```latex
Choosing a set for its expected score presupposes that the answers reflect how likely each emotion is. Group support does approximate the probability that a group is correct (Figure~\ref{fig:evidence}b): with each group counted once, the expected calibration error is 0.07--0.15 across benchmarks and model families.
```

### 18. §5.1, Calibration
Thống nhất từ dense/sparse.

Cũ:
```latex
On MER2025-FG, whose references are the most extensive, groups
```
Mới:
```latex
On MER2025-FG, whose references are the densest, groups
```

### 19. Conclusion
Khớp với khung decision-theoretic ở abstract và intro.

Cũ:
```latex
and treated the question as a decoding problem over answers sampled from a frozen MLLM.
```
Mới:
```latex
and treated the question as a decision problem over answers sampled from a frozen MLLM.
```

### 20. Phụ lục A.2, Prior knowledge
Thống nhất từ dense/sparse.

Cũ:
```latex
If extensive references are expected, precision
```
Mới:
```latex
If dense references are expected, precision
```

### 21. Phụ lục D.6
Dữ liệu cho thấy đây là một nguyên nhân, không chứng minh là nguyên nhân duy nhất.

Cũ:
```latex
The remaining difference arises because the answers resemble one another more than they resemble human references, and therefore overstate what a further emotion costs.
```
Mới:
```latex
One reason for the remaining difference is that the answers resemble one another more than they resemble human references, and therefore overstate what a further emotion costs.
```

### 22. §4.2, Label-informed decoders
Trên hai benchmark này Agent-MER đã chỉnh cũng nhỉnh hơn BALANCE (0,6 và 0,03 điểm); câu cũ khiến người đọc tưởng chỉ có MultiMER.

Cũ:
```latex
and below tuned MultiMER on MER2025-FG and MER2026-FG, by 0.8 and 1.8 points.
```
Mới:
```latex
and below the better of the two, MultiMER, on MER2025-FG and MER2026-FG, by 0.8 and 1.8 points.
```

### 23. §5.4, đổi thứ tự và tên đoạn
Thứ tự cũ: What the rate stands for → The rate λ = 1 → What the answers reveal → Thinned references → Transfer. Đoạn λ = 1 mở đầu bằng "without knowing this number" khi bài chưa cho thấy vì sao không biết được.

Thứ tự mới, mỗi đoạn dẫn sang đoạn sau: **Rate and reference size** (λ tốt nhất đi theo số cảm xúc của nhãn) → **Thinned references** (kiểm soát: chỉ đổi mật độ) → **Estimating the reference size** (câu trả lời không cho biết con số đó) → **The rate λ = 1** (vậy phải chọn trước, và lựa chọn này tốt tới đâu) → **Transfer across benchmarks**.

Từ ngữ bên trong chỉ đổi ở các chỗ: "whatever the annotation guidelines" → "whereas the references name between 1.0 and 2.2 (Figure 7a)"; bỏ "and on which clips more of them are needed"; "It can be … taken from" → "This number could be … inferred from"; "this number" → "how many emotions the references name"; extensive/brief → dense/sparse; thêm "(Figure 7b)".

## 4. Đã xét và giữ nguyên
- Title, câu mở đầu abstract, đoạn 1–3 của intro, Related Work: bạn đã chốt, không thấy lỗi.
- "Remains competitive", "natural alternative", "headroom": giọng trung tính, có số đi kèm.
- Limitations: không có kết quả mới (đúng quy định ARR); không mục nào khác nêu hạn chế.

## 5. Chờ bạn quyết
- **Câu kết abstract — ĐÃ GHÉP 23/12 (user đồng ý).** Abstract trước đây kết bằng điểm số. Với một nghiên cứu decision-theoretic, nên thêm một câu phát hiện ở cuối (17 từ, abstract thành khoảng 241 từ):
```latex
The best trade-off follows annotation density, which explains why settings tuned on one benchmark can be harmful on another.
```
- Bảng EW-F mức 2 cho phụ lục (`fixes_2026-12-23.md`, phần B).
- Cắt phần chính về 8 trang trước hạn 04/01/2027.
