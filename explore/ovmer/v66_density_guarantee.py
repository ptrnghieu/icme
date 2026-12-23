"""Numerical checks for a version of Proposition 2 that allows references of unknown density (2026-12-23; idea of a simulated reviewer, generalized here to any rate).
Setting: against the references, the expected precision of every candidate set is s times its value against the answers and the expected recall is unchanged (references
that name every group s times as often and are s times as long; random thinning of the answers gives this exactly for s < 1). Decisions maximize p_i + lam r_i.
Claim A: with kappa = p/r (averages) at these decisions, F(s p, r) >= B(lam, s, kappa) * best attainable value, B = kappa (1 + sqrt(s lam))^2 / ((lam + kappa)(1 + s kappa)).
Claim B: B is attained (two candidate sets).  Claim C: for (log s, log kappa) in a set symmetric about 0, min B is largest at lam = 1."""
import itertools
import numpy as np
F = lambda x, y: 2 * x * y / (x + y)
B = lambda l, s, k: k * (1 + np.sqrt(s * l)) ** 2 / ((l + k) * (1 + s * k))
rng = np.random.default_rng(11); bad, tight = 0, 9.
for _ in range(30000):
    n, K = rng.integers(1, 5), rng.integers(2, 6); r = rng.uniform(.05, 1, (n, K)); p = r * np.exp(rng.uniform(-1.3, 1.3, (n, K))); s, l = np.exp(rng.uniform(-1.3, 1.3, 2)); q = max(1, p.max(), s * p.max()); p, r = p / q, r / q
    ch = np.array(list(itertools.product(range(K), repeat=n))); P = p[np.arange(n), ch].mean(1); R = r[np.arange(n), ch].mean(1); i = (p + l * r).argmax(1); a, b = p[np.arange(n), i].mean(), r[np.arange(n), i].mean()
    sh = F(s * a, b) / F(s * P, R).max(); g = B(l, s, a / b); bad += sh < g - 1e-12; tight = min(tight, sh / g)
print("Claim A: 30,000 random problems, violations", bad, "| smallest share / bound %.4f" % tight)
err = 0.
for _ in range(20000):
    s, l, k = np.exp(rng.uniform(-1.3, 1.3, 3)); rA = .1; C = k * rA + l * rA; rho = np.sqrt(l / s); rB = C / (rho + l); err = max(err, abs(F(s * k * rA, rA) / F(s * rho * rB, rB) - B(l, s, k)))
print("Claim B: 20,000 two-set examples, largest difference between share and bound %.1e" % err)
lam = np.exp(np.linspace(-1.2, 1.2, 241)); worst = 0.
for _ in range(300):
    pts = rng.uniform(-1, 1, (rng.integers(2, 40), 2)); pts = np.vstack([pts, -pts]); W = np.array([B(l, np.exp(pts[:, 0]), np.exp(pts[:, 1])).min() for l in lam]); worst = max(worst, W.max() - B(1., np.exp(pts[:, 0]), np.exp(pts[:, 1])).min())
print("Claim C: 300 symmetric uncertainty sets, largest advantage of another rate over 1: %.1e" % worst)
for c, d in ((1.5, 1.5), (1.5, 2.), (1.25, 2.)):
    g = np.linspace(0, 1, 201); S, Kp = np.meshgrid(np.exp((2 * g - 1) * np.log(d)), np.exp((2 * g - 1) * np.log(c))); print(f"kappa within {c}, density within {d}: rate 1 keeps at least {B(1., S, Kp).min():.3f}; rate 1.5 {B(1.5, S, Kp).min():.3f}; rate 0.67 {B(1/1.5, S, Kp).min():.3f}")
bad, tight = 0, 9.  # Claim D: five wheels, the same number of clips on each, one s: share >= min over wheels of B(lam, s, kappa_w)
for _ in range(6000):
    n, K, w = rng.integers(1, 4), rng.integers(2, 6), rng.integers(2, 6); r = rng.uniform(.05, 1, (n, K, w)); p = r * np.exp(rng.uniform(-1.3, 1.3, (n, K, w))); s, l = np.exp(rng.uniform(-1.3, 1.3, 2)); q = max(1, p.max(), s * p.max()); p, r = p / q, r / q
    ch = np.array(list(itertools.product(range(K), repeat=n))); P = p[np.arange(n), ch].mean(1); R = r[np.arange(n), ch].mean(1); i = (p + l * r).sum(2).argmax(1); a, b = p[np.arange(n), i].mean(0), r[np.arange(n), i].mean(0)
    sh = F(s * a, b).mean() / F(s * P, R).mean(1).max(); g = B(l, s, a / b).min(); bad += sh < g - 1e-12; tight = min(tight, sh / g)
print("Claim D: 6,000 problems with two to five wheels, violations", bad, "| smallest share / bound %.4f" % tight)
# Closed form of the guarantee of rate 1 for s in [1/d, d], kappa in [1/c, c]: c (1 + sqrt d)^2 / ((1 + c)(1 + c d))
err = 0.
for _ in range(400):
    c, d = 1 + rng.exponential(.8, 2); g = np.linspace(-1, 1, 161); S, Kp = np.meshgrid(np.exp(g * np.log(d)), np.exp(g * np.log(c))); err = max(err, abs(B(1., S, Kp).min() - c * (1 + d ** .5) ** 2 / ((1 + c) * (1 + c * d))))
print("Closed form: 400 ranges, largest deviation from the grid minimum %.1e" % err)
# Tightness inside the family of ALL sets of sampled words: every answer names l groups; a groups have support f, b - a further groups f l / (l + lam b), the rest is spread
# over many rare groups. Sets are described by the numbers of groups of each kind. The two best sets of p + lam r are the first a and the first b groups, and the share is B.
bad, worst, m = 0, 0., 0
for _ in range(3000):
    l = int(rng.integers(3, 40)); a, b = sorted(rng.integers(1, 3 * l, 2)); 
    if a == b: continue
    s, big = float(np.exp(rng.uniform(-1.3, 1.3))), bool(rng.integers(2)); better, chosen = (a, b) if big else (b, a); lam = s * (l / better) ** 2; f = .5 / (3 * l); f2 = f * l / (l + lam * b); tiny = 1e-12
    val = lambda i, j, k: ((i * f + j * f2 + k * tiny) / (i + j + k), (i * f + j * f2 + k * tiny) / l); obj = lambda i, j, k: val(i, j, k)[0] + lam * val(i, j, k)[1]
    V_ = {(i, j, k): obj(i, j, k) for i in range(a + 1) for j in range(b - a + 1) for k in (0, 1, 5) if i + j + k}; top = max(V_.values()); m += 1; bad += abs(obj(a, 0, 0) - top) > 1e-12 or abs(obj(a, b - a, 0) - top) > 1e-12
    q = lambda n: val(a, 0, 0) if n == a else val(a, b - a, 0); p1, r1 = q(chosen); p2, r2 = q(better); hi = max(F(s * val(*t)[0], val(*t)[1]) for t in V_); worst = max(worst, abs(F(s * p1, r1) / hi - B(lam, s, p1 / r1)), abs(F(s * p2, r2) - hi) / hi)
print(f"Tightness with all sets of sampled words: {m} examples, sets that beat the tie {bad}, largest error of the share {worst:.1e}")
