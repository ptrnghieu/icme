# DEV ONLY. Which label-free signals separate correct from wrong candidate labels beyond sample frequency?
# Unit: (clip, candidate label in the 12-candidate pool). Target: hit = share of wheels on which the label's group is in the GT groups (>= 0.5 -> positive).
import sys, json, csv, numpy as np, collections
sys.path.insert(0, "/home/user/icme/explore/ovmer")
from ew_metric import EW, WHEELS; from p13_mbr import parse; from t3_score import N_CAND
from t4_score import auroc, oof_logistic
ew = EW(sys.argv[1])
recs = {json.loads(l)["key"]: [parse(t) for t in json.loads(l)["samples"][:16]] for l in open(sys.argv[2]) if json.loads(l).get("ok")}
rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(sys.argv[3], encoding="utf-8"))}
pyes = {}
for f in sys.argv[4:]:
    for l in open(f):
        r = json.loads(l); pyes[r["key"]] = dict(zip(r["cands"], r["p_yes"]))
F = collections.defaultdict(list); Y = []
for k, S in recs.items():
    gt = rows[k.split(":", 1)[1]]; gg = [ew.groups(gt, w) for w in WHEELS]
    cnt = collections.Counter(x for s in S for x in set(s) if ew.in_vocab(x))
    pool = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0]))][:N_CAND]
    ne = [s for s in S if s]
    gfreq = [collections.Counter(g for s in ne for g in ew.groups(s, w)) for w in WHEELS]
    for x in pool:
        xg = [ew.groups([x], w) for w in WHEELS]
        hit = np.mean([bool(a & b) for a, b in zip(xg, gg) if b]) if any(gg) else 0
        Y.append(int(hit >= 0.5))
        F["label frequency"].append(cnt[x] / 16)
        F["group frequency (mean over wheels)"].append(np.mean([max((gfreq[w][g] for g in xg[w]), default=0) / max(len(ne), 1) for w in range(5)]))
        pos = [s.index(x) / max(len(s) - 1, 1) for s in S if x in s]
        F["mean relative position in list (lower = earlier)"].append(-np.mean(pos))
        F["first in list share"].append(np.mean([s[0] == x for s in S if s]))
        F["list length when present (shorter lists)"].append(-np.mean([len(s) for s in S if x in s]))
        F["P(yes) self-verification"].append(pyes.get(k, {}).get(x, 0.5))
        sz = [len(s) for s in ne]; F["clip: mean list length"].append(np.mean(sz) if sz else 0)
        F["clip: dispersion (distinct groups wheel1)"].append(len(gfreq[0]))
Y = np.array(Y); print(f"pairs {len(Y)}, positive rate {Y.mean():.3f}")
for n, v in F.items(): print(f"AUROC {auroc(Y, v):.3f}  {n}")
base = ["label frequency"]
for extra in [["group frequency (mean over wheels)"], ["mean relative position in list (lower = earlier)"], ["P(yes) self-verification"],
              ["group frequency (mean over wheels)", "mean relative position in list (lower = earlier)", "P(yes) self-verification", "first in list share", "list length when present (shorter lists)", "clip: mean list length", "clip: dispersion (distinct groups wheel1)"]]:
    X = np.column_stack([F[c] for c in base + extra]); print(f"OOF logistic AUROC {auroc(Y, oof_logistic(X, Y)):.3f}  frequency + {extra if len(extra) < 3 else 'all'}")
