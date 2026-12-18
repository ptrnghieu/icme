import sys, json
sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.path.insert(0, sys.argv[3])
from collections import defaultdict
import numpy as np
import v25_analyses as V
from sp import gsupports
sp, bb = sys.argv[1], sys.argv[2]
V.init(sp); a4 = json.load(open(f"{sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{sp}/spec_v20b.json"))
R = {}
for ds in V.SETS:
    keys, X, Xs, GT = V.load_any(bb, ds, sp, spec_mc, a4)
    cp, rp = defaultdict(float), defaultdict(float)
    for q, g in zip(keys, GT):
        for w in V.WHEELS:
            for k, v in gsupports(Xs[q], w).items(): cp[(w, k)] += v / len(keys)
            for k in V.EW_.groups(g, w): rp[(w, k)] += 1 / len(keys)
    U = sorted(set(cp) | set(rp)); c = np.array([cp[u] for u in U]); r = np.array([rp[u] for u in U])
    rk = lambda a: np.argsort(np.argsort(a))
    R[ds] = (c, r, U)
    print(ds, "units", len(U), "pearson %.2f spearman %.2f" % (np.corrcoef(c, r)[0, 1], np.corrcoef(rk(c), rk(r))[0, 1]),
          "crowd/ref mass %.2f" % (c.sum() / r.sum()), flush=True)
# is the over/under-saying pattern stable across sets? correlate log ratio between sets on shared units
ds = list(R); lr = {}
for d in ds:
    c, r, U = R[d]; lr[d] = {u: np.log((ci + .01) / (ri + .01)) for u, ci, ri in zip(U, c, r) if ci + ri > 0.02}
for i in range(4):
    for j in range(i + 1, 4):
        s = sorted(set(lr[ds[i]]) & set(lr[ds[j]]))
        print(ds[i], ds[j], "log(crowd/ref) correlation %.2f (n %d)" % (np.corrcoef([lr[ds[i]][u] for u in s], [lr[ds[j]][u] for u in s])[0, 1], len(s)))
