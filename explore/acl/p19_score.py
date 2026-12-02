"""P19 scorer (CPU): does the MLLM reproduce (i) the mean and (ii) the between-rater dispersion of human affect judgements, and
(iii) does its own uncertainty track where humans disagree? Decision rules are those of explore/acl/p19_prereg.md (G-a, G-b);
everything else is descriptive.

PRE-REGISTERED 2026-12-02 with p19_data.py, p19_probe.py and p19_prereg.md, before any model output exists. Run exactly once on
the real outputs; any later change is an amendment recorded in the report.

Per (unit, task):
  continuous (9-point answer; VEATIC mapped to [-1, 1] by (k - 5) / 4, AFFEC kept on 1..9):
    model E = sum_k p_k v_k, model SD = sqrt(sum_k p_k (v_k - E)^2); human mean, human SD (ddof 1) over raters.
  categorical: model p over K options; human q = normalised (weighted) votes;
    dispersion = entropy / log K for both.
Per task (units pooled; 95% percentile CIs from a cluster bootstrap, B = 2000, numpy seed 0; clusters = VEATIC video, AFFEC /
CREMA-D unit, M3ED dialogue):
  r_mean      Pearson(model E, human mean)                 (continuous)
  acc, JSD    argmax agreement with the human plurality, mean Jensen-Shannon divergence (base 2) and the JSD of the dataset's
              mean human distribution used as a constant predictor (categorical; descriptive)
  R           mean(model dispersion) / mean(human dispersion)     R < 1: the model is more homogeneous than the crowd
  rho         Spearman(model dispersion, human dispersion)
  rho_partial Spearman partialled on |human mean - scale midpoint| (continuous; descriptive)
  ceiling     sqrt of the Spearman-Brown corrected split-half reliability of the human dispersion (20 random rater splits,
              units with >= 4 raters; numpy seed 1); not computable for M3ED (3 raters)
Usage: python -I p19_score.py <human.jsonl> <probe glob> <out.md>
"""
import glob, json, math, sys
import numpy as np
from scipy.stats import pearsonr, rankdata, spearmanr

CONT = {"veatic_V": ("veatic", "V", "veatic"), "veatic_A": ("veatic", "A", "veatic"),
        "affec_pV": ("affec", "pV", "affec"), "affec_pA": ("affec", "pA", "affec"),
        "affec_fV": ("affec", "fV", "affec"), "affec_fA": ("affec", "fA", "affec")}
CAT = {"cremad_cat": ("cremad", ["anger", "disgust", "fear", "happy", "neutral", "sad"]),
       "m3ed_cat": ("m3ed", ["neutral", "happy", "sad", "anger", "disgust", "fear", "surprise"])}
SCALE = {"veatic": (np.array([(k - 5) / 4 for k in range(1, 10)]), 0.0), "affec": (np.arange(1, 10, dtype=float), 5.0)}
B, MIN_SPLIT = 2000, 4


def ent(p):
    p = np.asarray(p, float); p = p[p > 0]
    return float(-(p * np.log(p)).sum())


def jsd(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float); m = (p + q) / 2
    kl = lambda a, b: float(sum(x * math.log2(x / y) for x, y in zip(a, b) if x > 0))  # noqa: E731
    return (kl(p, m) + kl(q, m)) / 2


def partial_spearman(x, y, z):
    rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)
    Z = np.c_[np.ones_like(rz), rz]
    res = lambda v: v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0]  # noqa: E731
    return float(pearsonr(res(rx), res(ry))[0])


def sp(x, y):
    r = spearmanr(x, y)[0]
    return float(r) if np.isfinite(r) else float("nan")


def boot(clusters, fn, seed=0):
    """Percentile CI of fn(index array) under a cluster bootstrap."""
    cl = np.asarray(clusters); u, inv = np.unique(cl, return_inverse=True)
    members = [np.flatnonzero(inv == i) for i in range(len(u))]
    rng = np.random.default_rng(seed); vals = []
    for _ in range(B):
        pick = rng.integers(0, len(u), len(u)); idx = np.concatenate([members[i] for i in pick])
        v = fn(idx)
        if np.isfinite(v):
            vals.append(v)
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if vals else (float("nan"), float("nan"))


