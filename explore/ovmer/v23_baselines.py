"""Addendum 7 (ideas/F1_addendum7_checklist_2026-12-15.md), checklist items 01, 02, 04, 05: new label-free baselines on the cached
answers, three backbones, four sets. Aggregate numbers only.
  GROUP-TOPK / GROUP-MAJ (01): group-level voting over the five wheels; an emotion is a cluster of words with the same five-wheel
                               signature (synonyms for the metric), represented by its most-named word.
  MARGINAL-EF (02): greedy CONSTRUCT search with the expected F computed under independent groups (exact Poisson-binomial DP).
  WORD-CONSTRUCT (04): greedy CONSTRUCT search with a lexical F utility (no wheel mapping).
  AGENT-MER-PUB / MULTIMER-PUB (05 i): published settings (Agent-MER k = 4 of N = 10 -> k = 7 of 16; MultiMER tau = 0.29).
  AGENT-MER-DEV / MULTIMER-DEV (05 ii): k, tau selected on MER2025-FG and applied to the other three sets.
  SINGLE-MEAN: one stochastic answer, mean EW-F over the 16 answer positions.
Usage: python -I v23_baselines.py --sp SCRATCHPAD --backbone 7B|3B|MC --out report.md --json out.json [--boot 2000]
"""
import argparse, json, math, os, sys
from collections import defaultdict
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups, N_CAND, K_MAX  # noqa: E402
from t4_score import decode_all  # noqa: E402
from v7_addendum4 import kofn, TAUS  # noqa: E402
from v16_tables import load as load_omni, SETS  # noqa: E402
from v20_score import load_set as load_mc  # noqa: E402

ROWS = ("CONSTRUCT", "MBR", "GROUP-TOPK", "GROUP-MAJ", "MARGINAL-EF", "WORD-CONSTRUCT",
        "AGENT-MER-PUB", "MULTIMER-PUB", "AGENT-MER-DEV", "MULTIMER-DEV")
K_PUB, TAU_PUB = 7, 0.29


class GW:
    """Groups of a word on every wheel (cached)."""
    def __init__(self, ew):
        self.ew = ew; self.c = {}

    def __call__(self, x):
        if x not in self.c:
            self.c[x] = [frozenset(self.ew.groups([x], w)) for w in WHEELS]
        return self.c[x]


def pool(S, ew):
    cnt = defaultdict(int)
    for s in S:
        for x in set(s):
            cnt[x] += 1
    return [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)][:N_CAND], cnt


def greedy(cands, util):
    cur, best = [], -1.0
    while len(cur) < K_MAX:
        g = None
        for x in cands:
            if x not in cur:
                u = util(cur + [x])
                if g is None or u > g[0]:
                    g = (u, x)
        if g is None or g[0] <= best:
            break
        best = g[0]; cur.append(g[1])
    return cur or cands[:1]


def support(S, gw):
    """s_w(g): share of non-empty answers containing group g on wheel w."""
    ne = [s for s in S if s]; sup = [defaultdict(float) for _ in WHEELS]
    for s in ne:
        for w in range(len(WHEELS)):
            for g in set().union(*[gw(x)[w] for x in s]):
                sup[w][g] += 1.0 / len(ne)
    return sup, ne


def group_vote(S, ew, gw, mode):
    sup, ne = support(S, gw)
    if not ne:
        return []
    cnt = defaultdict(int)
    for s in ne:
        for x in set(s):
            if ew.in_vocab(x):
                cnt[x] += 1
    reps = {}
    sig = lambda x: tuple(tuple(sorted(v)) for v in gw(x))  # noqa: E731  (five-wheel signature)
    for x in sorted(cnt, key=lambda z: (-cnt[z], z)):  # most named word first -> representative of its five-wheel cluster
        key = sig(x) if any(gw(x)) else ("_" + x,)
        reps.setdefault(key, x)

    def score(x):
        v = [sup[w][next(iter(gw(x)[w]))] if len(gw(x)[w]) == 1 else max([sup[w][g] for g in gw(x)[w]] or [0.0])
             for w in range(len(WHEELS)) if gw(x)[w]]
        return float(np.mean(v)) if v else 0.0
    R = sorted(reps.values(), key=lambda x: (-score(x), -cnt[x], x))
    if mode == "maj":
        out = [x for x in R if score(x) >= 0.5]
    else:
        k = int(np.median([len({sig(x) for x in s if ew.in_vocab(x) and any(gw(x))}) or 1 for s in ne]))  # emotions per answer
        out = R[:max(k, 1)]
    return out or R[:1]


