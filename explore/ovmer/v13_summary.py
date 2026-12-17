"""Summary of v13_agrl_timing.py (+ the extraction timing of v11_timing_n.py extract --ns 1) for AffectGPT-RL. Aggregate only.
GPU-seconds = wall seconds x 2 (the model is split over two T4 GPUs for the whole call).
Usage: python v13_summary.py --gen timing_agrl.jsonl --ext timing_agrl_ext.jsonl --out v13_report.md
"""
import argparse, json
import numpy as np


def main(a):
    G = [json.loads(l) for l in open(a.gen)]
    C = [r for r in G if r["kind"] == "clip"]; meta = next(r for r in G if r["kind"] == "meta")
    E = [json.loads(l) for l in open(a.ext)] if a.ext else []
    ext = [r["wall"] for r in E if r["kind"] == "ext_clip" and r["N"] == 1]
    L = [f"# AffectGPT-RL latency on OV-MERD+ ({meta['ckpt']}; {meta['gpus']}; torch {meta['torch']}, transformers {meta['transformers']}, "
         f"{meta['dtype']}; {len(C)} clips after {meta['warmup']} warm-up)", "",
         "| stage | mean (s/clip) | median | p90 |", "|---|---|---|---|"]
    rows = {}
    raw = all("t_face" in r for r in C) and bool(C)
    pre = (("t_audio", "audio from the mp4: ffmpeg 16 kHz mono (CPU)"), ("t_face", "faces from the mp4: OpenFace FeatureExtraction + npy (CPU)")) if raw else ()
    for k, lab in pre + (("t_load", "load face/audio/frame (CPU)"), ("t_encode", "encoders + Q-Formers"), ("t_prefill", "prefill (1 new token)"),
                   ("t_generate", "generate (official call)")):
        v = np.array([r[k] for r in C]); rows[k] = float(v.mean())
        L.append(f"| {lab} | {v.mean():.2f} | {np.median(v):.2f} | {np.percentile(v, 90):.2f} |")
    dec = np.array([r["t_generate"] - r["t_prefill"] for r in C]); tok = np.array([r["out_tok"] for r in C])
    L.append(f"| decode (generate - prefill) | {dec.mean():.2f} | {np.median(dec):.2f} | {np.percentile(dec, 90):.2f} |")
    if ext:
        L.append(f"| extraction, 1 description (Qwen2.5-7B, vLLM, 2 T4) | {np.mean(ext):.2f} | {np.median(ext):.2f} | {np.percentile(ext, 90):.2f} |")
    lat = rows["t_load"] + rows["t_encode"] + rows["t_generate"] + (float(np.mean(ext)) if ext else 0.0) + (rows["t_audio"] + rows["t_face"] if raw else 0.0)
    L += ["", f"- output tokens per clip: mean {tok.mean():.0f}, median {np.median(tok):.0f}, max {tok.max()}",
          f"- end-to-end latency per clip ({'ffmpeg + OpenFace + ' if raw else ''}load + encode + generate + extraction): {lat:.2f} s; GPU-seconds (x2, load on CPU excluded): "
          f"{2 * (rows['t_encode'] + rows['t_generate'] + (float(np.mean(ext)) if ext else 0.0)):.2f}",
          ("- raw-video mode: the clip is preprocessed from its mp4 as the MER tools do (ffmpeg, OpenFace), timings included above; "
           f"face fallback {sum(r['face_fallback'] for r in C)}, audio fallback {sum(r['audio_fallback'] for r in C)} of {len(C)} clips; "
           f"face frames fresh / released (median) {np.median([r['n_face'] for r in C]):.0f} / {np.median([r['n_face_released'] for r in C]):.0f}; "
           f"mean absolute pixel difference on common frames (median) {np.median([r['face_mad'] for r in C if r['face_mad'] is not None] or [float('nan')]):.2f}"
           if raw else "- not included: OpenFace face extraction, which the release pre-computes for every clip.")]
    open(a.out, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--gen"); ap.add_argument("--ext", default=""); ap.add_argument("--out")
    main(ap.parse_args())
