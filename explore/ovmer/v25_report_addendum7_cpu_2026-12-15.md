<!-- five-wheel statistics (2026-12-17); extension (items 19-20) rerun 2026-12-18 with B restricted to a label-free menu (the first runs let B pick the oracle-weighted C output); aggregate only -->
# Addendum 7, items 07 and 08 (7B; v25_analyses.py rq1; aggregate only)

## MER2025-FG
- all candidate words (n 61986): AUROC group 0.761 / word 0.578; AUPRC 0.823 / 0.701; ECE 0.127
- unique groups, five wheels pooled (n 18737): AUROC 0.749; ECE 0.149
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 4298, 0.06, 0.23; 0.1: 4096, 0.15, 0.35; 0.2: 1536, 0.24, 0.44; 0.3: 1888, 0.34, 0.51; 0.4: 950, 0.44, 0.57; 0.5: 1362, 0.53, 0.64; 0.6: 1212, 0.65, 0.72; 0.7: 618, 0.75, 0.83; 0.8: 1059, 0.84, 0.80; 0.9: 1718, 0.97, 0.88
- coverage by N (words / groups, mean over five wheels): N=1: 9.2% / 44.8%, N=2: 14.6% / 58.4%, N=4: 20.8% / 70.4%, N=8: 27.4% / 79.5%, N=16: 34.0% / 86.4%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.368, random 0.401, oracle 0.210; Spearman(entropy, risk) +0.148

## MER2026-FG
- all candidate words (n 52281): AUROC group 0.831 / word 0.616; AUPRC 0.885 / 0.738; ECE 0.072
- unique groups, five wheels pooled (n 16513): AUROC 0.809; ECE 0.096
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 4062, 0.06, 0.16; 0.1: 3491, 0.15, 0.28; 0.2: 1297, 0.25, 0.38; 0.3: 1347, 0.34, 0.49; 0.4: 627, 0.44, 0.54; 0.5: 1024, 0.53, 0.63; 0.6: 891, 0.65, 0.68; 0.7: 506, 0.75, 0.72; 0.8: 1044, 0.85, 0.82; 0.9: 2224, 0.98, 0.93
- coverage by N (words / groups, mean over five wheels): N=1: 2.5% / 54.5%, N=2: 4.6% / 67.3%, N=4: 8.1% / 77.4%, N=8: 13.2% / 85.4%, N=16: 20.1% / 90.8%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.278, random 0.328, oracle 0.132; Spearman(entropy, risk) +0.220

## OV-MERD+
- all candidate words (n 30198): AUROC group 0.774 / word 0.589; AUPRC 0.801 / 0.651; ECE 0.090
- unique groups, five wheels pooled (n 9101): AUROC 0.783; ECE 0.086
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 2041, 0.06, 0.15; 0.1: 1839, 0.15, 0.25; 0.2: 608, 0.25, 0.35; 0.3: 825, 0.34, 0.40; 0.4: 424, 0.44, 0.47; 0.5: 622, 0.53, 0.50; 0.6: 629, 0.65, 0.57; 0.7: 287, 0.75, 0.60; 0.8: 675, 0.84, 0.73; 0.9: 1151, 0.98, 0.88
- coverage by N (words / groups, mean over five wheels): N=1: 13.5% / 56.3%, N=2: 20.5% / 68.6%, N=4: 28.0% / 77.5%, N=8: 35.8% / 84.4%, N=16: 43.6% / 89.0%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.268, random 0.360, oracle 0.147; Spearman(entropy, risk) +0.441

## EmoS-MELD
- all candidate words (n 111190): AUROC group 0.772 / word 0.584; AUPRC 0.645 / 0.467; ECE 0.190
- unique groups, five wheels pooled (n 32743): AUROC 0.777; ECE 0.138
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 6875, 0.06, 0.08; 0.1: 6592, 0.15, 0.12; 0.2: 2637, 0.25, 0.16; 0.3: 3282, 0.34, 0.21; 0.4: 1628, 0.44, 0.24; 0.5: 2320, 0.53, 0.28; 0.6: 2324, 0.65, 0.39; 0.7: 1121, 0.75, 0.45; 0.8: 2362, 0.84, 0.53; 0.9: 3602, 0.97, 0.71
- coverage by N (words / groups, mean over five wheels): N=1: 4.3% / 54.7%, N=2: 7.5% / 67.9%, N=4: 13.1% / 77.7%, N=8: 21.0% / 85.2%, N=16: 30.1% / 90.5%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.375, random 0.480, oracle 0.209; Spearman(entropy, risk) +0.389


# Addendum 7, items 07 and 08 (3B; v25_analyses.py rq1; aggregate only)

## MER2025-FG
- all candidate words (n 65638): AUROC group 0.768 / word 0.583; AUPRC 0.823 / 0.689; ECE 0.133
- unique groups, five wheels pooled (n 19972): AUROC 0.751; ECE 0.146
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 4686, 0.06, 0.22; 0.1: 4579, 0.15, 0.34; 0.2: 1703, 0.25, 0.44; 0.3: 2274, 0.34, 0.49; 0.4: 981, 0.44, 0.59; 0.5: 1470, 0.53, 0.68; 0.6: 1371, 0.65, 0.76; 0.7: 568, 0.75, 0.78; 0.8: 1167, 0.84, 0.85; 0.9: 1173, 0.97, 0.89
- coverage by N (words / groups, mean over five wheels): N=1: 9.3% / 44.1%, N=2: 14.9% / 59.0%, N=4: 21.7% / 71.8%, N=8: 29.2% / 82.0%, N=16: 36.3% / 88.9%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.365, random 0.395, oracle 0.211; Spearman(entropy, risk) +0.174

## MER2026-FG
- all candidate words (n 54819): AUROC group 0.826 / word 0.616; AUPRC 0.868 / 0.716; ECE 0.072
- unique groups, five wheels pooled (n 17538): AUROC 0.808; ECE 0.088
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 4491, 0.06, 0.16; 0.1: 3810, 0.15, 0.25; 0.2: 1329, 0.25, 0.38; 0.3: 1602, 0.34, 0.45; 0.4: 629, 0.44, 0.53; 0.5: 1116, 0.53, 0.64; 0.6: 1073, 0.66, 0.71; 0.7: 603, 0.75, 0.81; 0.8: 1157, 0.84, 0.85; 0.9: 1728, 0.98, 0.93
- coverage by N (words / groups, mean over five wheels): N=1: 1.5% / 53.2%, N=2: 3.0% / 67.2%, N=4: 5.6% / 78.2%, N=8: 9.9% / 86.2%, N=16: 16.2% / 91.6%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.285, random 0.327, oracle 0.135; Spearman(entropy, risk) +0.198

## OV-MERD+
- all candidate words (n 31457): AUROC group 0.780 / word 0.597; AUPRC 0.798 / 0.634; ECE 0.085
- unique groups, five wheels pooled (n 9491): AUROC 0.777; ECE 0.080
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 2233, 0.06, 0.16; 0.1: 1943, 0.15, 0.24; 0.2: 699, 0.25, 0.31; 0.3: 894, 0.34, 0.40; 0.4: 421, 0.44, 0.46; 0.5: 640, 0.53, 0.49; 0.6: 620, 0.66, 0.59; 0.7: 366, 0.75, 0.60; 0.8: 700, 0.84, 0.74; 0.9: 975, 0.97, 0.90
- coverage by N (words / groups, mean over five wheels): N=1: 13.3% / 54.3%, N=2: 20.0% / 67.3%, N=4: 27.3% / 77.0%, N=8: 34.8% / 84.4%, N=16: 42.1% / 89.9%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.260, random 0.367, oracle 0.148; Spearman(entropy, risk) +0.482

