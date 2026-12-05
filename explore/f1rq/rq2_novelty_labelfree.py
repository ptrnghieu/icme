"""F1 RQ2, label-free (reads no ground truth): how often is the CONSTRUCT (U0, frozen p13 version) set absent from the
sampled answers? Compared at the word level and at the wheel-1 group level. Usage: python -I rq2_novelty_labelfree.py WHEEL_NPZ LABELS.jsonl ..."""
import sys, json, numpy as np, importlib.util, collections
sys.path.insert(0, '/home/user/icme/explore/ovmer')
from ew_metric import EW
spec = importlib.util.spec_from_file_location('m', '/home/user/icme/explore/ovmer/p13_mbr.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ew = EW(sys.argv[1])
for path in sys.argv[2:]:
    R = [json.loads(l) for l in open(path)]
    n = nov_w = nov_g = nov_g1 = 0; src = []; ksz = []
    for r in R:
        S = [m.parse(x) for x in r["samples"]]; C = m.construct(S, m.parse(r["greedy"]) if r.get("greedy") else [], ew)
        if not C: continue
        n += 1
        Cw = set(C); Sw = [set(s) for s in S if s]
        sig = lambda L: tuple(frozenset(ew.groups(L, w)) for w in ('wheel1', 'wheel2', 'wheel3', 'wheel4', 'wheel5'))
        Cg = sig(C); Sg = [sig(s) for s in S if s]
        Cg1 = Cg[0]; Sg1 = [g[0] for g in Sg]
        nov_w += all(Cw != s for s in Sw); nov_g += all(Cg != s for s in Sg); nov_g1 += all(Cg1 != s for s in Sg1)
        # how many different samples are needed to cover the constructed words (greedy set cover)
        need, left = 0, set(Cw)
        while left:
            best = max(Sw, key=lambda s: len(s & left), default=set())
            if not best & left: break
            left -= best; need += 1
        src.append(need); ksz.append(len(C))
    print(f"{path.split('/')[-2]}/{path.split('/')[-1]}: clips {n}; CONSTRUCT set not among samples: words {100*nov_w/n:.1f}%, "
          f"wheel-1 groups {100*nov_g1/n:.1f}%, all-5-wheel group signature {100*nov_g/n:.1f}%; samples needed to cover its words: mean {np.mean(src):.2f}, "
          f"share needing >= 2: {100*np.mean(np.array(src) >= 2):.1f}%; mean set size {np.mean(ksz):.2f}")