def pb(ps):
    d = np.zeros(len(ps) + 1); d[0] = 1.0
    for p in ps:
        d[1:] = d[1:] * (1 - p) + d[:-1] * p; d[0] *= (1 - p)
    return d


def marginal_ef(S, ew, gw):
    sup, ne = support(S, gw)
    if not ne:
        return []
    cands, _ = pool(S, ew)

    def util(Y):
        num = den = 0.0
        for w in range(len(WHEELS)):
            Q = set().union(*[gw(x)[w] for x in Y]); a = len(Q)
            pin = [sup[w][g] for g in Q if sup[w].get(g, 0) > 0]; pout = [p for g, p in sup[w].items() if g not in Q and p > 0]
            dx, dz = pb(pin), pb(pout); p0 = dx[0] * dz[0]; pne = 1 - p0
            if pne <= 1e-12:
                continue
            e = 0.0
            if a:
                for x in range(1, len(dx)):
                    for z in range(len(dz)):
                        e += dx[x] * dz[z] * 2 * x / (a + x + z)
            num += e; den += pne  # pne * E[F | nonempty] = e
        return num / den if den else 0.0
    return greedy(cands, util)


def word_construct(S, ew):
    cands, _ = pool(S, ew)
    refs = [set(x for x in s if ew.in_vocab(x)) for s in S]; refs = [r for r in refs if r]
    if not refs:
        return cands[:1]

    def util(Y):
        y = set(Y)
        return float(np.mean([2 * len(y & r) / (len(y) + len(r)) for r in refs]))
    return greedy(cands, util)


def load_any(bb, ds, sp, spec_mc, a4):
    if bb == "MC":
        s = spec_mc["MC"][ds]; keys, X, Xs, GT = load_mc(ds, s["labels"], s.get("items"), a4); return keys, X, Xs, GT
    keys, X, Xs, GT, _ = load_omni(ds, sp, bb); return keys, X, Xs, GT


