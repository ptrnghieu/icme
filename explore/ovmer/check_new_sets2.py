"""Second availability check before the GPU runs on the two new OV-MER test sets (2026-12-08). CPU only; prints aggregate counts,
never clip names, subtitles or labels.

MER2026-FG test (track2_test.csv, 998 clips):
  1. which zip archives contain the test videos: central directory of every video zip whose path mentions 'candidate' or 'test'
     (remote range reads, nothing downloaded); test names found per archive; whether members are encrypted;
  2. where an English subtitle for the test clips can be found: every CSV in the repo with a 'name'-like column and a column whose
     name mentions english / subtitle / text / transcript -> test names covered (non-empty); also AffectGPT-RL subtitle_chieng.csv.
E3mo-Bench expressed subset (dataset/expressed_information.json):
  3. records by source dataset x anchor type; transcript present; video file present in expressed_videos/;
  4. MELD records: whether the video name encodes MELD dialogue/utterance ids, and the overlap with the EmoS-MELD clips used in the
     paper (explore/ovmer/emos_meld2_ids.txt) and with all EmoS MELD clips (if --emos is given).
Usage (Kaggle, HF_TOKEN with access to MERChallenge/MER2026 and Workerred/E3mo-Bench):
  python check_new_sets2.py --affectgpt DIR [--emos EmoS_DIR]
"""
import argparse, collections, csv, io, json, os, re, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from check_mer2026fg import items, name_col, read_csv  # noqa: E402


def mer2026(a, api, fs, dl):
    files = [f for f in api.list_repo_tree("MERChallenge/MER2026", repo_type="dataset", recursive=True) if hasattr(f, "size")]
    tpath = [f.path for f in files if re.search(r"^track2_test\.csv$", f.path.lower())][0]
    rows = read_csv(dl, "MERChallenge/MER2026", tpath); nk = name_col(rows)
    names = {r[nk].strip() for r in rows}
    print(f"## MER2026-FG test: {len(names)} names")
    print("\n## 1. video archives (candidate / test)")
    found = set()
    for f in sorted(files, key=lambda f: f.path):
        p = f.path.lower()
        if p.endswith(".zip") and "video" in p and ("candidate" in p or "test" in p):
            try:
                with fs.open(f"datasets/MERChallenge/MER2026/{f.path}", "rb", block_size=2 ** 20) as fh:
                    zf = zipfile.ZipFile(fh); infos = [i for i in zf.infolist() if not i.filename.endswith("/")]
                stems = {os.path.splitext(os.path.basename(i.filename))[0] for i in infos}
                enc = sum(1 for i in infos if i.flag_bits & 0x1)
                hit = names & stems; found |= hit
                print(f"  {f.path}: {len(infos)} members ({enc} encrypted); test names inside {len(hit)}")
            except Exception as e:  # noqa: BLE001
                print(f"  {f.path}: listing failed: {type(e).__name__}: {str(e)[:150]}")
    print(f"  test names with a video in some archive: {len(found)}/{len(names)}")
    print("\n## 2. English subtitles for the test names")
    for f in sorted(files, key=lambda f: f.path):
        if not f.path.lower().endswith(".csv") or f.size > 50e6:
            continue
        try:
            r2 = read_csv(dl, "MERChallenge/MER2026", f.path)
        except Exception as e:  # noqa: BLE001
            print(f"  {f.path}: read failed {type(e).__name__}"); continue
        if not r2:
            continue
        k2 = name_col(r2); cols = [c for c in r2[0] if c != k2 and re.search(r"english|subtitle|text|transcript|sentence", c.lower())]
        if not cols:
            continue
        for c in cols:
            cov = sum(1 for r in r2 if r.get(k2, "").strip() in names and (r.get(c) or "").strip())
            print(f"  {f.path} column {c!r}: test names with non-empty value {cov}/{len(names)}")
    sc = os.path.join(a.affectgpt, "AffectGPT-RL/dataset/subtitle_chieng.csv")
    if os.path.exists(sc):
        s = {r["name"].strip(): (r.get("english") or "").strip() for r in csv.DictReader(open(sc, encoding="utf-8"))}
        print(f"  AffectGPT-RL subtitle_chieng.csv (english): {sum(1 for n in names if s.get(n))}/{len(names)}")


