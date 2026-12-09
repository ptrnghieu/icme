"""Inputs of the released AffectGPT-RL pipeline for a list of OV-MERD+ clips (Kaggle; descriptive cost comparison, 2026-12-09).
The released Stage-2 model reads, per clip: dataset/openface_face/<name>/<name>.npy (OpenFace-aligned faces, pre-extracted by the
MER organisers), dataset/audio/<name>.wav, dataset/video/<name>.mp4 (one frame is decoded by the official loop), and the subtitle
and label csvs that ship with the repository. Faces and audio are read from the MER2026 archives of track2_train_human by remote
range requests (HfFileSystem), so only the requested members are downloaded (the face archive is 5 GB).
Nothing is written to the notebook output: media stay under --root.
Usage: python v13_agrl_prepare.py --items items.jsonl [--names names.txt] --root /tmp/agrl/dataset
"""
import argparse, json, os, zipfile

REPO = "MERChallenge/MER2026"
FACE_ZIP = "openface_7z/openface_track2_train_human/openface_split.zip"
AUDIO_ZIP = "audio_7z/audio_track2_train_human/audio_split.zip"


def fetch(fs, zp, want, ext, dest, show=5):
    """Copy the members whose basename is <name><ext> for name in want; dest(name) gives the output path. Returns names found."""
    got = set()
    with fs.open(f"datasets/{REPO}/{zp}", "rb", block_size=2 ** 22) as fh:
        zf = zipfile.ZipFile(fh); infos = zf.infolist()
        print(f"{zp}: {len(infos)} members; first: {[i.filename for i in infos[:show]]}", flush=True)
        for zi in infos:
            b = os.path.basename(zi.filename)
            if not b.endswith(ext):
                continue
            n = b[: -len(ext)]
            if n in want and n not in got:
                assert not zi.flag_bits & 0x1, f"encrypted member {zi.filename}"
                p = dest(n); os.makedirs(os.path.dirname(p), exist_ok=True)
                with zf.open(zi) as src, open(p + ".part", "wb") as dst:
                    while True:
                        chunk = src.read(2 ** 22)
                        if not chunk:
                            break
                        dst.write(chunk)
                os.replace(p + ".part", p); got.add(n)
    return got


def main(a):
    from huggingface_hub import HfFileSystem
    items = [json.loads(l) for l in open(a.items)]
    name_of = {it["key"]: os.path.splitext(os.path.basename(it["video"]))[0] for it in items}
    want = {name_of[it["key"]] for it in items}
    if a.names:
        want &= {l.strip() for l in open(a.names) if l.strip()}
    face = lambda n: os.path.join(a.root, "openface_face", n, n + ".npy")
    wav = lambda n: os.path.join(a.root, "audio", n + ".wav")
    os.makedirs(os.path.join(a.root, "video"), exist_ok=True)
    for it in items:  # videos: links to the OV-MERD+ files prepared by kaggle_t1.prepare
        n = name_of[it["key"]]
        if n in want:
            v = os.path.join(a.root, "video", n + ".mp4")
            if not os.path.exists(v):
                os.symlink(os.path.abspath(it["video"]), v)
    fs = HfFileSystem(token=os.environ.get("HF_TOKEN"))
    todo_f = {n for n in want if not os.path.exists(face(n))}
    todo_a = {n for n in want if not os.path.exists(wav(n))}
    if todo_f:
        fetch(fs, FACE_ZIP, todo_f, ".npy", face)
    if todo_a:
        fetch(fs, AUDIO_ZIP, todo_a, ".wav", wav)
    ok = [n for n in sorted(want) if os.path.exists(face(n)) and os.path.exists(wav(n))]
    print(f"clips requested {len(want)} | face {sum(os.path.exists(face(n)) for n in want)} | audio {sum(os.path.exists(wav(n)) for n in want)} "
          f"| complete {len(ok)}", flush=True)
    with open(os.path.join(a.root, "ready_names.txt"), "w") as f:
        f.write("\n".join(ok) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--items"); ap.add_argument("--names", default=""); ap.add_argument("--root")
    main(ap.parse_args())
