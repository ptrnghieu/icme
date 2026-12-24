"""Brute-force test of Propositions 1 and 2 (2026-12-24). Every joint choice of candidate sets is enumerated, so "best" is exact. Two families of problems:
 free  : arbitrary p, r in (0, 1];  sets : p and r computed from real sampled answers (groups of one wheel), as in the paper.
Checked: P1 (condition => global maximum; maximum => condition up to 2/(n(x+y))), P2a (bound), P2b (share g), the order of the guarantees, and the
assumption-free form of P2a: for ANY references and ANY two predictions, F' - F <= (A' - A) + (P - R)^2 / (2 (P + R)), A = (P + R) / 2.
Usage: python -I v86_rate_argument_math.py"""
import itertools
import numpy as np
rng = np.random.default_rng(3); F = lambda x, y: np.where(x + y > 0, 2 * x * y / np.maximum(x + y, 1e-300), 0.); g = lambda l, k: k * (1 + l ** .5) ** 2 / ((1 + k) * (l + k))  # noqa: E731
def free(n, K): return [(rng.uniform(.02, 1, K), rng.uniform(.02, 1, K)) for _ in range(n)]
def sets(n, K):
    o = []; U = int(rng.integers(4, 8)); w = rng.dirichlet(np.ones(U) * .6)
    for _ in range(n):
        q = rng.dirichlet(w * 6 + .05); L = [set(rng.choice(U, size=min(U, int(rng.integers(1, 4))), replace=False, p=(q + 1e-9) / (q + 1e-9).sum())) for _ in range(16)]
        C = [set(c) for r in range(1, 4) for c in itertools.combinations(range(U), r)]; C = [C[i] for i in rng.choice(len(C), size=min(K, len(C)), replace=False)]
        o.append((np.array([np.mean([len(c & l) / len(c) for l in L]) for c in C]), np.array([np.mean([len(c & l) / len(l) for l in L]) for c in C])))
    return o
bad = dict(P1=0, P1conv=0, P2a=0, P2b=0, any=0); cnt = dict(P1=0, all=0); tight = 9.
for fam in (free, sets):
    for _ in range(6000):
        n, K = int(rng.integers(1, 5)), int(rng.integers(2, 7)); D = fam(n, K); K = min(len(d[0]) for d in D); ch = np.array(list(itertools.product(range(K), repeat=n)))
        P = np.mean([D[i][0][ch[:, i]] for i in range(n)], 0); R = np.mean([D[i][1][ch[:, i]] for i in range(n)], 0); J = F(P, R); b = int(J.argmax()); cnt["all"] += 1
        # P1: any joint choice that satisfies the condition at its own averages is a global maximum
        for j in rng.integers(0, len(ch), 6).tolist() + [b]:
            if P[j] <= 0 or R[j] <= 0: continue
            l = (P[j] / R[j]) ** 2
            if all((D[i][0] + l * D[i][1]).max() <= D[i][0][ch[j, i]] + l * D[i][1][ch[j, i]] + 1e-12 for i in range(n)): cnt["P1"] += 1; bad["P1"] += J[j] < J[b] - 1e-10
        p, r = P[b], R[b]; a_, b_ = 2 * r * r / (p + r) ** 2, 2 * p * p / (p + r) ** 2
        for i in range(n):
            v = a_ * D[i][0] + b_ * D[i][1]; m = int(v.argmax()); dl = v[m] - v[ch[b, i]]; x, y = p + (D[i][0][m] - D[i][0][ch[b, i]]) / n, r + (D[i][1][m] - D[i][1][ch[b, i]]) / n; bad["P1conv"] += dl > 2 / (n * (x + y)) + 1e-10
        for l in (1., .5, .8, 1.25, 2., 3.):
            j = [int((D[i][0] + l * D[i][1]).argmax()) for i in range(n)]; p, r = np.mean([D[i][0][j[i]] for i in range(n)]), np.mean([D[i][1][j[i]] for i in range(n)]); f = float(F(p, r)); k = p / r if r else np.inf
            if l == 1: bad["P2a"] += J[b] > f + (p - r) ** 2 / (2 * (p + r)) + 1e-10
            if 0 < k < np.inf: bad["P2b"] += f / J[b] < g(l, k) - 1e-10; tight = min(tight, f / J[b] / g(l, k))
        u, v = rng.integers(0, len(ch), 2); bad["any"] += J[v] - J[u] > (P[v] + R[v] - P[u] - R[u]) / 2 + (P[u] - R[u]) ** 2 / (2 * (P[u] + R[u])) + 1e-10
print("problems", cnt["all"], "| choices meeting the condition of P1", cnt["P1"], "| violations", bad, "| smallest share / guarantee %.4f" % tight)
G = np.exp(np.linspace(-1.6, 1.6, 3201)); print("largest guarantee by c:", {c: (round(float(G[np.argmax([min(g(l, 1 / c), g(l, c)) for l in G])]), 3), round(4 * c / (1 + c) ** 2, 3)) for c in (1.1, 1.25, 1.5, 2., 3.)}, "| c = 1.5:", {l: round(float(min(g(l, 1 / 1.5), g(l, 1.5))), 3) for l in (.8, 1., 1.25, 1.5, 2.)})
print("best fixed rate if the ratio is known to lie in [lo, hi]:", {(lo, hi): round(float(G[np.argmax([min(g(l, lo), g(l, hi)) for l in G])]), 2) for lo, hi in ((.67, 1.5), (.81, .93), (.7, 1.), (1., 1.4))}, "(theory: lo x hi)")
