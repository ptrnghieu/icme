"""Annotation density on fixed clips: EmoS-MELD references that keep the emotions chosen by at least one, two (paper) or all three annotators (2026-12-23; test proposed by a
simulated reviewer). Same clips, answers and language; only the vote threshold changes. Aggregate output only.
Usage: python -I v62_votes.py CELL_INDEX SPEC.json EMOS_DIR OUT.json"""
import json, os, pickle, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC, EMOS, OUT = sys.argv[2:5]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np, pandas as pd
from multiprocessing import Pool
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS

def main():
    V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys); pk = f"{SP}/acl_review/clip/lam_{idx}.pkl"
    if os.path.exists(pk): res = pickle.load(open(pk, "rb"))
    else:
        with Pool(2, initializer=B.init) as P: res = P.map(B.enum, [Xs[k] for k in keys], chunksize=8)
        pickle.dump(res, open(pk, "wb"))
    d = pd.concat([pd.read_excel(f"{EMOS}/datasets/data-final/English/goemotion/goemotion_soft_labels_{s}.xlsx") for s in ("first3000", "last2000")], ignore_index=True); cols = [c for c in d.columns if c.startswith("goemotion_prob_") and c.split("_")[-1] not in ("neutral", "unsure")]
    vote = {f"meld:{int(r['Dialogue_ID'])}_{int(r['Utterance_ID'])}": {c.replace("goemotion_prob_", ""): float(r[c] or 0) for c in cols} for _, r in d.iterrows()}
    memo = {}
    def g(ys, w):
        o = set()
        for x in ys:
            if (x, w) not in memo: memo[x, w] = frozenset(ew.groups([x], w, "level1"))
            o |= memo[x, w]
        return o
    Ys = {"CLIP-F": [r[0] for r in res], **{lam: [r[1][lam] for r in res] for lam in B.LAMS}}; Q = {m: [[g(y, w) for w in WHEELS] for y in Y] for m, Y in Ys.items()}
    rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(1000)] + [np.ones(n)]).astype(float); out = dict(name=name, n=n)
    for lab_, th in (("one", .3), ("two", .5), ("three", .9)):
        gt = [[e for e, v in vote[k].items() if v >= th] for k in keys]; R = [[g(y, w) for w in WHEELS] for y in gt]; ok = np.array([[bool(r) for r in x] for x in R]); E = {}
        if lab_ == "two": assert sum(sorted(a) != sorted(b) for a, b in zip(gt, GT)) == 0, "the two-vote references differ from the paper"
        for m in Ys:
            p = np.array([[len(q & r) / len(q) if q else 0. for q, r in zip(a, b)] for a, b in zip(Q[m], R)]); r_ = np.array([[len(q & r) / len(r) if r else 0. for q, r in zip(a, b)] for a, b in zip(Q[m], R)]); D = W @ ok
            a, b = (W @ (p * ok)) / D, (W @ (r_ * ok)) / D; E[m] = 100 * (2 * a * b / (a + b)).mean(1)
        c = lambda v: [round(float(v[-1]), 2), *[round(float(x), 2) for x in np.percentile(v[:-1], [2.5, 97.5])]]; best = max(B.LAMS, key=lambda l: E[l][-1])
        out[lab_] = dict(clips=int(ok.any(1).sum()), words=round(float(np.mean([len(x) for x in gt if x])), 2), groups=round(float(np.mean([[len(r) for r in x if r] and np.mean([len(r) for r in x if r]) for x in R if any(x)])), 2), ewf1=c(E[1.0])[0], best=best,
                         gain_best=c(E[best] - E[1.0]), change={str(l): c(E[l] - E[1.0]) for l in (0.8, 1.25, 1.5, 2.0)}, minus_clipf=c(E[1.0] - E["CLIP-F"]))
    json.dump(out, open(OUT, "w"), indent=0); print(name); [print("  ", k, v) for k, v in out.items() if isinstance(v, dict)]

if __name__ == "__main__": main()
