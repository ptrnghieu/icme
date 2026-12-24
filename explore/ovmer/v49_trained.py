"""Items 12-13 with BALANCE: 16 answers of AffectGPT-RL and of the frozen Omni-7B on the 532 OV-MERD+ clips (AffectGPT SFT answers are not
in this container; its MBR / CLIP-F values stay those of v25). Single answer = mean over the 16 answers. MBR without a greedy answer for
AffectGPT-RL (none exists); for Omni-7B both with and without. Five wheels. Aggregate output only.
Usage: python -I v49_trained.py SP SPEC.json AGRL_LABELS OUT.json [NAME=LABELS ...]   (extra sets of answers on the same clips, scored alike;
for each of them also the paired difference to one answer of AffectGPT-RL)"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, AG, OUT = sys.argv[1:5]; EXTRA = [x.split('=', 1) for x in sys.argv[5:]]
sys.argv = [sys.argv[0], SP, SPEC, "-", "/dev/null", "7B", "OV-MERD+"]
import v49_checklist_balance as Q  # noqa: E402
V, G, ew, Fast = Q.V, Q.G, Q.ew, Q.Fast


def main():
    spec = [r for r in json.load(open(SPEC)) if r[0] == "7B/OV-MERD+/seed1"][0]; k7, g7, x7, gt = Q.load(spec[2], spec[3])
    ka, _, xa, _ = Q.load(AG, spec[3]); out = {}; ref = None
    more = [(nm, *(lambda z: (z[0], z[2]))(Q.load(p, spec[3]))) for nm, p in EXTRA]
    for name, keys, X in (("AffectGPT-RL", ka, xa), ("Qwen2.5-Omni-7B", k7, x7), *more):
        GT = [gt[k] for k in keys]; n = len(keys); fast = Fast(ew, GT); one = np.ones(n); f = lambda Y: Fast.f(fast.pr(Y), one)  # noqa: E731
        S_ = [X[k] for k in keys]; rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
        TB = [Q.table(S) for S in S_]; lam = {l_: [Q.pick(T, T[3] + l_ * T[4]) if T else [] for T in TB] for l_ in Q.LAM}; B = lam[1.0]
        C = [Q.construct_cell(S, [], G, ew) for S in S_]; M = [Q.mbr_pick(S, [], G) for S in S_]
        PR = {m: fast.pr(v) for m, v in dict(B=B, C=C, M=M).items()}; ans = [fast.pr([S[j] for S in S_]) for j in range(16)]
        single = [Fast.f(p, one) for p in ans]; boot = lambda a, b: list(map(float, np.percentile([Fast.f(PR[a], w) - (np.mean([Fast.f(p, w) for p in ans]) if b == "S" else Fast.f(PR[b], w)) for w in BW], [2.5, 97.5])))  # noqa: E731
        s1 = [[Q.sig(x) for x in S if x] for S in S_]; ls = {l_: f(v) for l_, v in lam.items()}
        fcl = lambda Y, g: float(Q.clip_f(np.array([G.masks(Y)], dtype=np.int64), g)[0])  # noqa: E731
        os_ = [max([s for s in S if s] or [[]], key=lambda y: fcl(y, g)) for S, g in zip(S_, GT)]; oc = [Q.oracle_set(S, g)[0] for S, g in zip(S_, GT)]
        reg = []
        for S, T in zip(S_, TB):
            A_ = [q for q in [[x for x in s if ew.in_vocab(x)] for s in S] if q]
            if A_:
                u = [Q.U(a, S) for a in A_]; T2 = Q.table(S, extra=A_[int(np.argmax(u))]); reg.append(float((T2[3] + T2[4]).max() / 10 * 100) - max(u))
        w = lambda Y: float(np.mean([len(y) for y in Y]))  # noqa: E731
        cov = [V.cov5([x for s in S for x in s], g) for S, g in zip(S_, GT)]
        out[name] = dict(n=n, single=float(np.mean(single)), single_sd=float(np.std(single, ddof=1)), single_max=max(single), mbr=f(M), clipf=f(C), balance=f(B), best=[max(ls, key=ls.get), max(ls.values())], b_minus_s=[f(B) - float(np.mean(single)), *boot("B", "S")],
                         b_minus_m=[f(B) - f(M), *boot("B", "M")], b_minus_c=[f(B) - f(C), *boot("B", "C")], words=dict(single=float(np.mean([len(s) for S in S_ for s in S])), mbr=w(M), clipf=w(C), balance=w(B)),
                         identical=float(np.mean([len(set(z)) == 1 and len(z) == 16 for z in s1])), new=float(np.mean([all(Q.sig(y) != t for t in z) for y, z in zip(B, s1)])), new_clipf=float(np.mean([all(Q.sig(y) != t for t in z) for y, z in zip(C, s1)])),
                         groups=float(np.mean([V.ng5([x for s in S for x in s]) for S in S_])), coverage=float(np.mean([c for c in cov if c is not None])), oracle_sel=f(os_), oracle_con=f(oc), regret=float(np.mean(reg)))
        if ref is None: ref = (keys, [np.mean([Fast.f(p, w) for p in ans]) for w in [one, *BW]])
        assert keys == ref[0]; d = {m: np.array([Fast.f(PR[k], w) for w in [one, *BW]]) - np.array(ref[1]) for m, k in (("balance", "B"), ("clipf", "C"), ("mbr", "M"))}
        out[name]["minus_one_answer_of_AffectGPT-RL"] = {m: [float(v[0]), *map(float, np.percentile(v[1:], [2.5, 97.5]))] for m, v in d.items()}
        print(name, json.dumps(out[name]), flush=True)
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
