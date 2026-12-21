"""BALANCE (paper method from 2026-12-21; = V1, lambda = 1) on every run used in the F1 paper tables. Descriptive, aggregate only.

BALANCE: per clip, argmax over subsets of at most K_MAX = 6 distinct five-wheel signatures among CONSTRUCT's candidate pool (top
N_CAND = 12 in-vocabulary words by sample count, ties alphabetical; one representative word per signature, the most frequent) of
sum_w (E[P_w] + E[R_w]) against the 16 sampled answers (v31_corpus_construct.stats). BALANCE-lambda: sum_w (E[P_w] + lambda E[R_w]).
Clip-F = CONSTRUCT of the earlier draft (t3_score.construct_cell). MBR / TOP-K / VOTE from p13_mbr.decode, k-of-N and MultiMER as in
v16_tables. References (items files) used only for scoring.

Per run: EW-F and words of every decoder; paired bootstrap (2,000, seed 7) of BALANCE minus GREEDY / MBR / CLIP-F / TOP-K and of
BALANCE-lambda* minus KOFN* / THR*; novelty of BALANCE against the answers, Delta to MBR on novel / other / all clips, hybrid;
novel share and per-clip gain over MBR by crowd-diversity quintile; per-clip EW-F of BALANCE by crowd-entropy quintile (v9_extra
definitions); lambda sweep. Thinning of MER2025-FG references (v25_analyses rq3, 20 seeds, rng 7) and the transfer matrix of the
selected lambda for the 7B and 3B runs.
Usage: python -I v40_balance_paper.py SP SPEC.json OUT.json
SPEC: [[name, ds, labels, items], ...]; names 'BB/DS/tag'."""
import itertools, json, sys
from collections import defaultdict
from multiprocessing import Pool
import numpy as np

sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, OUT = sys.argv[1:4]
import v25_analyses as V  # noqa: E402
import v31_corpus_construct as CCm  # noqa: E402
from ew_metric import WHEELS  # noqa: E402
from p13_mbr import parse, decode as p13_decode  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import construct_cell, K_MAX  # noqa: E402
from v2_score import best_by_key  # noqa: E402
from v7_addendum4 import kofn, TAUS  # noqa: E402

LAMS = [0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0]


def init():
    V.init(SP)


def enum(S):
    """Clip-F decision and the BALANCE decision for every lambda in LAMS."""
    C = construct_cell(S, [], V.G_, V.EW_)
    refs, cands, cm = CCm.clip_struct(S)
    if not cands:
        return C, {lam: list(C) for lam in LAMS}
    rep = {}
    for x in cands:
        rep.setdefault(tuple(cm[x]), x)
    reps = list(rep.values()); subs, Ps, Rs = [], [], []
    for r in range(1, min(K_MAX, len(reps)) + 1):
        for comb in itertools.combinations(reps, r):
            p, rr, _ = CCm.stats(refs, CCm.masks_of(list(comb), cm)); subs.append(list(comb)); Ps.append(p.sum()); Rs.append(rr.sum())
    Ps, Rs = np.array(Ps), np.array(Rs)
    def pick(lam):  # near-ties (|diff| < 1e-9) go to the first subset in enumeration order, i.e. the smallest set
        o = Ps + lam * Rs
        return subs[int(np.flatnonzero(o >= o.max() - 1e-9)[0])]
    return C, {lam: pick(lam) for lam in LAMS}


def q5(x):
    x = np.asarray(x, float)
    return np.digitize(x, np.quantile(x, [.2, .4, .6, .8]))


def load(ds, lab, items):
    it = {json.loads(l)["key"]: json.loads(l) for l in open(items)}
    X = {k: r for k, r in best_by_key(lab).items() if r.get("ds") == ds and len(r["samples"]) >= 16 and k in it}
    keys = sorted(k for k in X if it[k].get("gt"))
    return keys, X, {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}, [it[k]["gt"] for k in keys]


