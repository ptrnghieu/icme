"""P20 scorer (CPU). Decision rules of explore/acl/p20_prereg.md section 4; everything else is descriptive.

PRE-REGISTERED 2026-12-02 with p20_probe.py and p20_prereg.md, before any model output exists. Run exactly once on the real
outputs; any later change is an amendment recorded in the report.

Q-a  per task, units pooled: rho_J = Spearman(D_jepa, human dispersion); controls D_mae, motion, clip_var.
     Human dispersion: SD over raters (VEATIC V and A in [-1, 1]; AFFEC pV and pA on 1..9), normalised vote entropy (CREMA-D).
     Ceiling: sqrt of the Spearman-Brown corrected split-half reliability of the human dispersion (p19_score.split_half).
Q-b  boundaries between VEATIC segments s and s+1: Delta = sqrt(dV^2 + dA^2) of the human mean ratings (mean over raters of the
     per-rater segment means). rho_J = Spearman(e_jepa, Delta); controls e_mae, motion, clip_diff.
     PRIMARY sample = boundaries with cut == False; all boundaries, V and A separately and a one-segment lag are descriptive.
95% percentile CIs from a cluster bootstrap (B = 2000, numpy seed 0; clusters: VEATIC video, AFFEC / CREMA-D unit); differences
between signals are paired (same resamples).
Usage: python -I p20_score.py <human.jsonl> '<p20 output glob>' <out.md>
"""
import glob, json, math, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p19_score import boot, cat_q, ent, f, ci, partial_spearman, sp, split_half  # noqa: E402

CONTROLS_A = ("D_mae", "motion", "clip_var")
CONTROLS_B = ("e_mae", "motion", "clip_diff")
CREMA = ["anger", "disgust", "fear", "happy", "neutral", "sad"]
GROUPS = {"VEATIC": ["veatic_V", "veatic_A"], "AFFEC-perceived": ["affec_pV", "affec_pA"], "CREMA-D": ["cremad"]}


def load(human_path, glob_out):
    H = {json.loads(l)["key"]: json.loads(l) for l in open(human_path)}
    R = {}
    for p in sorted(glob.glob(glob_out)):
        for l in open(p):
            r = json.loads(l)
            if r.get("kind") in ("qa", "qb"):
                R[r["key"]] = r
    return H, R


def human_disp(h, task):
    if task == "cremad":
        return ent(cat_q(h["raters"], CREMA)) / math.log(len(CREMA)), h["raters"], "cat"
    dim = {"veatic_V": "V", "veatic_A": "A", "affec_pV": "pV", "affec_pA": "pA"}[task]
    x = np.array(h["dims"][dim], float)
    return float(x.std(ddof=1)), list(x), "cont"


def qa(H, R):
    out = {}
    for task in ("veatic_V", "veatic_A", "affec_pV", "affec_pA", "cremad"):
        ds = task.split("_")[0]
        keys = sorted(k for k, r in R.items() if r["kind"] == "qa" and r["ds"] == ds and k in H)
        if len(keys) < 10:
            continue
        hd, raters, kind = zip(*[human_disp(H[k], task) for k in keys])
        hd = np.array(hd); cl = [H[k]["cluster"] for k in keys]
        sig = {s: np.array([R[k][s] for k in keys], float) for s in ("D_jepa", "E_jepa") + CONTROLS_A}
        if kind[0] == "cont":
            rel = split_half([list(r) for r in raters], lambda r: float(np.std(r, ddof=1)))
            mid = 0.0 if ds == "veatic" else 5.0
            hm = np.array([np.mean(r) for r in raters])
            ext = np.abs(hm - mid)
        else:
            rel = split_half([list(r) for r in raters], lambda r: ent(cat_q(r, CREMA)) / math.log(len(CREMA)))
            ext = None
        o = dict(task=task, n=len(keys), n_cl=len(set(cl)), ceiling=math.sqrt(rel) if np.isfinite(rel) and rel > 0 else float("nan"))
        for s, v in sig.items():
            o["rho_" + s] = sp(v, hd); o["ci_" + s] = boot(cl, lambda i, v=v: sp(v[i], hd[i]))
        for c in CONTROLS_A:
            o["diff_" + c] = o["rho_D_jepa"] - o["rho_" + c]
            o["ci_diff_" + c] = boot(cl, lambda i, c=c: sp(sig["D_jepa"][i], hd[i]) - sp(sig[c][i], hd[i]))
        if ext is not None:
            o["rho_partial_ext"] = partial_spearman(sig["D_jepa"], hd, ext)
        o["rho_partial_motion"] = partial_spearman(sig["D_jepa"], hd, sig["motion"])
        out[task] = o
    return out