## EmoS-MELD
- all candidate words (n 113706): AUROC group 0.778 / word 0.581; AUPRC 0.650 / 0.449; ECE 0.176
- unique groups, five wheels pooled (n 34297): AUROC 0.781; ECE 0.131
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 7360, 0.06, 0.07; 0.1: 7394, 0.15, 0.12; 0.2: 2703, 0.25, 0.15; 0.3: 3530, 0.34, 0.21; 0.4: 1552, 0.44, 0.24; 0.5: 2527, 0.53, 0.30; 0.6: 2353, 0.65, 0.38; 0.7: 1135, 0.75, 0.44; 0.8: 2438, 0.84, 0.52; 0.9: 3305, 0.97, 0.72
- coverage by N (words / groups, mean over five wheels): N=1: 2.3% / 54.4%, N=2: 4.5% / 67.7%, N=4: 8.0% / 77.6%, N=8: 13.5% / 85.1%, N=16: 21.3% / 90.2%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.386, random 0.485, oracle 0.219; Spearman(entropy, risk) +0.397


# Addendum 7, items 07 and 08 (MC; v25_analyses.py rq1; aggregate only)

## MER2025-FG
- all candidate words (n 59858): AUROC group 0.756 / word 0.572; AUPRC 0.822 / 0.690; ECE 0.128
- unique groups, five wheels pooled (n 19038): AUROC 0.737; ECE 0.145
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 4405, 0.06, 0.24; 0.1: 4148, 0.15, 0.35; 0.2: 1712, 0.25, 0.44; 0.3: 2062, 0.34, 0.49; 0.4: 1046, 0.44, 0.57; 0.5: 1484, 0.53, 0.64; 0.6: 1277, 0.65, 0.72; 0.7: 577, 0.75, 0.78; 0.8: 1156, 0.84, 0.83; 0.9: 1171, 0.97, 0.90
- coverage by N (words / groups, mean over five wheels): N=1: 6.8% / 41.8%, N=2: 11.3% / 56.1%, N=4: 17.3% / 68.6%, N=8: 24.0% / 78.4%, N=16: 30.5% / 85.7%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.383, random 0.417, oracle 0.227; Spearman(entropy, risk) +0.177

## MER2026-FG
- all candidate words (n 52806): AUROC group 0.826 / word 0.603; AUPRC 0.877 / 0.700; ECE 0.070
- unique groups, five wheels pooled (n 17579): AUROC 0.794; ECE 0.067
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 4186, 0.06, 0.16; 0.1: 3620, 0.15, 0.25; 0.2: 1502, 0.25, 0.34; 0.3: 1694, 0.34, 0.42; 0.4: 858, 0.44, 0.49; 0.5: 1232, 0.53, 0.55; 0.6: 1208, 0.65, 0.65; 0.7: 585, 0.75, 0.76; 0.8: 1139, 0.85, 0.84; 0.9: 1555, 0.97, 0.94
- coverage by N (words / groups, mean over five wheels): N=1: 6.3% / 50.5%, N=2: 11.1% / 64.2%, N=4: 17.5% / 75.5%, N=8: 25.0% / 83.7%, N=16: 32.6% / 89.1%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.294, random 0.350, oracle 0.161; Spearman(entropy, risk) +0.280

## OV-MERD+
- all candidate words (n 31643): AUROC group 0.745 / word 0.574; AUPRC 0.747 / 0.597; ECE 0.098
- unique groups, five wheels pooled (n 9468): AUROC 0.735; ECE 0.099
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 2062, 0.06, 0.17; 0.1: 1888, 0.15, 0.25; 0.2: 819, 0.24, 0.31; 0.3: 982, 0.34, 0.42; 0.4: 466, 0.44, 0.42; 0.5: 718, 0.53, 0.49; 0.6: 717, 0.65, 0.55; 0.7: 355, 0.75, 0.59; 0.8: 624, 0.84, 0.69; 0.9: 837, 0.97, 0.80
- coverage by N (words / groups, mean over five wheels): N=1: 7.8% / 48.2%, N=2: 13.2% / 61.8%, N=4: 20.4% / 72.5%, N=8: 28.5% / 80.7%, N=16: 35.9% / 86.3%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.356, random 0.421, oracle 0.197; Spearman(entropy, risk) +0.346

## EmoS-MELD
- all candidate words (n 128801): AUROC group 0.720 / word 0.540; AUPRC 0.553 / 0.376; ECE 0.182
- unique groups, five wheels pooled (n 36234): AUROC 0.707; ECE 0.141
- reliability, unique groups (bin: n, mean freq, share correct): 0.0: 6979, 0.06, 0.11; 0.1: 7958, 0.15, 0.13; 0.2: 3377, 0.25, 0.16; 0.3: 4573, 0.34, 0.20; 0.4: 2139, 0.44, 0.26; 0.5: 3281, 0.53, 0.30; 0.6: 2905, 0.65, 0.36; 0.7: 1231, 0.75, 0.41; 0.8: 2150, 0.84, 0.49; 0.9: 1641, 0.97, 0.63
- coverage by N (words / groups, mean over five wheels): N=1: 5.1% / 43.8%, N=2: 9.0% / 58.7%, N=4: 14.9% / 71.1%, N=8: 22.6% / 79.9%, N=16: 31.4% / 86.2%
- risk-coverage (risk = 1 - per-clip F of CONSTRUCT): AURC entropy order 0.486, random 0.567, oracle 0.302; Spearman(entropy, risk) +0.289


# Addendum 7, items 10 and 11 (7B; v25_analyses.py rq2; aggregate only)

Regret in R-hat units (0-1), mean over clips; construction space = subsets (<= 6 distinct signatures) of the top-12 sample words, the greedy words and every in-vocabulary word of the answers, so that it contains every selection candidate (answers and greedy answer).

## MER2025-FG (1000 clips)
- N=4: selection regret 0.0205 (> 0 on 38.7% of clips), optimisation regret 0.0003 (> 0 on 2.7%); selection candidates kept 98.3%
- N=8: selection regret 0.0143 (> 0 on 37.1% of clips), optimisation regret 0.0006 (> 0 on 5.8%); selection candidates kept 98.4%
- N=16: selection regret 0.0096 (> 0 on 32.4% of clips), optimisation regret 0.0010 (> 0 on 10.2%); selection candidates kept 98.4%
- by diversity quintile (N=16), selection / optimisation regret: 0.0000/0.0000, 0.0007/0.0001, 0.0031/0.0008, 0.0092/0.0009, 0.0350/0.0030
- human-reference oracle, corpus EW-F: oracle selection 80.45, oracle construction 88.74; MBR 63.03, CONSTRUCT 64.67; CONSTRUCT realises 19.7% of the oracle gap (per-clip oracle means 77.5 / 87.0; not strict corpus bounds)
- oracle construction beats oracle selection on 69.8% of clips; CONSTRUCT < MBR on 12.5%; CONSTRUCT <= MBR although construction headroom exists on 56.0%

## MER2026-FG (997 clips)
- N=4: selection regret 0.0183 (> 0 on 31.5% of clips), optimisation regret 0.0002 (> 0 on 1.8%); selection candidates kept 97.8%
- N=8: selection regret 0.0122 (> 0 on 30.7% of clips), optimisation regret 0.0005 (> 0 on 3.7%); selection candidates kept 97.6%
- N=16: selection regret 0.0072 (> 0 on 25.4% of clips), optimisation regret 0.0010 (> 0 on 7.0%); selection candidates kept 97.8%
- by diversity quintile (N=16), selection / optimisation regret: 0.0000/0.0000, 0.0004/0.0001, 0.0008/0.0004, 0.0072/0.0006, 0.0274/0.0037
- human-reference oracle, corpus EW-F: oracle selection 88.57, oracle construction 93.27; MBR 70.98, CONSTRUCT 72.13; CONSTRUCT realises 24.5% of the oracle gap (per-clip oracle means 86.2 / 92.0; not strict corpus bounds)
- oracle construction beats oracle selection on 46.0% of clips; CONSTRUCT < MBR on 12.2%; CONSTRUCT <= MBR although construction headroom exists on 37.3%

