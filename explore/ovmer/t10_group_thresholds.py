# Group-space decision ceilings, vectorised. p(g|x) = share of the 16 samples whose labels hit group g (per wheel).
# Prediction on wheel w = groups with p >= threshold; corpus EW-F with the official arithmetic (mean of per-clip P and R per wheel, F, mean over wheels).
import sys, json, csv, numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
from ew_metric import EW, WHEELS; from p13_mbr import parse; from t4_score import decode_all; from t3_score import Groups
ew = EW(sys.argv[1]); G = Groups(ew)
TS = np.round(np.arange(0.0625, 1.0001, 0.0625), 4)
def load(labels, gtcsv, vocab=None):
    recs = {json.loads(l)["key"]: [parse(t) for t in json.loads(l)["samples"][:16]] for l in open(labels) if json.loads(l).get("ok")}
    rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(gtcsv, encoding="utf-8"))}
    keys = sorted(k for k in recs if k.split(":", 1)[1] in rows); GT = [rows[k.split(":", 1)[1]] for k in keys]
    W = []
    for wi, w in enumerate(WHEELS):
        gl = sorted(vocab[wi]) if vocab else sorted({g for k, gt in zip(keys, GT) for g in ew.groups(gt, w)} | {g for k in keys for s in recs[k] for g in ew.groups(s, w)})
        ix = {g: j for j, g in enumerate(gl)}
        P = np.zeros((len(keys), len(gl))); Y = np.zeros((len(keys), len(gl)), bool)
        for i, (k, gt) in enumerate(zip(keys, GT)):
            for g in ew.groups(gt, w):
                if g in ix: Y[i, ix[g]] = True
            for s in recs[k]:
                for g in ew.groups(s, w):
                    if g in ix: P[i, ix[g]] += 1 / 16
        W.append((gl, P, Y))
    return recs, keys, GT, W
def score(W, th, rows=None):  # th: list per wheel of threshold vectors
    res = []
    for (gl, P, Y), t in zip(W, th):
        if rows is not None: P, Y = P[rows], Y[rows]
        v = Y.any(1); P, Y = P[v], Y[v]
        Q = P >= t; tp = (Q & Y).sum(1); nq = Q.sum(1); ny = Y.sum(1)
        pi = np.where(nq > 0, tp / np.maximum(nq, 1), 0.0); ri = tp / ny
        pm, rm = pi.mean(), ri.mean(); res.append(2 * pm * rm / (pm + rm) if pm + rm else 0.0)
    return 100 * float(np.mean(res))
def fit_global(W, rows=None):
    return max(TS, key=lambda t: score(W, [np.full(len(gl), t) for gl, _, _ in W], rows))
def fit_group(W, rows=None, iters=3):
    t0 = fit_global(W, rows); th = [np.full(len(gl), t0) for gl, _, _ in W]
    for _ in range(iters):
        for wi in range(len(W)):
            for j in range(len(th[wi])):
                best, bv = th[wi][j], -1
                for t in TS:
                    th[wi][j] = t; v = score(W, th, rows)
                    if v > bv: bv, best = v, t
                th[wi][j] = best
    return t0, th
dev = load(sys.argv[2], sys.argv[3]); vocab = [set(gl) for gl, _, _ in dev[3]]
ov = load(sys.argv[4], sys.argv[5])
out = {}
for name, (recs, keys, GT, W) in (("dev", dev), ("OV-MERD+", ov)):
    c0 = {"dev": 65.05, "OV-MERD+": 67.94}[name]  # CONSTRUCT-U0, t10_headroom.py
    half = score(W, [np.full(len(gl), 0.5) for gl, _, _ in W])
    tg = fit_global(W); sg = score(W, [np.full(len(gl), tg) for gl, _, _ in W])
    t0, th = fit_group(W); sgrp = score(W, th)
    n = len(keys); fold = np.random.default_rng(0).permutation(n) % 5; cfs = []
    for f in range(5):
        tr, te = np.where(fold != f)[0], np.where(fold == f)[0]
        tgf = fit_global(W, tr); _, thf = fit_group(W, tr, iters=2)
        cfs.append((len(te), score(W, [np.full(len(gl), tgf) for gl, _, _ in W], te), score(W, thf, te)))
    cg = sum(a * b for a, b, _ in cfs) / n; cgrp = sum(a * c for a, _, c in cfs) / n
    out[name] = (tg, th, W)
    print(f"[{name}] CONSTRUCT-U0 (label space) {c0:.2f} | group space: t=0.5 {half:.2f} | global t (fit on set, t={tg}) {sg:.2f} | "
          f"per-group (fit on set) {sgrp:.2f} | 5-fold cross-fit: global {cg:.2f}, per-group {cgrp:.2f}", flush=True)
# transfer dev -> OV-MERD+: thresholds by group name
tgd, thd, Wd = out["dev"]; _, _, Wo = out["OV-MERD+"]
def map_th(th_src, W_src, W_dst, default):
    res = []
    for (gs, _, _), t, (gd, _, _) in zip(W_src, th_src, W_dst):
        m = dict(zip(gs, t)); res.append(np.array([m.get(g, default) for g in gd]))
    return res
print(f"[transfer dev -> OV-MERD+] global t from dev ({tgd}) {score(Wo, [np.full(len(gl), tgd) for gl, _, _ in Wo]):.2f} | "
      f"per-group from dev {score(Wo, map_th(thd, Wd, Wo, tgd)):.2f}", flush=True)
gl0 = Wd[0][0]; tho = dict(zip(Wo[0][0], out["OV-MERD+"][1][0]))
print("wheel-1 thresholds (dev / OV-MERD+):", {g: (float(t), float(tho.get(g, np.nan))) for g, t in zip(gl0, thd[0])})
