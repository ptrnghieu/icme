<!-- v46_lambda_words.py, descriptive, 2026-12-21; aggregate only -->
# Level versus allocation: BALANCE and CONSTRUCT at equal words per prediction (Omni-7B, run 1)

BALANCE lambda grid (EW-F, words) from v46_lambda_words.py; CONSTRUCT-beta grid (EW-F, words) from v25_report_construct_beta_grid_2026-12-18.md (same run). CONSTRUCT at BALANCE's word count is a linear interpolation along the beta grid. Level = CONSTRUCT at that word count minus CONSTRUCT (beta 1); allocation = BALANCE minus CONSTRUCT at the same word count.

| set | CONSTRUCT (words) | BALANCE lambda=1 (words) | CONSTRUCT interpolated at BALANCE's words | total | level | allocation | best BALANCE-lambda | best CONSTRUCT-beta |
|---|---|---|---|---|---|---|---|---|
| MER2025-FG | 64.67 (2.36) | 66.91 (2.85) | 67.24 | +2.24 | +2.57 | -0.33 | 69.29 | 69.11 |
| MER2026-FG | 72.13 (2.08) | 73.50 (2.37) | 73.33 | +1.37 | +1.20 | +0.17 | 74.40 | 74.24 |
| OV-MERD+ | 68.52 (2.25) | 69.97 (2.56) | 69.40 | +1.45 | +0.88 | +0.57 | 70.99 | 70.26 |
| EmoS-MELD | 59.99 (2.54) | 60.08 (2.95) | 59.22 | +0.09 | -0.77 | +0.86 | 60.53 | 59.99 |

Mean difference of the two EW-F-versus-words curves over their common word range: -0.01 / +0.39 / +0.53 / +0.51.

## BALANCE lambda grid (EW-F, words)

- MER2025-FG: 0.25: 59.16 (1.66); 0.5: 63.19 (2.16); 0.6: 64.07 (2.31); 0.7: 65.19 (2.48); 0.8: 66.02 (2.62); 0.9: 66.56 (2.75); 1.0: 66.91 (2.85); 1.1: 67.51 (2.99); 1.25: 67.92 (3.11); 1.5: 68.65 (3.36); 1.75: 69.09 (3.56); 2.0: 69.29 (3.70); 2.5: 69.21 (3.90); 3.0: 69.02 (4.07); 4.0: 68.93 (4.31)
- OV-MERD+: 0.25: 65.16 (1.57); 0.5: 68.03 (1.94); 0.6: 68.83 (2.08); 0.7: 69.29 (2.23); 0.8: 69.34 (2.36); 0.9: 70.03 (2.48); 1.0: 69.97 (2.56); 1.1: 70.20 (2.67); 1.25: 70.10 (2.79); 1.5: 70.99 (2.97); 1.75: 70.75 (3.16); 2.0: 70.34 (3.30); 2.5: 70.13 (3.57); 3.0: 69.35 (3.69); 4.0: 68.45 (3.92)
- EmoS-MELD: 0.25: 58.89 (1.75); 0.5: 60.12 (2.23); 0.6: 60.30 (2.40); 0.7: 60.44 (2.57); 0.8: 60.53 (2.70); 0.9: 60.39 (2.85); 1.0: 60.08 (2.95); 1.1: 59.95 (3.08); 1.25: 59.68 (3.22); 1.5: 58.69 (3.42); 1.75: 58.17 (3.59); 2.0: 57.54 (3.74); 2.5: 56.16 (3.98); 3.0: 55.38 (4.13); 4.0: 53.75 (4.35)
- MER2026-FG: 0.25: 68.59 (1.48); 0.5: 71.03 (1.80); 0.6: 71.70 (1.92); 0.7: 72.40 (2.05); 0.8: 72.95 (2.16); 0.9: 73.27 (2.26); 1.0: 73.50 (2.37); 1.1: 73.74 (2.48); 1.25: 74.23 (2.60); 1.5: 74.40 (2.78); 1.75: 74.27 (2.95); 2.0: 74.19 (3.08); 2.5: 73.73 (3.37); 3.0: 73.54 (3.54); 4.0: 72.54 (3.85)
