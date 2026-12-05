"""EmoS-MELD-2: the EmoS-MELD clips never scored by any earlier run (pre-registered 2026-12-05, ideas/F1_vllm_prereg_2026-12-05.md).
All EmoS MELD utterances with a non-empty GT (GoEmotions labels with annotator share >= 0.5, minus neutral/unsure; 2,732 rows of the
EmoS repository at commit 4fd2d8c), minus the P13 sample (400, numpy default_rng(0)) and the P14 'fresh' sample (400, default_rng(1)
on the remaining pool), drawn exactly as p13_prepare.emos_meld. Expected size 1,932.
Usage: python v2_emos_split.py --emos EmoS_dir [--items items.jsonl --out items_emos2.jsonl]   (filters an items file to EmoS-MELD-2)
"""
import argparse, json, os
import numpy as np

EMOS_COMMIT = "4fd2d8c"


def rows_of(emos_dir):
    import pandas as pd
    fr = [pd.read_excel(os.path.join(emos_dir, f"datasets/data-final/English/goemotion/goemotion_soft_labels_{s}.xlsx")) for s in ("first3000", "last2000")]
    d = pd.concat(fr, ignore_index=True); cols = [c for c in d.columns if c.startswith("goemotion_prob_")]
    rows = []
    for _, r in d.iterrows():
        gt = [c.replace("goemotion_prob_", "") for c in cols if float(r[c] or 0) >= 0.5 and c.split("_")[-1] not in ("neutral", "unsure")]
        if gt:
            rows.append((int(r["Dialogue_ID"]), int(r["Utterance_ID"])))
    return rows


def emos2_keys(emos_dir):
    rows = rows_of(emos_dir)
    p13 = {rows[i] for i in np.random.default_rng(0).choice(len(rows), min(400, len(rows)), replace=False)}
    pool = [r for r in rows if r not in p13]
    p14 = {pool[i] for i in np.random.default_rng(1).choice(len(pool), min(400, len(pool)), replace=False)}
    keys = [f"meld:{d}_{u}" for d, u in rows if (d, u) not in p13 and (d, u) not in p14]
    return keys, len(rows), len(p13), len(p14)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--emos"); ap.add_argument("--items", default=""); ap.add_argument("--out", default="")
    a = ap.parse_args()
    keys, n, a13, a14 = emos2_keys(a.emos)
    print(f"EmoS-MELD rows with GT {n} | P13 {a13} | P14 {a14} | EmoS-MELD-2 {len(keys)}")
    if a.items:
        ks = set(keys); n_in = n_out = 0
        with open(a.out, "w") as f:
            for l in open(a.items):
                it = json.loads(l)
                if it["ds"] != "EmoS-MELD" or it["key"] in ks:
                    f.write(l); n_out += 1
                n_in += 1
        print(f"items {n_in} -> {n_out}")
