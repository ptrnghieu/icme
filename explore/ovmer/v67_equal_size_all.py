"""Follow-up checks after the simulated reviews (2026-12-23), first sampling run; aggregate output only. For one cell:
 (a) BALANCE (rate 1) minus Agent-MER(k), Top-k(k), MultiMER(tau), Clip-F(beta) at equal size, size = words or groups per wheel, linear interpolation along the
     curve of the rule inside every bootstrap resample; a value outside the range of the curve is flagged (out = share of resamples).
 (b) the variant "one sampled answer as output, objective p + r" (candidates: 16 answers and the greedy answer, as MBR) minus BALANCE.
 (c) Top-k and majority voting when words outside the official mapping are removed before counting.
 (d) coverage of the reference by the 16 answers of the clip and by those of another clip (random derangement), words and groups per wheel.
Usage: python -I v67_equal_size_all.py CELL_INDEX SPEC.json OUT.json"""
import json, os, pickle, sys
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"; idx = int(sys.argv[1]); SPEC, OUT = sys.argv[2:4]; tag = os.path.basename(SPEC)[:-5]
sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import numpy as np
import v40_balance_paper as B, v25_analyses as V
from ew_metric import WHEELS
from p13_mbr import parse
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule
from p16_density import Fast, construct_beta
from v7_addendum4 import kofn, TAUS

V.init(SP); ew = V.EW_; NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py"); name, ds, lab, it = json.load(open(SPEC))[idx]; keys, X, Xs, GT = B.load(ds, lab, it); n = len(keys); F = Fast(ew, GT)
pred = pickle.load(open(f"{SP}/claims/preds_{idx}_{tag}.pkl", "rb")); S_ = [Xs[k] for k in keys]; memo = {}
def g(ys, w):
    o = set()
    for x in ys:
        if (x, w) not in memo: memo[x, w] = frozenset(ew.groups([x], w, "level1"))
        o |= memo[x, w]
    return o
def rank(S, only=None):
    c = {}
    for s in S:
        for x in set(s):
            if only is None or only(x): c[x] = c.get(x, 0) + 1
    return [x for x, _ in sorted(c.items(), key=lambda z: (-z[1], z[0]))], c
rk = [rank(S)[0] for S in S_]; SN = [[[y for y in (mm_normalize(x, NM) for x in s) if y] for s in S] for S in S_]
curves = {"KOFN": [[kofn(S, k) for S in S_] for k in range(1, 17)], "TOPK": [[r[:k] for r in rk] for k in range(1, 9)], "MULTIMER": [[multimer_rule(s, t) for s in SN] for t in TAUS], "CLIPF": [[construct_beta(S, [], ew, F, b, n_cand=12, kmax=6) for S in S_] for b in (.8, 1., 1.25, 1.5, 1.75, 2.)]}
sel = []
for k in keys:  # (b)
    S = Xs[k]; refs = [V.G_.masks(s) for s in S]; C = [[x for x in s if ew.in_vocab(x)] for s in list(S) + [parse(X[k].get("greedy") or "")]]; sc = [float(np.sum(sum(B.CCm.stats(refs, V.G_.masks(y))[:2]))) if y else -1. for y in C]; sel.append(C[int(np.argmax(sc))])
med = [int(round(np.median([len(s) for s in S if s]))) if any(S) else 1 for S in S_]; topm, votem = [], []
for S, k in zip(S_, med):  # (c)
    r, c = rank(S, ew.in_vocab); topm.append(r[:k]); votem.append(([x for x in r if c[x] >= len(S) / 2] or r[:1])[:6])
R = [[g(y, w) for w in WHEELS] for y in GT]; ok = np.array([[bool(r) for r in x] for x in R]); rng = np.random.default_rng(7); W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)] + [np.ones(n)]).astype(float); D = W @ ok
def ev(P):
    Q = [[g(y or [], w) for w in WHEELS] for y in P]; p = np.array([[len(q & r) / len(q) if q else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)]); r_ = np.array([[len(q & r) / len(r) if r else 0. for q, r in zip(a, b)] for a, b in zip(Q, R)])
    a, b = (W @ (p * ok)) / D, (W @ (r_ * ok)) / D; return 100 * (2 * a * b / np.maximum(a + b, 1e-12)).mean(1), W @ np.array([len(y or []) for y in P]) / n, W @ np.array([np.mean([len(q) for q in z]) for z in Q]) / n
c3 = lambda v: [round(float(v[-1]), 2), *[round(float(x), 2) for x in np.percentile(v[:-1], [2.5, 97.5])]]; bal = ev(pred["BALANCE"]); out = dict(name=name, n=n, balance=dict(ewf=round(float(bal[0][-1]), 2), words=round(float(bal[1][-1]), 2), groups=round(float(bal[2][-1]), 2)), equal={})
for m, L in curves.items():
    E = [ev(P) for P in L]; out["equal"][m] = {}
    for nm, ix in (("words", 1), ("groups", 2)):
        d, bad = [], 0
        for i in range(len(W)):
            o = np.argsort([e[ix][i] for e in E], kind="stable"); xs = [E[j][ix][i] for j in o]; ys = [E[j][0][i] for j in o]; bad += not xs[0] <= bal[ix][i] <= xs[-1]; d.append(bal[0][i] - np.interp(bal[ix][i], xs, ys))
        out["equal"][m][nm] = dict(diff=c3(np.array(d)), out=round(bad / len(W), 3), range=[round(float(min(e[ix][-1] for e in E)), 2), round(float(max(e[ix][-1] for e in E)), 2)])
s = ev(sel); out["select"] = dict(ewf=round(float(s[0][-1]), 2), balance_minus=c3(bal[0] - s[0])); out["mapped"] = {k: dict(ewf=round(float(ev(P)[0][-1]), 2), ewf_all=round(float(ev(Q)[0][-1]), 2)) for k, P, Q in (("TOPK", topm, pred["TOPK"]), ("VOTE", votem, pred["VOTE"]))}
u = [x for S in S_ for s in S for x in s]; out["unmapped_share"] = round(100 * float(np.mean([not ew.in_vocab(x) for x in u])), 1)
pm = np.random.default_rng(3).permutation(n); pm = np.array([j if j != i else (i + 1) % n for i, j in enumerate(pm)]); cov = {}
for nm, ix in (("own", np.arange(n)), ("other", pm)):
    lw, lg = [], []
    for i, j in enumerate(ix):
        U = {x for s in S_[j] for x in s}; q = {x.lower().strip() for x in GT[i]}; lw.append(len(U & q) / max(len(q), 1)); z = [len(g(U, w) & R[i][a]) / len(R[i][a]) for a, w in enumerate(WHEELS) if R[i][a]]; lg += [np.mean(z)] if z else []
    cov[nm] = dict(words=round(100 * float(np.mean(lw)), 1), groups=round(100 * float(np.mean(lg)), 1))
out["coverage"] = cov; json.dump(out, open(OUT, "w"), indent=0); print(name, json.dumps({k: v for k, v in out.items() if k != "name"}), flush=True)
