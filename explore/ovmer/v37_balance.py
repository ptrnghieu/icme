import sys, json
sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.path.insert(0, "/tmp/claude-0/s/963531029021/scratchpad/a18")
sys.argv = sys.argv[:1] + ["/tmp/claude-0/s/963531029021/scratchpad", "/dev/null"]
import clipadapt as CA
import numpy as np
import v25_analyses as V, v31_corpus_construct as CCm
from t3_score import construct_cell
CA.init(CA.SP)
for tag in ("O7r2",):
    for ds in CA.SRC:
        keys, Xs, GT = CA.load(ds, tag)
        SP_, SR_, SM_ = np.zeros(5), np.zeros(5), np.zeros(5)
        for k in keys:
            S = Xs[k]; refs, cands, cm = CCm.clip_struct(S); C = construct_cell(S, [], V.G_, V.EW_)
            cm.update({x: V.G_.mask(x) for x in C if x not in cm})
            P, R, M = CCm.stats(refs, CCm.masks_of([x for x in C if x in cm], cm)); SP_ += P; SR_ += R; SM_ += M
        p, r = SP_ / SM_, SR_ / SM_
        print(tag, ds, "n", len(keys), "Mbar_w", np.round(SM_ / len(keys), 3).tolist(), "plug-in P/R per wheel", np.round(p, 3).tolist(), np.round(r, 3).tolist(),
              "(P/R)^2", np.round((p / r) ** 2, 2).tolist(), "P+R min", round(float((p + r).min()), 3), flush=True)
