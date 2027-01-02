"""How often do the 16 sampled answers of a clip agree on a word and on a group? First sampling run, five wheels, no labels read; aggregate output only.
 any_word / any_group : share of clips on which some word (some group, mean over wheels) is named by at least half of the answers
 maj_words            : words named by at least half of the answers; majority_output: the same after the fallback of p13_mbr.decode (most frequent word)
 sim_words            : mean Jaccard similarity of two answers on words; sim_groups: on (wheel, group) pairs pooled over the wheels (= 1 - diversity of the paper)
Usage: python -I v60_word_agreement.py SP SPEC.json OUT.json"""
import sys, json
from collections import Counter
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer"); SP, SPEC, OUT = sys.argv[1:4]
import v25_analyses as V  # noqa: E402
from p13_mbr import parse  # noqa: E402
from v2_score import best_by_key  # noqa: E402


def run(r):
    V.init(SP); G = V.G_; R = best_by_key(r[2]); R = list(R.values()) if isinstance(R, dict) else R; a = []
    for x in R:
        if not x.get("ok", True): continue
        S = [set(parse(s) if isinstance(s, str) else s) for s in x["samples"]]; n = len(S); c = Counter(w for s in S for w in s)
        if not c: continue
        M = [set((k, b) for k, m in enumerate(G.masks(s)) for b in range(12) if m >> b & 1) for s in S]; g = Counter(z for m in M for z in m); on = {k for k, _ in g}
        maj = sum(k >= n / 2 for k in c.values()); P = [(i, j) for i in range(n) for j in range(i)]
        sw = [len(S[i] & S[j]) / len(S[i] | S[j]) for i, j in P if S[i] | S[j]]; sg = [len(M[i] & M[j]) / len(M[i] | M[j]) for i, j in P if M[i] | M[j]]
        a.append((maj > 0, np.mean([any(v >= n / 2 for (k, _), v in g.items() if k == w) for w in on]) if on else np.nan, maj, max(1, min(6, maj)), np.mean(sw) if sw else np.nan, np.mean(sg) if sg else np.nan))
    m = np.nanmean(np.array(a, float), 0); return r[0], dict(clips=len(a), **{k: round(float(v), 4) for k, v in zip(("any_word", "any_group", "maj_words", "majority_output", "sim_words", "sim_groups"), m)})


if __name__ == "__main__":
    spec = [r for r in json.load(open(SPEC)) if r[0].startswith(("7B/", "MC/", "3B/", "G4/"))]
    with Pool(4) as p: out = dict(p.map(run, spec, chunksize=1))
    json.dump(out, open(OUT, "w"), indent=0); [print(k, v) for k, v in sorted(out.items())]