## OV-MERD+ (532 clips)
- N=4: selection regret 0.0144 (> 0 on 32.0% of clips), optimisation regret 0.0002 (> 0 on 1.9%); selection candidates kept 98.3%
- N=8: selection regret 0.0098 (> 0 on 30.3% of clips), optimisation regret 0.0005 (> 0 on 4.9%); selection candidates kept 98.3%
- N=16: selection regret 0.0067 (> 0 on 26.9% of clips), optimisation regret 0.0006 (> 0 on 6.8%); selection candidates kept 98.4%
- by diversity quintile (N=16), selection / optimisation regret: 0.0000/0.0000, 0.0003/0.0001, 0.0017/0.0001, 0.0067/0.0006, 0.0248/0.0023
- human-reference oracle, corpus EW-F: oracle selection 85.53, oracle construction 90.66; MBR 68.21, CONSTRUCT 68.52; CONSTRUCT realises 5.9% of the oracle gap (per-clip oracle means 82.9 / 89.2; not strict corpus bounds)
- oracle construction beats oracle selection on 46.2% of clips; CONSTRUCT < MBR on 13.2%; CONSTRUCT <= MBR although construction headroom exists on 39.7%

## EmoS-MELD (1931 clips)
- N=4: selection regret 0.0163 (> 0 on 39.8% of clips), optimisation regret 0.0004 (> 0 on 4.1%); selection candidates kept 98.8%
- N=8: selection regret 0.0113 (> 0 on 38.3% of clips), optimisation regret 0.0006 (> 0 on 7.1%); selection candidates kept 98.8%
- N=16: selection regret 0.0079 (> 0 on 33.1% of clips), optimisation regret 0.0008 (> 0 on 10.5%); selection candidates kept 98.7%
- by diversity quintile (N=16), selection / optimisation regret: 0.0001/0.0000, 0.0005/0.0001, 0.0025/0.0006, 0.0092/0.0008, 0.0270/0.0025
- human-reference oracle, corpus EW-F: oracle selection 84.34, oracle construction 91.56; MBR 59.07, CONSTRUCT 59.99; CONSTRUCT realises 12.7% of the oracle gap (per-clip oracle means 78.7 / 88.5; not strict corpus bounds)
- oracle construction beats oracle selection on 49.4% of clips; CONSTRUCT < MBR on 13.6%; CONSTRUCT <= MBR although construction headroom exists on 42.6%


# Addendum 7, items 10 and 11 (MC; v25_analyses.py rq2; aggregate only)

Regret in R-hat units (0-1), mean over clips; construction space = subsets (<= 6 distinct signatures) of the top-12 sample words, the greedy words and every in-vocabulary word of the answers, so that it contains every selection candidate (answers and greedy answer).

## MER2025-FG (1000 clips)
- N=4: selection regret 0.0303 (> 0 on 52.7% of clips), optimisation regret 0.0008 (> 0 on 5.7%); selection candidates kept 98.7%
- N=8: selection regret 0.0223 (> 0 on 54.7% of clips), optimisation regret 0.0016 (> 0 on 12.2%); selection candidates kept 98.6%
- N=16: selection regret 0.0142 (> 0 on 49.4% of clips), optimisation regret 0.0022 (> 0 on 19.1%); selection candidates kept 98.7%
- by diversity quintile (N=16), selection / optimisation regret: 0.0005/0.0006, 0.0032/0.0005, 0.0087/0.0012, 0.0169/0.0032, 0.0420/0.0053
- human-reference oracle, corpus EW-F: oracle selection 78.59, oracle construction 87.66; MBR 60.75, CONSTRUCT 62.68; CONSTRUCT realises 21.2% of the oracle gap (per-clip oracle means 75.8 / 86.0; not strict corpus bounds)
- oracle construction beats oracle selection on 75.3% of clips; CONSTRUCT < MBR on 19.1%; CONSTRUCT <= MBR although construction headroom exists on 52.4%

## MER2026-FG (997 clips)
- N=4: selection regret 0.0257 (> 0 on 46.6% of clips), optimisation regret 0.0005 (> 0 on 4.8%); selection candidates kept 98.9%
- N=8: selection regret 0.0186 (> 0 on 41.9% of clips), optimisation regret 0.0011 (> 0 on 8.6%); selection candidates kept 99.0%
- N=16: selection regret 0.0123 (> 0 on 37.2% of clips), optimisation regret 0.0016 (> 0 on 11.9%); selection candidates kept 98.9%
- by diversity quintile (N=16), selection / optimisation regret: 0.0000/0.0000, 0.0014/0.0002, 0.0047/0.0010, 0.0162/0.0018, 0.0388/0.0051
- human-reference oracle, corpus EW-F: oracle selection 85.22, oracle construction 91.22; MBR 67.46, CONSTRUCT 69.81; CONSTRUCT realises 39.1% of the oracle gap (per-clip oracle means 82.6 / 89.8; not strict corpus bounds)
- oracle construction beats oracle selection on 57.8% of clips; CONSTRUCT < MBR on 15.8%; CONSTRUCT <= MBR although construction headroom exists on 44.0%

## OV-MERD+ (532 clips)
- N=4: selection regret 0.0257 (> 0 on 48.3% of clips), optimisation regret -0.0014 (> 0 on 3.9%); selection candidates kept 98.5%
- N=8: selection regret 0.0179 (> 0 on 47.4% of clips), optimisation regret 0.0013 (> 0 on 9.4%); selection candidates kept 98.8%
- N=16: selection regret 0.0125 (> 0 on 44.2% of clips), optimisation regret 0.0016 (> 0 on 16.5%); selection candidates kept 98.7%
- by diversity quintile (N=16), selection / optimisation regret: 0.0003/0.0003, 0.0024/0.0005, 0.0073/0.0009, 0.0137/0.0011, 0.0388/0.0052
- human-reference oracle, corpus EW-F: oracle selection 80.73, oracle construction 88.13; MBR 60.40, CONSTRUCT 62.13; CONSTRUCT realises 23.4% of the oracle gap (per-clip oracle means 77.8 / 86.5; not strict corpus bounds)
- oracle construction beats oracle selection on 61.3% of clips; CONSTRUCT < MBR on 16.4%; CONSTRUCT <= MBR although construction headroom exists on 47.2%

## EmoS-MELD (1932 clips)
- N=4: selection regret 0.0309 (> 0 on 63.5% of clips), optimisation regret 0.0009 (> 0 on 8.4%); selection candidates kept 98.7%
- N=8: selection regret 0.0220 (> 0 on 64.8% of clips), optimisation regret 0.0018 (> 0 on 18.1%); selection candidates kept 98.5%
- N=16: selection regret 0.0155 (> 0 on 61.1% of clips), optimisation regret 0.0023 (> 0 on 26.6%); selection candidates kept 98.6%
- by diversity quintile (N=16), selection / optimisation regret: 0.0020/0.0004, 0.0054/0.0011, 0.0115/0.0019, 0.0197/0.0030, 0.0391/0.0048
- human-reference oracle, corpus EW-F: oracle selection 76.35, oracle construction 87.94; MBR 47.64, CONSTRUCT 48.54; CONSTRUCT realises 7.7% of the oracle gap (per-clip oracle means 70.9 / 84.0; not strict corpus bounds)
- oracle construction beats oracle selection on 69.8% of clips; CONSTRUCT < MBR on 21.8%; CONSTRUCT <= MBR although construction headroom exists on 55.2%


