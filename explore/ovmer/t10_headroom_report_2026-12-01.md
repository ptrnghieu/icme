# Headroom và lỗi theo nhóm cảm xúc của CONSTRUCT (Omni-3B, S2/X0, N = 16), 2026-12-01

Script: `explore/ovmer/t10_headroom.py`. Dòng oracle dùng GT. **Mọi quyết định chỉ dựa trên dev MER2025-FG; các số OV-MERD+ chỉ để mô tả.**

## Headroom decomposition, dev MER2025-FG (Omni-3B, S2/X0) (1000 clips; GT labels/clip 6.23)

| row | EW-F L1 | P | R | labels per set |
|---|---|---|---|---|
| CONSTRUCT-U0 | 65.05 | 72.61 | 58.91 | 2.53 |
| CONSTRUCT-U2m3 | 68.90 | 65.73 | 72.40 | 3.73 |
| ORACLE-SIZE (model order) | 68.44 | 79.69 | 59.98 | 2.56 |
| ORACLE-SIZE (freq order) | 78.50 | 76.68 | 80.41 | 5.50 |
| CARDINALITY = |GT| | 67.26 | 63.83 | 71.09 | 6.21 |
| ORACLE-RANK (model size) | 67.83 | 80.15 | 58.80 | 2.53 |
| ORACLE-SUBSET pool 12 | 87.03 | 92.42 | 82.24 | 2.67 |
| ORACLE-SUBSET full pool | 89.92 | 93.83 | 86.33 | 2.87 |
| BEST SAMPLE | 80.72 | 89.47 | 73.54 | 2.92 |

- wheel-1 GT groups covered: pool of 12 83.7%, full pool 88.4%
- mean CONSTRUCT-U0 set size 2.53

## Headroom decomposition, OV-MERD+ (descriptive only) (532 clips; GT labels/clip 3.84)

| row | EW-F L1 | P | R | labels per set |
|---|---|---|---|---|
| CONSTRUCT-U0 | 67.94 | 69.12 | 66.86 | 2.29 |
| CONSTRUCT-U2m3 | 68.26 | 61.31 | 77.09 | 3.26 |
| ORACLE-SIZE (model order) | 73.42 | 78.75 | 68.78 | 2.18 |
| ORACLE-SIZE (freq order) | 79.92 | 77.38 | 82.67 | 3.95 |
| CARDINALITY = |GT| | 65.51 | 62.80 | 68.52 | 3.83 |
| ORACLE-RANK (model size) | 74.96 | 78.94 | 71.42 | 2.29 |
| ORACLE-SUBSET pool 12 | 88.88 | 92.55 | 85.49 | 1.98 |
| ORACLE-SUBSET full pool | 90.97 | 93.95 | 88.17 | 2.08 |
| BEST SAMPLE | 85.26 | 89.76 | 81.20 | 2.44 |
| GREEDY | 59.84 | 65.05 | 55.48 | 2.18 |

- wheel-1 GT groups covered: pool of 12 88.4%, full pool 91.2%
- mean CONSTRUCT-U0 set size 2.29
