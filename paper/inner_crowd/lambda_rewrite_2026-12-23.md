# Vì sao λ = 1: bản 2, thay hoàn toàn bản trước (23/12/2026)

Đã biên dịch thử cả bài: không lỗi, không tràn cột. Mọi số trong câu chữ đã đối chiếu tự động với dữ liệu. **ĐÃ GHÉP vào nguồn trong repo và `submission/main.tex` (23/12, user yêu cầu); file đó là bản chuẩn.** Khi ghép, phần chứng minh ở 3.7 được viết lại cho khoảng tổng quát [ℓ, u] (λ = ℓu là λ cố định tốt nhất, chứng minh cả hai chiều; phản ví dụ dựng từ cùng một bộ câu trả lời). Script: `explore/ovmer/v57_rate_checks.py`, `v57_universal_rate.py`, `v58_reference_size.py`; bảng: `make_rate_table.py`; hình: `figures_v4.py` (Hình 7c).

## 1. Chuỗi lập luận
| Bước | Nội dung | Bằng chứng |
|---|---|---|
| 1 | λ đúng phụ thuộc nhãn liệt kê bao nhiêu cảm xúc | Đẳng thức P/R = số nhóm của nhãn / số nhóm dự đoán; thí nghiệm nhãn dựng từ câu trả lời: 0,8 → 2,5 nhóm thì λ tốt nhất 0,6 → 2,7 (20/20 lượt chạy, cả khi câu trả lời tách rời) |
| 2 | Câu trả lời của model không cho biết con số đó | Mỗi câu trả lời 1,3–1,5 nhóm ở mọi benchmark, trong khi nhãn 1,0–2,2 |
| 3 | Vậy phải chọn trước một λ cố định; λ = 1 là lựa chọn duy nhất có bảo đảm xấu nhất tốt nhất | Mệnh đề 2 mới (chứng minh đầy đủ; kiểm 6.000 + 5.000 + 6.000 bài toán ngẫu nhiên và 42 ví dụ có tập cụ thể, 0 vi phạm; `explore/ovmer/v59_rate_proof_checks.py`) |
| 4 | Không có λ cố định nào tốt hơn một cách đáng tin | λ chọn bằng nhãn của 3 benchmark, áp sang benchmark thứ 4: −0,18 [−0,52; +0,17] (Omni-7B, 3 lượt), −0,04 [−0,39; +0,32] (MiniCPM-o), +0,03 [−0,61; +0,40] (Omni-3B). λ = 0,8: −0,38, −0,44, −0,27, CI đều loại 0 |

**Lỗ hổng của bản 1 (đã bỏ):** mệnh đề minimax cũ so các cận trên và chỉ đúng khi giữ nguyên p̄ + r̄; câu "λ = 1 tương ứng với nhãn dài bằng dự đoán" không đúng hẳn, vì p_i, r_i tính trên câu trả lời, không phải trên nhãn.

## 2. Câu hỏi reviewer có thể đặt và câu trả lời
| Câu hỏi | Trả lời | Ở đâu |
|---|---|---|
| λ = 1 có tùy tiện không? | Không: duy nhất có bảo đảm lớn nhất, J ≥ 4c/(1+c)² J* | Mệnh đề 2 |
| Mệnh đề 1 cho λ = (p̄/r̄)², tính được không cần nhãn, sao không dùng? | Chỉ thêm ≤ 0,23 / 0,74 điểm J, và kém 0,4 điểm EW-F vì J coi một câu trả lời là nhãn | §3.4, §5.4 |
| λ = 1,5 hay 2 tốt hơn trên 3/4 benchmark? | Cần nhãn của chính benchmark; chọn từ ba benchmark khác thì không lợi, và mất 1,2–2,4 điểm trên EmoS-MELD | Bảng 5 |
| Nhìn lại thì 1,5 vẫn hơn? | Có, 0,3 điểm trung bình, nhờ 3/4 benchmark có nhãn dày; bài nói thẳng điều này | §5.4 |
| Khoảng [1/c, c] đối xứng là giả định có lợi cho mình? | Nó diễn đạt việc không biết trước; nếu biết khoảng [a, b] thì λ tốt nhất là ab | Phụ lục A.2 |
| Điều kiện của Mệnh đề 1 tự tham chiếu? | Bổ đề 2: chỉ có một λ thỏa (sai khác bậc 1/n), nằm giữa 1 và (p̄/r̄)² tại λ = 1 | Phụ lục A.2 |
| J không phải EW-F? | Đúng; Limitations nói rõ bảo đảm là cho J, còn EW-F được kiểm bằng số | Limitations |

