"""Batch-level BALANCE and two theory checks (descriptive, aggregate only; 2026-12-21).

Per clip (exhaustive candidate family of BALANCE: subsets of at most 6 distinct five-wheel signatures of the top-12 pool) we keep
the expected per-wheel precision P[s, w] and recall R[s, w] of every candidate s against the 16 answers, and the expected evaluable
mass M[w] (v31_corpus_construct.stats).

1. BALANCE-batch(B): the clips are split into batches of B clips (10 random partitions). Within a batch, decisions start at BALANCE;
   the plug-in operating point (P~_w, R~_w) = sum_i P_i,w(d_i) / S_w, sum_i R_i,w(d_i) / S_w with S_w = sum_i M_i,w is computed on the
   batch, the weights a_w = 2 R~^2 / (P~ + R~)^2, b_w = 2 P~^2 / (P~ + R~)^2 are set (gradient of F at that point), and every clip is
   re-decided by argmax sum_w (a_w P_w + b_w R_w) / S_w; repeated until no decision changes (at most 30 rounds). B = 1 uses the clip's
   own plug-in point; B = n the whole benchmark. EW-F is computed on the whole benchmark; mean and SD over partitions.
2. SELECT-BALANCE: the 2x2 cell 'select one answer with the BALANCE objective' = argmax over the 16 answers and the greedy answer (the
   MBR candidate set) of sum_w (E[P_w] + E[R_w]); compared with MBR (select, per-clip expected F), CLIP-F and BALANCE.
3. Operating point: with the human references, per-wheel P_w, R_w of BALANCE's predictions -> lambda_pred,w = (P_w / R_w)^2 (the weight
   ratio b_w / a_w of the first-order theory at the true operating point), mean over wheels; compared with lambda* selected by grid
   (v40_balance_paper.LAMS) and with the label-free plug-in ratio (P~ / R~)^2 of the whole set.
Usage: python -I v44_batch_theory.py SP SPEC.json BB OUT.json   (SPEC as v40; runs named BB/<set>/seed1)"""
import itertools, json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, BB, OUT = sys.argv[1:5]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B0  # noqa: E402
import v25_analyses as V  # noqa: E402
import v31_corpus_construct as CCm  # noqa: E402
from p13_mbr import parse, decode as p13_decode  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import construct_cell, K_MAX  # noqa: E402

BS = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 0]  # 0 = whole benchmark
PARTS = 10


def enum2(args):
    S, greedy = args
    C = construct_cell(S, [], V.G_, V.EW_)
    refs, cands, cm = CCm.clip_struct(S)
    _, _, Mw = CCm.stats(refs, [0] * 5)
    subs, Ps, Rs = [], [], []
    if cands:
        rep = {}
        for x in cands:
            rep.setdefault(tuple(cm[x]), x)
        reps = list(rep.values())
        for r in range(1, min(K_MAX, len(reps)) + 1):
            for comb in itertools.combinations(reps, r):
                p, rr, _ = CCm.stats(refs, CCm.masks_of(list(comb), cm)); subs.append(list(comb)); Ps.append(p); Rs.append(rr)
    else:
        subs, Ps, Rs = [list(C)], [np.zeros(5)], [np.zeros(5)]
    # select with the BALANCE objective among the answers and the greedy answer (MBR's candidate set), in-vocabulary words only
    cand_sel = [[x for x in s if V.EW_.in_vocab(x)] for s in list(S) + [greedy]]
    sc = [float(np.sum(sum(CCm.stats(refs, V.G_.masks(y))[:2]))) if y else -1.0 for y in cand_sel]
    sel = cand_sel[int(np.argmax(sc))]
    return C, subs, np.array(Ps, np.float64), np.array(Rs, np.float64), np.asarray(Mw, np.float64), sel


def pick(P, R, a, b, Sw):
    o = (P * (a / Sw)).sum(1) + (R * (b / Sw)).sum(1)
    return int(np.flatnonzero(o >= o.max() - 1e-9)[0])


