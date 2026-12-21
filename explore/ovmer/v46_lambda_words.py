"""BALANCE EW-F and words per prediction over the lambda grid, Omni-7B run 1 (descriptive; aggregate only). Usage: python -I v46_lambda_words.py SP SPEC.json (SPEC = a20/spec.json)"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC = sys.argv[1:3]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B
import v25_analyses as V
from p16_density import Fast
V.init(SP); out = {}
for r in json.load(open(SPEC)):
    if not (r[0].startswith("7B/") and r[0].endswith("seed1")): continue
    keys, X, Xs, GT = B.load(r[1], r[2], r[3]); n = len(keys)
    with Pool(4, initializer=B.init) as P:
        res = P.map(B.enum, [Xs[k] for k in keys], chunksize=8)
    fast = Fast(V.EW_, GT); one = np.ones(n)
    row = {}
    for l in B.LAMS:
        Y = [x[1][l] for x in res]; row[str(l)] = (Fast.f(fast.pr(Y), one), float(np.mean([len(y) for y in Y])))
    out[r[1]] = row; print(r[1], {k: (round(a, 2), round(w, 2)) for k, (a, w) in row.items()}, flush=True)
json.dump(out, open(SP + "/a22/lamwords.json", "w"), indent=1)
