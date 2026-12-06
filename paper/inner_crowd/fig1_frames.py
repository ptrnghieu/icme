"""Extract 4 frames of the Figure 1 case clip (run on the user's Kaggle; frames stay in the private notebook output, never in the repo).
Frames at 12.5 / 37.5 / 62.5 / 87.5 % of the clip duration, 360 px high JPEG. Checks (QA gate, CLAUDE.md 4.6): the 4 frames exist,
are not near-black and are not all identical.
Usage: python fig1_frames.py --items items_OV-MERDp.jsonl --key <clip key given in chat> --out /kaggle/working/fig1_frames
"""
import argparse, json, os, subprocess, hashlib


def main(a):
    it = next(json.loads(l) for l in open(a.items) if json.loads(l)["key"] == a.key)
    v = it["video"]; os.makedirs(a.out, exist_ok=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                               capture_output=True, text=True, check=True).stdout.strip())
    hashes = []
    for i, q in enumerate((0.125, 0.375, 0.625, 0.875), 1):
        f = os.path.join(a.out, f"f{i}.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{q * dur:.3f}", "-i", v, "-frames:v", "1", "-vf", "scale=-2:360", "-q:v", "3", f], check=True)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "scale=32:18,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
        mean = sum(raw) / max(len(raw), 1); hashes.append(hashlib.md5(raw).hexdigest())
        print(f"f{i}.jpg at {q * dur:.2f}s of {dur:.2f}s, {os.path.getsize(f)} bytes, mean grey {mean:.0f}", flush=True)
        assert mean > 10, f"frame {i} is near-black"
    assert len(set(hashes)) > 1, "all frames identical"
    print("frames OK ->", a.out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("items", "key", "out"):
        ap.add_argument("--" + k, required=True)
    main(ap.parse_args())