def batch_decode(E, idx, d0):
    d = {i: d0[i] for i in idx}
    Sw = np.maximum(sum(E[i][4] for i in idx), 1e-9)
    for _ in range(30):
        Pt = sum(E[i][2][d[i]] for i in idx) / Sw; Rt = sum(E[i][3][d[i]] for i in idx) / Sw
        den = np.maximum((Pt + Rt) ** 2, 1e-12); a = 2 * Rt ** 2 / den; b = 2 * Pt ** 2 / den
        new = {i: pick(E[i][2], E[i][3], a, b, Sw) for i in idx}
        if new == d:
            break
        d = new
    return d


def main():
    V.init(SP); ew = V.EW_; v40 = None
    try:
        v40 = json.load(open(SP + "/a20/v40.json"))["runs"]
    except Exception:
        pass
    out = {}
    for name, ds, lab, items in json.load(open(SPEC)):
        if not name.startswith(BB + "/"):
            continue
        keys, X, Xs, GT = B0.load(ds, lab, items); n = len(keys)
        with Pool(4, initializer=B0.init) as P:
            E = P.map(enum2, [(Xs[k], parse(X[k].get("greedy") or "")) for k in keys], chunksize=8)
        fast = Fast(ew, GT); one = np.ones(n)
        f = lambda Y: Fast.f(fast.pr(Y), one)  # noqa: E731
        bal = [pick(e[2], e[3], np.ones(5), np.ones(5), np.ones(5)) for e in E]
        Ybal = [E[i][1][bal[i]] for i in range(n)]
        Mbr = [p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)["MBR"] for k in keys]
        row = dict(n=n, ewf=dict(BALANCE=f(Ybal), MBR=f(Mbr), CLIP_F=f([e[0] for e in E]), SELECT_BALANCE=f([e[5] for e in E])),
                   words=dict(SELECT_BALANCE=float(np.mean([len(e[5]) for e in E])), BALANCE=float(np.mean([len(y) for y in Ybal]))))
        # operating point
        Pc, Rc, Mc = fast.pr(Ybal); W = Mc.sum(0); pw = (Pc * Mc).sum(0) / W; rw = (Rc * Mc).sum(0) / W
        Sw = sum(e[4] for e in E); pt = sum(E[i][2][bal[i]] for i in range(n)) / Sw; rt = sum(E[i][3][bal[i]] for i in range(n)) / Sw
        row["op"] = dict(true_P=pw.tolist(), true_R=rw.tolist(), lambda_pred=((pw / rw) ** 2).tolist(), lambda_pred_mean=float(np.mean((pw / rw) ** 2)),
                         plugin_P=pt.tolist(), plugin_R=rt.tolist(), lambda_plugin_mean=float(np.mean((pt / rt) ** 2)),
                         lambda_star=(v40[name]["best"]["lam"] if v40 and name in v40 else None))
        # batch decoding
        res = {}
        for Bsz in BS:
            sc, rounds = [], []
            for part in range(PARTS if Bsz not in (0,) else 1):
                perm = np.random.default_rng(part).permutation(n); size = n if Bsz == 0 else Bsz; dec = {}
                for s in range(0, n, size):
                    dec.update(batch_decode(E, list(perm[s:s + size]), bal))
                sc.append(f([E[i][1][dec[i]] for i in range(n)]))
                if Bsz == 1 and part:
                    break  # B = 1 does not depend on the partition
            res[str(Bsz or "all")] = [float(np.mean(sc)), float(np.std(sc)), len(sc)]
            print(name, "B", Bsz or "all", "%.2f +- %.2f" % tuple(res[str(Bsz or "all")][:2]), flush=True)
        row["batch"] = res; out[name] = row
        print(name, json.dumps({k: (round(v, 2) if isinstance(v, float) else v) for k, v in row["ewf"].items()}),
              "lambda_pred %.2f plugin %.2f star %s" % (row["op"]["lambda_pred_mean"], row["op"]["lambda_plugin_mean"], row["op"]["lambda_star"]), flush=True)
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
