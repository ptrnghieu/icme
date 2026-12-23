"""How often do the 16 answers agree on a word / on a group (level 1, five wheels)? No labels read; aggregate output only.
Usage: python -I v60_word_agreement.py SP SPEC.json"""
import sys, json, numpy as np
from collections import Counter
sys.path.insert(0, "/home/user/icme/explore/ovmer"); SP, SPEC = sys.argv[1:3]
import v25_analyses as V
from p13_mbr import parse, decode
from v2_score import best_by_key
V.init(SP); G, ew = V.G_, V.EW_
print("run | clips | any word >= 8/16 | words >= 8/16 | majority output | top word share | any group >= 8/16 (mean wheels) | groups >= 8/16 | top group share | pairwise Jaccard word / group")
for r in json.load(open(SPEC)):
    if not r[0].startswith(("7B/", "MC/")): continue
    R = best_by_key(r[2]) if isinstance(r[2], str) else r[2]; R = list(R.values()) if isinstance(R, dict) else R
    a = []
    for x in R:
        if not x.get("ok", True): continue
        S = [set(parse(s) if isinstance(s, str) else s) for s in x["samples"]]; S = [s for s in S]; n = len(S)
        c = Counter(w for s in S for w in s)
        if not c: continue
        maj = [w for w, k in c.items() if k >= n / 2]; M = [G.masks(s) for s in S]; gw, gk, gt, jg = [], [], [], []
        for w in range(5):
            cg = Counter(b for m in M for b in range(12) if m[w] >> b & 1)
            if cg: gw.append(any(k >= n / 2 for k in cg.values())); gk.append(sum(k >= n / 2 for k in cg.values())); gt.append(max(cg.values()) / n)
        jw = [len(S[i] & S[j]) / max(1, len(S[i] | S[j])) for i in range(n) for j in range(i)]
        for w in range(5):
            jg.append(np.mean([(M[i][w] & M[j][w]).bit_count() / max(1, (M[i][w] | M[j][w]).bit_count()) for i in range(n) for j in range(i)]))
        a.append((bool(maj), len(maj), max(1, min(6, len(maj))), max(c.values()) / n, np.mean(gw) if gw else 0, np.mean(gk) if gk else 0, np.mean(gt) if gt else 0, np.mean(jw), np.mean(jg)))
    A = np.array(a, float); m = A.mean(0); print(f"{r[0]:22s} | {len(A)} | {100*m[0]:.0f}% | {m[1]:.2f} | {m[2]:.2f} | {m[3]:.2f} | {100*m[4]:.0f}% | {m[5]:.2f} | {m[6]:.2f} | {m[7]:.2f} / {m[8]:.2f}", flush=True)
