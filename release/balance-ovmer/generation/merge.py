"""Step 3: one file per sampling run, as read by the experiments.

python generation/merge.py --words $W/words.jsonl --usc $W/usc.jsonl --out runs/omni7b/EmoS/run1.jsonl
"""

import argparse
import json
from pathlib import Path

from common import read


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--words", required=True)
    for name in ("usc", "usc-text", "fusion"):
        a.add_argument("--" + name)
    a.add_argument("--out", required=True)
    args = a.parse_args()
    usc, usc_text, fusion = read(args.usc), read(args.usc_text), read(args.fusion)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        for i, r in sorted(read(args.words).items()):
            record = dict(id=i, greedy=r["greedy"], samples=r["samples"])
            if i in usc:
                record["usc"] = usc[i]["choice"]
            if i in usc_text:
                record["usc_text"] = usc_text[i]["choice"]
            if i in fusion:
                record["fusion"] = fusion[i]["words"]
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
