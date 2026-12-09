"""Summary of v11_timing_n.py (aggregate only). For each backbone: per-clip cost of the CONSTRUCT pipeline as a function of N,
and of the single-answer (greedy) pipeline.
  media       : mean sec_media per clip (once per clip, independent of N; CPU);
  gen  B=1    : wall seconds of one request with n=N for one clip (latency);  gen B=4: batch wall / clips (throughput, as the main runs);
  extract     : per-clip mode (one call with the clip's N descriptions); bulk throughput x N as a second estimate;
  decode      : CONSTRUCT on CPU (milliseconds);
  GPU-s       : generation x tp_gen + extraction x tp_ext; total adds media (CPU seconds, reported separately in the table).
Usage: python v11_summary.py --gen timing_gen_3B.jsonl --ext timing_ext_3B.jsonl --name 3B [--gen ... --ext ... --name 7B] --out report.md
"""
import argparse, json
import numpy as np


def load(p):
    return [json.loads(l) for l in open(p)] if p else []


def one(gen, ext, name):
    G, E = load(gen), load(ext)
    mg = next(r for r in G if r["kind"] == "meta"); me = next(r for r in E if r["kind"] == "meta")
    tpg, tpe = mg["tp"], me["tp"]
    media = np.mean([r["sec"] for r in G if r["kind"] == "media"])
    ns = mg["ns"]; L = [f"## {name} ({mg['model']}, tp {tpg}; extractor tp {tpe}; clips {mg['clips']}; cache {mg['cache_off']}; gen run {'complete' if any(r['kind'] == 'done' for r in G) else 'PARTIAL'})", "",
                        f"- media per clip: {media:.2f} s (CPU); failures: gen {sum(r['kind'] == 'gen_fail' for r in G)}, "
                        f"media {sum(r['kind'] == 'media_fail' for r in G)}", ""]
    bulk = [r for r in E if r["kind"] == "ext_bulk"]
    per_desc = sum(r["wall"] for r in bulk) / max(1, sum(r["prompts"] for r in bulk))
    L += [f"- bulk extraction: {per_desc:.3f} s wall per description ({per_desc * tpe:.3f} GPU-s)", "",
          "| N | gen B=1 (s/clip) | gen B=4 (s/clip) | out tok/clip | ended % | extract per-clip (s) | decode (ms) | "
          "GPU-s/clip (B=4 gen + per-clip extract) | GPU-s/clip (B=4 gen + bulk extract) |",
          "|---|---|---|---|---|---|---|---|---|"]
    rows = {}
    for n in ns + ["greedy"]:
        def gen_s(B):
            R = [r for r in G if r["kind"] == "gen" and r["B"] == B and r["N"] == n]
            return (sum(r["wall"] for r in R) / max(1, sum(r["clips"] for r in R))) if R else float("nan"), R
        g1, _ = gen_s(1); g4, R4 = gen_s(4)
        otok = sum(r["out_tok"] for r in R4) / max(1, sum(r["clips"] for r in R4)) if R4 else float("nan")
        endp = 100 * sum(r["ended"] for r in R4) / max(1, sum(r["samples"] for r in R4)) if R4 else float("nan")
        ec = [r["wall"] for r in E if r["kind"] == "ext_clip" and r["N"] == n]; ex = float(np.mean(ec)) if ec else float("nan")
        dc = [r["sec"] for r in E if r["kind"] == "decode" and r["N"] == n]; dm = 1000 * float(np.mean(dc)) if dc else 0.0
        nn = 1 if n == "greedy" else n
        gpu_a = g4 * tpg + ex * tpe; gpu_b = g4 * tpg + per_desc * nn * tpe
        rows[n] = dict(gen1=g1, gen4=g4, otok=otok, ended=endp, ext=ex, dec=dm, gpu_clip=gpu_a, gpu_bulk=gpu_b)
        L.append(f"| {n} | {g1:.2f} | {g4:.2f} | {otok:.0f} | {endp:.1f} | {ex:.2f} | {dm:.2f} | {gpu_a:.2f} | {gpu_b:.2f} |")
    gr = rows["greedy"]
    ref = {"3B": 6.74}.get(name)  # main vLLM runs, OV-MERD+, 1 T4, B=4: mean sec_samples (ideas/F1_experiment_plan_2026-12-06.md)
    if ref:
        L += ["", f"- check against the main runs: gen B=4 at N=16 {rows[16]['gen4']:.2f} s/clip here vs {ref:.2f} s/clip in the main 3B runs"]
    pre = {B: [r for r in G if r["kind"] == "gen" and r["B"] == B and r["N"] == "prefill"] for B in (1, 4)}
    pf = {B: (sum(r["wall"] for r in R) / max(1, sum(r["clips"] for r in R))) if R else float("nan") for B, R in pre.items()}
    L += ["", f"- prefill (max_tokens=1): B=1 {pf[1]:.2f} s/clip, B=4 {pf[4]:.2f} s/clip; decoding = gen - prefill: "
          + ", ".join(f"N={n}: {rows[n]['gen1'] - pf[1]:.2f} (B=1) / {rows[n]['gen4'] - pf[4]:.2f} (B=4)" for n in ns + ["greedy"])]
    out_pf = pf
    L += ["", "Ratio to the single-answer pipeline (greedy + one extraction), GPU-s with bulk extraction, media excluded: "
          + ", ".join(f"N={n}: {rows[n]['gpu_bulk'] / gr['gpu_bulk']:.2f}x" for n in ns), ""]
    return L, dict(media=media, rows={str(k): v for k, v in rows.items()}, per_desc=per_desc, tp_gen=tpg, tp_ext=tpe, prefill=out_pf)


def main(a):
    L = ["# CONSTRUCT cost vs crowd size N (v11_timing_n.py; descriptive, aggregate only)", ""]; out = {}
    for g, e, n in zip(a.gen, a.ext, a.name):
        l, d = one(g, e, n); L += l; out[n] = d
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.out.replace(".md", ".json"), "w"), indent=1)
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", action="append"); ap.add_argument("--ext", action="append"); ap.add_argument("--name", action="append")
    ap.add_argument("--out"); main(ap.parse_args())