def split_half(rater_lists, disp, seed=1, reps=20):
    """Spearman-Brown corrected split-half reliability (Spearman across units) of a per-unit dispersion statistic."""
    rng = np.random.default_rng(seed); L = [r for r in rater_lists if len(r) >= MIN_SPLIT]
    if len(L) < 10:
        return float("nan")
    rs = []
    for _ in range(reps):
        a, b = [], []
        for r in L:
            i = rng.permutation(len(r)); h = len(r) // 2
            a.append(disp([r[j] for j in i[:h]])); b.append(disp([r[j] for j in i[h:2 * h]]))
        rs.append(sp(a, b))
    r = float(np.nanmean(rs))
    return 2 * r / (1 + r) if r > -1 else float("nan")


def cat_q(raters, opts):
    q = np.zeros(len(opts))
    for cs in raters:
        for c in cs:
            q[opts.index(c)] += 1 / len(cs)
    return q / q.sum()


def score(human_path, probe_glob):
    H = {json.loads(l)["key"]: json.loads(l) for l in open(human_path)}
    P = {}
    for f in sorted(glob.glob(probe_glob)):
        for l in open(f):
            r = json.loads(l)
            if r.get("ok"):
                P[r["key"]] = r
    out = {}
    for task, (ds, dim, sc) in CONT.items():
        keys = sorted(k for k in P if task in P[k]["res"] and k in H and len(H[k]["dims"][dim]) >= 2)
        if not keys:
            continue
        vals, mid = SCALE[sc]
        p = np.array([P[k]["res"][task]["p"] for k in keys]); E = p @ vals; S = np.sqrt(p @ vals ** 2 - E ** 2).clip(0)
        hv = [np.array(H[k]["dims"][dim], float) for k in keys]
        hm = np.array([x.mean() for x in hv]); hs = np.array([x.std(ddof=1) for x in hv]); cl = [H[k]["cluster"] for k in keys]
        mass = np.array([P[k]["res"][task]["mass"] for k in keys])
        ceil_r = split_half([list(x) for x in hv], lambda r: float(np.std(r, ddof=1)))
        o = dict(kind="cont", ds=ds, n=len(keys), n_cl=len(set(cl)), mass=float(mass.mean()), frac_mass50=float((mass >= .5).mean()),
                 r_mean=float(pearsonr(E, hm)[0]), r_mean_ci=boot(cl, lambda i: pearsonr(E[i], hm[i])[0]),
                 model_mean=float(E.mean()), human_mean=float(hm.mean()), model_sd=float(S.mean()), human_sd=float(hs.mean()),
                 R=float(S.mean() / hs.mean()), R_ci=boot(cl, lambda i: S[i].mean() / hs[i].mean()),
                 rho=sp(S, hs), rho_ci=boot(cl, lambda i: sp(S[i], hs[i])),
                 rho_partial=partial_spearman(S, hs, np.abs(hm - mid)),
                 rho_partial_ci=boot(cl, lambda i: partial_spearman(S[i], hs[i], np.abs(hm[i] - mid))),
                 rel_sb=ceil_r, ceiling=math.sqrt(ceil_r) if np.isfinite(ceil_r) and ceil_r > 0 else float("nan"),
                 model_extremity=float(np.abs(E - mid).mean()), human_extremity=float(np.abs(hm - mid).mean()))
        sel = mass >= .5
        o["r_mean_mass50"] = float(pearsonr(E[sel], hm[sel])[0]) if sel.sum() > 3 else float("nan")
        o["rho_mass50"] = sp(S[sel], hs[sel]) if sel.sum() > 3 else float("nan")
        out[task] = o
    for task, (ds, opts) in CAT.items():
        keys = sorted(k for k in P if task in P[k]["res"] and k in H)
        if not keys:
            continue
        K = len(opts); p = np.array([P[k]["res"][task]["p"] for k in keys]); q = np.array([cat_q(H[k]["raters"], opts) for k in keys])
        hp = np.array([ent(x) for x in p]) / math.log(K); hq = np.array([ent(x) for x in q]) / math.log(K)
        cl = [H[k]["cluster"] for k in keys]; mass = np.array([P[k]["res"][task]["mass"] for k in keys])
        acc = np.array([q[i][p[i].argmax()] >= q[i].max() - 1e-9 for i in range(len(keys))], float)
        J = np.array([jsd(p[i], q[i]) for i in range(len(keys))]); qbar = q.mean(0); J0 = np.array([jsd(qbar, x) for x in q])
        ceil_r = split_half([[c for c in r] for r in (H[k]["raters"] for k in keys)],
                            lambda r: ent(cat_q(r, opts)) / math.log(K))
        o = dict(kind="cat", ds=ds, n=len(keys), n_cl=len(set(cl)), mass=float(mass.mean()), frac_mass50=float((mass >= .5).mean()),
                 acc=float(acc.mean()), acc_ci=boot(cl, lambda i: acc[i].mean()), jsd=float(J.mean()), jsd_ci=boot(cl, lambda i: J[i].mean()),
                 jsd_prior=float(J0.mean()), model_ent=float(hp.mean()), human_ent=float(hq.mean()),
                 R=float(hp.mean() / hq.mean()), R_ci=boot(cl, lambda i: hp[i].mean() / hq[i].mean()),
                 rho=sp(hp, hq), rho_ci=boot(cl, lambda i: sp(hp[i], hq[i])),
                 rel_sb=ceil_r, ceiling=math.sqrt(ceil_r) if np.isfinite(ceil_r) and ceil_r > 0 else float("nan"),
                 model_class_share={c: float((p.argmax(1) == j).mean()) for j, c in enumerate(opts)},
                 human_class_share={c: float(q[:, j].mean()) for j, c in enumerate(opts)})
        sel = mass >= .5
        o["rho_mass50"] = sp(hp[sel], hq[sel]) if sel.sum() > 3 else float("nan")
        out[task] = o
    return out


