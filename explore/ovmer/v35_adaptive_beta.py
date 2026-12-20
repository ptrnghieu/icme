"""Exploratory (CPU, no prereg, not a paper result): adaptive-beta CONSTRUCT, Omni-7B, notebook 40 runs 2 and 3.
A  dataset-level beta from the declared reference density (mean groups per reference), mapping fitted on the other sets (LOSO);
   A1 natural sets only, A2 + controlled thinning points of MER2025-FG (7B run 1, v25 report).
B  clip-level beta_i = beta_D * exp(alpha * z_i), z_i = z-score of crowd entropy within the set; alpha chosen on the other three sets.
C  CC (corpus objective, beta 1) versus CONSTRUCT-beta at the same mean set size.
Usage: python -I adaptive.py SP OUT.json"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
import v25_analyses as V
import v31_corpus_construct as CCm
from p16_density import Fast, construct_beta
from v2_score import best_by_key
from p13_mbr import parse

SP, OUT = sys.argv[1], sys.argv[2]
U1, U2 = f"{SP}/up_161a7eab", f"{SP}/up_209613b9"
SRC = {"MER2025-FG": (f"{U1}/results-4", "A"), "OV-MERD+": (f"{U1}/results-2", "B"),
       "MER2026-FG": (f"{U2}/results", "D"), "EmoS-MELD": (f"{U2}/results-2", "C")}
GRID = [round(x, 3) for x in np.arange(0.25, 4.001, 0.125)]
THIN = [(0.72, 1.43), (1.30, 1.62), (1.73, 2.17), (1.99, 2.26), (2.12, 2.25)]   # MER2025-FG thinning, 7B run 1 (v25 report)
ALPHAS = [-1.0, -0.5, -0.25, 0.0, 0.25, 0.5, 1.0]
EWM = f"{SP}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"


def load(ds, tag):
    d, N = SRC[ds]
    it = {json.loads(l)["key"]: json.loads(l) for l in open(f"{d}/items_v27_{N}.jsonl")}
    X = {k: r for k, r in best_by_key(f"{d}/labels_{tag}_{N}.jsonl").items() if len(r["samples"]) >= 16 and k in it}
    keys = sorted(k for k in X if it[k].get("gt"))
    return keys, {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}, [it[k]["gt"] for k in keys]


_F = None
def _init(sp, gts):
    global _F
    V.init(sp); _F = Fast(V.EW_, gts)

def _grid_one(S):
    return [construct_beta(S, [], V.EW_, _F, b, n_cand=12, kmax=6) for b in GRID]


def main():
    V.init(SP); res = {}
    for tag in ("O7r2", "O7r3"):
        D = {}
        for ds in SRC:
            keys, Xs, GT = load(ds, tag)
            with Pool(4, initializer=_init, initargs=(SP, GT)) as P:
                preds = P.map(_grid_one, [Xs[k] for k in keys], chunksize=8)     # preds[i][j]: clip i at GRID[j]
            fast = Fast(V.EW_, GT); one = np.ones(len(keys)); ew = (lambda L, _f=fast, _o=one: Fast.f(_f.pr(L), _o))
            curve = [ew([p[j] for p in preds]) for j in range(len(GRID))]
            words = [float(np.mean([len(p[j]) for p in preds])) for j in range(len(GRID))]
            ent = np.array([V.entropy1([s for s in Xs[k] if s]) for k in keys]); z = (ent - ent.mean()) / (ent.std() + 1e-12)
            dens = float(np.mean([V.ng5(g) for g in GT]))
            # C: CC at beta 1
            A, ST, CL = CCm.run_set(keys, Xs); cc, _ = CCm.cc_full(A, ST, CL)
            D[ds] = dict(keys=keys, Xs=Xs, GT=GT, preds=preds, curve=curve, words=words, z=z, dens=dens, ew=ew,
                         cc_ew=ew(cc), cc_words=float(np.mean([len(c) for c in cc])), cc_extra=[len(c) - len(a) for c, a in zip(cc, A)])
            print(tag, ds, "density %.2f" % dens, "beta1 %.2f" % curve[GRID.index(1.0)], "best %.2f@%s" % (max(curve), GRID[int(np.argmax(curve))]),
                  "CC %.2f" % D[ds]["cc_ew"], flush=True)
        r = {}
        j1 = GRID.index(1.0)
        bstar = {ds: GRID[int(np.argmax(D[ds]["curve"]))] for ds in D}
        for ds in D:
            o = [s for s in D if s != ds]; d = D[ds]; base = d["curve"][j1]
            row = dict(density=d["dens"], beta_star=bstar[ds], best=max(d["curve"]), beta1=base)
            # A: linear map density -> beta* fitted on the other sets
            for name, pts in (("A1", [(D[s]["dens"], bstar[s]) for s in o]),
                              ("A2", [(D[s]["dens"], bstar[s]) for s in o] + (THIN if ds != "MER2025-FG" else []))):
                x, y = np.array(pts).T; b, a0 = np.polyfit(x, y, 1)
                bp = float(np.clip(a0 + b * d["dens"], GRID[0], GRID[-1])); jj = int(np.argmin([abs(g - bp) for g in GRID]))
                row[name] = dict(beta=GRID[jj], ew=d["curve"][jj], gain=d["curve"][jj] - base)
            # B: clip-level beta, alpha chosen on the other sets (mean gain), for beta_D = 1 and beta_D = beta* (Table B)
            def clipwise(dd, bD, al):
                js = [int(np.argmin([abs(g - bD * np.exp(al * zi)) for g in GRID])) for zi in dd["z"]]
                return dd["ew"]([p[j] for p, j in zip(dd["preds"], js)])
            for mode in ("b1", "bstar"):
                bD = (lambda s: 1.0) if mode == "b1" else (lambda s: bstar[s])
                ref = (lambda s: D[s]["curve"][j1]) if mode == "b1" else (lambda s: max(D[s]["curve"]))
                sc = {al: np.mean([clipwise(D[s], bD(s), al) - ref(s) for s in o]) for al in ALPHAS}
                al = max(ALPHAS, key=sc.get); v = clipwise(d, bD(ds), al)
                row["B_" + mode] = dict(alpha=al, ew=v, gain=v - ref(ds), train_gain=float(sc[al]),
                                        oracle_alpha=max(ALPHAS, key=lambda a_: clipwise(d, bD(ds), a_)))
            # C: CONSTRUCT-beta at CC's mean set size (linear interpolation on the grid)
            w = np.array(d["words"]); cvv = np.array(d["curve"]); k = int(np.searchsorted(w, d["cc_words"]))
            k = min(max(k, 1), len(w) - 1); t = (d["cc_words"] - w[k - 1]) / (w[k] - w[k - 1])
            beq = GRID[k - 1] + t * (GRID[k] - GRID[k - 1]); ewq = cvv[k - 1] + t * (cvv[k] - cvv[k - 1])
            q = np.quantile(d["z"], [0.2, 0.4, 0.6, 0.8]); qi = np.searchsorted(q, d["z"])
            row["C"] = dict(cc_ew=d["cc_ew"], cc_words=d["cc_words"], beta_same_size=float(beq), constructbeta_same_size=float(ewq),
                            cc_minus=float(d["cc_ew"] - ewq), cc_minus_beta1=float(d["cc_ew"] - base),
                            extra_by_entropy_quintile=[float(np.mean([e for e, b in zip(d["cc_extra"], qi) if b == k_])) for k_ in range(5)])
            r[ds] = row; print(tag, ds, json.dumps({k_: v_ for k_, v_ in row.items()}, default=float)[:900], flush=True)
        res[tag] = r
    json.dump(res, open(OUT, "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
