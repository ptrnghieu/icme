"""Smoke QA gate of prereg 4 (ideas/F1_prereg4_2026-12-12.md section 3b), label-free.
For one condition (description file + extracted-label file of the smoke clips): every smoke clip ok with 16 samples; >= 95% of samples
end with a stop token; median sample length 30-600 tokens (--min_tok/--max_tok; 3-48 for the AffectGPT-matched prompt); CJK characters < 5% of all characters; >= 80% of samples with >= 1 extracted
word. Prints one line ending in PASS or FAIL; --examples N prints N descriptions and label lists (notebook only: MER-derived text).
Usage: python v15_smoke_qa.py --descs smoke_desc.jsonl --labels smoke_labels.jsonl --n_clips 6 [--examples 3] [--name cond]
"""
import argparse, json, re, statistics

CJK = re.compile(r"[぀-ヿ㐀-䶿一-鿿가-힯]")


def stats(descs, labels, n_clips, min_tok=30, max_tok=600):
    R = {r["key"]: r for r in descs if r.get("ok") and len(r.get("samples", [])) >= 16}
    L = {r["key"]: r for r in labels}
    ended = [e for r in R.values() for e in r["ended"]]
    ntok = [n for r in R.values() for n in r["n_tok"]]
    text = "".join(s for r in R.values() for s in r["samples"])
    lab = [s for k in R if k in L for s in L[k]["samples"][:16]]
    out = dict(clips_ok=len(R), n_clips=n_clips,
               ended=sum(ended) / len(ended) if ended else 0.0,
               med_tok=statistics.median(ntok) if ntok else 0,
               cjk=len(CJK.findall(text)) / max(1, len(text)),
               nonempty=sum(1 for s in lab if s) / len(lab) if lab else 0.0)
    out["pass"] = (out["clips_ok"] == n_clips and out["ended"] >= 0.95 and min_tok <= out["med_tok"] <= max_tok and out["cjk"] < 0.05
                   and out["nonempty"] >= 0.80)
    return out, R, L


def main(a):
    descs = [json.loads(l) for l in open(a.descs)]
    try:
        labels = [json.loads(l) for l in open(a.labels)]
    except FileNotFoundError:
        labels = []
    s, R, L = stats(descs, labels, a.n_clips, a.min_tok, a.max_tok)
    print(f"smoke {a.name}: clips ok {s['clips_ok']}/{s['n_clips']} | ended {100 * s['ended']:.1f}% | median tokens {s['med_tok']} | "
          f"CJK {100 * s['cjk']:.2f}% | samples with >= 1 word {100 * s['nonempty']:.1f}% | {'PASS' if s['pass'] else 'FAIL'}")
    for k in list(R)[: a.examples]:
        print(f"  [{a.name}] greedy:", repr((R[k].get("greedy") or "")[:300]))
        print(f"  [{a.name}] sample:", repr(R[k]["samples"][0][:300]))
        if k in L:
            print(f"  [{a.name}] labels:", L[k]["samples"][:4])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--descs"); ap.add_argument("--labels"); ap.add_argument("--n_clips", type=int, default=6)
    ap.add_argument("--examples", type=int, default=0); ap.add_argument("--name", default="cond")
    ap.add_argument("--min_tok", type=int, default=30); ap.add_argument("--max_tok", type=int, default=600)
    main(ap.parse_args())
