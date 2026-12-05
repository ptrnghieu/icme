"""QA gate of the vLLM run (process v5 step 6; label-free, no ground truth read).
  verify : P(yes) of v2_verify.py (vLLM) vs t4_verify.py (transformers) on the same clips and candidates:
           Pearson r, mean |difference|, agreement of the VF decision (P(yes) < 0.1), one-side / None counts.
           PASS rule (fixed before the run): r >= 0.95 and decision agreement >= 95% on the smoke clips.
  files  : per output file: clips ok / failed, samples per clip, share of samples that ended by themselves, mean new tokens,
           mean prompt tokens, resolution fallbacks; printed examples go to the notebook only (MER-derived text).
Usage: python v2_qa.py verify --a verify_v.jsonl --b verify_hf.jsonl
       python v2_qa.py files --files f1.jsonl,f2.jsonl [--examples 2]
"""
import argparse, json, os
import numpy as np


def load(p):
    out = {}
    for l in open(p):
        r = json.loads(l)
        out[r["key"]] = r
    return out


def verify(a):
    A, B = load(a.a), load(a.b)
    x, y = [], []
    for k in sorted(set(A) & set(B)):
        if not (A[k].get("ok") and B[k].get("ok")):
            continue
        pb = dict(zip(B[k]["cands"], B[k]["p_yes"]))
        for c, p in zip(A[k]["cands"], A[k]["p_yes"]):
            if p is not None and c in pb:
                x.append(p); y.append(pb[c])
    x, y = np.array(x), np.array(y)
    if not len(x):
        print("verify QA: no common (clip, candidate) pairs -> FAIL"); return
    r = float(np.corrcoef(x, y)[0, 1]) if len(x) > 2 else float("nan"); agree = float(np.mean((x < 0.1) == (y < 0.1)))
    one = sum(A[k].get("n_one_side", 0) for k in A); none = sum(A[k].get("n_none", 0) for k in A)
    ok = r >= 0.95 and agree >= 0.95
    print(f"verify QA: {len(x)} (clip, candidate) pairs | Pearson r {r:.3f} | mean |diff| {np.mean(np.abs(x - y)):.3f} | "
          f"VF decision agreement {100 * agree:.1f}% | vLLM one-side {one}, None {none} | {'PASS' if ok else 'FAIL'}")


def files(a):
    for f in a.files.split(","):
        if not os.path.exists(f):
            print(os.path.basename(f), "missing"); continue
        R = list(load(f).values()); ok = [r for r in R if r.get("ok")]
        if not ok:
            print(os.path.basename(f), f"clips {len(R)}, none ok", R[:1]); continue
        S = [s for r in ok for s in r.get("samples", [])]; en = [e for r in ok for e in r.get("ended", [])]
        nt = [t for r in ok for t in r.get("n_tok", [])]
        print(f"{os.path.basename(f)}: clips ok {len(ok)}, failed {len(R) - len(ok)} | samples/clip {len(S) / len(ok):.1f} | "
              f"ended {100 * np.mean(en) if en else float('nan'):.1f}% | new tokens {np.mean(nt) if nt else float('nan'):.0f} | "
              f"prompt tokens {np.mean([r.get('prompt_tokens', 0) for r in ok]):.0f} | resolution fallbacks "
              f"{sum(1 for r in ok if r.get('max_pixels'))} | empty samples {100 * np.mean([not str(s).strip() for s in S]) if S else 0:.1f}%")
        for r in ok[: a.examples]:  # notebook only; never commit
            print("   greedy:", repr(str(r.get("greedy"))[:250]))
            for s in r.get("samples", [])[:2]:
                print("   sample:", repr(str(s)[:250]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["verify", "files"])
    ap.add_argument("--a"); ap.add_argument("--b"); ap.add_argument("--files"); ap.add_argument("--examples", type=int, default=2)
    a = ap.parse_args()
    verify(a) if a.mode == "verify" else files(a)