def qb(H, R):
    def means(key):
        h = H.get(key)
        return None if h is None else (float(np.mean(h["dims"]["V"])), float(np.mean(h["dims"]["A"])))
    rows = []
    for k, r in R.items():
        if r["kind"] != "qb":
            continue
        a, b = means(f"veatic_{r['video']}_{r['s']}"), means(f"veatic_{r['video']}_{r['s'] + 1}")
        c = means(f"veatic_{r['video']}_{r['s'] + 2}")
        if a is None or b is None:
            continue
        rows.append(dict(r, dV=abs(b[0] - a[0]), dA=abs(b[1] - a[1]), D=math.hypot(b[0] - a[0], b[1] - a[1]),
                         D_lag=math.hypot(c[0] - b[0], c[1] - b[1]) if c else float("nan")))
    out = {"n_all": len(rows), "n_cut": sum(r["cut"] for r in rows)}

    def block(rs, target, name):
        y = np.array([r[target] for r in rs], float); ok = np.isfinite(y)
        rs = [r for r, g in zip(rs, ok) if g]; y = y[ok]; cl = [r["video"] for r in rs]
        sig = {s: np.array([r[s] for r in rs], float) for s in ("e_jepa",) + CONTROLS_B}
        o = dict(sample=name, target=target, n=len(rs), n_cl=len(set(cl)))
        for s, v in sig.items():
            o["rho_" + s] = sp(v, y); o["ci_" + s] = boot(cl, lambda i, v=v: sp(v[i], y[i]))
        for c in CONTROLS_B:
            o["diff_" + c] = o["rho_e_jepa"] - o["rho_" + c]
            o["ci_diff_" + c] = boot(cl, lambda i, c=c: sp(sig["e_jepa"][i], y[i]) - sp(sig[c][i], y[i]))
        o["rho_partial_motion"] = partial_spearman(sig["e_jepa"], y, sig["motion"])
        return o
    nocut = [r for r in rows if not r["cut"]]
    out["primary"] = block(nocut, "D", "no cut")
    out["desc"] = [block(rows, "D", "all"), block(nocut, "dV", "no cut"), block(nocut, "dA", "no cut"), block(nocut, "D_lag", "no cut, lag 1")]
    return out


def decide(A, B):
    d = {}
    gp = {}
    for g, ts in GROUPS.items():
        ok = [t for t in ts if t in A and A[t]["ci_D_jepa"][0] > .15 and all(A[t]["ci_diff_" + c][0] > 0 for c in CONTROLS_A)]
        gp[g] = ("pass: " + ", ".join(ok)) if ok else ("fail" if any(t in A for t in ts) else "missing")
    d["Q-a"] = "PASS" if sum(v.startswith("pass") for v in gp.values()) >= 2 else "NOT PASS"
    d["Q-a detail"] = gp
    p = B["primary"]
    okb = p["ci_e_jepa"][0] > .10 and all(p["ci_diff_" + c][0] > 0 for c in CONTROLS_B)
    d["Q-b"] = "PASS" if okb else "NOT PASS"
    d["Q-b detail"] = dict(rho_lo=p["ci_e_jepa"][0], diff_lo={c: p["ci_diff_" + c][0] for c in CONTROLS_B})
    return d


def report(A, B, D, path):
    L = ["# P20: V-JEPA 2 predictive signals vs human disagreement (Q-a) and human-rated change (Q-b); scored once", "",
         f"- **Q-a: {D['Q-a']}** — per group: {json.dumps(D['Q-a detail'])}",
         f"- **Q-b: {D['Q-b']}** — {json.dumps(D['Q-b detail'])}", "",
         "## Q-a: Spearman with human dispersion", "",
         "| task | n (clusters) | ceiling | D_jepa [CI] | D_mae | motion | clip_var | D_jepa − D_mae [CI] | − motion [CI] | − clip_var [CI] | partial (extremity) | partial (motion) | E_jepa |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for t, o in A.items():
        L.append(f"| {t} | {o['n']} ({o['n_cl']}) | {f(o['ceiling'])} | {f(o['rho_D_jepa'])} {ci(o['ci_D_jepa'])} | {f(o['rho_D_mae'])} | "
                 f"{f(o['rho_motion'])} | {f(o['rho_clip_var'])} | {f(o['diff_D_mae'])} {ci(o['ci_diff_D_mae'])} | "
                 f"{f(o['diff_motion'])} {ci(o['ci_diff_motion'])} | {f(o['diff_clip_var'])} {ci(o['ci_diff_clip_var'])} | "
                 f"{f(o.get('rho_partial_ext'))} | {f(o['rho_partial_motion'])} | {f(o['rho_E_jepa'])} |")
    L += ["", f"## Q-b: Spearman with human change at segment boundaries (boundaries: {B['n_all']}, with a cut: {B['n_cut']})", "",
          "| sample | target | n (videos) | e_jepa [CI] | e_mae | motion | clip_diff | e_jepa − e_mae [CI] | − motion [CI] | − clip_diff [CI] | partial (motion) |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for o in [B["primary"]] + B["desc"]:
        L.append(f"| {o['sample']} | {o['target']} | {o['n']} ({o['n_cl']}) | {f(o['rho_e_jepa'])} {ci(o['ci_e_jepa'])} | {f(o['rho_e_mae'])} | "
                 f"{f(o['rho_motion'])} | {f(o['rho_clip_diff'])} | {f(o['diff_e_mae'])} {ci(o['ci_diff_e_mae'])} | "
                 f"{f(o['diff_motion'])} {ci(o['ci_diff_motion'])} | {f(o['diff_clip_diff'])} {ci(o['ci_diff_clip_diff'])} | {f(o['rho_partial_motion'])} |")
    L += ["", "First row of the Q-b table = primary sample; other rows descriptive."]
    open(path, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    H, R = load(sys.argv[1], sys.argv[2]); A = qa(H, R); B = qb(H, R); D = decide(A, B); report(A, B, D, sys.argv[3])
    json.dump(dict(qa=A, qb=B, decisions=D), open(sys.argv[3].replace(".md", ".json"), "w"), indent=1, default=str)