def e3mo(a, api, dl):
    repo = "Workerred/E3mo-Bench"
    p = dl(repo_id=repo, repo_type="dataset", filename="dataset/expressed_information.json", token=os.environ.get("HF_TOKEN"))
    obj = json.load(open(p))
    R = obj if isinstance(obj, list) else next(v for v in obj.values() if isinstance(v, list))
    vids = {os.path.basename(f.path) for f in api.list_repo_tree(repo, repo_type="dataset", path_in_repo="dataset/expressed_videos", recursive=True)
            if hasattr(f, "size")}
    vstem = {os.path.splitext(v)[0] for v in vids}
    print(f"\n## 3. E3mo expressed: {len(R)} records; {len(vids)} files in expressed_videos/")
    tab = collections.Counter((r.get("dataset"), r.get("anchor_type")) for r in R)
    for (src, an), c in sorted(tab.items()):
        sub = [r for r in R if r.get("dataset") == src and r.get("anchor_type") == an]
        has_v = sum(1 for r in sub if os.path.splitext(os.path.basename(str(r.get("video") or r.get("sample_video_name") or "")))[0] in vstem)
        has_t = sum(1 for r in sub if str(r.get("transcript") or "").strip())
        nl = [len(r.get("gt_ov_emotions") or []) for r in sub]
        print(f"  {src:6s} {an:13s} {c:4d} records; video file found {has_v}; transcript {has_t}; labels/record {sum(nl) / len(nl):.2f}")
    print("\n## 4. MELD records vs EmoS-MELD")
    meld = [r for r in R if r.get("dataset") == "MELD"]
    pat = re.compile(r"dia(\d+)_utt(\d+)", re.I)
    ids = [pat.search(str(r.get("sample_video_name") or r.get("video") or "")) for r in meld]
    parsed = {f"{m.group(1)}_{m.group(2)}" for m in ids if m}
    print(f"  MELD records {len(meld)}; video name encodes dia/utt ids: {sum(1 for m in ids if m)}")
    split = collections.Counter(next((s for s in ("train", "dev", "test") if s in str(r.get("video") or r.get("sample_video_name") or "").lower()), "?") for r in meld)
    print(f"  split hints in the video path: {dict(split)}")
    e2 = {l.strip() for l in open(os.path.join(HERE, "emos_meld2_ids.txt")) if l.strip() and not l.startswith("#")}
    print(f"  overlap (dia_utt) with EmoS-MELD of the paper: {len(parsed & e2)} (note: MELD ids repeat across splits; only a hint)")
    if a.emos:
        from v2_emos_split import rows_of
        allm = {f"{d}_{u}" for d, u in rows_of(a.emos)}
        print(f"  overlap with all EmoS MELD clips: {len(parsed & allm)}")


def main(a):
    from huggingface_hub import HfApi, HfFileSystem, hf_hub_download
    tok = os.environ.get("HF_TOKEN"); api, fs = HfApi(token=tok), HfFileSystem(token=tok)
    try:
        if not a.only_e3mo:
            mer2026(a, api, fs, hf_hub_download)
    except Exception as e:  # noqa: BLE001
        print("MER2026 check failed:", type(e).__name__, str(e)[:200])
    try:
        e3mo(a, api, hf_hub_download)
    except Exception as e:  # noqa: BLE001
        print("E3mo check failed:", type(e).__name__, str(e)[:200])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--affectgpt", required=True); ap.add_argument("--emos", default="")
    ap.add_argument("--only_e3mo", action="store_true", help="skip the MER2026 part (already checked)")
    main(ap.parse_args())
