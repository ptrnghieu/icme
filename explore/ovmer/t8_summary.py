"""Efficiency table (pre-registered 2026-12-01 with t8_timing.py). Aggregates only.

Per stage (t8_timing.py output, one T4, Omni-3B fp16): mean and median seconds, generated tokens, peak GPU memory.
Per pipeline, GPU-seconds per clip on a T4 (stage means; extraction from the production run, given as --extract_pps prompts per
second on --extract_gpus GPUs, i.e. extract_gpus / extract_pps GPU-seconds per prompt; verification as mean seconds per candidate
times --cands candidates per clip from the production run):
  GREEDY          prep + greedy + 1 extraction prompt
  CONSTRUCT N     prep + N_N + N extraction prompts           (N = 4, 8, 16)
  CONSTRUCT 16+VF CONSTRUCT 16 + cands x verify_per_cand
  DIRECT ...      prep_direct + Dgreedy or D_N (label lists sampled directly; no extraction)
Training compute reported by the papers (copied, read 2026-12-01; not measured here):
  AffectGPT-R1 (2508.01318, Sec. 4.2): one A100 80 GB, up to 60 epochs, training time not reported.
  MER-R1 (2606.27652, Appendix C): SFT 2 epochs + RL 1 epoch (3,262 steps) on 16 H100; RL stage about 18 h (= about 288 H100-hours);
    SFT time not reported.
  This work: no training.
Usage: python t8_summary.py --timing timing_0of2.jsonl,timing_1of2.jsonl --extract_pps 11.5 --extract_gpus 2 --cands 14.48
        --report t8_report.md
"""
import argparse, json
import numpy as np

STAGES = ["prep", "greedy", "N4", "N8", "N16", "prep_direct", "Dgreedy", "D4", "D8", "D16", "verify_per_cand"]


def main(a):
    R = [json.loads(l) for f in a.timing.split(",") for l in open(f)]
    ok = [r for r in R if r.get("ok")]
    m = {s: np.array([r["sec"][s] for r in ok]) for s in STAGES}
    L = [f"# Efficiency (one T4, Qwen2.5-Omni-3B fp16), clips {len(ok)} of {len(R)} ok", "",
         "| stage | mean s | median s | p90 s | generated tokens (mean) | peak GPU memory GB (max) |", "|---|---|---|---|---|---|"]
    for s in STAGES:
        tok = np.mean([r["tok"][s] for r in ok]) if s in ok[0]["tok"] else float("nan")
        mk = "verify" if s == "verify_per_cand" else s
        L.append(f"| {s} | {m[s].mean():.2f} | {np.median(m[s]):.2f} | {np.percentile(m[s], 90):.2f} | {tok:.0f} | "
                 f"{max(r['mem_gb'][mk] for r in ok):.2f} |")
    ext = a.extract_gpus / a.extract_pps
    pipes = {"GREEDY": m["prep"] + m["greedy"] + ext}
    for N in (4, 8, 16):
        pipes[f"CONSTRUCT N={N}"] = m["prep"] + m[f"N{N}"] + N * ext
    pipes["CONSTRUCT N=16 + VF"] = pipes["CONSTRUCT N=16"] + a.cands * m["verify_per_cand"]
    pipes["DIRECT GREEDY (no extractor)"] = m["prep_direct"] + m["Dgreedy"]
    for N in (4, 8, 16):
        pipes[f"DIRECT CONSTRUCT N={N} (no extractor)"] = m["prep_direct"] + m[f"D{N}"]
    g = pipes["GREEDY"].mean()
    L += ["", f"## Pipelines: T4 GPU-seconds per clip (extraction {ext:.3f} GPU-s per prompt; verification {a.cands} candidates per clip)",
          "| pipeline | mean | median | x GREEDY (mean) | T4-hours for 532 clips (OV-MERD+) |", "|---|---|---|---|---|"]
    for k, v in pipes.items():
        L.append(f"| {k} | {v.mean():.1f} | {np.median(v):.1f} | {v.mean() / g:.1f} | {v.mean() * 532 / 3600:.2f} |")
    L += ["", "## Training compute reported by the papers (not measured)",
          "- AffectGPT-R1: one A100 80 GB, up to 60 epochs; training time not reported (2508.01318, Sec. 4.2).",
          "- MER-R1: 16 H100; RL stage about 18 h (about 288 H100-hours), SFT time not reported (2606.27652, Appendix C).",
          "- This work: no training."]
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--timing"); ap.add_argument("--report", default="t8_report.md")
    ap.add_argument("--extract_pps", type=float, default=11.5); ap.add_argument("--extract_gpus", type=int, default=2)
    ap.add_argument("--cands", type=float, default=14.48)
    main(ap.parse_args())
