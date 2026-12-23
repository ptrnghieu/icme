# Vì sao λ = 1: phần viết lại (23/12/2026)

Đã biên dịch thử trên bản nháp: không lỗi, không tràn cột. Chưa ghi vào bài. Số: `explore/ovmer/v56_rate.py`, `data/rate_v56.json` (lượt 1, 8 ô, 16 giá trị λ từ 0,25 đến 4); bảng sinh bằng `make_rate_table.py`.

## Lập luận
1. **Ý nghĩa của λ.** Trên một clip, P/R = (số nhóm của nhãn) / (số nhóm dự đoán), đúng tuyệt đối khi hai tập có nhóm chung (kiểm trên 8 ô, sai số 1e-16). λ > 1 giả định nhãn dày hơn dự đoán, λ < 1 giả định thưa hơn, λ = 1 giả định bằng nhau.
2. **Trung lập.** Cận tổn thất cho λ bất kỳ: J* − J ≤ 2(p̄ + r̄)(p̄/(p̄ + r̄) − √λ/(1 + √λ))². Khi tỉ phần precision có thể lệch khỏi 1/2 về cả hai phía như nhau, λ = 1 cho giá trị xấu nhất nhỏ nhất (kiểm bằng 4.000 bài toán ngẫu nhiên: 0 vi phạm).
3. **Không lấy nghiệm tối ưu của J (0,68–0,87):** J coi từng câu trả lời là nhãn (1,3–1,5 nhóm mỗi bánh xe); nhãn của ba benchmark MER có 1,7–2,2 nhóm, dự đoán với λ = 1 cũng có 1,7–2,2.
4. **Không lấy λ lớn hơn:** λ = 1,5 mất 1,0–2,9 điểm J; EW-F +0,0 đến +1,7 trên MER, −1,2 đến −1,4 trên EmoS-MELD.
5. **Nhìn lại bằng nhãn:** trung bình bốn benchmark, λ cố định tốt nhất (1,5) chỉ hơn λ = 1 là 0,57 (Omni-7B) và 0,32 (MiniCPM-o); Omni-3B 0,23 (λ = 1,25).
6. **Vì sao λ tốt nhất lớn hơn λ đo từ nhãn 1,3–2,8 lần:** câu trả lời phóng đại cái giá của việc thêm cảm xúc. Khi λ đi từ 0,8 lên 1,25, precision thật chỉ giảm 41–78% mức dự đoán, recall thật tăng 98–124%.

**Giới hạn khi viết:** không viết "λ = 1 là tối ưu". Mục 2 là về cận trên của J; với EW-F đây là lập luận đối xứng cộng kiểm chứng bằng số.

## 1. §3.4, đoạn mở đầu (thay đoạn "The averages in Eq. … over the five wheels $w$:")
```latex
The rate in Eq.~\ref{eq:rule} reflects how extensive the references are relative to the predictions. For a single clip, whenever prediction and reference share a group, the ratio of precision to recall equals the number of reference groups divided by the number of predicted groups. A rate above one is therefore appropriate when the references name more emotions than the predictions, and a rate below one when they name fewer. Which case applies depends on how a benchmark was annotated and is unknown at decoding time. \balance{} assumes neither and sets $\lambda=1$, the rate that corresponds to references as extensive as the predictions. Like $F$ itself, the decision is then symmetric in precision and recall. Summed over the five wheels $w$, it is
```

## 2. §3.4, đoạn cuối, sau Mệnh đề 2 (thay cả đoạn "Appendix A.2 extends the bound … to a benchmark.")
```latex
Appendix~\ref{app:v1proof} extends the bound to five wheels and to any fixed rate. When precision may exceed recall or the reverse, $\lambda=1$ has the smallest worst-case bound. The rate that maximizes $J$ could also be computed without labels, by iterating Eq.~\ref{eq:rule} over the whole test set. However, $J$ uses single answers as references. It thus presupposes annotators who name as few emotions as one answer, which leads to a rate near 0.8 on every benchmark (\S\ref{sec:density}).
```

## 3. §5.4 (thay đoạn "Density and the best rate")
```latex
\paragraph{The rate $\lambda=1$.}
The references name 2.2 groups per wheel on MER2025-FG, 1.7 on MER2026-FG and OV-MERD+, and 1.0 on EmoS-MELD, whereas one sampled answer names 1.3--1.5 on every benchmark (Figure~\ref{fig:transfer}a). The maximizer of $J$, which takes such answers as references, has a rate of 0.68--0.87 in all eight combinations of benchmark and backbone. With $\lambda=1$, the predictions name 1.7--2.2 groups on the MER benchmarks, as the references do, and score 0.2--1.4 points higher than the maximizer of $J$. On EmoS-MELD, where the references are briefer than one answer, they score 0.2--0.4 points lower. In terms of $J$, $\lambda=1$ stays within 0.23 points of the maximum with the main backbone and within 0.74 with MiniCPM-o-2.6 (Proposition~\ref{prop:gap}; Table~\ref{tab:optgap}). A rate of 1.5 loses 1.0--2.9 points of $J$. In EW-F, it gains 0.0--1.7 points on the MER benchmarks and loses 1.2--1.4 on EmoS-MELD. Averaged over the four benchmarks, none of the tested rates exceeds $\lambda=1$ by more than 0.6 points, even when it is chosen with all references (Table~\ref{tab:ratecost}).

\paragraph{Density and the best rate.}
Selecting the rate on each benchmark with labels adds 0.3--2.4 points of EW-F. The selected rate falls with density, from 2.0 on MER2025-FG to 0.8 on EmoS-MELD, with one exception (MiniCPM-o-2.6 on MER2026-FG), and so does the rate measured against the references, from 1.2--1.3 to 0.3--0.4 (Table~\ref{tab:lambda}). The selected rate is 1.3--2.8 times the measured one, because the answers overstate what a further emotion costs. When $\lambda$ is raised from 0.8 to 1.25, precision falls by only 41--78\% of the expected amount, whereas recall rises by 98--124\% of it (Table~\ref{tab:ratecost}).
```

