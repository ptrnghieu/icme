# Cost tables (notebook 34; B = 1, one clip per call; caches reset before each timed call)

## O7a (backbone tensor parallel 2; extractor 2; N = 16)

Parts (mean s/clip): media 0.53; prefill 3.23; greedy 4.99; N=16 6.82; N=4 5.96; N=8 6.12; joint 6.95; USC-self call nan; extraction N=16 1.09, one description 0.48; USC-text call nan; CPU decision (ms): CONSTRUCT 4.0, MBR 2.5, TOPK+VOTE 34.2, KOFN 0.0
Counts: {'media': 48, 'prefill': 48, '4': 48, 'joint': 48, 'greedy': 48, '8': 48, '16': 48}

| decoder | latency s/clip | GPU-s/clip | vs Greedy |
|---|---|---|---|
| Greedy | 6.00 | 10.94 | 1.00x |
| CONSTRUCT N=4 | 7.14 | 13.22 | 1.19x |
| CONSTRUCT N=8 | 7.45 | 13.83 | 1.24x |
| CONSTRUCT N=16 | 8.44 | 15.81 | 1.41x |
| CONSTRUCT | 8.44 | 15.81 | 1.41x |
| Top-k / Majority | 8.47 | 15.81 | 1.41x |
| k-of-N | 8.44 | 15.81 | 1.41x |
| MBR | 9.05 | 17.03 | 1.51x |

## MCa (backbone tensor parallel 2; extractor 2; N = 16)

Parts (mean s/clip): media 0.54; prefill 0.71; greedy 1.32; N=16 1.90; N=4 1.68; N=8 1.71; joint 1.94; USC-self call nan; extraction N=16 1.00, one description 0.47; USC-text call nan; CPU decision (ms): CONSTRUCT 4.2, MBR 2.2, TOPK+VOTE 35.1, KOFN 0.0
Counts: {'media': 48, 'prefill': 48, '4': 48, 'joint': 48, 'greedy': 48, '8': 48, '16': 48}

| decoder | latency s/clip | GPU-s/clip | vs Greedy |
|---|---|---|---|
| Greedy | 2.33 | 3.58 | 1.00x |
| CONSTRUCT N=4 | 2.87 | 4.66 | 1.23x |
| CONSTRUCT N=8 | 3.03 | 4.96 | 1.30x |
| CONSTRUCT N=16 | 3.45 | 5.80 | 1.48x |
| CONSTRUCT | 3.45 | 5.80 | 1.48x |
| Top-k / Majority | 3.48 | 5.80 | 1.49x |
| k-of-N | 3.44 | 5.80 | 1.48x |
| MBR | 3.95 | 6.81 | 1.69x |

