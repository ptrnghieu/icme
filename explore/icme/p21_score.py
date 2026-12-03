"""P21 scorer (CPU). Decision rules of explore/icme/p21_prereg.md section 4; everything else is descriptive.

PRE-REGISTERED 2026-12-03, before any output of the confirmatory run. Run exactly once; later changes are amendments.
AMENDMENT 1 (2026-12-03, after the first run was found invalid; see p21_prereg.md section 7): rows whose L or R is not finite
(a zero distance from a degenerate input) are dropped and counted in the report. Decision rules unchanged.
Pilot actors are excluded from every test. L = log(s / n) per pair, encoder and layer (p21_dist.py).
C1  (sensitivity-invariance, primary)  I = mean over pairs of [L_VJ(low) - L_VM(low)] - [L_VJ(high) - L_VM(high)], last layer;
    low/high = LO/HI (CREMA-D), normal/strong (RAVDESS). Same with IJ vs MH (matched data and architecture; attribution check).
C1b (duration)  R_k = log(s_emo,k / s_ctl,k) per (actor, emotion) injection; I_dur = [R_VJ(2) - R_VM(2)] - [R_VJ(16) - R_VM(16)].
C2  (depth)     per pair and encoder, gap(l) = L(low, l) - L(high, l) for the 6 layers; OLS slope of gap on relative depth
    (l + 1) / 6; Delta = mean over pairs of slope_VJ - slope_VM.
C3  (fix)       accuracy of the VJ probes on low-intensity test clips: sel - last; and on high-intensity clips.
CIs: 95% percentile, cluster bootstrap over actors (B = 2000, numpy seed 0).
Usage: python -I p21_score.py <dist.csv> <probe.jsonl> <out.md>
"""
import json, sys
import numpy as np

LOW = {"cremad": ("LO", "HI"), "ravdess": ("normal", "strong")}
CLS = {"cremad": ["NEU", "ANG", "DIS", "FEA", "HAP", "SAD"],
       "ravdess": ["neutral", "calm", "happy", "sad", "angry", "fearful", "disgust", "surprised"]}
B = 2000


def cboot(actors, vals, fn=np.mean, seed=0):
    actors = np.asarray(actors); vals = np.asarray(vals, float)
    u = np.unique(actors); groups = [np.flatnonzero(actors == a) for a in u]
    rng = np.random.default_rng(seed); out = []
    for _ in range(B):
        idx = np.concatenate([groups[i] for i in rng.integers(0, len(u), len(u))])
        out.append(fn(vals[idx]))
    return float(fn(vals)), (float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))), len(u), len(vals)


def pair_table(D, ds, encs, layer=5):
    lo, hi = LOW[ds]
    d = D[(D.kind == "pair") & (D.ds == ds) & (D.layer == layer) & (D.enc.isin(encs)) & (~D.pilot)].copy()
    d["L"] = np.log(d.s / d.n); d = d[np.isfinite(d.L)]  # amendment 1: drop degenerate rows (s or n = 0)
    w = d.pivot_table(index=["pair", "actor"], columns=["enc", "level"], values="L")
    need = [(e, l) for e in encs for l in (lo, hi)]
    return w.dropna(subset=need).reset_index() if all(c in w.columns for c in need) else None


def c1(D, ds, a, b):
    lo, hi = LOW[ds]; w = pair_table(D, ds, [a, b])
    if w is None or not len(w):
        return None
    I = (w[(a, lo)] - w[(b, lo)]) - (w[(a, hi)] - w[(b, hi)])
    est, ci, na, n = cboot(w["actor"], I)
    return dict(est=est, ci=ci, actors=na, pairs=n, d_low=float((w[(a, lo)] - w[(b, lo)]).mean()), d_high=float((w[(a, hi)] - w[(b, hi)]).mean()))


def c1b(D):
    d = D[(D.kind == "inj") & (D.layer == 5) & (D.enc.isin(["VJ", "VM"])) & (~D.pilot)].copy()
    if not len(d):
        return None
    ctl = d[d.cond == "ctl"].set_index(["enc", "actor", "k"]).s
    e = d[d.cond == "emo"].copy()
    e["R"] = [np.log(s / ctl.get((en, ac, k), np.nan)) for s, en, ac, k in zip(e.s, e.enc, e.actor, e.k)]
    e = e[np.isfinite(e.R)]  # amendment 1
    w = e.pivot_table(index=["pair", "actor"], columns=["enc", "k"], values="R").dropna().reset_index()
    if not len(w):
        return None
    I = (w[("VJ", 2)] - w[("VM", 2)]) - (w[("VJ", 16)] - w[("VM", 16)])
    est, ci, na, n = cboot(w["actor"], I)
    prof = {k: float((w[("VJ", k)] - w[("VM", k)]).mean()) for k in (2, 4, 8, 16)}
    return dict(est=est, ci=ci, actors=na, pairs=n, vj_minus_vm_by_k=prof)


