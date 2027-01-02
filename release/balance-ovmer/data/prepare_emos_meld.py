"""EmoS-MELD: references from the EmoS repository, videos from MELD.

    python data/prepare_emos_meld.py --references demo/references --no-videos
    python data/prepare_emos_meld.py --references references --media media/meld

A reference holds the GoEmotions categories chosen by at least two of the three annotators, without "neutral" and
"unsure". data/emos_meld_ids.txt lists the clips used in the paper. The MELD archive (10.9 GB) is streamed once and
only the listed clips are kept.
"""

import argparse
import io
import json
import subprocess
import urllib.request
from pathlib import Path

import pandas as pd

EMOS = "https://raw.githubusercontent.com/NLP2CT/EmoS/4fd2d8cf287ac28282d7c5525738647b404d4a75/datasets/data-final/English/goemotion/goemotion_soft_labels_{}.xlsx"
MELD = "https://huggingface.co/datasets/declare-lab/MELD/resolve/main/MELD.Raw.tar.gz"
HERE = Path(__file__).resolve().parent


def annotations():
    parts = [
        pd.read_excel(io.BytesIO(urllib.request.urlopen(EMOS.format(s), timeout=60).read()))
        for s in ("first3000", "last2000")
    ]
    table = pd.concat(parts, ignore_index=True)
    columns = [
        c
        for c in table.columns
        if c.startswith("goemotion_prob_") and c.split("_")[-1] not in ("neutral", "unsure")
    ]
    for _, row in table.iterrows():
        votes = {
            c[len("goemotion_prob_") :]: round(3 * float(row[c])) for c in columns if float(row[c] or 0) > 0
        }
        yield (int(row["Dialogue_ID"]), int(row["Utterance_ID"])), str(row["Utterance"]), votes


def extract_videos(names, media):
    missing = [n for n in names if not (media / n).exists()]
    if missing:
        media.mkdir(parents=True, exist_ok=True)
        listing = media / "missing.txt"
        listing.write_text("\n".join(missing) + "\n")
        subprocess.run(
            f"curl -sL '{MELD}' | tar -xzO MELD.Raw/train.tar.gz | tar -xz -C '{media}' -T '{listing}'",
            shell=True,
            check=True,
        )


def write(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    print(f"{path}: {len(records)} clips")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--media", type=Path, default=Path("media/meld"))
    a.add_argument("--references", type=Path, default=Path("references"))
    a.add_argument("--no-videos", action="store_true")
    args = a.parse_args()
    wanted = (HERE / "emos_meld_ids.txt").read_text().split()
    found = {f"{d}_{u}": (text, votes) for (d, u), text, votes in annotations()}
    write(
        args.references / "EmoS.jsonl",
        [dict(id=i, emotions=[e for e, n in found[i][1].items() if n >= 2]) for i in wanted],
    )
    write(args.references / "EmoS_votes.jsonl", [dict(id=i, votes=found[i][1]) for i in wanted])
    if not args.no_videos:
        video = {i: "train_splits/dia{}_utt{}.mp4".format(*i.split("_")) for i in wanted}
        extract_videos(video.values(), args.media)
        write(
            HERE / "clips" / "EmoS.jsonl",
            [
                dict(id=i, video=str(args.media / video[i]), subtitle=found[i][0])
                for i in wanted
                if (args.media / video[i]).exists()
            ],
        )


if __name__ == "__main__":
    main()
