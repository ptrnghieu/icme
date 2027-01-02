"""Gemma 4 E4B: the quantities behind the general sentences of sections 4.2 and 4.3, with the code of the other two models (aggregate output only, 2027-01-02).
Per run and benchmark: EW-F at levels 1 and 2, mean per-clip F-score, precision, recall and groups per wheel for MBR, Clip-F, the shared-rate decoder (v91: maximizer of J, no labels) and BALANCE; J of BALANCE and of the maximizer;
words per non-empty sampled answer and groups per wheel in an answer. Paired 95% intervals: 2,000 clip resamples shared across runs, differences averaged over runs.
Usage: python -I v99_gemma_checks.py cell SP SPEC_LIST.json NAME OUTDIR | join OUTDIR OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
MODE = sys.argv[1]; M_ = ("MBR", "CLIP-F", "JMAX", "BALANCE")


def cell(SP, SPEC, NAME, OD):
    R = {r[0]: r for r in json.load(open(SPEC))}; sys.argv = ["v49", SP, SPEC, "", "", *NAME.split("/")[:2]]
    import v49_checklist_balance as Q
    from ew_metric import WHEELS
    from t3_score import construct_cell
    from v7_addendum4 import mbr_pick
    Q.DS = NAME.split("/")[1]; keys, Gr, Xs, gt = Q.load(R[NAME][2], R[NAME][3]); n = len(keys); T = []
    for k in keys:
        S = Xs[k]; w = Q.dedupe(Q.ranked(S)[:12])
        if not w: T.append(None); continue
        idx = Q.subsets(len(w), 6); um = np.bitwise_or.reduce(Q.masks_of(w)[idx], axis=1); p, r = Q.pr(um, S); T.append((w, idx, um, p, r, np.array([[x > 0 for x in Q.G.masks(s)] for s in S]).mean(0)))
    Sw = sum(t[5] for t in T if t); at = lambda t, i: [t[0][j] for j in t[1][i] if j < len(t[0])]  # noqa: E731
    def obj(o): P = sum(t[3][i] for t, i in zip(T, o) if t) / Sw; r = sum(t[4][i] for t, i in zip(T, o) if t) / Sw; return float((2 * P * r / (P + r)).mean()), P, r
    bal = [None if t is None else Q.first((t[3] + t[4]).sum(1)) for t in T]; a = b = np.ones(5); best = (-1, None)
    for _ in range(40):
        o = [None if t is None else Q.first(t[3] @ (a / Sw) + t[4] @ (b / Sw)) for t in T]; J, P, r = obj(o)
        if J <= best[0] + 1e-10: break
        best = (J, o); a, b = 2 * r ** 2 / (P + r) ** 2, 2 * P ** 2 / (P + r) ** 2
    Y = {"MBR": [mbr_pick(Xs[k], Gr[k], Q.G) for k in keys], "CLIP-F": [construct_cell(Xs[k], [], Q.G, Q.ew) for k in keys], "JMAX": [at(t, i) if t else [] for t, i in zip(T, best[1])], "BALANCE": [at(t, i) if t else [] for t, i in zip(T, bal)]}
    rng = np.random.default_rng(7); W = np.stack([np.ones(n)] + [np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(2000)]).astype(float); S_, prof = {}, {}
    for lev in ("level1", "level2"):
        memo = {}
        def g(ys, w):
            s = set()
            for x in ys:
                if (x, w) not in memo: memo[x, w] = frozenset(Q.ew.groups([x], w, lev))
                s |= memo[x, w]
            return s
        RG = [[g(gt[k], w) for w in WHEELS] for k in keys]; ok = np.array([[bool(x) for x in r] for r in RG]); D = W @ ok; has = ok.any(1)
        for m, y in Y.items():
            G = [[g(v or [], w) for w in WHEELS] for v in y]; p = np.array([[len(q & r) / len(q) if q else 0. for q, r in zip(c, d)] for c, d in zip(G, RG)]); r = np.array([[len(q & r) / len(r) if r else 0. for q, r in zip(c, d)] for c, d in zip(G, RG)])
            A, B = (W @ (p * ok)) / D, (W @ (r * ok)) / D; S_[f"{lev}|{m}"] = 100 * (2 * A * B / (A + B)).mean(1)
            if lev == "level1":
                f = np.where(p + r > 0, 2 * p * r / np.maximum(p + r, 1e-12), 0.); S_[f"clip|{m}"] = 100 * (W[:, has] @ ((f * ok).sum(1)[has] / ok.sum(1)[has])) / W[:, has].sum(1)
                prof[m] = [100 * float(A[0].mean()), 100 * float(B[0].mean()), float(np.mean([len(x) for c in G for x in c])), float(np.mean([len(v or []) for v in y]))]
        if lev == "level1": ans = [len(g(s, w)) for k in keys for s in Xs[k] if s for w in WHEELS]; ref = [len(x) for c in RG for x in c]
    nw = [len(s) for k in keys for s in Xs[k] if s]
    np.savez(f"{OD}/{NAME.replace('/', '__')}.npz", keys=np.array(keys), meta=json.dumps(dict(name=NAME, n=n, profile=prof, J=dict(balance=100 * obj(bal)[0], jmax=100 * best[0]), words_per_answer=float(np.mean(nw)), groups_per_answer=float(np.mean(ans)), groups_per_reference=float(np.mean(ref)))), **S_)
    print(NAME, n, {m: round(float(S_[f"level1|{m}"][0]), 2) for m in M_}, flush=True)


def join(OD, OUT):
    import glob
    out, avg = {}, {}
    for ds in ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"):
        Z = [np.load(f, allow_pickle=False) for f in sorted(glob.glob(f"{OD}/*__{ds}__*.npz"))]; M = [json.loads(str(z["meta"])) for z in Z]; assert all(list(z["keys"]) == list(Z[0]["keys"]) for z in Z)
        c = lambda x: [round(float(x[0]), 3), *[round(float(v), 3) for v in np.percentile(x[1:], [2.5, 97.5])]]; o = dict(runs=len(Z), n=M[0]["n"])  # noqa: E731
        for lev in ("level1", "level2", "clip"):
            E = {m: np.mean([z[f"{lev}|{m}"] for z in Z], 0) for m in M_}; o[lev] = {m: round(float(v[0]), 3) for m, v in E.items()}; o[lev + "_diff"] = {f"{a}-{b}": c(E[a] - E[b]) for a, b in (("BALANCE", "MBR"), ("BALANCE", "CLIP-F"), ("JMAX", "CLIP-F"), ("BALANCE", "JMAX"))}
            if ds != "EmoS-MELD":
                for a, b in (("BALANCE", "MBR"), ("BALANCE", "CLIP-F"), ("JMAX", "CLIP-F"), ("BALANCE", "JMAX")): avg.setdefault(f"{lev}|{a}-{b}", []).append(E[a] - E[b])
        o["profile"] = {m: np.mean([x["profile"][m] for x in M], 0).round(3).tolist() for m in M_}; o["J"] = [x["J"] for x in M]
        for q in ("words_per_answer", "groups_per_answer", "groups_per_reference"): o[q] = [round(x[q], 3) for x in M]
        out[ds] = o
    out["average of the three OV-MER benchmarks"] = {k: [round(float(np.mean([x[0] for x in v])), 3), *[round(float(q), 3) for q in np.percentile(np.mean([x[1:] for x in v], 0), [2.5, 97.5])]] for k, v in avg.items()}
    json.dump(out, open(OUT, "w"), indent=1)


cell(*sys.argv[2:6]) if MODE == "cell" else join(*sys.argv[2:4])
