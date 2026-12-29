"""MiniCPM-o-2.6, three sampling runs (seed 1 = original, seeds 2-3 = notebook 42): every decoder of Table 1, same code and selection rules as for
Qwen2.5-Omni-7B (v43 joint clip bootstrap, v23 group voting, v68 Clip-F grid, v16 USC, v49 fusion). Step 1 (cell): one benchmark and run; the bootstrap
values stay in the scratchpad. Step 2 (join): mean +- SD over the runs and 95% intervals of the mean differences. Aggregate output only.
Usage: python -I v92_minicpm_runs.py cell SPEC.json INDEX OUTDIR | join OUTDIR OUT.json"""
import json, os, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"
BETAS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0]
SETS = ("MER2025-FG", "MER2026-FG", "OV-MERD+")


def cell(SPEC, idx, OD):
    sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
    import v40_balance_paper as B, v25_analyses as V
    from p13_mbr import parse, decode as p13_decode
    from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule
    from p16_density import Fast, construct_beta
    from v4_score import load_usc
    from v7_addendum4 import kofn, TAUS
    from v23_baselines import GW, group_vote
    V.init(SP); ew = V.EW_; gw = GW(ew); NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py")
    s = json.load(open(SPEC))[idx]; ds = s["ds"]; keys, X, Xs, GT = B.load(ds, s["labels"], s["items"]); n = len(keys); F = Fast(ew, GT); one = np.ones(n)
    f = lambda Y: float(Fast.f(F.pr(Y), one)); B.init(); res = [B.enum(Xs[k]) for k in keys]  # noqa: E731
    P = {"GREEDY": [parse(X[k].get("greedy") or "") for k in keys], "CLIP-F": [r[0] for r in res], "BALANCE": [r[1][1.0] for r in res],
         "GROUP-TOPK": [group_vote(Xs[k], ew, gw, "topk") for k in keys], "GROUP-MAJ": [group_vote(Xs[k], ew, gw, "maj") for k in keys]}
    for k in keys:
        d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
        for m in ("TOPK", "VOTE", "MBR"): P.setdefault(m, []).append(d[m])
    miss = {}
    for m, q in (("USC", "usc_self"), ("USCT", "usc_text")):
        if q not in s: continue
        U = load_usc(s[q], ds); miss[m] = sum(k not in U for k in keys); assert miss[m] == 0, (m, miss)
        P[m] = [Xs[k][U[k]["choice"]] for k in keys]
    if s.get("fuse"):
        Z = {r["key"]: r for r in map(json.loads, open(s["fuse"])) if r.get("ok") and r["ds"] == ds}; assert all(k in Z for k in keys); P["FUSE"] = [parse(Z[k]["labels"]) for k in keys]
    SN = {k: [[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]] for k in keys}; best = {}
    grid = {"KOFN*": {q: [kofn(Xs[k], q) for k in keys] for q in range(1, 17)}, "THR*": {float(t): [multimer_rule(SN[k], t) for k in keys] for t in TAUS},
            "CFB": {b: [construct_beta(Xs[k], [], ew, F, b, n_cand=12, kmax=6) for k in keys] for b in BETAS}, "BALANCE-lambda*": {l_: [r[1][l_] for r in res] for l_ in B.LAMS}}
    curve = {}
    for m, g in grid.items():
        sc = {q: f(v) for q, v in g.items()}; b = max(sc, key=sc.get); best[m] = b; P[m] = g[b]; curve[m] = {str(q): round(v, 4) for q, v in sc.items()}
    PR = {m: F.pr(v) for m, v in P.items()}; rng = np.random.default_rng(7); W = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]
    o = dict(ds=ds, run=s["run"], n=n, ewf={m: float(Fast.f(PR[m], one)) for m in PR}, words={m: float(np.mean([len(y) for y in v])) for m, v in P.items()}, best=best, curve=curve)
    np.savez(f"{OD}/{ds}__{s['run']}.npz", meta=json.dumps(o), keys=np.array(keys), **{m: np.array([Fast.f(PR[m], w) for w in W]) for m in PR}); print(ds, s["run"], {m: round(v, 2) for m, v in o["ewf"].items()}, best, flush=True)


def join(OD, OUT):
    out = {}
    for ds in SETS:
        Z = [np.load(f"{OD}/{ds}__{r}.npz", allow_pickle=False) for r in (1, 2, 3)]; M = [json.loads(str(z["meta"])) for z in Z]; assert all(list(z["keys"]) == list(Z[0]["keys"]) for z in Z)
        ms = list(M[0]["ewf"]) + ["FUSE"] * ("FUSE" not in M[0]["ewf"]); has = lambda m: [i for i in range(3) if m in M[i]["ewf"]]  # noqa: E731,B023
        q = lambda g, m: [M[i][g][m] for i in has(m)]  # noqa: E731,B023
        o = dict(n=M[0]["n"], runs=M, mean={m: float(np.mean(q("ewf", m))) for m in ms}, sd={m: float(np.std(q("ewf", m), ddof=1)) for m in ms}, words={m: float(np.mean(q("words", m))) for m in ms}, n_runs={m: len(has(m)) for m in ms}, ci={})
        for a, b in [("BALANCE", x) for x in ms if x != "BALANCE"] + [("BALANCE-lambda*", x) for x in ("KOFN*", "THR*", "CFB")]:
            i = has(b); d = np.mean([Z[j][a] - Z[j][b] for j in i], axis=0); o["ci"][f"{a}-{b}"] = [float(np.mean([M[j]["ewf"][a] - M[j]["ewf"][b] for j in i])), *map(float, np.percentile(d, [2.5, 97.5]))]
        out[ds] = o
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "cell": cell(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    else: join(sys.argv[2], sys.argv[3])
