import json, sys
sys.path.insert(0, "/tmp/claude-0/s/963531029021/scratchpad/a17"); sys.argv = ["x", "/tmp/claude-0/s/963531029021/scratchpad", "/dev/null"]
import adaptive as A
from multiprocessing import Pool
import numpy as np
from p16_density import Fast
R = json.load(open("/tmp/claude-0/s/963531029021/scratchpad/a18/clipadapt.json")); A.V.init(A.SP)
for tag in ("O7r2", "O7r3"):
    for ds in A.SRC:
        keys, Xs, GT = A.load(ds, tag)
        with Pool(4, initializer=A._init, initargs=(A.SP, GT)) as P:
            preds = P.map(A._grid_one, [Xs[k] for k in keys], chunksize=8)
        fast = Fast(A.V.EW_, GT); one = np.ones(len(keys))
        cur = np.array([Fast.f(fast.pr([p[j] for p in preds]), one) for j in range(len(A.GRID))])
        w = np.array([np.mean([len(p[j]) for p in preds]) for j in range(len(A.GRID))])
        r = R[f"{tag}/{ds}"]; out = []
        for m in ("V1", "V2"):
            tw = r[m]["words"]; k = min(max(int(np.searchsorted(w, tw)), 1), len(w) - 1); t = (tw - w[k - 1]) / (w[k] - w[k - 1])
            b = A.GRID[k - 1] + t * (A.GRID[k] - A.GRID[k - 1]); e = cur[k - 1] + t * (cur[k] - cur[k - 1])
            out.append(f"{m} {r[m]['ew']:.2f} vs CONSTRUCT-beta@{b:.2f} {e:.2f} -> {r[m]['ew'] - e:+.2f}")
        print(tag, ds, " | ".join(out), flush=True)
