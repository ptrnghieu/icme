"""Ablation of BALANCE with Gemma 4 E4B, first run (the lower blocks of the ablation table and its per-benchmark version), with the code of the other two models:
selection of one answer with the objective of BALANCE (v44), word-level and independent-group evidence and greedy search (v49). Aggregate output only (2027-01-02).
Usage: python -I v100_gemma_ablation.py SP SPEC_LIST.json NAME OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, NAME, OUT = sys.argv[1:5]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, RUN = NAME.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
from t3_score import construct_cell
from v7_addendum4 import mbr_pick
Q.DS = DS; keys, Gr, Xs, gt = Q.load(R[NAME][2], R[NAME][3]); fast = Q.Fast(Q.ew, [gt[k] for k in keys]); Y = {m: [] for m in ("balance", "clip_f", "one_answer", "mbr", "words", "independent", "greedy_search")}
for k in keys:
    S = Xs[k]; c = [[x for x in s if Q.ew.in_vocab(x)] for s in S + [Gr[k]]]; Y["one_answer"].append(c[int(np.argmax([Q.U(y, S) if y else -1. for y in c]))])
    Y["balance"].append(Q.balance(S)); Y["clip_f"].append(construct_cell(S, [], Q.G, Q.ew)); Y["mbr"].append(mbr_pick(S, Gr[k], Q.G)); Y["words"].append(Q.word_level(S)); Y["independent"].append(Q.independent(S)); Y["greedy_search"].append(Q.greedy_search(S))
n = len(keys); one = np.ones(n); e = {m: Q.Fast.f(fast.pr(y), one) for m, y in Y.items()}
res = dict(cell=NAME, n=n, ewf={m: round(float(v), 3) for m, v in e.items()}, change={m: round(float(v - e["balance"]), 3) for m, v in e.items() if m != "balance"}); json.dump(res, open(OUT, "w")); print(json.dumps(res))
