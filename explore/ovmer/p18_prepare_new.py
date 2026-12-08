"""Items for the two new OV-MER test sets of prereg 3 (ideas/F1_prereg3_2026-12-08.md). Runs on Kaggle (HF_TOKEN).

Builds items.jsonl = {key, ds, video, sub, gt, src, anchor, audio_added} for:
  MER2026-FG  MERChallenge/MER2026 track2_test.csv (998 clips; label column 'openset', comma-separated; 997 non-empty).
              Videos: video_7z/video_track1_track2_candidate/video_split_000{1,2}.zip (not encrypted; checked by notebook 28).
              Only the test members are read, by remote range requests through HfFileSystem (the archives are 18 GB each).
              Subtitle: ENGLISH column of AffectGPT-RL/dataset/subtitle_chieng.csv (998/998 covered), as for OV-MERD+.
  E3mo        Workerred/E3mo-Bench dataset/expressed_information.json (expressed domain only), sources in --e3mo_sources
              (default MELD,CAER: the sources usable without an extra licence; DFEW is added once its EULA is granted).
              Video: dataset/expressed_videos/<file whose stem equals the stem of the record's video name>.
              Subtitle: the record's 'transcript' (empty for some CAER/DFEW/MAFW records; kept empty).
              Reference: 'gt_ov_emotions'. src = 'dataset' field, anchor = 'anchor_type' field.
Audio: the vLLM pipeline needs an audio track (use_audio_in_video). A clip whose video has no audio stream (ffprobe) gets a silent
  16 kHz mono track of the same duration (ffmpeg anullsrc, -shortest); audio_added = True records it (pre-registered rule).
Clips without a non-empty reference are kept in the items (generation does not read labels) and dropped by the scorer.
Prints aggregate counts only (never names, subtitles or labels).
Usage: python p18_prepare_new.py --sets MER2026-FG|E3mo --affectgpt DIR --work DIR --out items.jsonl [--e3mo_sources MELD,CAER]
       [--limit N]  (first N clips, for tests)
"""
import argparse, csv, io, json, os, subprocess, sys, zipfile

MER_REPO, E3_REPO = "MERChallenge/MER2026", "Workerred/E3mo-Bench"
MER_TEST_CSV = "track2_test.csv"
MER_ZIPS = ["video_7z/video_track1_track2_candidate/video_split_0001.zip", "video_7z/video_track1_track2_candidate/video_split_0002.zip"]
E3_INFO, E3_VDIR = "dataset/expressed_information.json", "dataset/expressed_videos"
VIDEO_EXT = (".mp4", ".avi", ".mkv", ".mov", ".webm")


def split_labels(s):
    return [x.strip() for x in (s or "").split(",") if x.strip()]