## 3. Các chỗ thay trong bài
### 3.1. §3.4: thay cả mục, từ `\subsection{\balance{}}` đến trước `\subsection{Relation to Existing Decoders}`
```latex
\subsection{\balance{}}
\label{sec:balance}

A decoder that sees neither the references nor the other clips has to fix the rate in advance. Which rate is right depends on the references. On a single clip, whenever prediction and reference share a group, precision divided by recall equals the number of reference groups divided by the number of predicted groups. Extensive references therefore call for a high rate and brief ones for a low rate, but the sampled answers do not reveal which kind a benchmark has (\S\ref{sec:density}). \balance{} sets $\lambda=1$, which gives precision and recall equal weight, and sums over the five wheels $w$:
\begin{equation}
\hat Y_i=\arg\max_{Y\in\mathcal D_i}\;\sum_{w=1}^{5}\big[p_{i,w}(Y)+r_{i,w}(Y)\big].
\label{eq:balance}
\end{equation}
A larger set is preferred when the expected recall it gains exceeds the expected precision it loses. The sets in $\mathcal D_i$ contain up to $M=6$ of the $K=12$ words that appear in the most answers, and no two words with the same groups on all wheels. This leaves at most 2{,}509 sets per clip, all of which are evaluated (Appendix~\ref{app:balancealg}).

Among all fixed rates, $\lambda=1$ has the best worst-case guarantee.

\begin{proposition}\label{prop:gap}
Let $J^\star$ be the maximum of $J$ over all choices of candidate sets, with a single wheel, and let $c>1$. If $\frac1c\le\bar p/\bar r\le c$ for every choice, the predictions with $\lambda=1$ satisfy
\[
J\;\ge\;\frac{4c}{(1+c)^2}\,J^\star,
\]
and no other fixed rate guarantees as large a share of $J^\star$ on all such problems.
\end{proposition}

If precision and recall differ by a factor of at most 1.5, for example, $\lambda=1$ attains at least 96\% of $J^\star$. On the four benchmarks, it attains 99.0--99.9\% (Table~\ref{tab:optgap}). The proof, the case of five wheels, and the best rate for a known range of $\bar p/\bar r$ are given in Appendix~\ref{app:v1proof}. The rate that maximizes $J$ could also be computed without labels, by iterating Eq.~\ref{eq:rule} over the whole test set. However, $J$ takes single answers as references, so this rate stays between 0.68 and 0.87 on every benchmark, whether its references are extensive or brief (\S\ref{sec:density}).
```

### 3.2. Bảng 5: thay cả bảng có `\label{tab:lambda}`
```latex
\begin{table}[t]
\centering\small
\setlength{\tabcolsep}{3pt}
\begin{tabular}{l cccc}
\toprule
& MER25 & MER26 & OV & EmoS \\
\midrule
Words per reference & 6.2 & 5.1 & 3.8 & 1.3 \\
Groups per reference & 2.19 & 1.74 & 1.66 & 0.98 \\
\midrule
\multicolumn{5}{l}{\emph{Qwen2.5-Omni-7B}} \\
Groups per answer & 1.39 & 1.31 & 1.42 & 1.54 \\
Best rate for $J$ & 0.77 & 0.87 & 0.83 & 0.80 \\
Best rate for EW-F & 2.0 & 1.5 & 1.5 & 0.8 \\
Rate from the others & 1.1 & 1.5 & 1.25 & 1.75 \\
\quad change in EW-F & +0.56 & +0.62 & +0.48 & $-$2.39 \\
\midrule
\multicolumn{5}{l}{\emph{MiniCPM-o-2.6}} \\
Groups per answer & 1.35 & 1.33 & 1.40 & 1.54 \\
Best rate for $J$ & 0.76 & 0.83 & 0.80 & 0.68 \\
Best rate for EW-F & 2.0 & 1.25 & 1.5 & 0.8 \\
Rate from the others & 1.1 & 1.5 & 1.1 & 1.5 \\
\quad change in EW-F & +0.46 & +0.01 & +0.61 & $-$1.22 \\
\bottomrule
\end{tabular}
\caption{Size of the references and rates of \balance{}. Groups are counted per wheel. The best rate for $J$ requires no labels, the best rate for EW-F those of the benchmark. The rate from the others maximizes the average EW-F of the other three benchmarks; the last row gives its EW-F minus that of $\lambda=1$. First sampling run; last two rows of the main backbone: three runs.}
\label{tab:lambda}
\end{table}
```

