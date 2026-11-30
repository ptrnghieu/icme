"""Tier 4 (P18): does self-verification (P(yes) per candidate label, t4_verify.py) improve CONSTRUCT on the dev set?

PRE-REGISTERED 2026-11-30, before any P(yes) exists. Dev: MER2025-FG, 1,000 clips; samples = tier-3 configuration S2/X0 (16 samples,
official extraction); O0 (no out-of-vocabulary map). OV-MERD+ is not used here.
Base (the tier-3 final configuration, user decision 2026-11-30): S2/X0/O0/W0/U2m3, N = 16. Also reported: the same with U0.

Variants (each has ONE parameter, chosen by 5-fold cross-fitting x 5 repetitions on dev, the folds of p17_score.crossfit; the grid
includes the value that switches the variant off, so cross-fitting can fall back to the base):
  VF  filter: every sampled label with P(yes) < tau is removed from every sample before decoding (pool and references);
      tau in {0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7}.
  VB  bonus: the decoding objective becomes R-hat(Y) + lambda * sum over labels in Y of (P(yes) - 0.5);
      lambda in {0, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2}.
  Labels without a P(yes) (beyond the 24 verified candidates of a clip) are kept by VF and get no bonus in VB.
Statistics: paired bootstrap over clips (2,000 draws, seed 7) of the cross-fitted score minus the base score.
DECISION: take the variant with the higher cross-fitted point gain; ADOPT it if its gain over the base has CI lower bound > 0.
  If adopted, its parameter for the test sets is the value with the best dev score on all 1,000 clips (one value, frozen then).
  Otherwise tier 4 DOES NOT HOLD and the tier-3 configuration is kept.
Power (reported before the decision): bootstrap SE of (variant - base) for the cross-fitted rows -> MDE = 2.8 x SE; tier-3 paired
  comparisons on the same samples gave MDE about 1.0.
Diagnostics (reported, not decisions): over all (clip, verified candidate) pairs, AUROC for "the candidate's wheel-1 level-1 group is
  in the GT groups" of (a) P(yes), (b) the fraction of samples that contain the candidate, (c) both (logistic regression,
  5-fold out-of-fold); mean labels per decoded set.
Aggregate scores only.
Usage: python t4_score.py --labels labels_S2_X0.jsonl --verify verify_*.jsonl (comma list) --gt_csv mer2025ov1000-emotion.csv
        --mapping wheel_mapping.npz --report t4_report.md [--boot 2000] [--fake_gt 1]
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p16_density import Fast  # noqa: E402
from p17_score import crossfit, score  # noqa: E402
from t3_score import Groups, construct_cell  # noqa: E402

TAUS = [0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
LAMBDAS = [0, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2]


def u2_refs(S, G, m):
    ne = [i for i, s in enumerate(S) if s]
    return [(G.masks([x for q in range(m) for x in S[ne[(t + q) % len(ne)]]]), 1.0) for t in range(len(ne))] if ne else []


def decode_all(recs, keys, ew, G, U, pmap, tau=0.0, lam=0.0):
    out = {}
    for k in keys:
        p = pmap.get(k, {})
        S = [[x for x in s if not (x in p and p[x] < tau)] for s in recs[k]] if tau > 0 else recs[k]
        refs = u2_refs(S, G, int(U[-1])) if U.startswith("U2") else None
        bonus = {x: lam * (v - 0.5) for x, v in p.items()} if lam > 0 else None
        out[k] = construct_cell(S, [], G, ew, None, refs, None, None, bonus)
    return out


def auroc(y, s):
    y = np.asarray(y); s = np.asarray(s, float); pos, neg = s[y == 1], s[y == 0]
    if not len(pos) or not len(neg):
        return float("nan")
    r = np.argsort(np.argsort(np.concatenate([pos, neg]))) + 1.0
    return float((r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def oof_logistic(X, y, folds=5, iters=50):
    """Out-of-fold predictions of a logistic regression (Newton steps, small ridge), no external dependency."""
    Xb = np.column_stack([np.ones(len(X)), (X - X.mean(0)) / (X.std(0) + 1e-9)]); out = np.zeros(len(y))
    fold = np.random.default_rng(0).permutation(len(y)) % folds
    for f in range(folds):
        tr, te = fold != f, fold == f; w = np.zeros(Xb.shape[1])
        for _ in range(iters):
            p = 1 / (1 + np.exp(-Xb[tr] @ w)); g = Xb[tr].T @ (p - y[tr]) + 1e-3 * w
            H = (Xb[tr] * (p * (1 - p))[:, None]).T @ Xb[tr] + 1e-3 * np.eye(len(w)); w -= np.linalg.solve(H, g)
        out[te] = 1 / (1 + np.exp(-Xb[te] @ w))
    return out


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    recs = {}
    for l in open(a.labels):
        r = json.loads(l)
        if r.get("ok"):
            recs[r["key"]] = [parse(t) for t in r["samples"][:16]]
    pmap = {}
    for f in a.verify.split(","):
        for l in open(f):
            r = json.loads(l)
            if r.get("ok"):
                pmap[r["key"]] = dict(zip(r["cands"], r["p_yes"]))
    keys = sorted(k for k in recs if k in pmap); n = len(keys)
    if a.fake_gt:
        rng0 = np.random.default_rng(0); gt = {k: (recs[k][int(rng0.integers(len(recs[k])))] or ["happy"]) for k in keys}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    fast = Fast(ew, [gt[k] for k in keys]); one = np.ones(n)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    L = [f"# Tier 4 (P18 self-verification), dev MER2025-FG{' [TEST MODE: fake GT]' if a.fake_gt else ''}",
         f"clips with labels and P(yes): {n} of {len(recs)}", ""]

    def prm(dec):
        return fast.pr([dec[k] for k in keys])
    base = {U: prm(decode_all(recs, keys, ew, G, U, pmap)) for U in ("U2m3", "U0")}
    fb = {U: (Fast.f(base[U], one), np.array([Fast.f(base[U], w) for w in BW])) for U in base}
    fam = {"VF": {t: (base["U2m3"] if t == 0 else prm(decode_all(recs, keys, ew, G, "U2m3", pmap, tau=t))) for t in TAUS},
           "VB": {l: (base["U2m3"] if l == 0 else prm(decode_all(recs, keys, ew, G, "U2m3", pmap, lam=l))) for l in LAMBDAS}}
    cf, chosen = crossfit(fam, n, 5)
    L += ["## Base", f"- S2/X0/O0/W0/U2m3: {fb['U2m3'][0]:.2f}", f"- S2/X0/O0/W0/U0: {fb['U0'][0]:.2f}", "",
          "## Variants (cross-fitted, 5 folds x 5 repetitions)", "| variant | cross-fitted EW-F | parameter chosen (mode) | - base [95% CI] | SE -> MDE |",
          "|---|---|---|---|---|"]
    res = {}
    for m in ("VF", "VB"):
        f = score(cf[m], one); bs = np.array([score(cf[m], w) for w in BW]); d = bs - fb["U2m3"][1]
        lo, hi = np.percentile(d, [2.5, 97.5]); mode = max(set(chosen[m]), key=chosen[m].count); res[m] = (f - fb["U2m3"][0], lo, hi)
        L.append(f"| {m} | {f:.2f} | {mode} | {f - fb['U2m3'][0]:+.2f} [{lo:+.2f}, {hi:+.2f}] | {d.std():.3f} -> {2.8 * d.std():.2f} |")
    L += ["", "## Full-dev curves (not cross-fitted; descriptive)"]
    for m, grid in fam.items():
        L.append(f"- {m}: " + ", ".join(f"{p}: {Fast.f(v, one):.2f}" for p, v in grid.items()))
    best = max(res, key=lambda m: res[m][0]); ok = res[best][1] > 0
    full = max(fam[best], key=lambda p: Fast.f(fam[best][p], one))
    L += ["", f"**Decision: tier 4 {'HOLDS: adopt ' + best + ' with parameter ' + str(full) if ok else 'DOES NOT HOLD (keep the tier-3 configuration)'}**"
          f" (best variant {best}: {res[best][0]:+.2f} [{res[best][1]:+.2f}, {res[best][2]:+.2f}])"]
    # diagnostics
    y, sp, sf = [], [], []
    for i, k in enumerate(keys):
        G1 = fast.G[i][0]
        for x, p in pmap[k].items():
            g = G.mask(x)
            gg = ew.groups([x], "wheel1")
            if not gg or not G1:
                continue
            y.append(int(bool(gg & G1))); sp.append(p); sf.append(np.mean([x in s for s in recs[k]]))
    X = np.column_stack([sp, sf]); comb = oof_logistic(X, np.asarray(y)) if len(set(y)) > 1 else np.asarray(sp)
    L += ["", "## Diagnostics (wheel 1, all verified candidates)", f"- pairs {len(y)}, positive rate {np.mean(y):.3f}",
          f"- AUROC P(yes) {auroc(y, sp):.3f}; sample fraction {auroc(y, sf):.3f}; both (out-of-fold logistic) {auroc(y, comb):.3f}"]
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels", "verify", "gt_csv", "mapping", "report"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
