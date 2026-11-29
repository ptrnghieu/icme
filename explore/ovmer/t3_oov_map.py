"""Knob O of tier 3: a map from out-of-vocabulary label strings to in-vocabulary ones, built WITHOUT ground truth.

PRE-REGISTERED 2026-11-29 with t3_score.py, before any tier-2 label exists. Frozen rule:
  - sources: every label string in the tier-2 label files (samples and greedy, all S and X) that is not in the emotion-wheel
    vocabulary (ew_metric.EW.in_vocab, i.e. the official format_mapping keys); strings of 1-3 words, letters, spaces and
    hyphens only;
  - targets: the in-vocabulary words (format_mapping keys);
  - encoder: intfloat/e5-large-v2, input "query: <word>", L2-normalised mean pooling (sentence-transformers);
  - each source maps to its most similar target if cosine >= 0.88; otherwise it is left unmapped (and dropped by the metric).
  The threshold is fixed here; the map is printed for inspection, and it may not be changed after any dev score is computed.
Prior art: MultiMER maps words with 211 hand-written rules (NORM_MAP); this map is automatic.
Usage: python t3_oov_map.py --labels l1.jsonl,l2.jsonl --mapping wheel_mapping.npz --out oov_map.json
"""
import argparse, json, os, re, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW  # noqa: E402
from p13_mbr import parse  # noqa: E402

THRESHOLD, MODEL = 0.88, "intfloat/e5-large-v2"
OK = re.compile(r"^[a-z][a-z\- ]*$")


def sources(paths, ew):
    c = {}
    for p in paths:
        for l in open(p):
            r = json.loads(l)
            texts = [t for ks in r.get("samples_k", []) for t in ks] or list(r.get("samples", []))
            texts += [r["greedy"]] if r.get("greedy") else []
            for t in texts:
                for x in parse(t):
                    if not ew.in_vocab(x) and OK.match(x) and len(x.split()) <= 3:
                        c[x] = c.get(x, 0) + 1
    return c


def build(src, targets, encode):
    S = sorted(src); T = sorted(targets)
    es, et = encode(S), encode(T)
    sim = es @ et.T; j = sim.argmax(1); best = sim[np.arange(len(S)), j]
    return {s: T[k] for s, k, b in zip(S, j, best) if b >= THRESHOLD}, dict(zip(S, best))


def main(a):
    ew = EW(a.mapping); src = sources(a.labels.split(","), ew); targets = [t for t in ew.fmt if OK.match(t)]
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(MODEL)
    enc = lambda xs: m.encode([f"query: {x}" for x in xs], normalize_embeddings=True, batch_size=256, convert_to_numpy=True)
    mp, best = build(src, targets, enc)
    json.dump(mp, open(a.out, "w"), ensure_ascii=False, indent=0, sort_keys=True)
    occ = sum(src.values()); cov = sum(v for k, v in src.items() if k in mp)
    print(f"out-of-vocabulary strings {len(src)} ({occ} occurrences); mapped {len(mp)} ({100 * cov / max(occ, 1):.1f}% of occurrences)")
    for k, v in sorted(src.items(), key=lambda z: -z[1])[:40]:
        print(f"  {k!r} x{v} -> {mp.get(k, '-')} (cos {best[k]:.3f})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--labels"); ap.add_argument("--mapping"); ap.add_argument("--out")
    main(ap.parse_args())