### 3.3. §5.4: thay hai đoạn "Density and the best rate" và "What the answers reveal" bằng ba đoạn
```latex
\paragraph{What the rate stands for.}
The best rate follows the number of emotions that the references name. This can be shown without labels, by scoring the predictions against references built from the sampled answers themselves: one emotion of an answer, one answer, or the union of two, three, or four answers. As these references grow from 0.8 to 2.5 groups per wheel, the best rate rises from 0.6 to 2.7 with the main backbone (Figure~\ref{fig:transfer}c; Table~\ref{tab:refsize}). For one answer it is about 0.8, which explains why the maximizer of $J$ has a rate of 0.68--0.87 on every benchmark. Human references show the same relation. They name 2.2 groups on MER2025-FG, 1.7 on MER2026-FG and OV-MERD+, and 1.0 on EmoS-MELD, and the rates that maximize EW-F are 2.0, 1.25--1.5, and 0.8 (Table~\ref{tab:lambda}).

\paragraph{The rate $\lambda=1$.}
A label-free decoder has to choose the rate without knowing this number. With $\lambda=1$, \balance{} stays within 0.23 points of the maximum of $J$ with the main backbone and within 0.74 with MiniCPM-o-2.6 (Table~\ref{tab:optgap}). A lower rate of 0.8 reduces EW-F by 0.4 points on average over the four benchmarks, and the interval excludes zero with both backbones. Higher rates help where references are extensive and hurt where they are brief. Selecting the rate on each benchmark with its own labels adds 0.3--2.4 points. A rate selected with the labels of three benchmarks and applied to the fourth, however, brings no gain: the average changes by $-0.2$ and $0.0$ points with the two backbones, both intervals include zero, and EmoS-MELD loses 1.2--2.4 points (Table~\ref{tab:lambda}). Even in hindsight, the best single rate is only 0.3 points better on average (Table~\ref{tab:ratecost}).

\paragraph{What the answers reveal.}
The answers do not indicate how many emotions the references name. One answer names 1.3--1.5 groups per wheel on every benchmark, whatever the annotation guidelines. Within a benchmark, the number of groups in the answers and the entropy of their votes correlate only weakly with the number of groups in the reference (Spearman $\rho$ between $-0.19$ and $+0.34$). A regression on these quantities, fitted on three benchmarks and applied to the fourth, predicts 2.0 groups for EmoS-MELD, the sparsest benchmark, and 1.3 for MER2025-FG, the densest, and explains none of the variance across clips. The sampled answers thus indicate which emotions are plausible and on which clips more of them are needed, whereas the number that a benchmark expects is a property of its annotation procedure. It can be estimated from labeled examples, as in task-aware calibration \citep{tomov2026taskaware}, or taken from the annotation guidelines. \citet{kotte2026frequencies} reports a similar dependence for micro-averaged F1, where the best threshold varies with the number of reference items.
```

### 3.4. Hình 7: tải lên `lambda_2026-12-23/fig_transfer.pdf` (đè file cũ), và trong caption thay câu (c) bằng
```latex
(c) Best rate against the average number of groups per reference, for the four benchmarks, for MER2025-FG with its references thinned to at most $1,\ldots,6$ distinct emotions, and for references built from the sampled answers (one emotion, one to four answers; mean over the benchmarks).
```

### 3.5. Conclusion: thay "\balance{} applies this result with equal weights." bằng
```latex
\balance{} applies this result with equal weights, which have the best worst-case guarantee among fixed trade-offs.
```

### 3.6. Limitations: sau câu "The equal weighting of precision and recall is a fixed choice." thêm
```latex
Its guarantee (Proposition~\ref{prop:gap}) concerns the label-free objective, and its value for EW-F is supported empirically.
```

