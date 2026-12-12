"""Cost tables of the restructured F1 paper from notebook 34 timings (v11_timing_n.py gen/extract files). Aggregate only.
Latency per clip (B = 1, wall seconds; GPU-seconds = wall x GPUs of each engine), built from the measured parts:
  Greedy            media + greedy generation + extraction of one description
  label-free and label-informed rules on N answers (CONSTRUCT, CONSTRUCT-beta, Top-k, Majority, k-of-N, Threshold):
                    media + generation of N answers + extraction of N descriptions + the rule's CPU time
  MBR               media + joint call (greedy and N answers in one generate call) + extraction of N descriptions and one more
                    (the greedy description, measured alone) + MBR CPU time
  USC-text          media + N answers + USC call of the extractor LLM + extraction of the chosen description only
  USC-self          media + N answers + USC call of the backbone with the clip + extraction of the chosen description
Parts that run on different engines are added (sequential pipeline); GPU-seconds exclude CPU work (media decoding, decision rules). CUDA-graph runs (eager 0) are reported as a ratio to eager runs
on the same clips. Usage:
  python v18_cost_summary.py --run NAME:GEN.jsonl:EXT.jsonl:TP [--run ...] [--graphs NAME:GEN.jsonl] --out report.md --json out.json
"""
import argparse, json
from collections import defaultdict
import numpy as np


def load(path):
    return [json.loads(l) for l in open(path)] if path else []


def mean(x):
    return float(np.mean(x)) if len(x) else float("nan")


def gen_parts(G):
    d = defaultdict(list)
    for r in G:
        if r.get("kind") == "gen" and r.get("B") == 1:
            d[str(r["N"])].append(r["wall"])
        elif r.get("kind") == "usc_self":
            d["usc_self"].append(r["wall"])
        elif r.get("kind") == "media":
            d["media"].append(r["sec"])
    return {k: mean(v) for k, v in d.items()}, {k: len(v) for k, v in d.items()}


def ext_parts(E):
    d = defaultdict(list)
    for r in E:
        if r.get("kind") == "ext_clip":
            d["ext_" + str(r["N"])].append(r["wall"])
        elif r.get("kind") == "usc_text":
            d["usc_text"].append(r["wall"])
        elif r.get("kind") == "dec":
            d["dec_" + r["rule"]].append(r["sec"])
        elif r.get("kind") == "decode":
            d["decode_" + str(r["N"])].append(r["sec"])
    return {k: mean(v) for k, v in d.items()}


def main(a):
    L, out = ["# Cost tables (notebook 34; B = 1, one clip per call; caches reset before each timed call)", ""], {}
    for spec in a.run:
        name, g, e, tp = spec.split(":"); tp = int(tp)
        gp, cnt = gen_parts(load(g)); ep = ext_parts(load(e)); N = a.n
        ext_tp = 2  # extractor: tensor parallel on both GPUs
        dec = lambda r: ep.get("dec_" + r, ep.get("decode_" + str(N), 0.0))  # noqa: E731
        lat, gpu = {}, {}
        def add(row, parts):  # parts: list of (seconds, gpus)
            lat[row] = sum(s for s, _ in parts); gpu[row] = sum(s * k for s, k in parts)
        m = (gp.get("media", 0.0), 0)  # media decoding runs on the CPU: counted in latency, not in GPU-seconds
        add("Greedy", [m, (gp["greedy"], tp), (ep["ext_greedy"], ext_tp)])
        for n in sorted(int(k) for k in gp if k.isdigit()):
            if f"ext_{n}" in ep:
                add(f"CONSTRUCT N={n}", [m, (gp[str(n)], tp), (ep[f"ext_{n}"], ext_tp), (ep.get(f"decode_{n}", 0.0), 0)])
        base = [m, (gp[str(N)], tp), (ep[f"ext_{N}"], ext_tp)]
        for row, rule in (("CONSTRUCT", "CONSTRUCT"), ("Top-k / Majority", "TOPK+VOTE"), ("k-of-N", "KOFN"), ("Threshold", "THR")):
            if "dec_" + rule in ep:
                add(row, base + [(ep["dec_" + rule], 0)])
        if "joint" in gp:
            add("MBR", [m, (gp["joint"], tp), (ep[f"ext_{N}"], ext_tp), (ep["ext_greedy"], ext_tp), (ep.get("dec_MBR", 0.0), 0)])
        gen_only = [m, (gp[str(N)], tp)]  # USC extracts only the chosen description (timed as one description)
        if "usc_text" in ep:
            add("USC-text", gen_only + [(ep["usc_text"], ext_tp), (ep["ext_greedy"], ext_tp)])
        if "usc_self" in gp:
            add("USC-self", gen_only + [(gp["usc_self"], tp), (ep["ext_greedy"], ext_tp)])
        out[name] = {"parts": {"gen": gp, "ext": ep, "counts": cnt}, "latency": lat, "gpu_s": gpu}
        L += [f"## {name} (backbone tensor parallel {tp}; extractor {ext_tp}; N = {N})", "",
              f"Parts (mean s/clip): media {gp.get('media', float('nan')):.2f}; prefill {gp.get('prefill', float('nan')):.2f}; greedy "
              f"{gp.get('greedy', float('nan')):.2f}; " + "; ".join(f"N={k} {v:.2f}" for k, v in sorted(gp.items(), key=lambda z: z[0]) if k.isdigit())
              + f"; joint {gp.get('joint', float('nan')):.2f}; USC-self call {gp.get('usc_self', float('nan')):.2f}; extraction N={N} "
              f"{ep.get(f'ext_{N}', float('nan')):.2f}, one description {ep.get('ext_greedy', float('nan')):.2f}; USC-text call "
              f"{ep.get('usc_text', float('nan')):.2f}; CPU decision (ms): " + ", ".join(f"{k[4:]} {1000 * v:.1f}" for k, v in ep.items() if k.startswith("dec_")),
              f"Counts: {cnt}", "", "| decoder | latency s/clip | GPU-s/clip | vs Greedy |", "|---|---|---|---|"]
        for row in lat:
            L.append(f"| {row} | {lat[row]:.2f} | {gpu[row]:.2f} | {(lat[row] / lat['Greedy']) if lat['Greedy'] else float('nan'):.2f}x |")
        L.append("")
    for spec in a.graphs or []:  # CUDA graphs vs eager on the SAME clips (the first n clips of the eager run; B = 1 calls are in clip order)
        name, g = spec.split(":"); GR = load(g)
        if name not in out:
            continue
        E = load(dict((s_.split(":")[0], s_.split(":")[1]) for s_ in a.run)[name])
        parts = []
        for k in ("prefill", "greedy", str(a.n)):
            gw = [r["wall"] for r in GR if r.get("kind") == "gen" and r.get("B") == 1 and str(r["N"]) == k]
            ew = [r["wall"] for r in E if r.get("kind") == "gen" and r.get("B") == 1 and str(r["N"]) == k][:len(gw)]
            if gw and ew:
                parts.append(f"{k} {mean(gw):.2f} s vs eager {mean(ew):.2f} s (x{mean(gw) / mean(ew):.2f}, {len(gw)} clips)")
                out[name].setdefault("graphs", {})[k] = {"graphs": mean(gw), "eager_same_clips": mean(ew), "n": len(gw)}
        L.append(f"CUDA graphs ({name}): " + "; ".join(parts))
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True); ap.add_argument("--graphs", action="append")
    ap.add_argument("--n", type=int, default=16); ap.add_argument("--out"); ap.add_argument("--json")
    main(ap.parse_args())
