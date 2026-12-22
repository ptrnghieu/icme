# Replacements proposed in review_2026-12-22.md: (id, location, reason in Vietnamese, old LaTeX, new LaTeX). LIMITS and TAB6 are inserted by hand.
A = [
("A1", "§5.2, đoạn \"Models trained for the task\"", "Câu \"the order is reversed\" không có ý nghĩa thống kê: Omni-7B + BALANCE hơn AffectGPT-RL + BALANCE 1,38 điểm, khoảng tin cậy [−0,78; 3,64] (`data/paired_published_v51.json`). Bản thay chỉ báo mức tăng của từng model, và trỏ tới Phụ lục G (hiện không chỗ nào trong phần chính nhắc tới).",
r"""\balance{} still improves on a single answer, from 67.86 to 68.69 (+0.83, 95\% confidence interval [0.43, 1.24]), but its result remains below that of the frozen model with the same decoder. A single answer of the frozen model is 8.3 points weaker than one of AffectGPT-RL; the order is reversed once its answers are combined. The three models differ in architecture and training data as well as in the training objective, so the comparison describes these checkpoints and does not identify the cause of the lower diversity.""",
r"""\balance{} raises the score of a single answer by 0.8 points for AffectGPT-RL, from 67.86 to 68.69 (95\% confidence interval [0.43, 1.24]), and by 10.4 points for the frozen model, from 59.60 to 69.97 ([9.34, 11.42]; Appendix~\ref{app:trained})."""),
("A2", "§4.3, cuối đoạn", "Bảng 2 so số chép từ các bài khác nên chưa có kiểm định nào cho câu \"surpassing\" ở abstract. Phép so theo cặp trên cùng 532 clip đã tính (+2,22 [0,06; 4,40]). Câu cũ là hạn chế, chuyển xuống Limitations.",
r""" The systems differ in backbone, encoders, frame sampling, and training data, so the table indicates the level that decoding alone can reach rather than a controlled comparison of methods.""",
r""" On the same clips, \balance{} scores 2.2 points above a single answer of the public AffectGPT-RL checkpoint (95\% confidence interval [0.06, 4.40])."""),
("A3", "§4.4, câu cuối", "Hình 3c so độ trễ bằng prompt trả lời ngắn, nhưng phần chính không cho biết độ chính xác khi dùng prompt đó: 66,0 / 66,6 (Clip-F, N = 8 / 16), thấp hơn AffectGPT-RL (68,0). Người đọc sẽ ghép 7,9 giây với 70,07. Cần ghi số này cạnh độ trễ; khi có output notebook 35 thì thay bằng số của BALANCE.",
r"""Measured in GPU time, \balance{} is more expensive, with 14.6 and 16.7 GPU-seconds per clip against 4.1 (Appendix~\ref{app:cost}).""",
r"""In GPU time, \balance{} uses 14.6 and 16.7 GPU-seconds per clip and AffectGPT-RL 4.1 (Appendix~\ref{app:cost}). With this prompt, the frozen model scores 66.0 and 66.6 with \textsc{Clip-F} on 8 and 16 answers, and AffectGPT-RL scores 68.0."""),
("A4", "Phụ lục A.2", "Con số 0,07 đo với 3B trên ba tập. Tính lại trên cả bốn tập với hai model của bài (22/12): tối đa 0,08 với Omni-7B, nhưng 0,60 với MiniCPM-o (MER2026-FG: 69,81 → 69,21).",
r"""An exhaustive search over the same candidates changes EW-F by at most 0.07 points.""",
r"""An exhaustive search over the same candidates changes EW-F by at most 0.08 points with the main backbone and 0.60 with MiniCPM-o-2.6."""),
("A5", "§2, đoạn \"Inference-Time Aggregation\"", "Thiếu hai công trình phải trích: Atomic Self-Consistency (EMNLP 2024) và Raina & Gales (IJCNLP-AACL 2023, tiền lệ của Clip-F); nên thêm Goto et al. (2026) và Kotte (12/2026, bài đồng thời). \"Fewer build a new output\" cũng không còn đúng.",
r"""Methods that sample a language model repeatedly usually return one of the samples: the most frequent answer \citep{wang2023selfconsistency}, the one an LLM judges most consistent \citep{chen2023usc}, a central one \citep{choi2026modex}, or, in MBR decoding, the one with the highest expected utility \citep{freitag2022mbr,vamvas2024linear,kamigaito2025diversity,ichihara2025mbrtheory,eikema2025structure}. Fewer build a new output, for instance by merging translation hypotheses \citep{vernikos2024combine} or aggregating numerical estimates \citep{chuang2025woc}. Sets of emotions suit this second approach, because words from different answers can be recombined without concern for fluency.""",
r"""Methods that sample a language model repeatedly often return one of the samples: the most frequent answer \citep{wang2023selfconsistency}, the one an LLM judges most consistent \citep{chen2023usc}, a central one \citep{choi2026modex}, or, in MBR decoding, the one with the highest expected utility \citep{freitag2022mbr,vamvas2024linear,kamigaito2025diversity,ichihara2025mbrtheory,eikema2025structure}. Others combine parts of several samples, such as facts and list items \citep{thirukovalluru2024atomic}, translation hypotheses \citep{vernikos2024combine}, numerical estimates \citep{chuang2025woc}, or edits in grammatical error correction, chosen by votes \citep{goto2026edit} or by their expected F-score \citep{raina2023mbrgec}. In concurrent work, \citet{kotte2026frequencies} derives a label-free threshold on sample frequencies for the micro-averaged F1 of set-valued outputs. EW-F instead averages precision and recall over clips and compares groups of emotions, so \balance{} scores whole sets rather than thresholding single words."""),
("A5b", "§3.5, câu giới thiệu Clip-F", "Ghi nhận tiền lệ của Clip-F.",
r"""and \textsc{Clip-F}, a variant included here for comparison, combines sampled words into the set with the highest $\bar F_i$.""",
r"""and \textsc{Clip-F}, included here for comparison, combines sampled words into the set with the highest $\bar F_i$, as \citet{raina2023mbrgec} do for edits in grammatical error correction."""),
("A5c", "§3.3, câu về tuyến tính hóa", "Thêm Narasimhan et al. (ICML 2015) cạnh Koyejo và Schultheis.",
r"""\citep{koyejo2015consistent,schultheis2024consistent}.

\subsection{\balance{}}""",
r"""\citep{koyejo2015consistent,narasimhan2015multiclass,schultheis2024consistent}.

\subsection{\balance{}}"""),
("A6", "§5.4, đoạn đầu", "Lời giải thích sai với EmoS-MELD: ở đó câu trả lời dài hơn nhãn (2,60 so với 1,31 từ) mà λ⋆ vẫn gấp 1,9–2,8 lần λ_ref.",
r"""It amounts to 1.3--2.8 times $\lambda_{\text{ref}}$, since the decoder applies its rate to precision and recall measured against sampled answers, which contain fewer words than the references of the MER sets.""",
r"""It is 1.3--2.8 times $\lambda_{\text{ref}}$; the two need not coincide, because the decoder applies its rate to expected rather than actual precision and recall."""),
("A7", "Phụ lục F.7", "Câu này chỉ đúng với BALANCE. Agent-MER với k chuyển từ tập MER khác luôn thấp hơn BALANCE không nhãn (−0,1 đến −4,4).",
r"""Values selected on one of the MER sets often remain useful on the other two but not on EmoS-MELD, where every transferred value of $k$ or $\tau$ and every rate selected on a MER set is 1.2--5.2 points below label-free \balance{}.""",
r"""For \balance{}, a rate selected on one of the MER sets changes EW-F by $-0.4$ to $+1.7$ points on the other two. On EmoS-MELD, every transferred value of $k$ or $\tau$ and every rate selected on a MER set is 1.2--5.2 points below label-free \balance{}."""),
("A8", "§1, đoạn 3", "Đoạn này nêu hai điều các luật cũ bỏ qua, nhưng BALANCE chỉ xử lý điều thứ nhất; điều thứ hai (mật độ nhãn) bài cũng không giải quyết được. Đổi vế cuối thành điều bài có bằng chứng (§5.4, chuyển tham số giữa các benchmark).",
r"""from 1.3 to 6.2 reference words per clip in the four studied here, and a model has no direct access to this information.""",
r"""from 1.3 to 6.2 reference words per clip in the four studied here, so a rule tuned on one benchmark need not suit another."""),
("A9", "Abstract", "BALANCE cũng quyết định từng clip, nên \"optimize each clip on its own\" không phân biệt được hai bên.",
r"""rely on a preset threshold or optimize each clip on its own, whereas""",
r"""rely on a preset threshold or maximize the F-score of each clip, whereas"""),
("A10", "Phụ lục B, đoạn Datasets", "Mâu thuẫn với Hình 2 (có frame và phụ đề của một clip).",
r"""which allow academic research and forbid redistribution; only code and aggregate results are released with this paper.""",
r"""which allow academic research and forbid redistribution; apart from the example in Figure~\ref{fig:method}, only aggregate results are reported."""),
("A10b", "Phụ lục B, đoạn Datasets", "Bài nói đã phát hành code nhưng không có link hay file. ARR yêu cầu không dẫn tới tài liệu reviewer không xem được (`cfp.md`, mục Anonymity), nên phải nộp kèm code ẩn danh.",
r"""The identifiers of the EmoS-MELD clips are released with the code.""",
r"""The code and the identifiers of the EmoS-MELD clips are part of the supplementary material."""),
("A11", "Phụ lục B, đoạn Models", "Bảng 2 có dòng A+T và V+T nhưng bài chưa mô tả cách chạy.",
r"""The sampling settings were selected on MER2025-FG with Qwen2.5-Omni-3B and then applied unchanged.""",
r"""The sampling settings were selected on MER2025-FG with Qwen2.5-Omni-3B and then applied unchanged. For the A+T and V+T rows of Table~\ref{tab:published}, the video frames or the audio track are omitted, and A+T uses the official prompt for audio input."""),
("A12", "Caption Hình 2", "Hình dùng câu trả lời của 3B nhưng caption không nói, trong khi model chính là 7B.",
r"""\caption{\balance{} on one OV-MERD+ clip. (a)""",
r"""\caption{\balance{} on one OV-MERD+ clip, with answers of the smaller backbone. (a)"""),
("A13", "§4.2, cuối đoạn \"Label-free decoders\"", "Kết quả 3B không được nhắc trong phần chính.",
r"""Standard deviations across sampling runs do not exceed 0.5 points for \balance{}.""",
r"""Standard deviations across sampling runs do not exceed 0.5 points for \balance{}. With the smaller backbone, \balance{} is best on the three MER sets and level with \textsc{Clip-F} on EmoS-MELD (Appendix~\ref{app:3b})."""),
("A14", "§4.2, đoạn \"Label-free decoders\"", "Clip-F còn khác ở cách tìm kiếm (tham lam), nên không \"isolate\" được mục tiêu một cách tuyệt đối (xem A4).",
r"""isolates the effect of the objective.""", r"""shows the effect of the objective."""),
("A15", "Phụ lục A.3", "Bài chỉ nêu hai mức có lợi của MiniCPM-o. K = 8 và M = 4 làm giảm tới 1,04 và 0,94 điểm. Nên thêm các dòng của MiniCPM-o vào Bảng 6 (đã có số).",
r"""Eight candidates or a limit of four words cost at most 0.6 points, and larger values change the score by at most 0.2. MiniCPM-o-2.6 behaves similarly: $K=16$ and $M=8$ change EW-F by at most 0.41 points. The answers of a clip contain more than 12 distinct mapped words on 59--97\% of clips""",
r"""Eight candidates or a limit of four words cost at most 0.64 points, and larger values change the score by at most 0.2. MiniCPM-o-2.6 shows the same pattern with larger changes: $K=8$ and $M=4$ cost at most 1.04 points, and $K=16$ and $M=8$ change EW-F by at most 0.41. The answers of a clip contain more than 12 distinct mapped words on 58--97\% of clips"""),
("A16", "Bảng 2, tên khối thứ hai", "Khối này có AffectGPT + LAMR, chạy trên model đã huấn luyện cho cảm xúc.",
r"""\emph{No task-specific training}""", r"""\emph{Training-free methods}"""),
("A17", "Caption Bảng 2", "Đã chốt ngày 12/12 là ghi input khuôn mặt của nhóm AffectGPT, nhưng bản hiện tại chưa có; độ lệch chuẩn 0,33 lấy từ Bảng 4 của bài AffectGPT-RL.",
r"""A: audio; V: video; T: text; --: not reported.""",
r"""A: audio; V: video (face crops for AffectGPT and AffectGPT-RL); T: text; --: not reported."""),
("A18", "§5.1, câu cuối đoạn đầu", "Nói quá: AUROC của từ vẫn trên 0,5.",
r"""therefore discard most of the evidence that the answers provide.""", r"""therefore discard much of the evidence that the answers provide."""),
("A19", "§5.4, đoạn đầu", "\"which pays off\" là văn nói.",
r"""lowers precision from 71.5 to 66.8, which pays off; on EmoS-MELD,""", r"""lowers precision from 71.5 to 66.8, and EW-F rises by 2.4 points; on EmoS-MELD,"""),
]
NUM = [
("§5.1, đoạn Disagreement", r"from 51.2 to 61.4 on EmoS-MELD", r"from 51.1 to 61.4 on EmoS-MELD", "giá trị là 51,146"),
("§5.2, \"Groups, dependence, and search\"", r"and a greedy search by at most 0.5.", r"and a greedy search by at most 0.52.", "Bảng 3 ghi −0,52"),
("§4.2, \"Label-informed decoders\"", r"by at least 1.3 and 2.4 points, and below", r"by 1.3 and 2.4--2.9 points, and below", "giá trị nhỏ nhất là 1,29 và 2,36"),
("Bảng 3, OV-MERD+, dòng \"both (MBR)\"", r"$-$3.88 & $-$2.52 & $-$1.76 & $-$1.01", r"$-$3.88 & $-$2.52 & $-$1.75 & $-$1.01", "giá trị là −1,753; Bảng 20 ghi +1,75"),
("Bảng 14, EmoS-MELD, MBR, N = 16", r"\textbf{51.28} & 52.08 & 56.10 & 57.66 & 58.51 \\", r"\textbf{51.28} & 52.08 & 56.10 & 57.66 & 58.52 \\", "Bảng 15 ghi 58,52; giá trị là 58,517"),
]
B = [
("B1", "§3.4, câu đầu", "Đổi thành lý do trung tính",
r"""The averages in Eq.~\ref{eq:rule} are known only after all clips have been decoded, and the sampled answers do not recover the rate implied by the references (\S\ref{sec:density}). \balance{} therefore adopts the rate of the balanced case $\bar p=\bar r$, that is, $\lambda=1$, and sums over the five wheels $w$:""",
r"""The averages in Eq.~\ref{eq:rule} depend on all predictions at once, and the references behind EW-F are unknown at decoding time. \balance{} therefore adopts the rate of the balanced case $\bar p=\bar r$, that is, $\lambda=1$, which gives precision and recall equal weight, and sums over the five wheels $w$:"""),
("B2", "§3.4, sau Mệnh đề 2", "Bỏ con số mất mát (đã có ở §5.4 và Bảng 7); \"main backbone\" và \"evaluation sets\" cũng chưa được giới thiệu ở §3",
r"""With five wheels, the loss $J^\star-J$ on the four evaluation sets is at most 0.23 points with the main backbone and 0.74 with the second one (Appendix~\ref{app:v1proof}). The effect of the rate on EW-F is studied in \S\ref{sec:density}.""",
r"""Appendix~\ref{app:v1proof} extends the bound to five wheels, and \S\ref{sec:density} studies the effect of the rate on EW-F."""),
("B3", "§4.1, cuối đoạn Baselines", "Viết trung tính",
r"""These results are upper bounds for all three methods rather than deployable settings.""", r"""These results serve as upper bounds."""),
("B4", "Caption Bảng 1", "Viết trung tính",
r"""$^\ddagger$First sampling run only, not run with MiniCPM-o-2.6. $^\star$Upper bounds rather than deployable settings.""",
r"""$^\ddagger$First sampling run. $^\star$Upper bounds: hyperparameter selected on the evaluated set. --: not evaluated."""),
("B5", "§4.2, \"Label-informed decoders\"", "Giữ ý nghĩa thống kê, bỏ \"although … only\"",
r"""With MiniCPM-o-2.6 it scores above both on every set, although the interval against the better of the two excludes zero only on EmoS-MELD.""",
r"""With MiniCPM-o-2.6 it scores above both on every set, by 0.3--3.3 points over the better of the two; the interval excludes zero on EmoS-MELD (Appendix~\ref{app:ci})."""),
("B6", "§4.3", "Viết trung tính",
r"""With audio and text it reaches 64.64, below the 65.49 of AffectGPT-RL.""", r"""With audio and text it reaches 64.64, second to AffectGPT-RL (65.49)."""),
("B7", "Caption Hình 5", "Viết trung tính (hết cần nếu có output notebook 37)",
r"""\balance{} was not run for the SFT model. (a)--(c): main backbone.""", r"""The SFT model is shown with \textsc{Clip-F}. (a)--(c): main backbone."""),
("B8", "Caption Bảng 4", "Như trên",
r"""$^\S$With \textsc{Clip-F}; \balance{} was not run for AffectGPT.""", r"""$^\S$With \textsc{Clip-F}. --: not evaluated."""),
("B9", "§5.2, \"Upper bounds\"", "Bỏ vế cuối",
r"""points of attainable score, and the distance of both bounds from the label-free results shows how much depends on identifying the correct words.""", r"""points of attainable score."""),
("B10", "§5.2, đoạn thứ hai của \"New sets\"", "Số liệu chuyển sang Phụ lục F.3 (B10b), ý hạn chế chuyển xuống Limitations",
r"""The gain is a property of the benchmark average rather than of each clip. Where the groups predicted by \balance{} and MBR differ, \balance{} is closer to the reference on 36--55\% of clips with the main backbone and further from it on 41--47\%, and the expected gain of a clip correlates only weakly with its actual gain (Spearman $\rho$ of 0.04--0.15). EmoS-MELD illustrates""",
r"""EmoS-MELD illustrates"""),
("B10b", "Phụ lục F.3, câu cuối", "Nhận số liệu từ B10, viết trung tính",
r"""The lower rows compare the predictions of \balance{} and MBR with the human reference.""",
r"""The lower rows compare the predictions of \balance{} and MBR with the human reference. Where their groups differ, \balance{} is closer to the reference on 36--55\% of clips with the main backbone and MBR on 41--47\%, and the Spearman correlation between the expected and the actual gain of a clip is 0.04--0.15."""),
("B11", "§5.3, \"The rate λ = 1\"", "Nêu dưới dạng tác dụng của việc chọn λ",
r"""The fixed rate of \balance{} is not optimal on every benchmark. The best rate in hindsight improves EW-F by 0.3--2.4 points across the eight combinations of set and backbone. It yields larger sets than $\lambda=1$ on the three MER sets and smaller ones on EmoS-MELD, which suggests that the appropriate size depends on the benchmark as well as on the clip.""",
r"""Selecting the rate on each set adds 0.3--2.4 points across the eight combinations of set and backbone. The selected rate yields larger predictions than $\lambda=1$ on the three MER sets and smaller ones on EmoS-MELD, so the appropriate size depends on the benchmark as well as on the clip."""),
("B12", "§5.4, cuối đoạn \"What the answers reveal\"", "Nêu dưới dạng phát hiện; thêm trích dẫn Kotte (A5)",
r"""The sampled answers can therefore indicate which emotions are plausible and on which clips more of them are needed, but not how many a particular benchmark expects. This information has to come from elsewhere, for example from labeled examples, as in task-aware calibration \citep{tomov2026taskaware}, or from the annotation guidelines. In its absence, $\lambda=1$ treats precision and recall symmetrically.""",
r"""The sampled answers thus indicate which emotions are plausible and on which clips more of them are needed, whereas the number that a benchmark expects is a property of its annotation procedure. It can be estimated from labeled examples, as in task-aware calibration \citep{tomov2026taskaware}, or taken from the annotation guidelines; without either, $\lambda=1$ treats precision and recall symmetrically. \citet{kotte2026frequencies} reports a similar dependence for micro-averaged F1, where the best threshold varies with the number of reference items."""),
("B13", "§5.4, đoạn về Mệnh đề 2", "Bỏ \"costs\", \"loses\", \"gives up\"; câu cuối lặp lại Bảng 1",
r"""Proposition~\ref{prop:gap} helps to locate what this choice costs. With the main backbone, the fixed rate loses at most 0.23 points of the label-free objective $J$ (Table~\ref{tab:optgap}), whereas the best rate on each set gains 0.5--2.4 points of EW-F against the references. The remaining gap therefore stems from the difference between the sampled answers and the human annotations, not from how the objective is optimized. Compared with the best label-informed decoder on each set, \balance{} with $\lambda=1$ gives up 2.1, 1.8, 0.9, and 0.3 points, from the densest set to the sparsest (Table~\ref{tab:main}, main backbone).""",
r"""Proposition~\ref{prop:gap} and Table~\ref{tab:optgap} show that the gain from selecting the rate comes from the references, not from a better optimum of the label-free objective: with the main backbone, the predictions of \balance{} are within 0.23 points of the maximum of $J$, whereas selecting the rate on each set adds 0.5--2.4 points of EW-F."""),
("B14", "§5.4, cuối đoạn \"Thinned references\"", "Số liệu chuyển sang Phụ lục F.6 (B14b); ý hạn chế đã có trong Limitations",
r""" It does not account for the whole difference between benchmarks: at the density of EmoS-MELD, the thinned references favor a rate of about 1.3, whereas EmoS-MELD itself favors 0.8.""", r""""""),
("B14b", "Phụ lục F.6, câu cuối", "Nhận số liệu từ B14",
r"""and Table~\ref{tab:thin} the results for thinned references.""",
r"""and Table~\ref{tab:thin} the results for thinned references. At the density of EmoS-MELD (0.98 groups per wheel), the thinned references favor a rate of about 1.3; the best rate on EmoS-MELD is 0.8."""),
("B15", "Kết luận, hai câu cuối", "Nêu dưới dạng phát hiện và hướng tiếp theo",
r"""The analysis also shows a limit of label-free decoding: the best trade-off depends on how densely a benchmark is annotated, which the sampled answers do not reveal. How a decoder could take this level of detail into account, for instance through the annotation guidelines, is left to future work.""",
r"""The best trade-off also depends on how densely a benchmark is annotated, which makes the number of words per reference a useful statistic to report. A natural next step is to condition the decoder on the annotation guidelines."""),
("B16", "Phụ lục A.2, câu cuối", "Bỏ (chi tiết về baseline; con số 0,8–2,1% cũng chỉ đúng với Omni-7B, MiniCPM-o là 2,1–3,6%)",
r""" This holds for the exact maximum. With a limited number of candidates and a greedy search, \textsc{Clip-F} returns a set with a lower $\bar F_i$ than the MBR answer on 0.8--2.1\% of clips.""", r""""""),
("B17", "Phụ lục A.4, Remarks (i)", "Giữ nội dung toán, bỏ giọng cảnh báo",
r"""(i) For finite $n$, the averages change in steps, so predictions that satisfy the condition of Proposition~\ref{prop:main} exactly need not exist.""",
r"""(i) The condition of Proposition~\ref{prop:main} is sufficient. For finite $n$, the averages change in steps, and $J^\star$ is located by the iteration described above."""),
("B18", "Phụ lục A.4, Remarks (iii)", "Như trên",
r"""(iii) All results concern $J$; \S\ref{sec:density} measures how the rate changes when human references are used.""",
r"""(iii) The propositions are stated for $J$; \S\ref{sec:density} reports the rates measured against human references."""),
("B19", "Phụ lục B, đoạn Overlap", "Chuyển xuống Limitations",
r""" Overlap at the level of episodes or frames was not checked.""", r""""""),
("B20", "Phụ lục B.1, cuối đoạn so với AffectGPT-RL", "Bỏ: Bảng 10 đã tách từng bước nên người đọc tự thấy (7,75 − 5,62)",
r""" If the crops and the audio track were available in advance, AffectGPT-RL would take 2.1\,s per clip.""", r""""""),
("B21", "Phụ lục B.1, đoạn \"Description prompt\"", "Chỉ báo số",
r"""The two prompts also differ in accuracy: with 16 answers and \textsc{Clip-F}, the short-answer prompt obtains 66.58 on OV-MERD+, compared with 68.52 for the description prompt.""",
r"""With 16 answers and \textsc{Clip-F}, EW-F on OV-MERD+ is 66.58 with the short-answer prompt and 68.52 with the description prompt."""),
("B22", "Phụ lục G, đoạn Gains", "Viết trung tính",
r"""For AffectGPT, only \textsc{Clip-F} was run; its difference to MBR is 0.43 [$-$0.13, 0.92].""", r"""For AffectGPT, the difference between \textsc{Clip-F} and MBR is 0.43 [$-$0.13, 0.92]."""),
("B23", "Phụ lục G, đoạn Reproduction", "Chỉ báo số; ý hạn chế chuyển xuống Limitations",
r"""scores 60.63 on average and at most 61.88, below the published 62.52. Sampling variation therefore does not fully explain the difference; the original paper does not state which epoch it reports. The comparisons above are made between decoders applied to the same checkpoint.""",
r"""scores 60.63 on average and 61.88 at most; the published score is 62.52. All comparisons above are made between decoders applied to the same checkpoint."""),
("B24", "§3, đoạn mở đầu", "Hình 2 chỉ minh họa cách làm, nên gọi là ví dụ. Luật chọn hiện tại dựa trên Clip-F và có một điều kiện thêm sau khi xem clip đầu tiên, nên \"fixed rule\" chưa chính xác",
r"""traces the steps on one clip, chosen by a fixed rule (Appendix~\ref{app:case}).""", r"""traces the steps on an example clip (Appendix~\ref{app:case})."""),
("B25", "Phụ lục H", "Đi cùng B24: bỏ phần kể luật chọn clip và điểm theo clip (BALANCE 0,43, thấp hơn Clip-F 0,49)",
r"""Figure~\ref{fig:method} shows one clip of OV-MERD+ with the answers of the smaller backbone. The clip was chosen by a rule rather than by hand. Among the clips for which \textsc{Clip-F} returns a new set and scores above MBR, at least as high as greedy decoding, and the reference has at most four words and the subtitle at most 25, the rule takes the clip whose gain over MBR is closest to the median. The condition on greedy decoding was added after inspecting the first clip selected, for which greedy decoding scored highest. The rule leaves 30 of 156 clips, three of which tie at the median, and one of these is shown. On this clip, \balance{} predicts a four-word set that matches no answer and obtains a per-clip EW-F of 0.43, compared with 0.27 for greedy decoding, 0.36 for MBR, and 0.49 for \textsc{Clip-F}. The figure displays the MBR answer and three of the other answers. \balance{} searches over all sets; panel (c) adds its words one at a time, in the order in which they increase the objective most, to show the contribution of each; its values are averaged over the wheels.""",
r"""Figure~\ref{fig:method} illustrates the steps of \balance{} on one clip of OV-MERD+ with the answers of the smaller backbone. The figure displays the MBR answer and three of the other answers. The predicted set has four words and matches none of the 16 answers. \balance{} searches over all sets; panel (c) adds its words one at a time, in the order in which they increase the objective most, to show the contribution of each. Its values are averaged over the wheels."""),
]
LAYOUT_TEXT = [
("§1, đoạn 4", r"""It remains unclear what the sampled answers agree on, whether one of them is sufficient, how many emotions to keep, and whether this number carries over to other benchmarks.""",
r"""It remains unclear what the sampled answers agree on (Figure~\ref{fig:teaser}b), whether one of them is sufficient (Figure~\ref{fig:teaser}c), how many emotions to keep, and whether this number carries over to other benchmarks (Figure~\ref{fig:teaser}d)."""),
("Phụ lục C", r"""Label-informed decoders ($^\star$) keep the hyperparameters selected on the full set.""",
r"""Label-informed decoders ($^\star$) keep the hyperparameters selected on the full set. Table~\ref{tab:ciabl} gives the intervals for group voting, LLM fusion, and the variants of Table~\ref{tab:grid}."""),
]
LIMITS = r"""\section*{Limitations}
The study covers one task and one metric. The analysis relies only on the form of EW-F, an F-score of averaged precision and recall, and may apply to other set-valued tasks evaluated in this way, but this was not tested. Results depend on the official mapping from words to groups and on one LLM extractor, and cover two open model families; models whose answers vary less, such as AffectGPT-RL, benefit less from combining them (Table~\ref{tab:trained}).

The equal weighting of precision and recall is a fixed choice. The sampled answers do not indicate how densely a benchmark is annotated, and a rate selected with labels scores higher on every benchmark (Table~\ref{tab:main}). The reported gains are averages over a benchmark: on individual clips, the prediction can be further from the reference than the answer selected by MBR (Table~\ref{tab:regret}). The four benchmarks differ in more than annotation density, and only the thinning experiment controls for the other factors; it reproduces the direction of the effect but not its full size.

The published systems in Table~\ref{tab:published} differ in backbone, visual input, and training data, so the table does not isolate the effect of decoding. The same holds for the models in Table~\ref{tab:trained}, where \balance{} was not run on AffectGPT and the reproduced score of this model is below the published one. The latency comparison with AffectGPT-RL uses a short-answer prompt, with which the frozen model is less accurate than with the description prompt used elsewhere, and sampling requires about four times the GPU time of that system. LLM fusion was run with the main backbone only, and the analyses of \S\ref{sec:analysis} use one sampling run.

The sampling settings were fixed on MER2025-FG with a smaller backbone, so this benchmark is not entirely unseen. The clips of EmoS-MELD come from the public training split of MELD and may have been part of the backbone's training data, which would affect all decoders alike because they share the same answers. Overlap between the benchmarks was checked by clip name only."""
TAB6 = r"""\midrule
\multicolumn{6}{l}{\emph{MiniCPM-o-2.6}} \\
12 & 6 & 65.52 & 71.13 & 63.07 & 48.85 \\
\midrule
4 & 6 & $-$5.69 & $-$4.08 & $-$2.96 & $-$2.24 \\
8 & 6 & $-$1.04 & $-$0.27 & $-$0.08 & $-$0.27 \\
16 & 6 & +0.41 & +0.01 & +0.20 & +0.07 \\
\midrule
12 & 2 & $-$6.41 & $-$2.85 & $-$4.09 & $-$2.11 \\
12 & 3 & $-$2.45 & $-$1.37 & $-$1.16 & $-$0.37 \\
12 & 4 & $-$0.94 & $-$0.46 & $-$0.40 & $-$0.11 \\
12 & 8 & +0.06 & +0.05 & +0.14 & +0.01 \\"""


if __name__ == "__main__":  # python3 review_items_2026-12-22.py [--apply]: check, or apply to the .tex sources in this directory
    import glob, sys
    src = {f: open(f).read() for f in glob.glob("*.tex") if f != "sec_ablation.tex"}; todo = [(i[0], i[3], i[4]) for i in A + B] + [(n[0], n[1], n[2]) for n in NUM] + [(l[0], l[1], l[2]) for l in LAYOUT_TEXT]; miss = 0
    for name, old, new in todo:
        hit = [f for f in src if old in src[f]]
        if len(hit) != 1 or src[hit[0]].count(old) != 1:
            print("not unique or not found:", name, hit); miss += 1; continue
        src[hit[0]] = src[hit[0]].replace(old, new)
    print(len(todo), "replacements,", miss, "problems")
    if "--apply" in sys.argv and not miss:
        for f, x in src.items():
            open(f, "w").write(x)