# Addendum 7, items 14, 15, 17, 18 (7B; v25_analyses.py rq3; aggregate only)

## MER2025-FG
- cardinality (words; groups on wheels 1..5 | mean): reference: 6.23 words, groups 2.21/2.21/2.04/2.44/2.04 | 2.19; answers: 2.55 words, groups 1.40/1.45/1.32/1.54/1.27 | 1.39; construct: 2.36 words, groups 1.67/1.75/1.64/1.90/1.59 | 1.71; mbr: 2.69 words, groups 1.55/1.58/1.49/1.74/1.44 | 1.56
- group-count histogram of references, clip x wheel pooled (0..6+): 2%, 23%, 40%, 27%, 8%, 1%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 46%, 40%, 12%, 3%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 59.41/76.9/48.4/1.73; 0.75: 62.27/75.4/53.1/2.07; 1.0: 64.68/73.9/57.5/2.36; 1.25: 66.43/72.4/61.3/2.66; 1.5: 67.52/71.0/64.3/2.91; 1.75: 68.19/69.5/67.0/3.17; 2.0: 68.71/68.3/69.2/3.38; 2.25: 69.11/67.1/71.3/3.60; 2.5: 69.09/65.9/72.7/3.74; 2.75: 69.06/64.7/74.1/3.90; 3.0: 69.03/63.7/75.3/4.04
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.232, union_groups -0.019, entropy -0.022, words_per_answer +0.033

## MER2026-FG
- cardinality (words; groups on wheels 1..5 | mean): reference: 5.07 words, groups 1.73/1.83/1.62/1.99/1.55 | 1.74; answers: 2.46 words, groups 1.28/1.35/1.22/1.50/1.18 | 1.31; construct: 2.08 words, groups 1.44/1.49/1.40/1.80/1.36 | 1.50; mbr: 2.55 words, groups 1.37/1.41/1.30/1.66/1.28 | 1.40
- group-count histogram of references, clip x wheel pooled (0..6+): 2%, 41%, 40%, 14%, 3%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 60%, 31%, 7%, 1%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 68.66/80.5/59.9/1.60; 0.75: 70.62/79.4/63.6/1.84; 1.0: 72.15/78.3/66.9/2.08; 1.25: 73.20/76.6/70.1/2.32; 1.5: 73.78/74.9/72.7/2.55; 1.75: 74.04/73.0/75.2/2.77; 2.0: 74.24/71.4/77.3/2.94; 2.25: 73.94/69.5/78.9/3.13; 2.5: 73.67/68.3/79.9/3.27; 2.75: 73.46/67.0/81.2/3.42; 3.0: 72.94/65.6/82.1/3.56
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.308, union_groups -0.036, entropy -0.050, words_per_answer -0.029

## OV-MERD+
- cardinality (words; groups on wheels 1..5 | mean): reference: 3.84 words, groups 1.63/1.66/1.59/1.83/1.59 | 1.66; answers: 2.44 words, groups 1.44/1.47/1.35/1.53/1.29 | 1.42; construct: 2.25 words, groups 1.65/1.68/1.58/1.83/1.52 | 1.65; mbr: 2.54 words, groups 1.55/1.55/1.50/1.68/1.45 | 1.55
- group-count histogram of references, clip x wheel pooled (0..6+): 3%, 45%, 37%, 12%, 2%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 48%, 40%, 10%, 2%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 65.81/73.0/59.9/1.67; 0.75: 67.63/71.4/64.3/1.98; 1.0: 68.52/69.8/67.3/2.25; 1.25: 69.18/68.1/70.4/2.51; 1.5: 70.18/67.3/73.4/2.73; 1.75: 70.26/65.9/75.3/2.95; 2.0: 70.23/64.4/77.3/3.15; 2.25: 69.84/62.8/78.8/3.34; 2.5: 69.21/61.2/79.6/3.45; 2.75: 69.20/60.4/81.1/3.60; 3.0: 68.99/59.7/81.8/3.72
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.176, union_groups +0.102, entropy +0.115, words_per_answer +0.069

## EmoS-MELD
- cardinality (words; groups on wheels 1..5 | mean): reference: 1.31 words, groups 1.04/1.05/0.94/1.08/0.80 | 0.98; answers: 2.60 words, groups 1.62/1.59/1.48/1.62/1.41 | 1.54; construct: 2.54 words, groups 1.92/1.85/1.74/1.93/1.71 | 1.83; mbr: 2.73 words, groups 1.79/1.72/1.61/1.79/1.58 | 1.70
- group-count histogram of references, clip x wheel pooled (0..6+): 14%, 74%, 12%, 0%, 0%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 39%, 43%, 15%, 3%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 59.03/55.3/63.3/1.80; 0.75: 59.97/53.5/68.3/2.20; 1.0: 59.99/51.5/72.0/2.54; 1.25: 59.40/49.4/74.6/2.85; 1.5: 58.89/47.6/77.2/3.14; 1.75: 58.22/46.1/79.1/3.39; 2.0: 57.35/44.5/80.7/3.61; 2.25: 56.50/43.1/82.0/3.79; 2.5: 55.88/42.2/82.9/3.95; 2.75: 55.02/41.0/83.7/4.09; 3.0: 54.32/40.1/84.4/4.22
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.044, union_groups -0.194, entropy -0.186, words_per_answer -0.022

## Transfer matrix (item 17): value selected on the row set, EW-F on the column set minus label-free CONSTRUCT

beta: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (2.25) | +4.44 | +1.81 | +1.33 | -3.49 |
| MER2026-FG (2.0) | +4.04 | +2.11 | +1.72 | -2.64 |
| OV-MERD+ (1.75) | +3.52 | +1.91 | +1.75 | -1.77 |
| EmoS-MELD (1.0) | +0.01 | +0.02 | +0.00 | +0.00 |

tau: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (0.1) | +3.17 | +1.29 | -0.76 | -4.94 |
| MER2026-FG (0.25) | +2.49 | +3.08 | +0.07 | -2.46 |
| OV-MERD+ (0.35) | +1.63 | +2.77 | +0.18 | -2.30 |
| EmoS-MELD (0.45) | +0.96 | +2.81 | -0.06 | -2.24 |

k: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (2) | +3.27 | +1.09 | -0.50 | -4.80 |
| MER2026-FG (3) | +0.42 | +1.29 | -0.31 | -2.68 |
| OV-MERD+ (3) | +0.42 | +1.29 | -0.31 | -2.68 |
| EmoS-MELD (4) | -4.01 | -1.76 | -2.33 | -2.59 |

## Density signal across sets (item 18): leave-one-set-out linear prediction of reference groups per clip (mean over five wheels)

- MER2025-FG: predicted mean 1.28 vs true 2.19; per-clip R^2 -1.447
- MER2026-FG: predicted mean 1.48 vs true 1.74; per-clip R^2 -0.182
- OV-MERD+: predicted mean 1.51 vs true 1.66; per-clip R^2 -0.107
- EmoS-MELD: predicted mean 2.03 vs true 0.98; per-clip R^2 -6.578
- set-level means (reference groups; crowd groups per answer, union groups, entropy, words per answer): MER2025-FG: 2.19 | 1.39, 3.82, 0.99, 2.55; MER2026-FG: 1.74 | 1.30, 3.39, 0.84, 2.46; OV-MERD+: 1.66 | 1.41, 3.53, 0.90, 2.44; EmoS-MELD: 0.98 | 1.54, 3.97, 1.03, 2.60

## Controlled thinning of MER2025-FG references (item 15), 20 seeds: mean words / groups (mean over five wheels) per reference; emotions removed as clusters of words with the same five-wheel signature; selected beta, selected tau, gain of best beta over beta = 1

