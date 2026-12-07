"""E3mo-Bench (arXiv 2608.10796; HF Workerred/E3mo-Bench, gated auto, card tag apache-2.0): can its Golden Anchor OV labels serve
as an OV-MER test set? (2026-12-07)

Facts from the paper (App. C.2-C.4): 400 candidates (200 evoked + 200 expressed) -> 383 Golden Anchors; 15 annotators watch each clip
with audio and pick >= 1 term from a 130-label hierarchical vocabulary (custom terms allowed) plus one dominant term; OV set = terms
with >= 2 votes, at most 5, padded up to 4 from uncovered semantic clusters. Expressed clips come from DFEW / CAER / MELD / MAFW.

This script downloads the JSON files only (no video) and prints the schema and aggregate statistics:
  - records per file, field names, value counts of short categorical fields (subset, source, golden/anchor flags, ...);
  - which field holds the OV label list; labels per record; share of labels in the EW vocabulary (official mapping);
  - whether per-annotator votes are released (fields mentioning vote / annot / rater);
  - for records flagged as golden (if a flag exists): the same statistics, split by subset and source;
  - how many videos the repo holds per subset.
Usage (Kaggle, HF_TOKEN of an account that accepted the dataset terms):
  python check_e3mo.py --affectgpt DIR [--local DIR_WITH_JSONS]
"""
import argparse, collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = "Workerred/E3mo-Bench"
FILES = ["dataset/expressed_information.json", "dataset/evoked_information.json", "dataset/expressed_QA.json", "dataset/evoked_QA.json"]


def records(obj):
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        vals = list(obj.values())
        if vals and all(isinstance(v, dict) for v in vals):
            return [dict(v, _key=k) for k, v in obj.items()]
        for v in vals:
            if isinstance(v, list) and v and isinstance(v[0], dict):
                return v
    return []


def flat(r, pre=""):
    out = {}
    for k, v in r.items():
        if isinstance(v, dict):
            out.update(flat(v, f"{pre}{k}."))
        else:
            out[f"{pre}{k}"] = v
    return out


def as_labels(v):
    if isinstance(v, list) and v and all(isinstance(x, str) for x in v):
        return [x.strip() for x in v if x.strip()]
    if isinstance(v, str) and re.fullmatch(r"\s*[\[\(]?[A-Za-z][A-Za-z \-']*([,;][ A-Za-z\-']+)+[\]\)]?\s*", v):
        return [x.strip(" '\"[]()") for x in re.split(r"[,;]", v) if x.strip(" '\"[]()")]
    return None


def describe(name, recs, ew):
    print(f"\n## {name}: {len(recs)} records")
    if not recs:
        return
    F = [flat(r) for r in recs]
    keys = collections.Counter(k for f in F for k in f)
    print("  fields (present in n records):", dict(keys.most_common(40)))
    for k in keys:
        vals = [f[k] for f in F if k in f]
        short = [v for v in vals if isinstance(v, (str, int, bool)) and len(str(v)) <= 24]
        c = collections.Counter(map(str, short))
        if short and len(c) <= 12 and len(short) >= 0.8 * len(vals):
            print(f"  {k}: {dict(c.most_common(12))}")
    lab_fields = []
    for k in keys:
        L = [as_labels(f.get(k)) for f in F if k in f]
        ok = [x for x in L if x]
        if len(ok) >= 0.5 * len(L) and any(len(x) >= 2 for x in ok):
            lab_fields.append(k)
            n = [len(x) for x in ok]
            allw = [w.lower() for x in ok for w in x]
            cov = sum(ew.in_vocab(w) for w in allw) / len(allw) if ew and allw else float("nan")
            g1 = [len(ew.groups(x, "wheel1")) for x in ok] if ew else []
            print(f"  LABEL FIELD {k!r}: {len(ok)} records; labels/record mean {sum(n) / len(n):.2f} (min {min(n)}, max {max(n)}); "
                  f"distinct {len(set(allw))}; in EW vocab {100 * cov:.1f}%"
                  + (f"; wheel-1 groups/record {sum(g1) / len(g1):.2f}" if g1 else ""))
            print(f"    20 most frequent: {collections.Counter(allw).most_common(20)}")
    votes = [k for k in keys if re.search(r"vote|annot|rater|count|score", k.lower())]
    print("  fields that may hold per-annotator votes or counts:", votes or "none")
    gold = [k for k in keys if re.search(r"gold|anchor|human", k.lower())]
    print("  fields that may flag golden anchors:", gold or "none")
    for g in gold:
        vals = collections.Counter(str(f.get(g)) for f in F)
        if len(vals) <= 4:
            for val in vals:
                sub = [f for f in F if str(f.get(g)) == val]
                srcs = collections.Counter(str(f.get(k)) for f in sub for k in keys if re.search(r"source|dataset|origin", k.lower()))
                print(f"    {g} = {val}: {len(sub)} records; sources {dict(srcs.most_common(8))}")
                for lf in lab_fields:
                    ok = [as_labels(f.get(lf)) for f in sub]; ok = [x for x in ok if x]
                    if ok:
                        print(f"      {lf}: labels/record {sum(map(len, ok)) / len(ok):.2f}")


def main(a):
    ew = None
    if a.affectgpt:
        from ew_metric import EW
        ew = EW(f"{a.affectgpt}/AffectGPT-RL/emotion_wheel/wheel_mapping.npz")
    if a.local:
        paths = {f: os.path.join(a.local, os.path.basename(f)) for f in FILES}
    else:
        from huggingface_hub import HfApi, hf_hub_download
        tok = os.environ.get("HF_TOKEN")
        try:
            files = [f.path for f in HfApi(token=tok).list_repo_tree(REPO, repo_type="dataset", recursive=True) if hasattr(f, "size")]
        except Exception as e:  # noqa: BLE001
            sys.exit(f"cannot list {REPO}: {type(e).__name__}: {str(e)[:200]}\n-> open huggingface.co/datasets/{REPO} with the account "
                     "whose token is in HF_TOKEN and accept the terms")
        vids = collections.Counter(p.split("/")[1] for p in files if p.endswith(".mp4"))
        print("videos per folder:", dict(vids))
        print("non-video files:", [p for p in files if not p.endswith(".mp4")])
        paths = {}
        for f in FILES:
            try:
                paths[f] = hf_hub_download(REPO, f, repo_type="dataset", token=tok)
            except Exception as e:  # noqa: BLE001
                print(f"{f}: {type(e).__name__}: {str(e)[:150]}")
    for f, p in paths.items():
        if p and os.path.exists(p):
            describe(f, records(json.load(open(p, encoding="utf-8"))), ew)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--affectgpt"); ap.add_argument("--local")
    main(ap.parse_args())
