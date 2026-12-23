"""BALANCE against CLIP-F, MBR and greedy decoding on thinned references (v78 thinning, same draws): each reference keeps at most k of its distinct emotions, chosen at random (20 draws); decisions unchanged.
Aggregates only; paired 95% interval, bootstrap over clips, averaged over the draws. Usage: python -I v81_thinned_decoders.py SP SPEC.json CELL PREDS.pkl OUT.json"""
import json, pickle, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, CELL, PREDS, OUT = sys.argv[1:6]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, _ = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; V = Q.V; bc = np.bitwise_count; keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys); pred = pickle.load(open(PREDS, "rb")); NM = ["BALANCE", "CLIP-F", "MBR", "GREEDY"]
mk = lambda ys: np.array([list(Q.G.masks(y)) if y else [0] * 5 for y in ys], dtype=np.int64); assert all(len(pred[m]) == n for m in NM)
YM = np.stack([mk(pred[m]) for m in NM]); ny = np.maximum(bc(YM), 1); chk = mk([Q.balance(Xs[k]) for k in keys]); assert (chk == YM[0]).mean() > .999, (chk == YM[0]).mean()     # stored predictions belong to these clips
EMO = []
for k in keys:
    by = defaultdict(list); [by[V.sig_word(x)].append(x) for x in gt[k]]; s = sorted((x for x in by if x is not None), key=lambda t: tuple(tuple(sorted(v)) for v in t)); EMO.append(mk([by[x] for x in s]) if s else np.zeros((0, 5), dtype=np.int64))
W = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(1000)]).astype(float); rng = np.random.default_rng(7); out = dict(cell=CELL, n=n, rows={})
def score(L):
    ok = (L > 0).astype(float); it = bc(YM & L).astype(float); D = W @ ok; P = np.stack([(W @ (a * ok)) / D for a in it / ny]); C = np.stack([(W @ (a * ok)) / D for a in it / np.maximum(bc(L), 1)]); return 100 * (2 * P * C / (P + C)).mean(2), float(bc(L).mean())
ci = lambda v: [round(float(v[0]), 2), *[round(float(z), 2) for z in np.percentile(v[1:], [2.5, 97.5])]]
for k in (1, 2, 3, 4, 6, 0):
    S, g, draws = 0, [], 20 if k else 1
    for _ in range(draws):
        L = np.array([np.bitwise_or.reduce(e if not k or len(e) <= k else e[rng.permutation(len(e))[:k]], axis=0) if len(e) else np.zeros(5, dtype=np.int64) for e in EMO]); s, a = score(L); S = S + s / draws; g.append(a)
    out["rows"][str(k or "all")] = dict(groups=round(float(np.mean(g)), 3), ewf={m: round(float(S[i, 0]), 2) for i, m in enumerate(NM)}, minus={m: ci(S[0] - S[i]) for i, m in enumerate(NM) if i})
out["groups_pred"] = {m: round(float(bc(YM[i]).mean()), 3) for i, m in enumerate(NM)}; out["groups_answer"] = round(float(np.mean([bc(mk([s for s in Xs[k] if s])).mean() for k in keys if any(Xs[k])])), 3); json.dump(out, open(OUT, "w")); print(CELL, out["groups_pred"], out["groups_answer"]); [print("  k=%-3s groups %.2f"%(k, r["groups"]), r["minus"]) for k, r in out["rows"].items()]