### 3.7. Phụ lục A.2: thay từ `\begin{proof}[Proof of Proposition~\ref{prop:gap}]` đến trước `\paragraph{Five wheels.}`
```latex
\begin{lemma}\label{lem:mono}
For $\lambda<\lambda'$, let $\hat Y_i$ maximize $p_i+\lambda r_i$ and $\hat Y'_i$ maximize $p_i+\lambda' r_i$ over $\mathcal D_i$. Then $p_i(\hat Y_i)\ge p_i(\hat Y'_i)$ and $r_i(\hat Y_i)\le r_i(\hat Y'_i)$.
\end{lemma}
\begin{proof}
Adding the two optimality conditions, $p_i(\hat Y_i)+\lambda r_i(\hat Y_i)\ge p_i(\hat Y'_i)+\lambda r_i(\hat Y'_i)$ and $p_i(\hat Y'_i)+\lambda' r_i(\hat Y'_i)\ge p_i(\hat Y_i)+\lambda' r_i(\hat Y_i)$, gives $(\lambda'-\lambda)\big(r_i(\hat Y'_i)-r_i(\hat Y_i)\big)\ge0$. The first condition then gives $p_i(\hat Y_i)\ge p_i(\hat Y'_i)$.
\end{proof}
The ratio $\bar p/\bar r$ thus never increases with $\lambda$, while $\sqrt\lambda$ does. The condition $\lambda=(\bar p/\bar r)^2$ of Proposition~\ref{prop:main} is therefore met at a single rate. If decisions change at this rate, ties can be resolved one clip at a time, which meets the condition up to a term of order $1/n$. The rate lies between one and the value of $(\bar p/\bar r)^2$ at $\lambda=1$. In all eight cases, the rate at $J^\star$ lies in this range (Tables~\ref{tab:optgap} and~\ref{tab:ratecost}).

\begin{proof}[Proof of Proposition~\ref{prop:gap}]
The result is shown for any interval. Let $0<\ell<u$ and $t=\sqrt{\ell u}$, and suppose that $\ell\le\bar p/\bar r\le u$ for every choice of candidate sets. The claim is that the rate $\lambda=\ell u$ guarantees
\[
J\;\ge\;\frac{(1+t)^2}{(1+\ell)(1+u)}\,J^\star,
\]
and that no other fixed rate guarantees as large a share on all such problems. Proposition~\ref{prop:gap} is the case $\ell=\frac1c$ and $u=c$, in which the rate is one and the share is $\frac{4c}{(1+c)^2}$.

Let the predictions use $\lambda=t^2$, and let $\kappa=\bar p/\bar r$ be the ratio of their averages. For any other choice with averages $x$ and $y$,
\[
F(x,y)\;\le\;\frac{2(x+t^2y)}{(1+t)^2}\;\le\;\frac{2(\bar p+t^2\bar r)}{(1+t)^2},
\]
where the first step is Lemma~\ref{lem:plane} for averages with ratio $t$, and the second holds because the predictions maximize $p_i+t^2r_i$ for every clip. With $J=2\bar p\bar r/(\bar p+\bar r)$, it follows that
\[
\frac{J}{J^\star}\;\ge\;\frac{\kappa(1+t)^2}{(1+\kappa)(\kappa+t^2)}\;=\;\frac{(1+t)^2}{1+t^2+\kappa+t^2/\kappa}.
\]
The denominator is convex in $\kappa$ and hence largest at an end of $[\ell,u]$. Since $t^2=\ell u$, it equals $(1+\ell)(1+u)$ at both ends.

For the second part, let $\lambda>\ell u$ and consider one clip with two candidate sets, $A$ with $(p,r)=(\ell s,s)$ and $B$ with $(p,r)=(tv,v)$, where $v=s\,\frac{\ell+\lambda}{t+\lambda}$. Their ratios are $\ell$ and $t$, and both have the same value of $p+\lambda r$. The rate $\lambda$ may thus return $A$, and does so if the precision of $A$ is raised by any small amount. The share of $J^\star$ that it attains is
\[
\frac{F(A)}{F(B)}=\frac{\ell\,(1+t)(t+\lambda)}{(1+\ell)\,t\,(\ell+\lambda)}.
\]
This share decreases with $\lambda$, because $\ell<t$, and equals the guarantee above at $\lambda=\ell u$. It is therefore smaller for every $\lambda>\ell u$. The case $\lambda<\ell u$ is analogous, with $u$ in place of $\ell$ and a share that increases with $\lambda$.

Both pairs can come from the same sampled answers. If a share $q$ of the answers covers $h$ groups, $k$ of them in $G(Y)$, and no other answer covers a group in $G(Y)$, then $p(Y)=qk/|G(Y)|$ and $r(Y)=qk/h$. It suffices that $A$ and $B$ have no group in common, that no answer covers groups of both, and that $s$ is small. Values that are not rational can be approximated, because the inequality is strict.
\end{proof}

\paragraph{Prior knowledge.}
The general form shows how knowledge about the annotation can enter the decision. The interval $[\frac1c,c]$ favors neither precision nor recall and leads to $\lambda=1$. If extensive references are expected, precision tends to exceed recall, the interval moves to larger ratios, and $\lambda=\ell u$ increases.
```

