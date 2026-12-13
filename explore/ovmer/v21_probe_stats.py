"""Label-free diversity probe of an inner crowd (notebook 36, 2026-12-13). Reads extracted label files (t1_extract.py output) and,
per model, reports: words per non-empty answer; share of empty answers; mean number of distinct wheel-1 groups over the N answers of a
clip; share of clips whose N answers all have the same group signature (five wheels); share of clips on which CONSTRUCT (U0, the
paper's constants) returns a group signature that matches no answer ("novel"); mean size of the constructed set. No reference
label is read. Aggregate output only.
Usage: python v21_probe_stats.py --mapping wheel_mapping.npz --run NAME:labels.jsonl [--run ...] [--n 16] --out report.md
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import parse  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402


def stats(path, ew, G, n):
    R = {}
    for l in open(path):
        r = json.loads(l)
        if r.get("ok") and len(r.get("samples", [])) >= n:
            R[r["key"]] = r
    keys = sorted(R)
    Xs = {k: [parse(t) for t in R[k]["samples"][:n]] for k in keys}
    C = decode_all(Xs, keys, ew, G, "U0", {})
    sig = lambda L: tuple(frozenset(ew.groups(L, w)) for w in WHEELS)  # noqa: E731
    w1 = WHEELS[0]
    nonempty = [s for k in keys for s in Xs[k] if s]
    distinct = [len(set().union(*[set(ew.groups(s, w1)) for s in Xs[k] if s] or [set()])) for k in keys]
    same = [len({sig(s) for s in Xs[k] if s}) <= 1 for k in keys]
    novel = [all(sig(C[k]) != sig(s) for s in Xs[k] if s) for k in keys]
    return dict(clips=len(keys), answers=n, words_per_answer=float(np.mean([len(s) for s in nonempty])) if nonempty else 0.0,
                empty_share=1 - len(nonempty) / max(1, len(keys) * n), distinct_wheel1_groups=float(np.mean(distinct)),
                all_same_signature=float(np.mean(same)), novel=float(np.mean(novel)), construct_words=float(np.mean([len(C[k]) for k in keys])))


def main(a):
    ew = EW(a.mapping); G = Groups(ew); out = {}
    L = ["| run | clips | words/answer | empty answers | distinct wheel-1 groups (N answers) | clips with identical answers | novel clips (CONSTRUCT) | CONSTRUCT words |",
         "|---|---|---|---|---|---|---|---|"]
    for spec in a.run:
        name, path = spec.split(":", 1)
        s = stats(path, ew, G, a.n); out[name] = s
        L.append(f"| {name} | {s['clips']} | {s['words_per_answer']:.2f} | {100 * s['empty_share']:.1f}% | {s['distinct_wheel1_groups']:.2f} | "
                 f"{100 * s['all_same_signature']:.1f}% | {100 * s['novel']:.1f}% | {s['construct_words']:.2f} |")
    print("\n".join(L))
    open(a.out, "w").write(f"# Inner-crowd diversity probe (label-free; N = {a.n})\n\n" + "\n".join(L) + "\n")
    json.dump(out, open(a.out.replace(".md", ".json"), "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mapping"); ap.add_argument("--run", action="append", required=True); ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--out", required=True)
    main(ap.parse_args())
