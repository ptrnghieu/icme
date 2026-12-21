"""Plug-in rate lambda_CC = mean_w (p_w/r_w)^2 at the CC-full fixed point, crowd as reference, run 1 (descriptive; aggregate only). Usage: python -I v45_lambda_cc.py SP SPEC.json DATASET"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, DS = sys.argv[1:4]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B
import v25_analyses as V
import v31_corpus_construct as CC
V.init(SP)
r = [r for r in json.load(open(SPEC)) if r[0] == f"7B/{DS}/seed1"][0]
keys, X, Xs, GT = B.load(DS, r[2], r[3])
A, ST, CL = CC.run_set(keys, Xs)
dec, _ = CC.cc_full(A, ST, CL)
tot = np.zeros((3, 5))
for d, (refs, cands, cm) in zip(dec, CL):
    st = CC.stats(refs, CC.masks_of([x for x in d if x in cm], cm)); tot += np.array(st)
p, rr = tot[0] / tot[2], tot[1] / tot[2]
print(DS, "lambda_cc %.2f" % np.mean((p / rr) ** 2), "p %.3f r %.3f" % (p.mean(), rr.mean()))