- group-level, at most 1: 2.67 words / 0.72 groups; beta 1.43; tau 0.44; gain +0.63
- group-level, at most 2: 3.80 words / 1.30 groups; beta 1.62; tau 0.31; gain +1.32
- group-level, at most 3: 4.80 words / 1.73 groups; beta 2.17; tau 0.19; gain +2.59
- group-level, at most 4: 5.54 words / 1.99 groups; beta 2.26; tau 0.11; gain +3.64
- group-level, at most 5: 5.95 words / 2.12 groups; beta 2.25; tau 0.10; gain +4.14
- group-level, at most 6: 6.14 words / 2.17 groups; beta 2.25; tau 0.10; gain +4.35
- word-level, at most 1: 1.00 words / 0.57 groups; beta 1.32; tau 0.50; gain +0.41
- word-level, at most 2: 2.00 words / 1.03 groups; beta 1.40; tau 0.39; gain +0.80
- word-level, at most 3: 2.99 words / 1.39 groups; beta 1.75; tau 0.26; gain +1.36
- word-level, at most 4: 3.94 words / 1.68 groups; beta 2.10; tau 0.24; gain +2.26
- word-level, at most 5: 4.78 words / 1.91 groups; beta 2.24; tau 0.17; gain +3.18
- word-level, at most 6: 5.41 words / 2.05 groups; beta 2.25; tau 0.12; gain +3.82

# Addendum 7, items 14, 15, 17, 18 (3B; v25_analyses.py rq3; aggregate only)

## MER2025-FG
- cardinality (words; groups on wheels 1..5 | mean): reference: 6.23 words, groups 2.21/2.21/2.04/2.44/2.04 | 2.19; answers: 2.54 words, groups 1.39/1.45/1.30/1.56/1.24 | 1.39; construct: 2.49 words, groups 1.76/1.83/1.68/2.01/1.64 | 1.78; mbr: 2.71 words, groups 1.59/1.65/1.51/1.78/1.46 | 1.60
- group-count histogram of references, clip x wheel pooled (0..6+): 2%, 23%, 40%, 27%, 8%, 1%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 42%, 41%, 14%, 3%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 59.00/76.3/48.1/1.77; 0.75: 62.78/74.8/54.1/2.16; 1.0: 65.26/73.1/58.9/2.50; 1.25: 66.97/71.3/63.2/2.88; 1.5: 67.73/69.3/66.3/3.20; 1.75: 68.26/67.7/68.8/3.46; 2.0: 69.03/66.7/71.5/3.68; 2.25: 69.19/65.2/73.7/3.89; 2.5: 69.10/63.8/75.5/4.07; 2.75: 69.07/62.7/76.9/4.24; 3.0: 68.75/61.5/78.0/4.37
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.253, union_groups +0.032, entropy +0.006, words_per_answer +0.009

## MER2026-FG
- cardinality (words; groups on wheels 1..5 | mean): reference: 5.07 words, groups 1.73/1.83/1.62/1.99/1.55 | 1.74; answers: 2.47 words, groups 1.27/1.37/1.20/1.53/1.16 | 1.31; construct: 2.26 words, groups 1.46/1.57/1.41/1.90/1.40 | 1.55; mbr: 2.58 words, groups 1.34/1.43/1.29/1.69/1.28 | 1.41
- group-count histogram of references, clip x wheel pooled (0..6+): 2%, 41%, 40%, 14%, 3%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 56%, 34%, 8%, 1%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 69.27/80.3/60.9/1.71; 0.75: 71.11/79.0/64.7/1.99; 1.0: 72.36/77.2/68.2/2.26; 1.25: 72.86/75.0/70.9/2.52; 1.5: 73.48/73.3/73.7/2.76; 1.75: 73.64/71.1/76.4/3.01; 2.0: 73.43/69.4/78.0/3.23; 2.25: 73.17/67.7/79.6/3.41; 2.5: 72.71/65.8/81.3/3.60; 2.75: 72.11/64.1/82.5/3.74; 3.0: 71.60/62.7/83.5/3.89
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.264, union_groups -0.031, entropy -0.077, words_per_answer -0.008

## OV-MERD+
- cardinality (words; groups on wheels 1..5 | mean): reference: 3.84 words, groups 1.63/1.66/1.59/1.83/1.59 | 1.66; answers: 2.47 words, groups 1.44/1.48/1.32/1.55/1.26 | 1.41; construct: 2.30 words, groups 1.72/1.77/1.56/1.86/1.51 | 1.68; mbr: 2.63 words, groups 1.61/1.63/1.46/1.70/1.40 | 1.56
- group-count histogram of references, clip x wheel pooled (0..6+): 3%, 45%, 37%, 12%, 2%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 47%, 40%, 10%, 2%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 65.06/71.9/59.5/1.72; 0.75: 66.44/70.3/63.0/2.00; 1.0: 67.65/68.5/66.9/2.30; 1.25: 68.37/66.8/70.1/2.61; 1.5: 68.59/65.3/72.4/2.84; 1.75: 68.97/64.0/74.8/3.07; 2.0: 68.36/62.1/76.2/3.29; 2.25: 67.98/60.5/77.7/3.50; 2.5: 67.61/59.3/78.8/3.67; 2.75: 67.01/57.7/79.9/3.81; 3.0: 66.90/57.1/81.0/3.95
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.191, union_groups +0.015, entropy +0.049, words_per_answer +0.061

## EmoS-MELD
- cardinality (words; groups on wheels 1..5 | mean): reference: 1.31 words, groups 1.04/1.05/0.94/1.08/0.80 | 0.98; answers: 2.62 words, groups 1.65/1.62/1.45/1.65/1.43 | 1.56; construct: 2.60 words, groups 2.02/1.92/1.71/2.02/1.75 | 1.88; mbr: 2.79 words, groups 1.85/1.75/1.56/1.84/1.58 | 1.72
- group-count histogram of references, clip x wheel pooled (0..6+): 14%, 74%, 12%, 0%, 0%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 36%, 44%, 16%, 3%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 58.92/55.0/63.5/1.83; 0.75: 59.54/52.8/68.5/2.23; 1.0: 59.51/50.7/72.2/2.60; 1.25: 59.31/49.0/75.3/2.92; 1.5: 58.46/47.0/77.5/3.23; 1.75: 57.98/45.6/79.9/3.50; 2.0: 56.77/43.7/81.1/3.73; 2.25: 55.89/42.3/82.5/3.93; 2.5: 55.14/41.1/83.8/4.12; 2.75: 54.28/40.0/84.7/4.27; 3.0: 53.38/39.0/85.0/4.39
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.033, union_groups -0.194, entropy -0.212, words_per_answer -0.034

## Transfer matrix (item 17): value selected on the row set, EW-F on the column set minus label-free CONSTRUCT

beta: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (2.25) | +3.93 | +0.80 | +0.33 | -3.60 |
| MER2026-FG (1.75) | +3.01 | +1.27 | +1.32 | -1.51 |
| OV-MERD+ (1.75) | +3.01 | +1.27 | +1.32 | -1.51 |
| EmoS-MELD (0.75) | -2.48 | -1.26 | -1.21 | +0.05 |

tau: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (0.15) | +3.31 | +0.85 | -0.63 | -3.90 |
| MER2026-FG (0.3) | +1.76 | +2.43 | -0.61 | -2.07 |
| OV-MERD+ (0.35) | +1.42 | +2.37 | -0.26 | -1.96 |
| EmoS-MELD (0.35) | +1.42 | +2.37 | -0.26 | -1.96 |

