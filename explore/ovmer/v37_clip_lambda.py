import sys
sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.path.insert(0, "/tmp/claude-0/s/963531029021/scratchpad/a18")
sys.argv = sys.argv[:1] + ["/tmp/claude-0/s/963531029021/scratchpad", "/dev/null"]
import clipadapt as CA
import numpy as np
import v25_analyses as V, v31_corpus_construct as CCm
from t3_score import construct_cell
CA.init(CA.SP)
for ds in CA.SRC:
    keys, Xs, GT = CA.load(ds, "O7r2"); lam, ent, pr = [], [], []
    for k in keys:
        S = Xs[k]; refs, cands, cm = CCm.clip_struct(S); C = construct_cell(S, [], V.G_, V.EW_); cm.update({x: V.G_.mask(x) for x in C if x not in cm})
        P, R, M = CCm.stats(refs, CCm.masks_of([x for x in C if x in cm], cm)); ok = M > 0
        p, r = (P[ok] / M[ok]).mean(), (R[ok] / M[ok]).mean()
        if r > 0:
            lam.append((p / r) ** 2); ent.append(V.entropy1([s for s in S if s])); pr.append((p, r))
    lam, ent = np.array(lam), np.array(ent); q = np.quantile(ent, [0.2, 0.4, 0.6, 0.8]); b = np.searchsorted(q, ent)
    print(ds, "clip lambda_i median %.2f (q10 %.2f, q90 %.2f)" % tuple(np.quantile(lam, [0.5, 0.1, 0.9])),
          "| median lambda_i by entropy quintile", [round(float(np.median(lam[b == i])), 2) for i in range(5)],
          "| mean P_i, R_i by quintile", [tuple(round(float(np.mean([pr[j][t] for j in np.where(b == i)[0]])), 2) for t in (0, 1)) for i in range(5)], flush=True)
