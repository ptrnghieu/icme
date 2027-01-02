"""Numbers of Figure 2 for one clip: votes per group on the five wheels, expected precision and recall of the best set of each size, of BALANCE and of MBR.
Input and output hold clip content (MER terms): keep both outside the repository.
Usage: python fig2_case.py CASE_IN.json SP OUT.json"""
import json, sys
from collections import Counter
src, SP, out = sys.argv[1:4]; sys.argv = ["x", SP, SP + "/a24/spec.json", "-", "/dev/null", "7B", "OV-MERD+"]; sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../explore/ovmer"))
import numpy as np
import v49_checklist_balance as Q
c = json.load(open(src)); S = c["samples"][:16]; ew = Q.ew; T = Q.table(S); sz = (T[1] < len(T[0])).sum(1); v = T[3] + T[4]; g1 = lambda x: [x, (sorted(ew.groups([x], "wheel1")) or [""])[0]]  # noqa: E731


def pr(Y):
    P = R = 0
    for w in ew.wm:
        G, L = ew.groups(Y, w), [ew.groups(s, w) for s in S]; P += np.mean([len(G & x) / len(G) if G else 0 for x in L]); R += np.mean([len(G & x) / len(x) if x else 0 for x in L])
    return float(P / 5), float(R / 5)


best = {}
for m in range(1, 5): i = np.where(sz == m)[0]; b = i[Q.first(v[i])]; best[m] = (set(T[0][j] for j in T[1][b] if j < len(T[0])), float(T[3][b] / 5), float(T[4][b] / 5))
bal = Q.balance(S); assert set(bal) == set(c["U0"]) == best[4][0] and all(best[m][0] < best[m + 1][0] for m in (1, 2, 3)) and np.allclose(pr(bal), best[4][1:])
shown = [4, S.index(c["MBR"]), 5]; n = {w: Counter(g for s in S for g in ew.groups(s, w)) for w in ew.wm}
json.dump(dict(sub=c["sub"], answers=[[g1(x) for x in S[j]] for j in shown], more=16 - len(shown), wheels={w: [[g, n[w].get(g, 0), int(g in ew.groups(bal, w))] for g in sorted(set(ew.wm[w]["level1"].values()))] for w in ew.wm}, subsets=[best[m][1:] for m in (1, 2, 3)],
               balance=dict(zip(("p", "r"), pr(bal)), words=[g1(next(iter(best[m][0] - (best[m - 1][0] if m > 1 else set())))) for m in (1, 2, 3, 4)]), mbr=dict(zip(("p", "r"), pr(c["MBR"])), words=[g1(x) for x in c["MBR"]])), open(out, "w"))
