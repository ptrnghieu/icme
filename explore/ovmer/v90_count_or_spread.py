"""Which part of the calibration gain comes from the number of emotions that an answer names, and which from how the support is spread over the groups? (2026-12-24; diagnostic that uses reference labels; aggregates only)
Built from v77_calibrated_rate.py; only the beliefs differ. Per wheel, five folds of clips:
 raw   : support as sampled
 cal   : isotonic calibration, as in the paper (corrects number and spread)
 count : support multiplied by one constant (capped at 1) so that the mean number of supported groups equals the mean reference size of the other four folds; ranking and relative support are untouched
 spread: calibrated support multiplied by one constant so that its mean number of groups is again that of the raw support (corrects the spread only)
Usage: python -I v90_count_or_spread.py run SP SPEC.json CELL OUTDIR"""
import json, os, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
STAGE, SP, SPEC, CELL, OUT = sys.argv[1:6]; R = {r[0]: r for r in json.load(open(SPEC))}; BB, DS, RUN = CELL.split("/"); sys.argv = ["v49", SP, SPEC, "", "", BB, DS]
import v49_checklist_balance as Q
Q.DS = DS; bc = np.bitwise_count; GRID = np.array([.25, .35, .5, .6, .7, .8, .9, 1., 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3., 4.]); one = 7; MER = ("MER2025-FG", "MER2026-FG", "OV-MERD+"); TAG = CELL.replace("/", "_")
keys, _, Xs, gt = Q.load(R[CELL][2], R[CELL][3]); n = len(keys)
AM = np.array([[list(Q.G.masks(s)) if s else [0] * 5 for s in Xs[k]] for k in keys], dtype=np.int64); RM = np.array([list(Q.G.masks(gt[k])) for k in keys], dtype=np.int64); K = [6, 7, 6, 6, 6]   # clip x answer x wheel
assert all(int(max(AM[:, :, w].max(), RM[:, w].max())) < 2 ** K[w] for w in range(5))
val = AM > 0; m = val.mean(1); rok = RM > 0; bit = lambda x, k: (x[..., None] >> np.arange(k)) & 1
q = [bit(AM[:, :, w], K[w]).sum(1) / np.maximum(val[:, :, w].sum(1), 1)[:, None] for w in range(5)]; ref = [bit(RM[:, w], K[w]) for w in range(5)]
def isotonic(x, y, c=None):
    c = np.ones(len(x)) if c is None else c; u, inv = np.unique(x, return_inverse=True); w = np.bincount(inv, c).astype(float); v = np.bincount(inv, y * c) / w; B = []
    for a, b in zip(v, w):
        B.append([a, b, 1])
        while len(B) > 1 and B[-2][0] >= B[-1][0]: a2, b2, c2 = B.pop(); a1, b1, c1 = B.pop(); B.append([(a1 * b1 + a2 * b2) / (b1 + b2), b1 + b2, c1 + c2])
    return u, np.clip(np.concatenate([[a] * k for a, _, k in B]), 1e-4, 1 - 1e-4)
if STAGE == "hist":   # aggregated counts only
    H = []
    for w in range(5):
        ok = rok[:, w] & val[:, :, w].any(1); u, inv = np.unique(q[w][ok].ravel(), return_inverse=True); H.append([u.tolist(), np.bincount(inv).tolist(), np.bincount(inv, ref[w][ok].ravel()).tolist()])
    json.dump(H, open(f"{OUT}/hist_{TAG}.json", "w")); sys.exit()
def folds(seed, fit):
    fold = np.random.default_rng(seed).permutation(n) % 5; out = []
    for w in range(5):
        z = np.zeros_like(q[w]); ok = rok[:, w] & val[:, :, w].any(1)
        for f in range(5): tr = ok & (fold != f); z[fold == f] = fit(q[w][tr].ravel(), ref[w][tr].ravel())(q[w][fold == f])
        out.append(z)
    return out
def iso(x, y): u, v = isotonic(x, y); return lambda t: np.interp(t, u, v)
def logi(x, y):
    f = lambda t: np.stack([np.ones(np.size(t)), (lambda s: np.log(s / (1 - s)))((np.ravel(t) * 16 + .5) / 17)], 1); X = f(x); b = np.zeros(2)
    for _ in range(30): p = 1 / (1 + np.exp(-X @ b)); b += np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X + 1e-9 * np.eye(2), X.T @ (y - p))
    return lambda t: np.clip(1 / (1 + np.exp(-f(t) @ b)), 1e-4, 1 - 1e-4).reshape(np.shape(t))
