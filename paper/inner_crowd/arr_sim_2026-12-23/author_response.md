# Author response

We thank the reviewers for checking the proofs and tables so closely. All numbers below come from the 16 answers already used in the paper (first sampling run, six cases: three benchmarks, two model families). Brackets are paired 95% bootstrap intervals.

## Reviewer 1

**W1, no control for a clip-specific number.** We ran the requested control: the same objective and the same candidates, with the number of words imposed.

| BALANCE minus | MER25, Omni | MER26, Omni | OV, Omni | MER25, MiniCPM | MER26, MiniCPM | OV, MiniCPM |
|---|---|---|---|---|---|---|
| Uniform size, same average number of words | +1.28 [0.70, 1.89] | +1.60 [0.98, 2.23] | +2.37 [1.56, 3.30] | +1.53 [0.99, 2.07] | +1.91 [1.29, 2.51] | +1.13 [0.51, 1.79] |
| Own sizes, shuffled across clips | +3.33 [2.75, 3.89] | +3.37 [2.73, 4.04] | +3.50 [2.63, 4.41] | +2.89 [2.37, 3.39] | +2.90 [2.30, 3.46] | +2.87 [2.15, 3.56] |

At an equal number of groups (interpolated), the difference is +0.3 to +1.9. The best single number over the three benchmarks, chosen with labels, is four words; BALANCE exceeds it by 0.7 (Omni) and 1.0 (MiniCPM) on average with 2.6 and 3.1 words. One case goes the other way: on MER25 with Omni, four to six words for every clip score 0.8 to 1.3 higher, because that benchmark rewards more emotions overall. The clip-specific number therefore contributes, and we will report this table.

**W2, "safest".** We agree. The bound and the guarantee concern the label-free objective, not EW-F against human references. We will say so in the abstract, contributions, Section 5.4 and conclusion, and call a rate of one neutral.

**W3, CLIP-F in the transfer table.** With the hyperparameter selected on the other two benchmarks, BALANCE and CLIP-F average 71.3 and 71.2 with Omni (three runs) and 67.1 and 66.3 with MiniCPM. A tuned CLIP-F is thus close to a tuned BALANCE. The larger difference is between the untuned versions. We will add the rows.

**W4.** We will write "about twice as much EW-F on average".

**W5, wheel normalization.** With the weighting of Eq. 4 in both decoders, BALANCE remains ahead in all six cases, by 0.7 to 2.4 points; five intervals exclude zero.

**W6, preliminary tuning.** We will list the settings tried. On the rate: we compared rates on these benchmarks and report all of them in Table 28. A rate above one scores higher in all six cases, so the rate of one was not chosen for its score.

## Reviewer 2

**W1, sparse references.** We scored all decoders on the thinned references of Table 32. With one emotion per reference (0.72 to 0.80 groups per wheel, fewer than the 1.30 to 1.42 of an answer):

| BALANCE minus | MER25, Omni | MER26, Omni | OV, Omni | MER25, MiniCPM | MER26, MiniCPM | OV, MiniCPM |
|---|---|---|---|---|---|---|
| CLIP-F | +0.40 [-0.10, 0.90] | +0.14 [-0.44, 0.69] | +0.83 [0.01, 1.67] | +1.03 [0.50, 1.57] | +0.17 [-0.36, 0.72] | -0.22 [-0.85, 0.46] |
| MBR | +0.90 [0.24, 1.52] | +0.74 [0.00, 1.46] | +0.93 [-0.01, 1.99] | +1.59 [0.98, 2.18] | +1.59 [0.84, 2.30] | +1.02 [0.27, 1.85] |

There is no reversal: the advantage over CLIP-F shrinks to 0.4 points on average and is mostly not significant, and with two emotions per reference it is 0.5 to 1.4 points. We will add the table and state that the size of the advantage depends on reference density.

**W2.** We agree that part of the gap comes from pooling annotators, and will say so next to Table 31 and in the abstract.

**W3 to W7.** We will describe Wan et al. (2026) in more detail, state the spoken language of the clips and the annotation of OV-MERD+, mention in the main text the share of reference words outside the official mapping, name the compared systems and the cost next to "on par", and cite work on mixed emotions and human label variation.

## Reviewer 3

**W1, W2.** See our reply to Reviewer 2 (W2, W7).

**W3.** In the most uncertain fifth of the clips, the precision of BALANCE is 41 to 53%, against 78 to 94% in the most certain fifth. We will report this and let the released decoder return the support of every word.

**W4, W5, withholding uncertain clips.** When the most uncertain 20% of clips are withheld, BALANCE stays ahead of CLIP-F by 0.1 to 1.6 points (five of six intervals exclude zero) and of MBR by 1.0 to 3.2 (all six). When half are withheld, the differences are 0.1 to 1.0 and 0.2 to 1.7. The gain therefore shrinks with abstention, as the reviewer expected, and we will say so and soften the sentence on entropy.

**W6, W7.** We will add the GPU cost to the abstract, and correct the sentence on MBR: its extra time comes from adding the greedy answer.

**W8.** We will add that the rate should reflect the cost of a false attribution, with values below one where that cost is high.