### 3.8. Phụ lục A.2, đầu đoạn "Five wheels." thêm
```latex
If $S_w$ is the same for all wheels and $\bar p_w/\bar r_w$ lies in $[\frac1c,c]$ on each of them, the first part of the proof holds for the sum over the wheels, and so does the guarantee. Its second part applies to problems with the same groups on all wheels.
```

### 3.9. Phụ lục "Annotation Density": thêm đoạn này ngay trước câu "Table~\ref{tab:lamsweep} gives the precision and recall behind the choice of $\lambda$."
```latex
Table~\ref{tab:refsize} gives the best rate for references built from the sampled answers and for human references. The relation is the same when the decoded answers and the references are disjoint. For references of the same size, human references favor a rate that is up to about 1.5 times higher. With the rate that this relation gives for the average size of a benchmark's human references, \balance{} obtains 67\% (main backbone) and 48\% (MiniCPM-o-2.6) of the gain from selecting the rate with labels. The remaining difference arises because the answers resemble one another more than they resemble human references, and therefore overstate what a further emotion costs. When $\lambda$ is raised from 0.8 to 1.25, precision falls by only 41--78\% of the amount expected from the answers, whereas recall rises by 98--124\% of it (Table~\ref{tab:ratecost}). For the same reason, the rates that maximize EW-F in Table~\ref{tab:lambda} exceed the rate $(\bar p/\bar r)^2$ measured against the references.
```

