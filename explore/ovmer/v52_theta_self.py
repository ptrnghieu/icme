"""Nearest label-free prior found in the novelty check (Kotte, arXiv 2612.13423, 8 Dec 2026): theta_self, one threshold per benchmark on the share of
sampled answers that name a candidate, chosen without labels as the cut that maximizes S(theta) / (P(theta) + G), G = sum of all shares (their Eq. 2).
Exploratory, not preregistered; aggregate output only. Applied to OV-MER in two ways:
 WORD   candidates = words, share = answers that contain the word (the rule as published).
 GROUP  candidates = one word per five-wheel signature, share = support of its groups averaged over wheels (as Group majority in the paper).
Also the best threshold per set chosen with the references (upper bound of any single cut of this kind). An empty prediction falls back to the
best-supported word, as in Group majority. BALANCE recomputed as in v49. Paired 95% CI: joint clip bootstrap over sampling runs, 2,000, seed 7.
Usage: python -I v52_theta_self.py SP SPEC.json OUT.json DATASET"""
import json, sys, time
from collections import Counter
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, OUT, DS = sys.argv[1:5]; sys.argv = ["v49", SP, SPEC, "-", "/dev/null", "7B", DS]
import v49_checklist_balance as Q  # noqa: E402
from v23_baselines import support  # noqa: E402
ew, gw = Q.ew, Q.gw


def words(S):
    c = Counter(x for s in S for x in set(s)); return sorted([(v / len(S), x) for x, v in c.items() if ew.in_vocab(x)], key=lambda z: (-z[0], z[1]))


def groups(S):
    sup, ne = support(S, gw); reps = Q.dedupe(Q.ranked(S)) if ne else []; out = []
    for x in reps:
        v = [max(sup[w][g] for g in gw(x)[w]) for w in range(5) if gw(x)[w]]
        if v:
            out.append((float(np.mean(v)), x))
    return sorted(out, key=lambda z: (-z[0], z[1]))


cut = lambda C, t: [[x for f, x in c if f >= t - 1e-9] or [x for _, x in c[:1]] for c in C]  # noqa: E731


def theta_self(C):
    f = np.sort(np.array([a for c in C for a, _ in c]))[::-1]; G = f.sum(); v = np.unique(f)[::-1]; S = np.array([f[f >= t - 1e-9].sum() for t in v]); P = np.array([(f >= t - 1e-9).sum() for t in v])
    return float(v[int(np.argmax(S / (P + G)))])


res = {}; spec = json.load(open(SPEC))
for BB in ("7B", "MC", "3B"):
    if not any(r[0].startswith(f"{BB}/{DS}/") for r in spec): continue
    t0 = time.time(); L = [Q.load(r[2], r[3]) for r in spec if r[0].startswith(f"{BB}/{DS}/")]; common = sorted(set.intersection(*[set(l[0]) for l in L])); n = len(common); GT = [L[0][3][k] for k in common]
    fast = Q.Fast(ew, GT); one = np.ones(n); F = Q.Fast.f; rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]; per = []
    for keys, Gr, Xs, _ in L:
        S_ = [Xs[k] for k in common]; W, H = [words(S) for S in S_], [groups(S) for S in S_]; tw, tg = theta_self(W), theta_self(H); P = {"BALANCE": [Q.balance(S) for S in S_], "WORD": cut(W, tw), "GROUP": cut(H, tg)}
        g = np.arange(0.05, 0.96, 0.05); bw = max((F(fast.pr(cut(W, t)), one), t) for t in g); bg = max((F(fast.pr(cut(H, t)), one), t) for t in g); PR = {m: fast.pr(v) for m, v in P.items()}
        per.append(dict(theta=[tw, tg], ewf={m: F(PR[m], one) for m in P}, words={m: float(np.mean([len(y) for y in v])) for m, v in P.items()}, best_word=bw, best_group=bg, BS={m: np.array([F(PR[m], w) for w in BW]) for m in P}))
    a = lambda f: float(np.mean([f(p) for p in per]))  # noqa: E731
    res[BB] = dict(n=n, runs=len(per), theta=np.mean([p["theta"] for p in per], 0).tolist(), ewf={m: a(lambda p: p["ewf"][m]) for m in P}, words={m: a(lambda p: p["words"][m]) for m in P}, best_word=[a(lambda p: p["best_word"][0]), a(lambda p: p["best_word"][1])], best_group=[a(lambda p: p["best_group"][0]), a(lambda p: p["best_group"][1])],
                   ci={m: [a(lambda p: p["ewf"]["BALANCE"] - p["ewf"][m]), *map(float, np.percentile(np.mean([p["BS"]["BALANCE"] - p["BS"][m] for p in per], 0), [2.5, 97.5]))] for m in ("WORD", "GROUP")})
    r = res[BB]; print(DS, BB, "theta w/g %.2f/%.2f" % tuple(r["theta"]), {m: round(v, 2) for m, v in r["ewf"].items()}, "words", {m: round(v, 2) for m, v in r["words"].items()}, "best cut word %.2f@%.2f group %.2f@%.2f" % (*r["best_word"], *r["best_group"]), "BAL-", {m: [round(x, 2) for x in v] for m, v in r["ci"].items()}, f"{time.time() - t0:.0f}s", flush=True); json.dump(res, open(OUT, "w"), indent=1)
