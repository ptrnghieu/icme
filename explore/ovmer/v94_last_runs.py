"""Last sampling runs of the paper (notebooks 42_09 to 42_11): LLM fusion of Qwen2.5-Omni-7B (runs 2, 3) and MiniCPM-o-2.6 (run 1), and greedy decoding / BALANCE of
Qwen2.5-Omni-7B with A+T and V+T on OV-MERD+ (runs 2, 3). Run 1 is rescored with the same code. Aggregates only; the MiniCPM-o value is also added to the cell files of v92.
Usage: python -I v94_last_runs.py SPEC.json V92DIR OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer"); SP = "/tmp/claude-0/s/963531029021/scratchpad"; SPEC, V92, OUT = sys.argv[1:4]; sys.argv = [sys.argv[0], SP, SPEC, "/dev/null"]
import v40_balance_paper as B, v25_analyses as V
from p13_mbr import parse
from p16_density import Fast
V.init(SP); ew = V.EW_; B.init(); S = json.load(open(SPEC)); out = {"fusion": {}, "modality": {}}
for r in S["fusion"]:
    keys, _, _, GT = B.load(r["ds"], r["labels"], r["items"]); Z = {x["key"]: x for x in map(json.loads, open(r["fuse"])) if x.get("ok") and x["ds"] == r["ds"]}; assert all(k in Z for k in keys)
    F = Fast(ew, GT); n = len(keys); P = [parse(Z[k]["labels"]) for k in keys]; PR = F.pr(P); e, w = float(Fast.f(PR, np.ones(n))), float(np.mean([len(y) for y in P]))
    out["fusion"].setdefault(r["model"], {}).setdefault(r["ds"], []).append(dict(run=r["run"], n=n, ewf=e, words=w)); print(r["model"], r["ds"], r["run"], n, round(e, 2), round(w, 2), flush=True)
    if r["model"] == "MC" and r["run"] == 1:
        f = f"{V92}/{r['ds']}__1.npz"; z = dict(np.load(f, allow_pickle=False)); assert list(z["keys"]) == keys; m = json.loads(str(z["meta"])); m["ewf"]["FUSE"], m["words"]["FUSE"] = e, w; z["meta"] = json.dumps(m)
        rng = np.random.default_rng(7); z["FUSE"] = np.array([Fast.f(PR, np.bincount(rng.integers(0, n, n), minlength=n).astype(float)) for _ in range(2000)]); np.savez(f, **z)
for r in S["modality"]:
    keys, X, Xs, GT = B.load("OV-MERD+", r["labels"], r["items"]); F = Fast(ew, GT); one = np.ones(len(keys)); R = [B.enum(Xs[k]) for k in keys]
    e = {"greedy": float(Fast.f(F.pr([parse(X[k].get("greedy") or "") for k in keys]), one)), "balance": float(Fast.f(F.pr([x[1][1.0] for x in R]), one))}
    out["modality"].setdefault(r["mod"], []).append(dict(run=r["run"], n=len(keys), **e)); print(r["mod"], r["run"], len(keys), {k: round(v, 2) for k, v in e.items()}, flush=True)
json.dump(out, open(OUT, "w"), indent=1)