## 4. §5.4, đoạn "What the answers reveal": bỏ câu bị lặp
Xóa: `References cover 2.2 groups per wheel on MER2025-FG and 1.0 on EmoS-MELD, whereas a sampled answer covers 1.4 and 1.5 (Figure~\ref{fig:transfer}a).`

## 5. Phụ lục A.2, chèn ngay trước `\paragraph{Five wheels.}`
```latex
\paragraph{Other rates.}
Let $t=\sqrt\lambda$ for a fixed rate $\lambda$. Lemma~\ref{lem:plane}, applied at $\bar p/\bar r=t$, gives $F(x,y)\le\frac{2(x+\lambda y)}{(1+t)^2}$ for all $x$ and $y$. If every $\hat Y_i$ maximizes $p_i+\lambda r_i$, the argument above yields
\[
J^\star-J\;\le\;2(\bar p+\bar r)\Big(\frac{\bar p}{\bar p+\bar r}-\frac{t}{1+t}\Big)^{2},
\]
which is Proposition~\ref{prop:gap} for $\lambda=1$. The bound vanishes when $\bar p/\bar r=t$: a rate presupposes that precision accounts for a share $t/(1+t)$ of the sum $\bar p+\bar r$. Suppose this share is only known to lie in $[\frac12-\delta,\frac12+\delta]$, because precision may exceed recall or the reverse. The largest value of the squared term is then $\big(\delta+\big|\frac{t}{1+t}-\frac12\big|\big)^2$, which is smallest for $t=1$, that is, for $\lambda=1$.
```

## 6. Phụ lục "Annotation Density": thêm một câu và một bảng
Sau câu "Table~\ref{tab:lamsweep} gives the precision and recall behind the choice of $\lambda$." thêm:
```latex
Table~\ref{tab:ratecost} compares fixed rates and reports the expected and the actual effect of a higher rate.
```
Sau bảng `tab:lamsweep` thêm:
```latex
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
$\lambda=0.5$ & $-$3.72 & $-$2.47 & $-$1.94 & +0.05 & $-$2.02 & $-$3.61 & $-$2.08 & $-$1.64 & $-$0.30 & $-$1.91 \\
$\lambda=0.8$ & $-$0.90 & $-$0.55 & $-$0.63 & +0.45 & $-$0.41 & $-$0.98 & $-$0.41 & $-$0.78 & +0.41 & $-$0.44 \\
$\lambda=1.25$ & +1.01 & +0.72 & +0.13 & $-$0.40 & +0.37 & +0.58 & +0.28 & +0.79 & $-$0.66 & +0.25 \\
$\lambda=1.5$ & +1.73 & +0.90 & +1.02 & $-$1.39 & +0.57 & +1.22 & +0.01 & +1.28 & $-$1.22 & +0.32 \\
$\lambda=2$ & +2.38 & +0.69 & +0.37 & $-$2.54 & +0.22 & +1.65 & $-$0.89 & +0.98 & $-$2.39 & $-$0.16 \\
\midrule
\multicolumn{11}{l}{\emph{Change when $\lambda$ is raised from 0.8 to 1.25}} \\
Precision, expected & $-$4.55 & $-$3.82 & $-$4.03 & $-$4.78 & $-$4.29 & $-$5.05 & $-$4.58 & $-$5.11 & $-$5.34 & $-$5.02 \\
Precision, actual & $-$2.93 & $-$2.67 & $-$2.59 & $-$3.22 & $-$2.85 & $-$3.26 & $-$3.57 & $-$2.12 & $-$2.80 & $-$2.94 \\
Recall, expected & +4.56 & +3.82 & +4.06 & +4.81 & +4.31 & +5.05 & +4.60 & +5.04 & +5.38 & +5.02 \\
Recall, actual & +5.63 & +4.69 & +4.44 & +4.78 & +4.89 & +5.66 & +5.09 & +6.20 & +5.29 & +5.56 \\
\bottomrule
\end{tabular}
\caption{\balance{} with fixed rates (first sampling run). Expected precision and recall are computed against the sampled answers, actual ones against the references.}
\label{tab:ratecost}
\end{table*}
```
