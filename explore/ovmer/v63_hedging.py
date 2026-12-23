"""Two questions of simulated reviewers (2026-12-23), first sampling run; aggregate output only.
 (a) mixed feelings or hedging: pairs of groups (same wheel) inside a prediction of BALANCE or MBR: how often one sampled answer names both, and whether the reference
     contains both, one or none of them; Spearman correlation between predicted and reference size (groups, mean over wheels).
 (b) chance level of agreement: Jaccard similarity of answers to different clips, on words and on groups pooled over the wheels; AUROC of group support in the clip
     against a prior that ignores the clip (share of all answers that name the group); units = distinct groups named for a clip and wheel.
Usage: python -I v63_hedging.py CELL_INDEX SPEC.json OUT.json"""
import json, os, pickle, sys
from collections import Counter
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC, OUT = sys.argv[2:4]; tag = os.path.basename(SPEC)[:-5]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS


def rankdata(x):  # average ranks
    x = np.asarray(x, float); u, inv, c = np.unique(x, return_inverse=True, return_counts=True); e = np.cumsum(c); return ((e - c + 1 + e) / 2)[inv]


def spearmanr(x, y): return (np.corrcoef(rankdata(x), rankdata(y))[0, 1],)


V.init(SP); ew = V.EW_; name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys); pred = pickle.load(open(f"{SP}/claims/preds_{idx}_{tag}.pkl", "rb")); memo = {}
def g(ys, w):
    o = set()
    for x in ys:
        if (x, w) not in memo: memo[x, w] = frozenset(ew.groups([x], w, "level1"))
        o |= memo[x, w]
    return o
A = [[[g(s, w) for w in WHEELS] for s in Xs[k]] for k in keys]; R = [[g(y, w) for w in WHEELS] for y in GT]; o = dict(name=name)
for m in ("BALANCE", "MBR", "CLIP-F"):
    Q = [[g(y or [], w) for w in WHEELS] for y in pred[m]]; c = Counter(); co = []
    for i in range(n):
        for w in range(5):
            q = sorted(Q[i][w]); r = R[i][w]
            if len(q) < 2 or not r: continue
            for a in range(len(q)):
                for b in range(a + 1, len(q)):
                    k = sum(q[a] in s[w] and q[b] in s[w] for s in A[i]); u = sum(q[a] in s[w] or q[b] in s[w] for s in A[i]); h = (q[a] in r) + (q[b] in r); c["pairs"] += 1; c[f"ref{h}"] += 1; c["together"] += k >= 1; c["together2"] += k >= 2; c[("t" if k >= 2 else "f") + f"ref{h}"] += 1; co.append(k / max(u, 1))
    N = c["pairs"]; t = sum(c[f"tref{h}"] for h in range(3)); f = N - t
    o[m] = dict(pairs_per_clip=round(N / n / 5, 2), named_together=round(100 * c["together"] / N, 1), named_together_twice=round(100 * c["together2"] / N, 1), share_naming_both=round(100 * float(np.mean(co)), 1), ref_both=round(100 * c["ref2"] / N, 1), ref_one=round(100 * c["ref1"] / N, 1), ref_none=round(100 * c["ref0"] / N, 1),
                ref_both_if_together_twice=round(100 * c["tref2"] / max(t, 1), 1), ref_both_if_not=round(100 * c["fref2"] / max(f, 1), 1))
    size = lambda G: np.array([np.mean([len(x) for x in z]) for z in G]); o[m]["rho_size"] = round(float(spearmanr(size(Q), size(R))[0]), 3)
rng = np.random.default_rng(3); perm = rng.permutation(n); jw, jg, sw, sg = [], [], [], []
for i in range(n):
    j = perm[i] if perm[i] != i else (i + 1) % n
    for (P, S) in (((i, j), (jw, jg)), ((i, i), (sw, sg))):
        for a, b in [(int(a), int(b)) for a, b in rng.integers(0, 16, (12, 2)) if P[0] != P[1] or a != b]:
            if a >= len(Xs[keys[P[0]]]) or b >= len(Xs[keys[P[1]]]): continue
            x, y = set(Xs[keys[P[0]]][a]), set(Xs[keys[P[1]]][b]); u = {(w, z) for w in range(5) for z in A[P[0]][a][w]}; v = {(w, z) for w in range(5) for z in A[P[1]][b][w]}
            if x | y: S[0].append(len(x & y) / len(x | y))
            if u | v: S[1].append(len(u & v) / len(u | v))
o["jaccard"] = dict(words_same=round(100 * float(np.mean(sw)), 1), words_other=round(100 * float(np.mean(jw)), 1), groups_same=round(100 * float(np.mean(sg)), 1), groups_other=round(100 * float(np.mean(jg)), 1))
prior = Counter((w, z) for a in A for s in a for w in range(5) for z in s[w]); lab_, sup, pri = [], [], []
for i in range(n):
    for w in range(5):
        if not R[i][w]: continue
        c = Counter(z for s in A[i] for z in s[w])
        for z, k in c.items(): lab_.append(z in R[i][w]); sup.append(k); pri.append(prior[w, z])
def auc(y, s): y = np.array(y); r = rankdata(s); p = y.sum(); return round(float((r[y].sum() - p * (p + 1) / 2) / (p * (len(y) - p))), 3)
o["auroc"] = dict(clip=auc(lab_, sup), prior=auc(lab_, pri)); json.dump(o, open(OUT, "w"), indent=0); print(name); [print("  ", k, v) for k, v in o.items() if isinstance(v, dict)]