def lobo():
    H = [json.load(open(f"{OUT}/hist_{BB}_{d}_seed1.json")) for d in MER if d != DS]; out = []
    for w in range(5): x, c, y = (np.concatenate([np.array(h[w][j], float) for h in H]) for j in range(3)); u, v = isotonic(x, y / c, c); out.append(np.interp(q[w], u, v))
    return out
def inclusion(b):
    """P(g in L | L not empty) = b -> unconditional probabilities of independent groups and P(L not empty)."""
    Z = np.ones(len(b))
    for _ in range(60): Z = 1 - np.prod(1 - np.minimum(b * Z[:, None], 1 - 1e-9), 1)
    return np.minimum(b * Z[:, None], 1 - 1e-9), np.maximum(Z, 1e-12)
def others(p, g):   # distribution of the number of other groups in L
    k = p.shape[1]; d = np.zeros((len(p), k)); d[:, 0] = 1
    for h in range(k):
        if h != g: d[:, 1:] = d[:, 1:] * (1 - p[:, [h]]) + d[:, :-1] * p[:, [h]]; d[:, 0] *= 1 - p[:, h]
    return d
def table(v):   # value of every bit mask
    a = np.zeros(1)
    for x in v: a = np.concatenate([a, a + x])
    return a
T = [Q.table(Xs[k]) for k in keys]; UM = [np.asarray(t[2], dtype=np.int64) if t else None for t in T]
def expected(b):
    """per clip: expected precision, recall and F of every candidate set (wheels as columns), times the share of answers covering the wheel"""
    RW, FW = [], []
    for x in b:
        p, Z = inclusion(x); k = x.shape[1]; W = np.zeros((n, k)); G = np.zeros((n, k + 1, k))
        for g in range(k):
            d = others(p, g); W[:, g] = p[:, g] * (d / (1 + np.arange(k))).sum(1) / Z
            for y in range(1, k + 1): G[:, y, g] = 2 * p[:, g] * (d / (y + 1 + np.arange(k))).sum(1) / Z
        RW.append(W); FW.append(G)
    E = []
    for i, um in enumerate(UM):
        if um is None: E.append(None); continue
        ny = bc(um).astype(int); p = np.stack([table(b[w][i])[um[:, w]] / np.maximum(ny[:, w], 1) for w in range(5)], 1); r = np.stack([table(RW[w][i])[um[:, w]] for w in range(5)], 1)
        f = np.stack([np.stack([table(FW[w][i][y]) for y in range(K[w] + 1)])[ny[:, w], um[:, w]] for w in range(5)], 1); E.append((p * m[i], r * m[i], f * m[i]))
    return E
words = lambda i, o: [T[i][0][c] for c in T[i][1][o] if c < len(T[i][0])]
def by_rate(E):
    pred = [[] for _ in GRID]; P, R_ = np.zeros((len(GRID), 5)), np.zeros((len(GRID), 5))
    for i, e in enumerate(E):
        if e is None: [y.append([]) for y in pred]; continue
        ps, rs = e[0].sum(1), e[1].sum(1)
        for j, l in enumerate(GRID): o = Q.first(ps + l * rs); pred[j].append(words(i, o)); P[j] += e[0][o]; R_[j] += e[1][o]
    return pred, P / m.sum(0), R_ / m.sum(0)
def proposition1(E):
    S = m.sum(0); a = b = np.ones(5) / 2; best = (-1, None, None)
    for _ in range(25):
        o = [None if e is None else Q.first(e[0] @ (a / S) + e[1] @ (b / S)) for e in E]; P = sum(e[0][j] for e, j in zip(E, o) if e is not None) / S; R_ = sum(e[1][j] for e, j in zip(E, o) if e is not None) / S; J = float((2 * P * R_ / (P + R_)).mean())
        if J <= best[0] + 1e-9: break
        best = (J, o, float(((P / R_) ** 2).mean())); a, b = 2 * R_ ** 2 / (P + R_) ** 2, 2 * P ** 2 / (P + R_) ** 2
    return [[] if j is None else words(i, j) for i, j in enumerate(best[1])], best[2], best[0]
