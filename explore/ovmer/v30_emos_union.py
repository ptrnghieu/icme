"""Post-hoc, descriptive (2026-12-17, not pre-registered). Usage: python -I v30_emos_union.py SCRATCHPAD 7B|3B.
EmoS-MELD references built as the UNION of the three annotators (share >= 1/3) instead of the
majority (share >= 1/2), same 1,931 clips and answers. Aggregate numbers only."""
import sys, os, json
sys.path.insert(0, "/home/user/icme/explore/ovmer")
import numpy as np, pandas as pd
from ew_metric import EW, WHEELS
from p13_mbr import parse
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule
from p16_density import Fast, construct_beta
from t3_score import Groups, construct_cell
from v7_addendum4 import kofn, TAUS, mbr_pick
from v16_tables import load, BETAS
SP, BB = sys.argv[1], sys.argv[2]
ew = EW(f"{SP}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew)
NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py")
keys, X, Xs, GTmaj, s = load("EmoS-MELD", SP, BB)
emos = json.load(open(f"{SP}/a4/spec7b_full.json"))["emos"]
fr = [pd.read_excel(os.path.join(emos, f"datasets/data-final/English/goemotion/goemotion_soft_labels_{x}.xlsx")) for x in ("first3000", "last2000")]
d = pd.concat(fr, ignore_index=True); cols = [c for c in d.columns if c.startswith("goemotion_prob_")]
uni = {}
for _, r in d.iterrows():
    k = f"meld:{int(r['Dialogue_ID'])}_{int(r['Utterance_ID'])}"
    uni[k] = [c.replace("goemotion_prob_", "") for c in cols if float(r[c] or 0) > 0.3 and c.split("_")[-1] not in ("neutral", "unsure")]
GTuni = [uni[k] for k in keys]
assert all(set(m) <= set(u) for m, u in zip(GTmaj, GTuni))
C = [construct_cell(Xs[q], [], G, ew) for q in keys]
M = [mbr_pick(Xs[q], parse(X[q].get("greedy") or ""), G) for q in keys]
GR = [parse(X[q].get("greedy") or "") for q in keys]
SN = {q: [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[q]] for q in keys}
fast0 = Fast(ew, GTmaj)
B = {b: [construct_beta(Xs[q], [], ew, fast0, b, n_cand=12, kmax=6) for q in keys] for b in BETAS}
T = {t: [multimer_rule(SN[q], t) for q in keys] for t in TAUS}
K = {k: [kofn(Xs[q], k) for q in keys] for k in range(1, 17)}
n = len(keys); one = np.ones(n); rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
out = {}
for name, GT in (("majority (>= 2 of 3, used in the paper)", GTmaj), ("union (>= 1 of 3)", GTuni)):
    f = Fast(ew, GT); ev = lambda Y: ew.corpus(GT, Y)[0]
    pc, pm = f.pr(C), f.pr(M); d_ = [Fast.f(pc, w) - Fast.f(pm, w) for w in BW]
    eb = {b: ev(B[b]) for b in BETAS}; et = {t: ev(T[t]) for t in TAUS}; ek = {k: ev(K[k]) for k in K}
    bs, ts, ks = max(eb, key=eb.get), max(et, key=et.get), max(ek, key=ek.get)
    r = dict(n=n, words=float(np.mean([len(g) for g in GT])), groups5=float(np.mean([[len(ew.groups(g, w)) for w in WHEELS] for g in GT])),
             one_group=float(np.mean([len(ew.groups(g, w)) == 1 for g in GT for w in WHEELS])),
             construct=ev(C), mbr=ev(M), greedy=ev(GR), c_minus_mbr=(ev(C) - ev(M), *np.percentile(d_, [2.5, 97.5])),
             beta_best=bs, beta_best_ewf=eb[bs], tau_best=ts, tau_best_ewf=et[ts], k_best=ks, k_best_ewf=ek[ks],
             transfer_beta225=eb[2.25] - ev(C), transfer_tau010=et[0.1] - ev(C), transfer_k2=ek[2] - ev(C),
             beta_curve={b: round(eb[b], 2) for b in BETAS})
    out[name] = r
    print(f"\n## {BB}, EmoS-MELD, reference = {name}")
    print(f"- {n} clips; {r['words']:.2f} words, {r['groups5']:.2f} groups per reference (mean over five wheels); one group on {100*r['one_group']:.0f}% of clip x wheel")
    print(f"- EW-F: CONSTRUCT {r['construct']:.2f}, MBR {r['mbr']:.2f}, Greedy {r['greedy']:.2f}; CONSTRUCT - MBR {r['c_minus_mbr'][0]:+.2f} [{r['c_minus_mbr'][1]:+.2f}, {r['c_minus_mbr'][2]:+.2f}]")
    print(f"- best beta {bs} -> {eb[bs]:.2f} ({eb[bs]-ev(C):+.2f} vs beta 1); best tau {ts} -> {et[ts]:.2f}; best k {ks} -> {ek[ks]:.2f}")
    print(f"- settings selected on MER2025-FG (beta 2.25 / tau 0.10 / k 2), minus CONSTRUCT: {r['transfer_beta225']:+.2f} / {r['transfer_tau010']:+.2f} / {r['transfer_k2']:+.2f}")
    print("- beta curve: " + ", ".join(f"{b}: {v:.2f}" for b, v in r["beta_curve"].items()), flush=True)
json.dump(out, open(f"{SP}/a7/emos_union_{BB}.json", "w"), indent=1, default=float)