def c2(D, ds):
    lo, hi = LOW[ds]
    d = D[(D.kind == "pair") & (D.ds == ds) & (D.enc.isin(["VJ", "VM"])) & (~D.pilot)].copy(); d["L"] = np.log(d.s / d.n)
    d = d[np.isfinite(d.L)]  # amendment 1
    w = d.pivot_table(index=["pair", "actor"], columns=["enc", "layer", "level"], values="L").dropna().reset_index()
    if not len(w):
        return None
    x = (np.arange(6) + 1) / 6.0; xc = x - x.mean()
    sl = {}
    for e in ("VJ", "VM"):
        gap = np.stack([w[(e, l, lo)] - w[(e, l, hi)] for l in range(6)], 1)
        sl[e] = gap @ xc / (xc @ xc)
    est, ci, na, n = cboot(w["actor"], sl["VJ"] - sl["VM"])
    prof = {e: [float((w[(e, l, lo)] - w[(e, l, hi)]).mean()) for l in range(6)] for e in ("VJ", "VM")}
    return dict(est=est, ci=ci, actors=na, pairs=n, gap_profile=prof)


def c3(P, ds):
    lo, hi = LOW[ds]; out = {}
    rows = [r for r in P if r["ds"] == ds]
    if not rows:
        return None
    acc = {}
    for r in rows:
        acc.setdefault((r["enc"], r["variant"]), {})[r["key"]] = (r["actor"], r["level"], int(np.argmax(r["probs"]) == CLS[ds].index(r["label"])))
    for enc in ("VJ", "VM"):
        if (enc, "last") not in acc:
            continue
        for var in ("sel", "rand"):
            if (enc, var) not in acc:
                continue
            for lev in (lo, hi):
                ks = [k for k, v in acc[(enc, "last")].items() if v[1] == lev and k in acc[(enc, var)]]
                diff = [acc[(enc, var)][k][2] - acc[(enc, "last")][k][2] for k in ks]
                est, ci, na, n = cboot([acc[(enc, "last")][k][0] for k in ks], diff)
                out[f"{enc} {var}-last @{lev}"] = dict(est=est, ci=ci, actors=na, n=n)
        for var in ("last", "sel", "rand"):
            if (enc, var) in acc:
                for lev in sorted({v[1] for v in acc[(enc, var)].values()}):
                    vs = [v[2] for v in acc[(enc, var)].values() if v[1] == lev]
                    out[f"acc {enc} {var} @{lev}"] = dict(est=float(np.mean(vs)), n=len(vs))
    sel = sorted({r["layer_sel"] for r in rows if r["variant"] == "sel" and r["enc"] == "VJ"})
    out["VJ selected layers"] = sel
    return out


def decide(R):
    d = {}
    cr, rv = R["C1"].get("cremad VJ-VM"), R["C1"].get("ravdess VJ-VM")
    if cr and cr["ci"][1] < 0 and rv and rv["ci"][1] < 0:
        d["C1"] = "PASS"
    elif cr and cr["ci"][1] < 0:
        d["C1"] = "PARTIAL (CREMA-D only)"
    else:
        d["C1"] = "FAIL"
    im = R["C1"].get("cremad IJ-MH")
    d["C1 attribution (matched image pair, same sign)"] = None if im is None else bool(im["est"] < 0)
    b = R.get("C1b"); d["C1b"] = "n/a" if b is None else ("SUPPORTED" if b["ci"][1] < 0 else "NOT SUPPORTED")
    c = R["C2"].get("cremad"); d["C2"] = "n/a" if c is None else ("PASS" if c["ci"][1] < 0 else "FAIL")
    ok = []
    for ds in ("cremad", "ravdess"):
        c3r = R["C3"].get(ds) or {}
        lo, hi = LOW[ds]
        a, h = c3r.get(f"VJ sel-last @{lo}"), c3r.get(f"VJ sel-last @{hi}")
        ok.append(bool(a and h and a["ci"][0] > 0 and h["ci"][0] > -0.01))
    d["C3"] = "PASS" if all(ok) else ("PARTIAL" if any(ok) else "FAIL")
    return d


def main(dist_p, probe_p, out):
    import pandas as pd
    D = pd.read_csv(dist_p)
    P = [json.loads(l) for l in open(probe_p)] if probe_p and probe_p != "-" else []
    R = {"C1": {}, "C2": {}, "C3": {}}
    for ds in ("cremad", "ravdess"):
        for a, b in (("VJ", "VM"), ("IJ", "MH"), ("VJ", "CL"), ("VM", "CL")):
            r = c1(D, ds, a, b)
            if r:
                R["C1"][f"{ds} {a}-{b}"] = r
        R["C2"][ds] = c2(D, ds)
        R["C3"][ds] = c3(P, ds) if P else None
    R["C1b"] = c1b(D)
    R["decisions"] = decide(R)
    L = ["# P21: does latent prediction discard weak and brief facial affect? (scored once by p21_score.py)", "",
         "## Decisions", ""] + [f"- **{k}: {v}**" for k, v in R["decisions"].items()] + ["", "## Details", "", "```json", json.dumps({k: v for k, v in R.items() if k != "decisions"}, indent=1, default=str), "```"]
    open(out, "w").write("\n".join(L) + "\n"); print("\n".join(L[:12]))
    json.dump(R, open(out.replace(".md", ".json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main(*sys.argv[1:4])