k: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (2) | +2.77 | -0.37 | -1.22 | -5.20 |
| MER2026-FG (3) | -1.23 | +0.64 | -1.42 | -2.73 |
| OV-MERD+ (2) | +2.77 | -0.37 | -1.22 | -5.20 |
| EmoS-MELD (3) | -1.23 | +0.64 | -1.42 | -2.73 |

## Density signal across sets (item 18): leave-one-set-out linear prediction of reference groups per clip (mean over five wheels)

- MER2025-FG: predicted mean 1.29 vs true 2.19; per-clip R^2 -1.468
- MER2026-FG: predicted mean 1.50 vs true 1.74; per-clip R^2 -0.198
- OV-MERD+: predicted mean 1.52 vs true 1.66; per-clip R^2 -0.116
- EmoS-MELD: predicted mean 2.06 vs true 0.98; per-clip R^2 -7.052
- set-level means (reference groups; crowd groups per answer, union groups, entropy, words per answer): MER2025-FG: 2.19 | 1.39, 4.07, 1.07, 2.54; MER2026-FG: 1.74 | 1.31, 3.59, 0.90, 2.47; OV-MERD+: 1.66 | 1.41, 3.69, 0.94, 2.46; EmoS-MELD: 0.98 | 1.56, 4.14, 1.08, 2.62

## Controlled thinning of MER2025-FG references (item 15), 20 seeds: mean words / groups (mean over five wheels) per reference; emotions removed as clusters of words with the same five-wheel signature; selected beta, selected tau, gain of best beta over beta = 1

- group-level, at most 1: 2.67 words / 0.72 groups; beta 1.11; tau 0.37; gain +0.15
- group-level, at most 2: 3.80 words / 1.30 groups; beta 1.65; tau 0.24; gain +0.75
- group-level, at most 3: 4.80 words / 1.73 groups; beta 2.00; tau 0.18; gain +1.94
- group-level, at most 4: 5.54 words / 1.99 groups; beta 2.15; tau 0.15; gain +3.08
- group-level, at most 5: 5.95 words / 2.12 groups; beta 2.25; tau 0.15; gain +3.54
- group-level, at most 6: 6.14 words / 2.17 groups; beta 2.25; tau 0.15; gain +3.81
- word-level, at most 1: 1.00 words / 0.57 groups; beta 1.01; tau 0.46; gain +0.19
- word-level, at most 2: 2.00 words / 1.03 groups; beta 1.18; tau 0.33; gain +0.23
- word-level, at most 3: 2.99 words / 1.39 groups; beta 1.65; tau 0.22; gain +0.80
- word-level, at most 4: 3.94 words / 1.68 groups; beta 1.99; tau 0.19; gain +1.76
- word-level, at most 5: 4.78 words / 1.91 groups; beta 2.02; tau 0.16; gain +2.55
- word-level, at most 6: 5.41 words / 2.05 groups; beta 2.17; tau 0.15; gain +3.12

# Addendum 7, items 14, 15, 17, 18 (MC; v25_analyses.py rq3; aggregate only)

## MER2025-FG
- cardinality (words; groups on wheels 1..5 | mean): reference: 6.23 words, groups 2.21/2.21/2.04/2.44/2.04 | 2.19; answers: 2.95 words, groups 1.24/1.25/1.35/1.61/1.30 | 1.35; construct: 2.79 words, groups 1.59/1.61/1.78/2.13/1.74 | 1.77; mbr: 3.15 words, groups 1.45/1.43/1.61/1.89/1.57 | 1.59
- group-count histogram of references, clip x wheel pooled (0..6+): 2%, 23%, 40%, 27%, 8%, 1%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 42%, 42%, 14%, 2%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 58.20/73.9/48.0/2.01; 0.75: 60.47/72.0/52.2/2.42; 1.0: 62.67/70.3/56.7/2.79; 1.25: 64.10/68.5/60.3/3.15; 1.5: 65.21/67.1/63.6/3.44; 1.75: 65.66/65.4/66.1/3.69; 2.0: 66.20/64.3/68.4/3.89; 2.25: 66.33/63.1/70.1/4.08; 2.5: 66.14/61.7/71.5/4.25; 2.75: 66.14/60.7/72.8/4.39; 3.0: 65.96/59.8/73.7/4.52
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.245, union_groups +0.106, entropy +0.094, words_per_answer +0.043

## MER2026-FG
- cardinality (words; groups on wheels 1..5 | mean): reference: 5.07 words, groups 1.73/1.83/1.62/1.99/1.55 | 1.74; answers: 2.84 words, groups 1.18/1.22/1.31/1.64/1.28 | 1.33; construct: 2.62 words, groups 1.44/1.46/1.65/2.08/1.62 | 1.65; mbr: 3.03 words, groups 1.33/1.33/1.53/1.88/1.50 | 1.51
- group-count histogram of references, clip x wheel pooled (0..6+): 2%, 41%, 40%, 14%, 3%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 48%, 39%, 11%, 1%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 67.21/76.0/60.3/2.01; 0.75: 69.05/74.7/64.3/2.30; 1.0: 69.82/72.5/67.5/2.62; 1.25: 70.46/70.8/70.3/2.91; 1.5: 70.51/68.4/73.0/3.17; 1.75: 70.68/66.7/75.5/3.42; 2.0: 70.04/64.6/76.8/3.61; 2.25: 69.15/62.2/78.2/3.82; 2.5: 68.66/60.6/79.4/3.98; 2.75: 68.04/59.2/80.2/4.11; 3.0: 67.77/58.3/81.3/4.25
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.337, union_groups +0.079, entropy +0.027, words_per_answer +0.044

## OV-MERD+
- cardinality (words; groups on wheels 1..5 | mean): reference: 3.84 words, groups 1.63/1.66/1.59/1.83/1.59 | 1.66; answers: 2.88 words, groups 1.33/1.33/1.38/1.61/1.33 | 1.40; construct: 2.64 words, groups 1.63/1.62/1.72/2.07/1.66 | 1.74; mbr: 3.05 words, groups 1.52/1.49/1.61/1.83/1.54 | 1.60
- group-count histogram of references, clip x wheel pooled (0..6+): 3%, 45%, 37%, 12%, 2%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 43%, 41%, 13%, 2%, 0%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 58.01/63.3/53.5/1.95; 0.75: 60.51/62.6/58.6/2.33; 1.0: 62.13/61.8/62.5/2.64; 1.25: 62.89/60.3/65.8/2.95; 1.5: 63.15/58.8/68.3/3.25; 1.75: 63.13/57.1/70.7/3.52; 2.0: 62.90/55.4/72.9/3.73; 2.25: 62.84/54.5/74.3/3.90; 2.5: 62.83/53.6/76.0/4.07; 2.75: 62.39/52.5/76.9/4.21; 3.0: 62.39/52.0/78.1/4.34
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.169, union_groups +0.072, entropy +0.080, words_per_answer +0.108

## EmoS-MELD
- cardinality (words; groups on wheels 1..5 | mean): reference: 1.31 words, groups 1.04/1.05/0.94/1.08/0.80 | 0.98; answers: 3.11 words, groups 1.42/1.55/1.56/1.67/1.51 | 1.54; construct: 3.09 words, groups 1.82/2.14/2.09/2.25/2.05 | 2.07; mbr: 3.36 words, groups 1.63/1.88/1.87/1.99/1.84 | 1.84
- group-count histogram of references, clip x wheel pooled (0..6+): 14%, 74%, 12%, 0%, 0%, 0%, 0%
- group-count histogram of CONSTRUCT, clip x wheel pooled (0..6+): 0%, 27%, 44%, 23%, 5%, 1%, 0%
- beta sweep (EW-F / P / R / words): 0.5: 47.00/42.7/52.3/2.14; 0.75: 48.29/41.2/58.5/2.63; 1.0: 48.54/39.5/63.1/3.09; 1.25: 48.50/38.1/67.2/3.50; 1.5: 47.93/36.5/70.1/3.86; 1.75: 47.22/35.2/72.2/4.15; 2.0: 46.55/34.0/74.0/4.39; 2.25: 45.76/33.0/75.2/4.61; 2.5: 45.18/32.2/76.2/4.76; 2.75: 44.59/31.5/76.9/4.89; 3.0: 44.20/31.0/77.6/5.01
- density signal: Spearman(crowd stat, reference groups, mean over five wheels) groups_per_answer +0.119, union_groups -0.067, entropy -0.088, words_per_answer +0.036