def main():
    V.init(SP); ew, G = V.EW_, V.G_
    NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py")
    spec = json.load(open(SPEC)); out = {}; keep = {}
    for name, ds, lab, items in spec:
        keys, X, Xs, GT = load(ds, lab, items); n = len(keys)
        with Pool(4, initializer=init) as P:
            res = P.map(enum, [Xs[k] for k in keys], chunksize=8)
        Pd = {"CLIP-F": [r[0] for r in res], "BALANCE": [r[1][1.0] for r in res], "GREEDY": [parse(X[k].get("greedy") or "") for k in keys]}
        for k in keys:
            d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
            for m in ("TOPK", "VOTE", "MBR"):
                Pd.setdefault(m, []).append(d[m])
        SN = [[[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]] for k in keys]
        fast = Fast(ew, GT); one = np.ones(n)
        ewf = lambda Y: Fast.f(fast.pr(Y), one)  # noqa: E731
        lam_sc = {lam: ewf([r[1][lam] for r in res]) for lam in LAMS}
        kof = {kk: [kofn(Xs[k], kk) for k in keys] for kk in range(1, 17)}; ksc = {kk: ewf(v) for kk, v in kof.items()}
        thr = {t: [multimer_rule(s, t) for s in SN] for t in TAUS}; tsc = {t: ewf(v) for t, v in thr.items()}
        lb, kb, tb = max(lam_sc, key=lam_sc.get), max(ksc, key=ksc.get), max(tsc, key=tsc.get)
        Pd["BALANCE-lambda*"] = [r[1][lb] for r in res]; Pd["KOFN*"] = kof[kb]; Pd["THR*"] = thr[tb]
        PR = {m: fast.pr(v) for m, v in Pd.items()}; pt = {m: Fast.f(PR[m], one) for m in Pd}
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
        BS = {m: np.array([Fast.f(PR[m], w) for w in BW]) for m in Pd}
        dif = lambda a, b: [pt[a] - pt[b], *map(float, np.percentile(BS[a] - BS[b], [2.5, 97.5]))]  # noqa: E731
        row = dict(n=n, ewf=pt, words={m: float(np.mean([len(y) for y in v])) for m, v in Pd.items()},
                   best=dict(lam=lb, k=kb, tau=tb), lam_sweep=lam_sc,
                   ci={f"BALANCE-{m}": dif("BALANCE", m) for m in ("GREEDY", "MBR", "CLIP-F", "TOPK", "KOFN*", "THR*")})
        row["ci"].update({f"BALANCE-lambda*-{m}": dif("BALANCE-lambda*", m) for m in ("KOFN*", "THR*")})
        # novelty and quintiles (v9_extra definitions)
        sig = lambda Y: tuple(frozenset(ew.groups(Y, w)) for w in WHEELS)  # noqa: E731
        B, M = Pd["BALANCE"], Pd["MBR"]
        nov = np.array([all(sig(b) != sig(x) for x in Xs[k] if x) for k, b in zip(keys, B)])
        same = np.array([sig(b) == sig(m) for b, m in zip(B, M)])
        fb = np.array([ew.sample_f(g, b) for g, b in zip(GT, B)]); fm = np.array([ew.sample_f(g, m) for g, m in zip(GT, M)])
        sub = lambda mask, Y: Fast.f(Fast(ew, [g for g, z in zip(GT, mask) if z]).pr([y for y, z in zip(Y, mask) if z]), np.ones(int(mask.sum())))  # noqa: E731
        hyb = [b if z else m for b, m, z in zip(B, M, nov)]
        div, ent = [], []
        for k in keys:
            ss = [sig(s) for s in Xs[k] if s]; d = []
            for i in range(len(ss)):
                for j in range(i + 1, len(ss)):
                    inter = sum(len(x & y) for x, y in zip(ss[i], ss[j])); uni = sum(len(x | y) for x, y in zip(ss[i], ss[j]))
                    d.append(1 - inter / uni if uni else 0.0)
            div.append(float(np.mean(d)) if d else 0.0)
            cnt = {}
            for s in Xs[k]:
                for gg in ew.groups(s, "wheel1"):
                    cnt[gg] = cnt.get(gg, 0) + 1
            v = np.array(list(cnt.values()), float); ent.append(float(-(v / v.sum() * np.log(v / v.sum())).sum()) if len(v) else 0.0)
        dq, eq = q5(div), q5(ent); dl = fb - fm
        row["novelty"] = dict(novel=float(nov.mean()), same_sig_as_mbr_other=float(same[~nov].mean()),
                              d_novel=sub(nov, B) - sub(nov, M), d_other=sub(~nov, B) - sub(~nov, M), d_all=pt["BALANCE"] - pt["MBR"],
                              hybrid_minus_mbr=ewf(hyb) - pt["MBR"],
                              novel_by_div_q=[float(nov[dq == q].mean()) for q in range(5)], gain_by_div_q=[float(dl[dq == q].mean()) for q in range(5)],
                              fb_by_entropy_q=[float(fb[eq == q].mean()) for q in range(5)])
        out[name] = row; keep[name] = (ds, keys, Xs, GT, res)
        print(name, n, " ".join(f"{m} {pt[m]:.2f}" for m in ("GREEDY", "MBR", "CLIP-F", "BALANCE")),
              "| B-MBR {:+.2f} [{:+.2f},{:+.2f}]".format(*row["ci"]["BALANCE-MBR"]),
              f"| lambda* {lb} {pt['BALANCE-lambda*']:.2f}, k* {kb} {pt['KOFN*']:.2f}, tau* {tb} {pt['THR*']:.2f}",
              f"| novel {100 * nov.mean():.1f}%", flush=True)
    # transfer matrix of the selected lambda, per backbone (4 sets of seed 1)
    TM = defaultdict(dict)
    for name, row in out.items():
        bb = name.split("/")[0]
        for name2, row2 in out.items():
            if name2.split("/")[0] == bb and name2.split("/")[2] == name.split("/")[2]:
                TM[name][name2] = row2["lam_sweep"][row["best"]["lam"]] - row2["ewf"]["BALANCE"]
    # thinning of MER2025-FG references (group- and word-level, 20 seeds), selected lambda and gain over lambda = 1
    TH = {}
    for name, (ds, keys, Xs, GT, res) in keep.items():
        if ds != "MER2025-FG" or name.split("/")[0] not in ("7B", "3B"):
            continue
        rng = np.random.default_rng(7)
        for mode in ("group", "word"):
            for k in range(1, 7):
                rows = []
                for _ in range(20):
                    GTk = []
                    for g in GT:
                        if mode == "word":
                            GTk.append(list(rng.permutation(g)[:k]) if len(g) > k else list(g))
                        else:
                            by = defaultdict(list)
                            for x in g:
                                by[V.sig_word(x)].append(x)
                            grp = sorted((x for x in by if x is not None), key=lambda t: tuple(tuple(sorted(v)) for v in t))
                            kp = [grp[i] for i in rng.permutation(len(grp))[:k]] if len(grp) > k else grp
                            GTk.append([x for gg in kp for x in by[gg]] + by.get(None, []))
                    f = Fast(ew, GTk); one = np.ones(len(GTk))
                    el = {lam: Fast.f(f.pr([r[1][lam] for r in res]), one) for lam in LAMS}; lb = max(el, key=el.get)
                    rows.append(dict(words=float(np.mean([len(x) for x in GTk])), lam=lb, gain=el[lb] - el[1.0]))
                TH[f"{name}/{mode}_{k}"] = {m: float(np.mean([r[m] for r in rows])) for m in rows[0]}
                print("thin", name, mode, k, TH[f"{name}/{mode}_{k}"], flush=True)
    json.dump(dict(runs=out, transfer=TM, thinning=TH), open(OUT, "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