def decide(S):
    """Pre-registered gates (p19_prereg.md section 4)."""
    d = {}
    a1 = {t: (t in S and S[t]["r_mean"] >= .30 and S[t]["r_mean_ci"][0] > .20) for t in ("veatic_V", "veatic_A")}

    def gap(t):
        o = S[t]; hom = o["R_ci"][1] < .80
        trk = np.isfinite(o["ceiling"]) and o["ceiling"] >= .30 and o["rho_ci"][1] < .5 * o["ceiling"]
        return hom or trk, hom, trk
    a2 = {t: gap(t) for t in a1 if a1[t]}
    if not any(a1.values()):
        d["G-a"] = "PERCEPTION BOTTLENECK (A1 fails on V and A): G-a dropped"
    elif any(v[0] for v in a2.values()):
        d["G-a"] = "HEADROOM (A1 and A2 hold on " + ", ".join(t for t, v in a2.items() if v[0]) + ")"
    else:
        d["G-a"] = "NO DISPERSION GAP (A1 holds, A2 fails): G-a dropped"
    d["G-a detail"] = {t: dict(A1=a1[t], A2=a2.get(t, (None,))[0], homogenisation=a2.get(t, (None, None))[1],
                               tracking_gap=a2.get(t, (None, None, None))[2]) for t in a1}
    groups = {"VEATIC": ["veatic_V", "veatic_A"], "AFFEC-perceived": ["affec_pV", "affec_pA"], "CREMA-D": ["cremad_cat"]}
    gb = {}
    for g, ts in groups.items():
        el = [t for t in ts if t in S and np.isfinite(S[t]["ceiling"]) and S[t]["ceiling"] >= .30]
        if not el:
            gb[g] = "not eligible"
        elif any(S[t]["rho_ci"][0] > .5 * S[t]["ceiling"] for t in el):
            gb[g] = "contradicts"
        elif all(S[t]["rho_ci"][1] < .5 * S[t]["ceiling"] for t in el):
            gb[g] = "supports"
        else:
            gb[g] = "neutral"
    ns, nc = sum(v == "supports" for v in gb.values()), sum(v == "contradicts" for v in gb.values())
    d["G-b"] = "HOLDS" if ns >= 2 else "REJECTED" if nc >= 2 else "INCONCLUSIVE"
    d["G-b detail"] = gb
    return d