## Transfer matrix (item 17): value selected on the row set, EW-F on the column set minus label-free CONSTRUCT

beta: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (2.25) | +3.65 | -0.66 | +0.70 | -2.78 |
| MER2026-FG (1.75) | +2.98 | +0.87 | +1.00 | -1.32 |
| OV-MERD+ (1.5) | +2.53 | +0.70 | +1.02 | -0.61 |
| EmoS-MELD (1.0) | -0.01 | +0.01 | +0.00 | +0.00 |

tau: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (0.1) | +2.21 | -0.94 | -0.67 | -3.97 |
| MER2026-FG (0.25) | +1.31 | +0.99 | -0.49 | -3.00 |
| OV-MERD+ (0.15) | +2.07 | +0.18 | -0.33 | -3.72 |
| EmoS-MELD (0.3) | +0.71 | +0.91 | -0.86 | -2.96 |

k: | selected on | MER2025-FG | MER2026-FG | OV-MERD+ | EmoS-MELD |
|---|---|---|---|---|
| MER2025-FG (2) | +1.92 | -2.55 | -0.05 | -3.79 |
| MER2026-FG (2) | +1.92 | -2.55 | -0.05 | -3.79 |
| OV-MERD+ (2) | +1.92 | -2.55 | -0.05 | -3.79 |
| EmoS-MELD (3) | -1.83 | -3.00 | -2.05 | -3.09 |

## Density signal across sets (item 18): leave-one-set-out linear prediction of reference groups per clip (mean over five wheels)

- MER2025-FG: predicted mean 1.30 vs true 2.19; per-clip R^2 -1.413
- MER2026-FG: predicted mean 1.53 vs true 1.74; per-clip R^2 -0.141
- OV-MERD+: predicted mean 1.56 vs true 1.66; per-clip R^2 -0.124
- EmoS-MELD: predicted mean 2.05 vs true 0.98; per-clip R^2 -6.889
- set-level means (reference groups; crowd groups per answer, union groups, entropy, words per answer): MER2025-FG: 2.19 | 1.35, 3.88, 1.04, 2.95; MER2026-FG: 1.74 | 1.32, 3.60, 0.95, 2.84; OV-MERD+: 1.66 | 1.39, 3.67, 0.98, 2.88; EmoS-MELD: 0.98 | 1.54, 4.37, 1.18, 3.10

## Controlled thinning of MER2025-FG references (item 15), 20 seeds: mean words / groups (mean over five wheels) per reference; emotions removed as clusters of words with the same five-wheel signature; selected beta, selected tau, gain of best beta over beta = 1

- group-level, at most 1: 2.67 words / 0.72 groups; beta 1.24; tau 0.32; gain +0.25
- group-level, at most 2: 3.80 words / 1.30 groups; beta 1.61; tau 0.26; gain +0.85
- group-level, at most 3: 4.80 words / 1.73 groups; beta 2.04; tau 0.19; gain +1.89
- group-level, at most 4: 5.54 words / 1.99 groups; beta 2.12; tau 0.13; gain +2.83
- group-level, at most 5: 5.95 words / 2.12 groups; beta 2.25; tau 0.09; gain +3.40
- group-level, at most 6: 6.14 words / 2.17 groups; beta 2.25; tau 0.09; gain +3.59
- word-level, at most 1: 1.00 words / 0.57 groups; beta 0.96; tau 0.40; gain +0.09
- word-level, at most 2: 2.00 words / 1.03 groups; beta 1.31; tau 0.26; gain +0.26
- word-level, at most 3: 2.99 words / 1.39 groups; beta 1.61; tau 0.25; gain +0.79
- word-level, at most 4: 3.94 words / 1.68 groups; beta 2.06; tau 0.22; gain +1.71
- word-level, at most 5: 4.78 words / 1.91 groups; beta 2.16; tau 0.13; gain +2.54
- word-level, at most 6: 5.41 words / 2.05 groups; beta 2.17; tau 0.11; gain +3.03

# Addendum 7, items 19 and 20 (7B; v25_analyses.py ext; aggregate only)

A: CONSTRUCT (per-clip objective, crowd as is). B: corpus EW-F objective with the crowd as reference distribution, coordinate ascent over each clip's candidate sets (A, CONSTRUCT-beta for every beta, MBR, the sampled answers; C is not in B's menu), label-free and transductive. C: CONSTRUCT with samples weighted so that their group-count distribution (mean over the five wheels, rounded) matches the target references (oracle, diagnostic). D: B with the weights of C.

## MER2025-FG (1000 clips)
- EW-F: A 64.67 (2.36 words), B 65.86 (2.73 words), C 66.51 (2.91 words), D 66.26 (3.02 words)
- B-A +1.20 [+0.59, +1.78]; C-A +1.84 [+0.93, +2.72]; D-B +0.39 [-0.48, +1.29]; D-C -0.25 [-0.71, +0.18]
- B vs A (label-free): same set 62.8% of clips; more words 25.0%; fewer 3.3%; groups (5-wheel mean) A 1.71 -> B 1.89; word change by crowd-entropy quintile (low -> high) +0.01, +0.12, +0.14, +0.47, +1.06; menu 16.7 sets per clip

## MER2026-FG (997 clips)
- EW-F: A 72.13 (2.08 words), B 73.29 (2.37 words), C 72.78 (2.35 words), D 73.58 (2.48 words)
- B-A +1.16 [+0.52, +1.82]; C-A +0.65 [-0.10, +1.50]; D-B +0.29 [-0.41, +1.06]; D-C +0.80 [+0.26, +1.39]
- B vs A (label-free): same set 67.3% of clips; more words 21.2%; fewer 4.0%; groups (5-wheel mean) A 1.50 -> B 1.66; word change by crowd-entropy quintile (low -> high) +0.03, +0.03, +0.10, +0.27, +1.04; menu 15.4 sets per clip

## OV-MERD+ (532 clips)
- EW-F: A 68.52 (2.25 words), B 69.67 (2.50 words), C 69.37 (2.39 words), D 70.05 (2.57 words)
- B-A +1.15 [+0.40, +1.92]; C-A +0.85 [+0.11, +1.61]; D-B +0.38 [-0.27, +1.04]; D-C +0.68 [-0.03, +1.46]
- B vs A (label-free): same set 69.7% of clips; more words 18.4%; fewer 4.7%; groups (5-wheel mean) A 1.65 -> B 1.79; word change by crowd-entropy quintile (low -> high) +0.01, +0.01, +0.00, +0.32, +0.92; menu 15.4 sets per clip

## EmoS-MELD (1931 clips)
- EW-F: A 59.99 (2.54 words), B 60.57 (2.86 words), C 58.59 (2.14 words), D 59.80 (2.40 words)
- B-A +0.58 [+0.12, +1.06]; C-A -1.39 [-2.20, -0.57]; D-B -0.77 [-1.51, -0.06]; D-C +1.21 [+0.74, +1.70]
- B vs A (label-free): same set 63.6% of clips; more words 22.8%; fewer 5.3%; groups (5-wheel mean) A 1.83 -> B 1.98; word change by crowd-entropy quintile (low -> high) +0.02, +0.05, +0.09, +0.38, +1.04; menu 16.5 sets per clip

