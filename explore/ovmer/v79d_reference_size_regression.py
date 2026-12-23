"""Linear regression of the number of groups in a reference on three quantities of the answers, fitted on the other two MER benchmarks (2026-12-23; aggregates only).
Usage: python -I v79d_reference_size_regression.py DIR_WITH_v49_CLIP_FILES OUT.json"""
import json, sys
import numpy as np
D = ["MER2025-FG", "MER2026-FG", "OV-MERD+"]
def data(b, d):
    z = json.load(open(f"{sys.argv[1]}/{b}_{d}.json.clip")); return np.stack([np.ones(len(z["rg"]))] + [np.array(z["ft"][k], float) for k in ("answer", "union", "entropy")], 1), np.array(z["rg"], float)
def run(b):
    out = []
    for d in D:
        t = [data(b, x) for x in D if x != d]; w, *_ = np.linalg.lstsq(np.concatenate([a for a, _ in t]), np.concatenate([y for _, y in t]), rcond=None); X, y = data(b, d); p = X @ w; out.append((float(p.mean()), float(1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum())))
    return out
json.dump({b: run(b) for b in ("7B", "MC")}, open(sys.argv[2], "w"))