def main(a):
    ew = EW(f"{a.sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew); gw = GW(ew)
    NM = load_norm_map(f"{a.sp}/multimer/track2/build_ensemble_v16.py")
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{a.sp}/spec_v20b.json"))
    data, P, F = {}, {}, {}
    for ds in SETS:
        keys, X, Xs, GT = load_any(a.backbone, ds, a.sp, spec_mc, a4); data[ds] = (keys, X, Xs, GT)
        p = {"CONSTRUCT": decode_all(Xs, keys, ew, G, "U0", {})}
        SN = {k: [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]] for k in keys}
        for k in keys:
            p.setdefault("MBR", {})[k] = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)["MBR"]
            p.setdefault("GROUP-TOPK", {})[k] = group_vote(Xs[k], ew, gw, "topk")
            p.setdefault("GROUP-MAJ", {})[k] = group_vote(Xs[k], ew, gw, "maj")
            p.setdefault("MARGINAL-EF", {})[k] = marginal_ef(Xs[k], ew, gw)
            p.setdefault("WORD-CONSTRUCT", {})[k] = word_construct(Xs[k], ew)
            p.setdefault("AGENT-MER-PUB", {})[k] = kofn(Xs[k], K_PUB)
            p.setdefault("MULTIMER-PUB", {})[k] = multimer_rule(SN[k], TAU_PUB)
        p["_SN"] = SN; P[ds] = p; print(ds, "decoded", len(keys), flush=True)
    # 05 (ii): k, tau selected on MER2025-FG
    keys, X, Xs, GT = data["MER2025-FG"]; SN = P["MER2025-FG"]["_SN"]
    k_dev = max(range(1, 17), key=lambda kk: ew.corpus(GT, [kofn(Xs[q], kk) for q in keys])[0])
    t_dev = max(TAUS, key=lambda t: ew.corpus(GT, [multimer_rule(SN[q], t) for q in keys])[0])
    out = {"backbone": a.backbone, "k_pub": K_PUB, "tau_pub": TAU_PUB, "k_dev": k_dev, "tau_dev": t_dev, "sets": {}}
    L = [f"# Addendum 7, items 01/02/04/05 ({a.backbone}; v23_baselines.py; aggregate only)", "",
         f"Agent-MER published k = 4 of N = 10 -> k = {K_PUB} of 16; MultiMER published tau = {TAU_PUB}; selected on MER2025-FG: k = {k_dev}, tau = {t_dev}.", ""]
    BSD = {}
    for ds in SETS:
        keys, X, Xs, GT = data[ds]; p = P[ds]; n = len(keys); fast = Fast(ew, GT); one = np.ones(n)
        p["AGENT-MER-DEV"] = {k: kofn(Xs[k], k_dev) for k in keys}; p["MULTIMER-DEV"] = {k: multimer_rule(p["_SN"][k], t_dev) for k in keys}
        PR = {m: fast.pr([p[m][k] for k in keys]) for m in ROWS}; pt = {m: Fast.f(PR[m], one) for m in ROWS}
        single = [ew.corpus(GT, [Xs[k][j] for k in keys])[0] for j in range(16)]
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
        BS = {m: np.array([Fast.f(PR[m], w) for w in BW]) for m in ROWS}
        BSD[ds] = {m: BS["CONSTRUCT"] - BS[m] for m in ROWS if m != "CONSTRUCT"}
        o = {"n": n, "ew": pt, "words": {m: float(np.mean([len(p[m][k]) for k in keys])) for m in ROWS},
             "single_mean": float(np.mean(single)), "single_sd": float(np.std(single, ddof=1)),
             "diff": {m: (pt["CONSTRUCT"] - pt[m], *map(float, np.percentile(BSD[ds][m], [2.5, 97.5]))) for m in BSD[ds]}}
        out["sets"][ds] = o
        L += [f"## {ds} ({n} clips)", "", "| row | EW-F | words | CONSTRUCT minus row [95% CI] |", "|---|---|---|---|"]
        for m in ROWS:
            c = "" if m == "CONSTRUCT" else "{:+.2f} [{:+.2f}, {:+.2f}]".format(*o["diff"][m])
            L.append(f"| {m} | {pt[m]:.2f} | {o['words'][m]:.2f} | {c} |")
        L += [f"| single answer (mean of 16 positions) | {o['single_mean']:.2f} (SD {o['single_sd']:.2f}) | | |", ""]
        print("\n".join(L[-16:]), flush=True)
    L += ["## Pooled over the four sets (unweighted mean of per-set differences; Q1 decision rows 01, 02, 04)", "",
          "| row | CONSTRUCT minus row [95% CI] | Q1 (lower bound > 0) |", "|---|---|---|"]
    out["pooled"] = {}
    for m in ROWS[1:]:
        d = np.mean([BSD[ds][m] for ds in SETS], 0); pt_d = float(np.mean([out["sets"][ds]["diff"][m][0] for ds in SETS]))
        lo, hi = map(float, np.percentile(d, [2.5, 97.5])); out["pooled"][m] = (pt_d, lo, hi)
        q = ("HOLDS" if lo > 0 else "NOT MET") if m in ("GROUP-TOPK", "GROUP-MAJ", "MARGINAL-EF", "WORD-CONSTRUCT") else "descriptive"
        L.append(f"| {m} | {pt_d:+.2f} [{lo:+.2f}, {hi:+.2f}] | {q} |")
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1); print("\n".join(L[-14:]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--backbone", choices=["7B", "3B", "MC"]); ap.add_argument("--out"); ap.add_argument("--json")
    ap.add_argument("--boot", type=int, default=2000)
    main(ap.parse_args())
