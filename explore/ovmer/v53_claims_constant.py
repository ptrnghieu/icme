"""Check of the paper's claims (aggregate only; 2026-12-23): EW-F of one constant set of words predicted for every clip. The set is built greedily with
the reference labels (40 most frequent mapped reference words, at most 6 words), so it is an upper reference for predictions that ignore the input.
Usage: python -I v53_claims_constant.py SP SPEC.json"""
import json, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC = sys.argv[1:3]; sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v25_analyses as V, v40_balance_paper as B
from p16_density import Fast
V.init(SP); ew = V.EW_
for name, ds, lab, it in [r for r in json.load(open(SPEC)) if r[0].startswith("7B/") and r[0].endswith("seed1")]:
    keys, _, _, GT = B.load(ds, lab, it); n = len(keys); fast = Fast(ew, GT); one = np.ones(n); cnt = {}
    for g in GT:
        for x in {str(y).lower() for y in g}:
            if ew.in_vocab(x): cnt[x] = cnt.get(x, 0) + 1
    pool = [x for x, _ in sorted(cnt.items(), key=lambda z: -z[1])[:40]]; cur, best = [], 0.0
    while len(cur) < 6:
        m = max((Fast.f(fast.pr([cur + [x]] * n), one), x) for x in pool if x not in cur)
        if m[0] <= best: break
        best = m[0]; cur.append(m[1])
    print(ds, "words", len(cur), "EW-F", round(best, 2), flush=True)