### 3.10. Hai bảng phụ lục, đặt sau bảng `tab:lamsweep`
```latex
\begin{table}[!htb]
\centering\small
\setlength{\tabcolsep}{3.5pt}
\begin{tabular}{l ccc ccc}
\toprule
& \multicolumn{3}{c}{Qwen2.5-Omni-7B} & \multicolumn{3}{c}{MiniCPM-o-2.6} \\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
References & Size & Rate & Disj. & Size & Rate & Disj. \\
\midrule
\multicolumn{7}{l}{\emph{Built from sampled answers}} \\
One emotion & 0.79 & 0.62 & 0.58 & 0.62 & 0.56 & 0.58 \\
One answer & 1.40 & 0.83 & 0.85 & 1.39 & 0.77 & 0.84 \\
Two answers & 1.94 & 1.35 & 1.18 & 1.99 & 1.23 & 1.21 \\
Three answers & 2.27 & 2.03 & 1.74 & 2.37 & 1.82 & 1.71 \\
Four answers & 2.51 & 2.68 & 2.36 & 2.64 & 2.56 & 2.18 \\
\midrule
\multicolumn{7}{l}{\emph{Human}} \\
EmoS-MELD & 0.98 & 0.78 &  & 0.98 & 0.76 &  \\
OV-MERD+ & 1.66 & 1.56 &  & 1.66 & 1.57 &  \\
MER2026-FG & 1.74 & 1.50 &  & 1.74 & 1.19 &  \\
MER2025-FG & 2.19 & 2.16 &  & 2.19 & 2.14 &  \\
\bottomrule
\end{tabular}
\caption{Best rate of \balance{} by the size of the references (groups per wheel; first sampling run). Answers are merged by taking their union, with 20 random draws per clip; averages over the four benchmarks. Disj.: 8 answers are decoded and the references are drawn from the other 8. Best rates are interpolated between the tested rates.}
\label{tab:refsize}
\end{table}

\begin{table*}[!htb]
\centering\small
\setlength{\tabcolsep}{4pt}
\begin{tabular}{l ccccc ccccc}
\toprule
& \multicolumn{5}{c}{Qwen2.5-Omni-7B} & \multicolumn{5}{c}{MiniCPM-o-2.6} \\
\cmidrule(lr){2-6}\cmidrule(lr){7-11}
& MER25 & MER26 & OV & EmoS & Avg. & MER25 & MER26 & OV & EmoS & Avg. \\
\midrule
\multicolumn{11}{l}{\emph{Distance from the maximum of $J$}} \\
$\lambda=0.5$ & 0.59 & 0.76 & 0.71 & 0.80 & 0.71 & 0.60 & 0.67 & 0.65 & 0.55 & 0.62 \\
$\lambda=0.8$ & 0.00 & 0.03 & 0.00 & 0.00 & 0.01 & 0.03 & 0.01 & 0.00 & 0.14 & 0.05 \\
$\lambda=1$ & 0.23 & 0.06 & 0.11 & 0.20 & 0.15 & 0.33 & 0.15 & 0.20 & 0.74 & 0.36 \\
$\lambda=1.25$ & 0.86 & 0.40 & 0.55 & 0.82 & 0.66 & 1.16 & 0.69 & 0.97 & 1.82 & 1.16 \\
$\lambda=1.5$ & 1.87 & 0.97 & 1.16 & 1.59 & 1.40 & 2.19 & 1.39 & 1.86 & 2.85 & 2.07 \\
$\lambda=2$ & 3.65 & 2.27 & 2.84 & 3.35 & 3.03 & 4.16 & 3.14 & 3.52 & 4.76 & 3.90 \\
\midrule
\multicolumn{11}{l}{\emph{EW-F relative to $\lambda=1$}} \\
$\lambda=0.5$ & $-$3.84 & $-$2.47 & $-$1.46 & $-$0.08 & $-$1.97 & $-$3.61 & $-$2.08 & $-$1.64 & $-$0.30 & $-$1.91 \\
$\lambda=0.8$ & $-$0.97 & $-$0.51 & $-$0.27 & +0.22 & $-$0.38 & $-$0.98 & $-$0.41 & $-$0.78 & +0.41 & $-$0.44 \\
$\lambda=1.25$ & +0.92 & +0.50 & +0.48 & $-$0.66 & +0.31 & +0.58 & +0.28 & +0.79 & $-$0.66 & +0.25 \\
$\lambda=1.5$ & +1.59 & +0.62 & +0.69 & $-$1.53 & +0.34 & +1.22 & +0.01 & +1.28 & $-$1.22 & +0.32 \\
$\lambda=2$ & +2.01 & +0.49 & +0.45 & $-$3.02 & $-$0.02 & +1.65 & $-$0.89 & +0.98 & $-$2.39 & $-$0.16 \\
$\lambda$ from the other three & +0.56 & +0.62 & +0.48 & $-$2.39 & $-$0.18 & +0.46 & +0.01 & +0.61 & $-$1.22 & $-$0.04 \\
\midrule
\multicolumn{11}{l}{\emph{Rate $(\bar p/\bar r)^2$ at the predictions with $\lambda=1$}} \\
against the sampled answers & 0.69 & 0.83 & 0.76 & 0.71 &  & 0.65 & 0.75 & 0.71 & 0.53 &  \\
against the references & 1.29 & 1.16 & 0.91 & 0.43 &  & 1.21 & 0.98 & 0.82 & 0.29 &  \\
\midrule
\multicolumn{11}{l}{\emph{Change when $\lambda$ is raised from 0.8 to 1.25}} \\
precision, expected & $-$4.55 & $-$3.82 & $-$4.03 & $-$4.78 & $-$4.29 & $-$5.05 & $-$4.58 & $-$5.11 & $-$5.34 & $-$5.02 \\
precision, actual & $-$2.93 & $-$2.67 & $-$2.59 & $-$3.22 & $-$2.85 & $-$3.26 & $-$3.57 & $-$2.12 & $-$2.80 & $-$2.94 \\
recall, expected & +4.56 & +3.82 & +4.06 & +4.81 & +4.31 & +5.05 & +4.60 & +5.04 & +5.38 & +5.02 \\
recall, actual & +5.63 & +4.69 & +4.44 & +4.78 & +4.89 & +5.66 & +5.09 & +6.20 & +5.29 & +5.56 \\
\bottomrule
\end{tabular}
\caption{\balance{} with fixed rates. Expected precision and recall are computed against the sampled answers, actual ones against the references. First sampling run; EW-F of the main backbone: mean of three runs.}
\label{tab:ratecost}
\end{table*}
```