def has_audio(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return bool(r.stdout.strip())


def add_silence(path):
    """Replace `path` by a copy with a silent 16 kHz mono audio track of the same duration (video stream copied)."""
    tmp = path + ".sil" + os.path.splitext(path)[1]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-f", "lavfi", "-i", "anullsrc=channel_layout=mono:sample_rate=16000",
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", tmp], check=True, timeout=300)
    os.replace(tmp, path)


def ensure_audio(path):
    if has_audio(path):
        return False
    add_silence(path)
    assert has_audio(path), "silent track not added"
    return True


def mer2026(a, tok):
    from huggingface_hub import HfFileSystem, hf_hub_download
    rows = list(csv.DictReader(io.StringIO(open(hf_hub_download(MER_REPO, MER_TEST_CSV, repo_type="dataset", token=tok), encoding="utf-8-sig").read())))
    if a.limit:
        rows = rows[: a.limit]
    sub = {r["name"]: (r.get("english") or "").strip()
           for r in csv.DictReader(open(os.path.join(a.affectgpt, "AffectGPT-RL/dataset/subtitle_chieng.csv"), encoding="utf-8"))}
    want = {r["name"].strip() for r in rows}
    out_dir = os.path.join(a.work, "mer26test"); os.makedirs(out_dir, exist_ok=True)
    path = {}
    for n in want:  # resume: videos already extracted in an earlier session
        for ext in VIDEO_EXT:
            if os.path.exists(os.path.join(out_dir, n + ext)):
                path[n] = os.path.join(out_dir, n + ext)
    fs = HfFileSystem(token=tok)
    for zp in MER_ZIPS:
        left = want - set(path)
        if not left:
            break
        with fs.open(f"datasets/{MER_REPO}/{zp}", "rb", block_size=2 ** 22) as fh:
            zf = zipfile.ZipFile(fh)
            for zi in zf.infolist():
                stem, ext = os.path.splitext(os.path.basename(zi.filename))
                if stem in left and ext.lower() in VIDEO_EXT:
                    assert not zi.flag_bits & 0x1, "encrypted member (notebook 28 found none)"
                    p = os.path.join(out_dir, stem + ext.lower())
                    with zf.open(zi) as src, open(p + ".part", "wb") as dst:
                        while True:
                            b = src.read(2 ** 22)
                            if not b:
                                break
                            dst.write(b)
                    os.replace(p + ".part", p); path[stem] = p
        print(f"{zp}: videos so far {len(path)}/{len(want)}", flush=True)
    items, added = [], 0
    for r in rows:
        n = r["name"].strip()
        if n not in path:
            continue
        ad = ensure_audio(path[n]); added += ad
        items.append(dict(key=f"MER2026-FG:{n}", ds="MER2026-FG", video=path[n], sub=sub.get(n, ""), gt=split_labels(r.get("openset")),
                          src="MER2026", anchor="", audio_added=ad))
    print(f"MER2026-FG: rows {len(rows)} | with video {len(items)} | with English subtitle {sum(1 for it in items if it['sub'])} | "
          f"non-empty reference {sum(1 for it in items if it['gt'])} | silent track added {added}", flush=True)
    return items


def e3mo(a, tok):
    from huggingface_hub import HfApi, hf_hub_download
    obj = json.load(open(hf_hub_download(E3_REPO, E3_INFO, repo_type="dataset", token=tok)))
    R = obj if isinstance(obj, list) else next(v for v in obj.values() if isinstance(v, list))
    srcs = set(a.e3mo_sources.split(","))
    R = [r for r in R if r.get("dataset") in srcs and r.get("gt_domain", "expressed") == "expressed"]
    if a.limit:
        R = R[: a.limit]
    files = {os.path.splitext(os.path.basename(f.path))[0]: f.path
             for f in HfApi(token=tok).list_repo_tree(E3_REPO, repo_type="dataset", path_in_repo=E3_VDIR, recursive=True) if hasattr(f, "size")}
    items, added, miss = [], 0, 0
    for r in R:
        stem = os.path.splitext(os.path.basename(str(r.get("video") or r.get("sample_video_name") or "")))[0]
        if stem not in files:
            miss += 1; continue
        p = hf_hub_download(E3_REPO, files[stem], repo_type="dataset", token=tok, local_dir=os.path.join(a.work, "e3mo"))
        ad = ensure_audio(p); added += ad
        items.append(dict(key=f"E3mo:{r.get('sample_id')}", ds="E3mo", video=p, sub=str(r.get("transcript") or "").strip(),
                          gt=[str(x).strip() for x in (r.get("gt_ov_emotions") or []) if str(x).strip()],
                          src=r.get("dataset"), anchor=r.get("anchor_type"), audio_added=ad))
    by = {}
    for it in items:
        k = (it["src"], it["anchor"]); by[k] = by.get(k, 0) + 1
    print(f"E3mo expressed, sources {sorted(srcs)}: records {len(R)} | with video {len(items)} | video missing {miss} | "
          f"with transcript {sum(1 for it in items if it['sub'])} | silent track added {added} | by source x anchor {sorted(by.items())}", flush=True)
    assert len({it["key"] for it in items}) == len(items), "duplicate sample_id"
    return items


def main(a):
    tok = os.environ.get("HF_TOKEN")
    os.makedirs(a.work, exist_ok=True)
    items = mer2026(a, tok) if a.sets == "MER2026-FG" else e3mo(a, tok)
    with open(a.out, "w", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    print("items:", len(items), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sets", choices=["MER2026-FG", "E3mo"], required=True)
    ap.add_argument("--affectgpt", required=True); ap.add_argument("--work", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--e3mo_sources", default="MELD,CAER"); ap.add_argument("--limit", type=int, default=0)
    main(ap.parse_args())
