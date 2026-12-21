"""V1 scoring on every available run: CONSTRUCT, V1 (lambda = 1), V1-plugin (per-wheel lambda_w = (P~_w/R~_w)^2 from the crowd at
CONSTRUCT's decisions, label-free pool statistic), and a reporting grid of shared lambda. Exhaustive search over CONSTRUCT's pool,
equal wheel weights. References from notebook items files, used only for scoring. Usage: python -I v1all.py SPEC.json OUT.json"""
import sys, json, itertools
sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.path.insert(0, "/tmp/claude-0/s/963531029021/scratchpad/a18")
SPEC, OUT = sys.argv[1], sys.argv[2]
sys.argv = sys.argv[:1] + ["/tmp/claude-0/s/963531029021/scratchpad", "/dev/null"]
import clipadapt as CA
import numpy as np
from multiprocessing import Pool
import v25_analyses as V, v31_corpus_construct as CCm
from t3_score import construct_cell, K_MAX
from p16_density import Fast
from v2_score import best_by_key
from p13_mbr import parse
GRID = [0.6, 0.8, 1.0, 1.2, 1.4]

def enum(S):
    C = construct_cell(S, [], V.G_, V.EW_); refs, cands, cm = CCm.clip_struct(S); cm.update({x: V.G_.mask(x) for x in C if x not in cm})
    P, R, M = CCm.stats(refs, CCm.masks_of([x for x in C if x in cm], cm)); cst = (P, R, M)
    if not cands:
        return C, [C], np.zeros((1, 5)), np.zeros((1, 5)), cst
    rep = {}
    for x in cands:
        rep.setdefault(tuple(cm[x]), x)
    reps = list(rep.values()); subs, Ps, Rs = [], [], []
    for r in range(1, min(K_MAX, len(reps)) + 1):
        for comb in itertools.combinations(reps, r):
            p, rr, m = CCm.stats(refs, CCm.masks_of(list(comb), cm)); subs.append(list(comb)); Ps.append(p); Rs.append(rr)
    return C, subs, np.array(Ps), np.array(Rs), cst

def main():
    CA.init(CA.SP); spec = json.load(open(SPEC)); out = {}
    for entry in spec:
        name, ds, lab, items = entry[:4]; fixed = np.array(entry[4]) if len(entry) > 4 else None
        it = {json.loads(l)["key"]: json.loads(l) for l in open(items)}
        X = {k: r for k, r in best_by_key(lab).items() if r.get("ds") == ds and len(r["samples"]) >= 16 and k in it}
        keys = sorted(k for k in X if it[k].get("gt")); Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}; GT = [it[k]["gt"] for k in keys]
        with Pool(4, initializer=CA.init, initargs=(CA.SP,)) as P:
            res = P.map(enum, [Xs[k] for k in keys], chunksize=8)
        SPw = sum(r[4][0] for r in res); SRw = sum(r[4][1] for r in res); lam_w = (SPw / SRw) ** 2
        pick = lambda lw: [r[1][int(np.argmax((r[2] + r[3] * lw).sum(1)))] for r in res]  # noqa: E731
        fast = Fast(V.EW_, GT); n = len(keys); one = np.ones(n)
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(1000)]
        PC = fast.pr([r[0] for r in res]); base = Fast.f(PC, one); bC = np.array([Fast.f(PC, w) for w in BW])
        row = {"n": n, "C": base, "C_words": float(np.mean([len(r[0]) for r in res])), "lambda_w": lam_w.tolist()}
        for lab_, lw in ([("V1-loso", fixed)] if fixed is not None else [("V1", np.ones(5)), ("V1-plugin", lam_w)] + [(f"grid{g}", np.full(5, g)) for g in GRID]):
            Y = pick(lw); PL = fast.pr(Y); e = Fast.f(PL, one); d = np.array([Fast.f(PL, w) for w in BW]) - bC
            row[lab_] = (e, e - base, float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)), float(np.mean([len(y) for y in Y])))
        out[name] = row
        print(name, n, "C %.2f" % base, {k_: ("%.2f (%+.2f [%+.2f,%+.2f])" % v[:4]) for k_, v in row.items() if k_.startswith("V1")}, "lambda own", np.round(lam_w, 2).tolist(), "fixed", None if fixed is None else np.round(fixed, 2).tolist(), flush=True)
    json.dump(out, open(OUT, "w"), indent=1)

if __name__ == "__main__":
    main()
