"""Prereg 5 scorer (2026-12-16). Usage: python -I v20b_prereg5_fast.py SP spec.json out.md out.json.
Parallel run of v20_score.describe(budget=True) for prereg 5: same draws (rng seed 7, N=4 then N=8, 20 draws each), same metric."""
import sys, json, time
sys.path.insert(0, "/home/user/icme/explore/ovmer")
import numpy as np
from multiprocessing import Pool
from ew_metric import EW
from p13_mbr import decode as p13_decode, parse
from p16_density import Fast
from t3_score import Groups
from t4_score import decode_all
import v20_score as V
SP = sys.argv[1]; spec = json.load(open(sys.argv[2])); BOOT = 2000
ew = EW(f"{SP}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew)
a4 = json.load(open(f"{SP}/a4/spec7b_full.json"))
DATA = {}
def load(path):
    if path not in DATA:
        DATA[path] = V.load_set("OV-MERD+", path, None, a4)
    return DATA[path]
def sub_score(args):
    path, idx = args
    keys, X, Xs, GT = load(path)
    sub = {k: [Xs[k][i] for i in idx] for k in keys}
    d = decode_all(sub, keys, ew, G, "U0", {})
    return ew.corpus(GT, [d[k] for k in keys])[0]
def full(path):
    keys, X, Xs, GT = load(path); fast = Fast(ew, GT); n = len(keys); one = np.ones(n)
    P = {"CONSTRUCT": decode_all(Xs, keys, ew, G, "U0", {}), "GREEDY": {k: parse(X[k].get("greedy") or "") for k in keys}, "MBR": {}}
    for k in keys:
        P["MBR"][k] = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)["MBR"]
    PR = {m: fast.pr([P[m][k] for k in keys]) for m in P}
    BW = [np.bincount(np.random.default_rng(7 + i).integers(0, n, n), minlength=n).astype(float) for i in range(BOOT)]
    r = {"n": n, "words_answer": float(np.mean([len(t) for k in keys for t in Xs[k] if t]))}
    for m in PR:
        r[m] = (Fast.f(PR[m], one), *np.percentile([Fast.f(PR[m], w) for w in BW], [2.5, 97.5])); r[m + "_words"] = float(np.mean([len(P[m][k]) for k in keys]))
    return r, keys, PR, BW
if __name__ == "__main__":
    t0 = time.time(); jobs = []
    for name, p in spec["agrl"].items():
        rng = np.random.default_rng(7)
        for N in (4, 8):
            for _ in range(20):
                jobs.append((name, N, (p, sorted(rng.choice(16, N, replace=False).tolist()))))
    with Pool(4) as pool:
        res = pool.map(sub_score, [j[2] for j in jobs])
    print(f"subsets done {time.time()-t0:.0f}s", flush=True)
    out, L = {}, ["| backbone | CONSTRUCT N=16 [95% CI] | N=8 | N=4 | Greedy | MBR | words/answer | words CONSTRUCT | vs official CONSTRUCT [paired 95% CI] |", "|---|---|---|---|---|---|---|---|---|"]
    for name, p in spec["agrl"].items():
        r, keys, PR, BW = full(p); ro, keys_o, PRo, _ = full(spec["official"][name])
        assert keys == keys_o, (len(keys), len(keys_o))
        for N in (4, 8):
            r[f"N{N}"] = float(np.mean([v for j, v in zip(jobs, res) if j[0] == name and j[1] == N]))
        dd = [Fast.f(PR["CONSTRUCT"], w) - Fast.f(PRo["CONSTRUCT"], w) for w in BW]
        r["vs_official"] = (r["CONSTRUCT"][0] - ro["CONSTRUCT"][0], *np.percentile(dd, [2.5, 97.5])); r["official"] = ro
        out[name] = r
        L.append(f"| {name} | {r['CONSTRUCT'][0]:.2f} [{r['CONSTRUCT'][1]:.2f}, {r['CONSTRUCT'][2]:.2f}] | {r['N8']:.2f} | {r['N4']:.2f} | {r['GREEDY'][0]:.2f} | {r['MBR'][0]:.2f} | {r['words_answer']:.2f} | {r['CONSTRUCT_words']:.2f} | {r['vs_official'][0]:+.2f} [{r['vs_official'][1]:+.2f}, {r['vs_official'][2]:+.2f}] (official {ro['CONSTRUCT'][0]:.2f}; official Greedy {ro['GREEDY'][0]:.2f}, MBR {ro['MBR'][0]:.2f}) |")
        print(L[-1], f"{time.time()-t0:.0f}s", flush=True)
    open(sys.argv[3], "w").write("\n".join(L) + "\n"); json.dump(out, open(sys.argv[4], "w"), indent=1, default=float)
