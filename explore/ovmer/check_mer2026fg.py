"""Is the MER2026-FG test set (Track 2, 1,000 manually labelled clips; 2604.19417 Sec. 3.1) usable as a 4th OV-MER set? (2026-12-07)

Run on Kaggle with HF_TOKEN attached. Prints AGGREGATES ONLY (column names, counts, means); never a clip name, label or subtitle
(MER terms). Checks:
  1. every MER2026 file whose path mentions track2 / test: size;
  2. track2 test CSV: rows, columns, non-empty cells per column, mean number of comma-separated items in label-like columns;
  3. name overlap with OV-MERD+ (AffectGPT-RL/dataset/ovmerdplus-emotion.csv), with MER2026 Human-OV train and with MER2025 track2_test
     (our dev, MER2025-FG);
  4. video archives that mention track2 and test: zip central directory (remote, range requests) -> how many test names have a video.
Usage: python check_mer2026fg.py --affectgpt DIR
"""
import argparse, csv, io, os, re, sys, zipfile


def read_csv(api_dl, repo, path):
    p = api_dl(repo_id=repo, repo_type="dataset", filename=path, token=os.environ.get("HF_TOKEN"))
    raw = open(p, "rb").read()
    for enc in ("utf-8-sig", "gbk", "latin-1"):
        try:
            txt = raw.decode(enc); break
        except UnicodeDecodeError:
            continue
    return list(csv.DictReader(io.StringIO(txt)))


def name_col(rows):
    for k in rows[0]:
        if k.strip().lower() in ("name", "names", "video", "video_name", "filename", "id"):
            return k
    return list(rows[0])[0]


def items(v):
    v = (v or "").strip().strip("[]")
    return [x for x in re.split(r"[,，;；]", v) if x.strip().strip("'\"")]


def main(a):
    from huggingface_hub import HfApi, HfFileSystem, hf_hub_download
    tok = os.environ.get("HF_TOKEN")
    api, fs = HfApi(token=tok), HfFileSystem(token=tok)
    files = [f for f in api.list_repo_tree("MERChallenge/MER2026", repo_type="dataset", recursive=True) if hasattr(f, "size")]
    print("## MER2026 files mentioning track2 or test")
    for f in sorted(files, key=lambda f: f.path):
        if re.search(r"track2|test", f.path.lower()):
            print(f"  {f.path}  {f.size / 1e6:.1f} MB")
    tpaths = [f.path for f in files if re.search(r"track2.*test.*\.csv$", f.path.lower())]
    trpaths = [f.path for f in files if re.search(r"track2.*train.*human.*\.csv$", f.path.lower())]
    if not tpaths:
        sys.exit("no track2 test csv found")
    rows = read_csv(hf_hub_download, "MERChallenge/MER2026", tpaths[0])
    nk = name_col(rows); names = {r[nk].strip() for r in rows}
    print(f"\n## {tpaths[0]}: {len(rows)} rows, {len(names)} distinct names (name column = {nk!r})")
    for k in rows[0]:
        nonempty = sum(1 for r in rows if (r.get(k) or "").strip())
        line = f"  column {k!r}: non-empty {nonempty}/{len(rows)}"
        if k != nk and nonempty and re.search(r"label|emo|open|ov|gt|answer", k.lower()):
            n = [len(items(r[k])) for r in rows if (r.get(k) or "").strip()]
            line += f"; items per row mean {sum(n) / len(n):.2f}, min {min(n)}, max {max(n)}"
        print(line)
    ov = {r["name"].strip() for r in csv.DictReader(open(f"{a.affectgpt}/AffectGPT-RL/dataset/ovmerdplus-emotion.csv", encoding="utf-8"))}
    print(f"\n## overlap: test ∩ OV-MERD+ = {len(names & ov)}")
    if trpaths:
        tr = read_csv(hf_hub_download, "MERChallenge/MER2026", trpaths[0])
        trn = {r[name_col(tr)].strip() for r in tr}
        print(f"   Human-OV train ({trpaths[0]}): {len(trn)} names; test ∩ train = {len(names & trn)}; train ∩ OV-MERD+ = {len(trn & ov)}")
    try:
        f25 = [f.path for f in api.list_repo_tree("MERChallenge/MER2025", repo_type="dataset", recursive=True)
               if hasattr(f, "size") and re.search(r"track2.*test.*\.csv$", f.path.lower())]
        d = read_csv(hf_hub_download, "MERChallenge/MER2025", f25[0])
        dn = {r[name_col(d)].strip() for r in d}
        print(f"   MER2025 {f25[0]}: {len(dn)} names; MER2026 test ∩ MER2025 test = {len(names & dn)}")
    except Exception as e:  # noqa: BLE001
        print(f"   MER2025 track2 test: {type(e).__name__}: {str(e)[:150]}")
    print("\n## video archives (track2 + test)")
    for f in files:
        p = f.path.lower()
        if "video" in p and "track2" in p and "test" in p and p.endswith(".zip"):
            try:
                with fs.open(f"datasets/MERChallenge/MER2026/{f.path}", "rb", block_size=2 ** 20) as fh:
                    stems = {os.path.splitext(os.path.basename(n))[0] for n in zipfile.ZipFile(fh).namelist() if not n.endswith("/")}
                print(f"  {f.path}: {len(stems)} entries; test names with a video {len(names & stems)}/{len(names)}")
            except Exception as e:  # noqa: BLE001
                print(f"  {f.path}: listing failed: {type(e).__name__}: {str(e)[:150]}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--affectgpt", required=True)
    main(ap.parse_args())