def f(x, n=3):
    return "n/a" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{x:.{n}f}"


def ci(c):
    return f"[{f(c[0])}; {f(c[1])}]"


def report(S, D, path):
    L = ["# P19: distributional fidelity of MLLM affect judgements (scored once by p19_score.py)", "",
         "## Decisions (pre-registered gates)", "", f"- **G-a (VEATIC dispersion headroom): {D['G-a']}**",
         f"  - detail: {json.dumps(D['G-a detail'])}", f"- **G-b (model uncertainty does not track human disagreement): {D['G-b']}**",
         f"  - per dataset: {json.dumps(D['G-b detail'])}", "",
         "## Continuous tasks", "",
         "| task | n (clusters) | mass | r_mean [CI] | model / human mean | model / human SD | R [CI] | rho [CI] | rho_partial [CI] | ceiling | rho (mass>=.5) |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for t, o in S.items():
        if o["kind"] == "cont":
            L.append(f"| {t} | {o['n']} ({o['n_cl']}) | {f(o['mass'], 2)} | {f(o['r_mean'])} {ci(o['r_mean_ci'])} | "
                     f"{f(o['model_mean'], 2)} / {f(o['human_mean'], 2)} | {f(o['model_sd'], 3)} / {f(o['human_sd'], 3)} | "
                     f"{f(o['R'], 2)} {ci(o['R_ci'])} | {f(o['rho'])} {ci(o['rho_ci'])} | {f(o['rho_partial'])} {ci(o['rho_partial_ci'])} | "
                     f"{f(o['ceiling'])} | {f(o['rho_mass50'])} |")
    L += ["", "## Categorical tasks", "",
          "| task | n (clusters) | mass | acc [CI] | JSD [CI] | JSD prior | model / human norm. entropy | R [CI] | rho [CI] | ceiling | rho (mass>=.5) |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for t, o in S.items():
        if o["kind"] == "cat":
            L.append(f"| {t} | {o['n']} ({o['n_cl']}) | {f(o['mass'], 2)} | {f(o['acc'])} {ci(o['acc_ci'])} | {f(o['jsd'])} {ci(o['jsd_ci'])} | "
                     f"{f(o['jsd_prior'])} | {f(o['model_ent'])} / {f(o['human_ent'])} | {f(o['R'], 2)} {ci(o['R_ci'])} | "
                     f"{f(o['rho'])} {ci(o['rho_ci'])} | {f(o['ceiling'])} | {f(o['rho_mass50'])} |")
    L += ["", "## Descriptive: felt vs perceived (AFFEC)", ""]
    for d in ("V", "A"):
        p, fe = S.get(f"affec_p{d}"), S.get(f"affec_f{d}")
        if p and fe:
            L.append(f"- {d}: human extremity |mean-5| perceived {f(p['human_extremity'], 2)} vs felt {f(fe['human_extremity'], 2)}; "
                     f"model {f(p['model_extremity'], 2)} vs {f(fe['model_extremity'], 2)}; human SD {f(p['human_sd'], 2)} vs {f(fe['human_sd'], 2)}; "
                     f"model SD {f(p['model_sd'], 2)} vs {f(fe['model_sd'], 2)}; r_mean {f(p['r_mean'])} vs {f(fe['r_mean'])}")
    L += ["", "## Class shares (categorical; model argmax vs mean human distribution)", ""]
    for t, o in S.items():
        if o["kind"] == "cat":
            L.append(f"- {t}: model {json.dumps({k: round(v, 3) for k, v in o['model_class_share'].items()})}; "
                     f"human {json.dumps({k: round(v, 3) for k, v in o['human_class_share'].items()})}")
    open(path, "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    S = score(sys.argv[1], sys.argv[2]); D = decide(S); report(S, D, sys.argv[3])
    json.dump(dict(stats=S, decisions=D), open(sys.argv[3].replace(".md", ".json"), "w"), indent=1, default=str)
