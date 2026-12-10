"""Efficiency screen of Qwen2.5-Omni (notebook 32): latency per clip on the same 48 OV-MERD+ clips under several engine and input
settings, one clip per request, caches reset before every timed call (v11_timing_n.py gen). Aggregate only.
Per setting: prefill (max_tokens=1), greedy, N=16 generation, decoding = N16 - prefill, output tokens per answer, prompt tokens.
Usage: python v14_summary.py --gen t_E0.jsonl,t_E1.jsonl,... --out v14_report.md
"""
import argparse, json
import numpy as np


def one(p):
    R = [json.loads(l) for l in open(p)]
    m = next(r for r in R if r["kind"] == "meta")
    def per(n):
        X = [r for r in R if r["kind"] == "gen" and r["B"] == 1 and r["N"] == n]
        if not X:
            return float("nan"), float("nan"), float("nan")
        c = sum(r["clips"] for r in X)
        return sum(r["wall"] for r in X) / c, sum(r["out_tok"] for r in X) / max(1, sum(r["samples"] for r in X)), sum(r["prompt_tok"] for r in X) / c
    pre, _, ptok = per("prefill"); gr, gtok, _ = per("greedy"); n16, tok16, _ = per(16)
    media = float(np.mean([r["sec"] for r in R if r["kind"] == "media"]))
    status = "complete" if any(r["kind"] == "done" for r in R) else "PARTIAL"
    fails = sum(r["kind"] == "gen_fail" for r in R)
    return m, dict(media=media, prefill=pre, greedy=gr, n16=n16, decode16=n16 - pre, tok_greedy=gtok, tok16=tok16, prompt_tok=ptok,
                   status=status, fails=fails)


def main(a):
    L = ["# Efficiency screen, Qwen2.5-Omni on two T4 (v14; latency per clip, one clip per request; aggregate only)", "",
         "| setting | GPUs | eager | max_pixels | prompt | prompt tok | prefill (s) | greedy (s) | N=16 (s) | decode N=16 (s) | tok/answer (greedy / N=16) | status |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in a.gen.split(","):
        try:
            m, r = one(p)
        except (FileNotFoundError, StopIteration):
            L.append(f"| {p} | missing | | | | | | | | | | |"); continue
        L.append(f"| {m.get('tag') or p} ({m['model'].split('/')[-1]}) | {m['tp']} | {m.get('eager')} | {m.get('max_pixels') or 'default'} | "
                 f"{'concise' if m.get('prompt_suffix') else 'official'} | {r['prompt_tok']:.0f} | {r['prefill']:.2f} | {r['greedy']:.2f} | "
                 f"{r['n16']:.2f} | {r['decode16']:.2f} | {r['tok_greedy']:.0f} / {r['tok16']:.0f} | {r['status']}, fails {r['fails']} |")
    open(a.out, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--gen"); ap.add_argument("--out"); main(ap.parse_args())
