"""MER2025-FG, MER2026-FG and OV-MERD+.

Needs access to https://huggingface.co/datasets/MERChallenge/MER2026 (granted by the organizers).

    git clone https://github.com/zeroQiaoba/AffectGPT
    git -C AffectGPT checkout 95b9257758df29fa6481c138252cdd317cce1735
    HF_TOKEN=... python data/prepare_mer.py --affectgpt AffectGPT --media media/mer

Writes data/clips/<benchmark>.jsonl and references/<benchmark>.jsonl. Subtitles are the released English translations.
Videos without an audio stream get a silent track.
"""

import argparse
import csv
import json
import os
import subprocess
import zipfile
from pathlib import Path

REPO = "MERChallenge/MER2026"
LABELS = {"MER25": "mer2025ov1000-emotion.csv", "OV": "ovmerdplus-emotion.csv"}  # in AffectGPT-RL/dataset
ARCHIVES = {
    "MER25": ["video_7z/video_track2_train_human/video_split.zip"],
    "OV": ["video_7z/video_track2_train_human/video_split.zip"],
    "MER26": [f"video_7z/video_track1_track2_candidate/video_split_000{i}.zip" for i in (1, 2)],
}
VIDEO = (".mp4", ".avi", ".mkv", ".mov", ".webm")
HERE = Path(__file__).resolve().parent


def table(path):
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def fetch_videos(names, archives, folder, password):
    """Read the wanted videos from the remote archives without downloading them in full."""
    from huggingface_hub import HfFileSystem

    folder.mkdir(parents=True, exist_ok=True)
    have = {p.stem: p for p in folder.iterdir() if p.suffix in VIDEO}
    for archive in archives:
        left = set(names) - set(have)
        if not left:
            break
        with HfFileSystem(token=os.environ["HF_TOKEN"]).open(
            f"datasets/{REPO}/{archive}", "rb", block_size=2**22
        ) as remote, zipfile.ZipFile(remote) as z:
            for member in z.infolist():
                name = Path(member.filename)
                if name.stem in left and name.suffix.lower() in VIDEO:
                    target = folder / (name.stem + name.suffix.lower())
                    target.write_bytes(z.read(member, pwd=password))
                    have[name.stem] = target
    return have


def ensure_audio(path):
    probe = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "a",
            "-show_entries",
            "stream=index",
            "-of",
            "csv=p=0",
            str(path),
        ],
        capture_output=True,
        text=True,
    )
    if not probe.stdout.strip():
        silent = path.with_name(path.stem + ".silent" + path.suffix)
        subprocess.run(
            [
                "ffmpeg",
                "-loglevel",
                "error",
                "-y",
                "-i",
                str(path),
                "-f",
                "lavfi",
                "-i",
                "anullsrc=channel_layout=mono:sample_rate=16000",
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-shortest",
                str(silent),
            ],
            check=True,
        )
        silent.replace(path)


def write(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    print(f"{path}: {len(records)} clips")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--affectgpt", type=Path, required=True, help="clone of the AffectGPT repository")
    a.add_argument("--media", type=Path, default=Path("media/mer"))
    a.add_argument("--references", type=Path, default=Path("references"))
    a.add_argument(
        "--benchmarks", nargs="+", default=["MER25", "MER26", "OV"], choices=["MER25", "MER26", "OV"]
    )
    args = a.parse_args()
    password = os.environ["MER2026_ZIP_PW"].encode() if os.environ.get("MER2026_ZIP_PW") else None
    labels = args.affectgpt / "AffectGPT-RL" / "dataset"
    subtitles = {r["name"]: (r.get("english") or "").strip() for r in table(labels / "subtitle_chieng.csv")}
    for benchmark in args.benchmarks:
        if benchmark == "MER26":
            from huggingface_hub import hf_hub_download

            rows = table(
                hf_hub_download(REPO, "track2_test.csv", repo_type="dataset", token=os.environ["HF_TOKEN"])
            )
        else:
            rows = table(labels / LABELS[benchmark])
        names = [r["name"].strip() for r in rows]
        videos = fetch_videos(
            names, ARCHIVES[benchmark], args.media / ("test" if benchmark == "MER26" else "human"), password
        )
        rows = [r for r, n in zip(rows, names) if n in videos]
        for r in rows:
            ensure_audio(videos[r["name"].strip()])
        write(
            HERE / "clips" / f"{benchmark}.jsonl",
            [
                dict(
                    id=r["name"].strip(),
                    video=str(videos[r["name"].strip()]),
                    subtitle=subtitles.get(r["name"].strip(), ""),
                )
                for r in rows
            ],
        )
        write(
            args.references / f"{benchmark}.jsonl",
            [
                dict(
                    id=r["name"].strip(),
                    emotions=[x.strip() for x in (r.get("openset") or "").split(",") if x.strip()],
                )
                for r in rows
            ],
        )


if __name__ == "__main__":
    main()
