"""Sensitivity of V1-exact (exhaustive) to the shared weight lambda: per clip maximise sum_w (P_iw + lambda R_iw).
Reporting only (no selection). Omni-7B, notebook 40 runs 2-3; references only for scoring; paired bootstrap 95% CI vs CONSTRUCT."""
import sys, json, itertools
sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.path.insert(0, "/tmp/claude-0/s/963531029021/scratchpad/a18")
sys.argv = sys.argv[:1] + ["/tmp/claude-0/s/963531029021/scratchpad", "/dev/null"]
import clipadapt as CA
import numpy as np
from multiprocessing import Pool
import v25_analyses as V, v31_corpus_construct as CCm
from t3_score import construct_cell, K_MAX
from p16_density import Fast
LAMS = [0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 2.0]

def job(S):
    C = construct_cell(S, [], V.G_, V.EW_); refs, cands, cm = CCm.clip_struct(S); cm.update({x: V.G_.mask(x) for x in C if x not in cm})
    if not cands:
        return [C] * len(LAMS), C
    rep = {}
    for x in cands:
        rep.setdefault(tuple(cm[x]), x)
    reps = list(rep.values()); subs, pr = [], []
    for r in range(1, min(K_MAX, len(reps)) + 1):
        for comb in itertools.combinations(reps, r):
            P, R, M = CCm.stats(refs, CCm.masks_of(list(comb), cm)); subs.append(list(comb)); pr.append((P.sum(), R.sum()))
    pr = np.array(pr)
    return [subs[int(np.argmax(pr[:, 0] + l * pr[:, 1] + 0 * np.arange(len(pr))))] for l in LAMS], C

CA.init(CA.SP); out = {}
for tag in ("O7r2", "O7r3"):
    for ds in CA.SRC:
        keys, Xs, GT = CA.load(ds, tag)
        with Pool(4, initializer=CA.init, initargs=(CA.SP,)) as P:
            res = P.map(job, [Xs[k] for k in keys], chunksize=8)
        fast = Fast(V.EW_, GT); n = len(keys); one = np.ones(n)
        PC = fast.pr([r[1] for r in res]); base = Fast.f(PC, one)
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(1000)]
        bC = np.array([Fast.f(PC, w) for w in BW]); row = {"C": base}
        for j, l in enumerate(LAMS):
            PL = fast.pr([r[0][j] for r in res]); e = Fast.f(PL, one); d = np.array([Fast.f(PL, w) for w in BW]) - bC
            row[str(l)] = (e - base, float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)), float(np.mean([len(r[0][j]) for r in res])))
        out[f"{tag}/{ds}"] = row
        print(tag, ds, "C %.2f" % base, " ".join("%s:%+.2f[%+.2f]" % (l, row[str(l)][0], row[str(l)][1]) for l in LAMS), flush=True)
json.dump(out, open("/tmp/claude-0/s/963531029021/scratchpad/a18/lamsweep.json", "w"), indent=1)