## Pooled over the four sets

- B-A: +1.02 [+0.70, +1.35]
- C-A: +0.49 [+0.08, +0.90]
- D-B: +0.07 [-0.31, +0.44]
- D-C: +0.61 [+0.34, +0.91]
- Q3 (switch method only if B - A pooled lower bound > 0 and no set below -0.5; worst set +0.58): HOLDS

# Addendum 7, items 19 and 20 (3B; v25_analyses.py ext; aggregate only)

A: CONSTRUCT (per-clip objective, crowd as is). B: corpus EW-F objective with the crowd as reference distribution, coordinate ascent over each clip's candidate sets (A, CONSTRUCT-beta for every beta, MBR, the sampled answers; C is not in B's menu), label-free and transductive. C: CONSTRUCT with samples weighted so that their group-count distribution (mean over the five wheels, rounded) matches the target references (oracle, diagnostic). D: B with the weights of C.

## MER2025-FG (1000 clips)
- EW-F: A 65.25 (2.49 words), B 66.37 (2.91 words), C 66.32 (3.07 words), D 66.45 (3.19 words)
- B-A +1.12 [+0.57, +1.72]; C-A +1.07 [+0.12, +2.04]; D-B +0.07 [-0.81, +0.98]; D-C +0.13 [-0.29, +0.56]
- B vs A (label-free): same set 56.1% of clips; more words 29.5%; fewer 6.6%; groups (5-wheel mean) A 1.78 -> B 1.99; word change by crowd-entropy quintile (low -> high) -0.04, +0.07, +0.26, +0.56, +1.25; menu 17.2 sets per clip

## MER2026-FG (997 clips)
- EW-F: A 72.37 (2.26 words), B 73.13 (2.51 words), C 71.95 (2.51 words), D 72.80 (2.65 words)
- B-A +0.76 [+0.24, +1.34]; C-A -0.41 [-1.10, +0.31]; D-B -0.33 [-1.00, +0.37]; D-C +0.85 [+0.29, +1.39]
- B vs A (label-free): same set 66.3% of clips; more words 20.3%; fewer 5.5%; groups (5-wheel mean) A 1.55 -> B 1.69; word change by crowd-entropy quintile (low -> high) -0.02, +0.05, +0.11, +0.29, +0.82; menu 16.0 sets per clip

## OV-MERD+ (532 clips)
- EW-F: A 67.65 (2.30 words), B 68.58 (2.60 words), C 67.94 (2.41 words), D 69.07 (2.64 words)
- B-A +0.92 [+0.17, +1.74]; C-A +0.29 [-0.46, +1.05]; D-B +0.50 [-0.18, +1.22]; D-C +1.13 [+0.34, +1.96]
- B vs A (label-free): same set 64.8% of clips; more words 21.1%; fewer 6.8%; groups (5-wheel mean) A 1.68 -> B 1.85; word change by crowd-entropy quintile (low -> high) -0.07, +0.00, +0.09, +0.25, +1.20; menu 15.9 sets per clip

## EmoS-MELD (1931 clips)
- EW-F: A 59.50 (2.60 words), B 60.32 (2.95 words), C 58.54 (2.15 words), D 59.80 (2.45 words)
- B-A +0.83 [+0.36, +1.29]; C-A -0.96 [-1.79, -0.08]; D-B -0.52 [-1.26, +0.22]; D-C +1.26 [+0.73, +1.79]
- B vs A (label-free): same set 59.6% of clips; more words 26.0%; fewer 7.2%; groups (5-wheel mean) A 1.88 -> B 2.05; word change by crowd-entropy quintile (low -> high) -0.02, -0.03, +0.15, +0.46, +1.19; menu 16.6 sets per clip

## Pooled over the four sets

- B-A: +0.91 [+0.62, +1.21]
- C-A: -0.00 [-0.40, +0.41]
- D-B: -0.07 [-0.43, +0.31]
- D-C: +0.84 [+0.55, +1.15]
- Q3 (switch method only if B - A pooled lower bound > 0 and no set below -0.5; worst set +0.76): HOLDS

# Addendum 7, items 19 and 20 (MC; v25_analyses.py ext; aggregate only)

A: CONSTRUCT (per-clip objective, crowd as is). B: corpus EW-F objective with the crowd as reference distribution, coordinate ascent over each clip's candidate sets (A, CONSTRUCT-beta for every beta, MBR, the sampled answers; C is not in B's menu), label-free and transductive. C: CONSTRUCT with samples weighted so that their group-count distribution (mean over the five wheels, rounded) matches the target references (oracle, diagnostic). D: B with the weights of C.

## MER2025-FG (1000 clips)
- EW-F: A 62.68 (2.79 words), B 63.96 (3.16 words), C 64.99 (3.22 words), D 65.17 (3.33 words)
- B-A +1.28 [+0.64, +1.91]; C-A +2.31 [+1.47, +3.21]; D-B +1.21 [+0.45, +2.01]; D-C +0.18 [-0.29, +0.61]
- B vs A (label-free): same set 52.4% of clips; more words 30.3%; fewer 6.4%; groups (5-wheel mean) A 1.77 -> B 1.94; word change by crowd-entropy quintile (low -> high) +0.14, +0.14, +0.24, +0.42, +0.93; menu 18.3 sets per clip

## MER2026-FG (997 clips)
- EW-F: A 69.81 (2.62 words), B 70.72 (2.91 words), C 70.30 (2.85 words), D 70.80 (2.97 words)
- B-A +0.91 [+0.34, +1.49]; C-A +0.49 [-0.26, +1.23]; D-B +0.08 [-0.54, +0.74]; D-C +0.50 [-0.01, +0.98]
- B vs A (label-free): same set 58.9% of clips; more words 24.5%; fewer 6.7%; groups (5-wheel mean) A 1.65 -> B 1.79; word change by crowd-entropy quintile (low -> high) +0.09, +0.13, +0.22, +0.31, +0.71; menu 17.5 sets per clip

## OV-MERD+ (532 clips)
- EW-F: A 62.13 (2.64 words), B 62.21 (2.96 words), C 62.58 (2.75 words), D 62.98 (2.99 words)
- B-A +0.08 [-0.69, +0.87]; C-A +0.44 [-0.23, +1.15]; D-B +0.77 [+0.07, +1.56]; D-C +0.40 [-0.26, +1.13]
- B vs A (label-free): same set 59.8% of clips; more words 24.1%; fewer 4.7%; groups (5-wheel mean) A 1.74 -> B 1.87; word change by crowd-entropy quintile (low -> high) +0.12, +0.03, +0.23, +0.23, +1.00; menu 17.8 sets per clip

## EmoS-MELD (1932 clips)
- EW-F: A 48.54 (3.09 words), B 49.08 (3.43 words), C 46.76 (2.75 words), D 47.52 (3.03 words)
- B-A +0.54 [+0.08, +1.00]; C-A -1.78 [-2.59, -1.00]; D-B -1.56 [-2.26, -0.81]; D-C +0.77 [+0.32, +1.20]
- B vs A (label-free): same set 50.4% of clips; more words 30.3%; fewer 8.5%; groups (5-wheel mean) A 2.07 -> B 2.20; word change by crowd-entropy quintile (low -> high) +0.10, +0.10, +0.17, +0.44, +0.91; menu 19.3 sets per clip

## Pooled over the four sets

- B-A: +0.70 [+0.38, +1.04]
- C-A: +0.37 [-0.01, +0.77]
- D-B: +0.13 [-0.23, +0.50]
- D-C: +0.46 [+0.20, +0.73]
- Q3 (switch method only if B - A pooled lower bound > 0 and no set below -0.5; worst set +0.08): HOLDS