clipf = lambda E: [[] if e is None else words(i, Q.first(e[2].sum(1))) for i, e in enumerate(E)]
W_ = np.stack([np.ones(n)] + [np.bincount(np.random.default_rng(100 + i).integers(0, n, n), minlength=n) for i in range(1000)]).astype(float); D_ = W_ @ rok
def pr(y): M = np.array([list(Q.G.masks(x)) if x else [0] * 5 for x in y], dtype=np.int64); it = bc(M & RM).astype(float); return it / np.maximum(bc(M), 1) * rok, it / np.maximum(bc(RM), 1) * rok, bc(M).mean()
def boot(y): a, c, _ = pr(y); a, c = (W_ @ a) / D_, (W_ @ c) / D_; return 100 * (2 * a * c / (a + c)).mean(1)
def ratio(y): a, c, _ = pr(y); return float((a.sum(0) / c.sum(0)).mean())
ci = lambda v: [round(float(v[0]), 2), *[round(float(z), 2) for z in np.percentile(v[1:], [2.5, 97.5])]]
def peak(v):
    i = int(np.argmax(v)); x = np.log(GRID)
    if 0 < i < len(v) - 1: a, b, _ = np.polyfit(x[i - 1:i + 2], v[i - 1:i + 2], 2); return float(np.exp(-b / (2 * a)))
    return float(GRID[i])
cross = lambda z: float(np.exp(np.interp(0, -(np.log(z) - np.log(GRID)), np.log(GRID))))     # rate at which (P/R)^2 equals the rate
gap = lambda P, R_: float(100 * ((P - R_) ** 2 / (2 * (P + R_))).mean())     # Proposition 2 at rate 1
joint = [[Q.pick(t, t[3] + l * t[4]) if t else [] for t in T] for l in GRID]; J0 = boot(joint[one]); res = dict(cell=CELL, n=n, grid=GRID.tolist()); keep = {"joint": pr(joint[one])[:2]}
def scale(b, target):   # b * c, capped, with mean row sum equal to target
    lo, hi = 0., 50.
    for _ in range(60):
        c = (lo + hi) / 2; lo, hi = (c, hi) if np.minimum(b * c, 1 - 1e-4).sum(1).mean() < target else (lo, c)
    return (lo + hi) / 2
def count_only(seed):
    fold = np.random.default_rng(seed).permutation(n) % 5; out, F = [], []
    for w in range(5):
        z = np.zeros_like(q[w]); ok = rok[:, w] & val[:, :, w].any(1)
        for f in range(5): tr = ok & (fold != f); c = scale(q[w][tr], ref[w][tr].sum(1).mean()); F.append(c); z[fold == f] = np.minimum(q[w][fold == f] * c, 1 - 1e-4)
        out.append(z)
    return out, float(np.mean(F))
def spread_only(cal):
    out = []
    for w in range(5): ok = val[:, :, w].any(1); out.append(np.minimum(cal[w] * scale(cal[w][ok], q[w][ok].sum(1).mean()), 1 - 1e-4))
    return out
C_ = folds(3, iso); N_, fac = count_only(3); bel = {"raw": q, "cal": C_, "count": N_, "spread": spread_only(C_)}; res["factor"] = fac
res["mass"] = {k_: float(np.mean([b[w][rok[:, w] & val[:, :, w].any(1)].sum(1).mean() for w in range(5)])) for k_, b in bel.items()}; res["mass"]["ref"] = float(np.mean([ref[w][rok[:, w] & val[:, :, w].any(1)].sum(1).mean() for w in range(5)]))
for nm in ("joint", *bel):
    E = None if nm == "joint" else expected(bel[nm]); pred, P, R_ = (joint, None, None) if E is None else by_rate(E); B = [boot(y) for y in pred]; e = np.array([x[0] for x in B]); rr = np.array([ratio(y) for y in pred])
    v = dict(ewf=e.round(3).tolist(), best=peak(e), at1=float(e[one]), top=float(e.max()), prescribed_refs=cross(rr ** 2), ratio_refs=float(rr[one]), groups=float(pr(pred[one])[2]), change={str(GRID[j]): ci(B[j] - B[one]) for j in (5, 9, 10, 12)}, minus_joint=ci(B[one] - J0))
    if E is not None:
        c, (p1, rate, J) = clipf(E), proposition1(E); C, P1 = boot(c), boot(p1); v.update(prescribed_own=cross((P / R_).mean(1) ** 2), bound=gap(P[one], R_[one]), J_loss=100 * (J - float((2 * P[one] * R_[one] / (P[one] + R_[one])).mean())), prop1=dict(rate=rate, ewf=float(P1[0]), minus_clipf=ci(P1 - C), minus_one=ci(P1 - B[one])), clipf=dict(ewf=float(C[0]), groups=float(pr(c)[2]), balance_minus=ci(B[one] - C)))
        for k_, y in (("bal", pred[one]), ("clipf", c), ("prop1", p1)): keep[f"{nm}_{k_}"] = pr(y)[:2]
    res[nm] = v
json.dump(res, open(f"{OUT}/{TAG}.json", "w")); np.savez_compressed(f"{OUT}/{TAG}.npz", rok=rok, **{k_: np.stack(v) for k_, v in keep.items()}); print("done", CELL, n)
