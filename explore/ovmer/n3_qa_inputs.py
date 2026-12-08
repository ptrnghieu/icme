"""QA gate (process v5 step 6a) for prereg 3: input content of the first clips of an items file, as the vLLM pipeline reads them.
Per clip: frames returned by qwen-omni-utils (shape, number of distinct frames by mean intensity, whether they span the clip),
audio as p17_describe.load_audio decodes it (seconds, RMS; a silent track added by p18_prepare_new.py has RMS 0), subtitle length.
Prints one line per clip (no subtitle text, no labels) and a PASS/FAIL line:
  PASS = every clip has >= 2 distinct frames, audio decodes with > 0 s, and no NaN/inf in the frames.
Usage (inside the vLLM venv): python n3_qa_inputs.py --items items.jsonl --n 6
"""
import argparse, json, os, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main(a):
    import numpy as np
    from qwen_omni_utils.v2_5 import vision_process as vp
    from p17_describe import load_audio
    items = [json.loads(l) for l in open(a.items)][: a.n]
    tmp = tempfile.mkdtemp(); ok_all = True
    for i, it in enumerate(items):
        try:
            v, fps = vp.fetch_video({"type": "video", "video": it["video"]}, return_video_sample_fps=True)
            x = v.float()
            means = [round(float(f.mean()), 3) for f in x]
            finite = bool(np.isfinite(x.numpy()).all())
            au = load_audio(it["video"], tmp); sec = len(au) / 16000; rms = float(np.sqrt(np.mean(np.square(au)))) if len(au) else 0.0
            ok = len(set(means)) >= 2 and sec > 0 and finite
            print(f"clip {i}: frames {tuple(v.shape)} distinct {len(set(means))} finite {finite} sample_fps {fps:.2f} | audio {sec:.1f} s "
                  f"rms {rms:.4f} added {it.get('audio_added')} | subtitle chars {len(it.get('sub') or '')} | {'ok' if ok else 'BAD'}", flush=True)
        except Exception as e:  # noqa: BLE001
            ok = False; print(f"clip {i}: ERROR {type(e).__name__}: {str(e)[:200]}", flush=True)
        ok_all &= ok
    print("INPUT QA", "PASS" if ok_all and items else "FAIL")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--items"); ap.add_argument("--n", type=int, default=6)
    main(ap.parse_args())
