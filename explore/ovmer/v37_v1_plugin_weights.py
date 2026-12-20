"""Diagnostic: V1 with the plug-in weight lambda_w = (P~_w / R~_w)^2 estimated label-free from the crowd at CONSTRUCT's decisions
(pool statistic), versus V1-exact (lambda = 1). Exhaustive search, wheel weights c_w = 1 / sum_j M_jw."""
import sys, json, itertools
sys.path.insert(0, "/home/user/icme/explore/ovmer"); sys.path.insert(0, "/tmp/claude-0/s/963531029021/scratchpad/a18")
sys.argv = sys.argv[:1] + ["/tmp/claude-0/s/963531029021/scratchpad", "/dev/null"]
import clipadapt as CA
import numpy as np
from multiprocessing import Pool
import v25_analyses as V, v31_corpus_construct as CCm
from t3_score import construct_cell, K_MAX
from p16_density import Fast
W = None

def setw(w):
    global W; W = w

def best(S, lam, cw):
    C = construct_cell(S, [], V.G_, V.EW_); refs, cands, cm = CCm.clip_struct(S); cm.update({x: V.G_.mask(x) for x in C if x not in cm})
    if not cands:
        return C
    rep = {}
    for x in cands:
        rep.setdefault(tuple(cm[x]), x)
    reps = list(rep.values()); b = (-1e9, reps[:1])
    for r in range(1, min(K_MAX, len(reps)) + 1):
        for comb in itertools.combinations(reps, r):
            P, R, M = CCm.stats(refs, CCm.masks_of(list(comb), cm)); v = float(np.sum(cw * (P + lam * R)))
            if v > b[0] + 1e-12:
                b = (v, list(comb))
    return b[1]

def job(a):
    S, lam, cw = a; return best(S, np.array(lam), np.array(cw))

CA.init(CA.SP); out = {}
for tag in ("O7r2", "O7r3"):
    for ds in CA.SRC:
        keys, Xs, GT = CA.load(ds, tag)
        SP_, SR_, SM_ = np.zeros(5), np.zeros(5), np.zeros(5)
        for k in keys:
            S = Xs[k]; refs, cands, cm = CCm.clip_struct(S); C = construct_cell(S, [], V.G_, V.EW_); cm.update({x: V.G_.mask(x) for x in C if x not in cm})
            P, R, M = CCm.stats(refs, CCm.masks_of([x for x in C if x in cm], cm)); SP_ += P; SR_ += R; SM_ += M
        lam = ((SP_ / SR_) ** 2).tolist(); cw = (1 / SM_ * len(keys)).tolist()
        fast = Fast(V.EW_, GT); one = np.ones(len(keys)); res = {}
        C = [construct_cell(Xs[k], [], V.G_, V.EW_) for k in keys]; base = Fast.f(fast.pr(C), one)
        with Pool(4, initializer=CA.init, initargs=(CA.SP,)) as Pp:
            for name, l_, c_ in (("V1-exact-cw", [1.0] * 5, cw), ("V1-plugin", lam, cw)):
                Y = Pp.map(job, [(Xs[k], l_, c_) for k in keys], chunksize=8)
                res[name] = (Fast.f(fast.pr(Y), one) - base, float(np.mean([len(y) for y in Y])))
        out[f"{tag}/{ds}"] = dict(base=base, lam=lam, **res)
        print(tag, ds, "lambda", [round(x, 2) for x in lam], {k: (round(v[0], 2), round(v[1], 2)) for k, v in res.items()}, flush=True)
json.dump(out, open("/tmp/claude-0/s/963531029021/scratchpad/a18/v1plugin.json", "w"), indent=1)
