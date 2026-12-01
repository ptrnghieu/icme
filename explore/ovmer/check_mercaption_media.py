"""Where are the MER-Caption+ videos? (2026-12-01) Run on Kaggle with HF_TOKEN set; prints counts and archive names only.

Ground truth list of MER-Caption+ clips: AffectGPT-RL/dataset/mercaptionplus-emotion.csv (31,327 names). The 99 names that also occur in
ovmerdplus-emotion.csv are excluded (they must never enter a dev set).
Steps:
  1. list the files of MERChallenge/MER2026 and MERChallenge/MER2025 (sizes);
  2. every .zip whose path mentions video or mercaption: read the central directory remotely (HfFileSystem, range requests; nothing
     is downloaded in full) and count entries whose file stem is a MER-Caption+ name;
  3. every .7z: try to list it remotely with py7zr (header only); a split archive (.001, .z01, .7z.001, ...) is reported, not opened.
Usage: python check_mercaption_media.py --affectgpt DIR [--repos MERChallenge/MER2026,MERChallenge/MER2025] [--max_bytes_7z 3e10]
"""
import argparse, csv, os, re, sys, time, zipfile


def main(a):
    from huggingface_hub import HfApi, HfFileSystem
    tok = os.environ.get("HF_TOKEN")
    ds = f"{a.affectgpt}/AffectGPT-RL/dataset"
    cap = {r["name"] for r in csv.DictReader(open(f"{ds}/mercaptionplus-emotion.csv", encoding="utf-8"))}
    ov = {r["name"] for r in csv.DictReader(open(f"{ds}/ovmerdplus-emotion.csv", encoding="utf-8"))}
    want = cap - ov
    print(f"MER-Caption+ names {len(cap)}; overlapping OV-MERD+ names {len(cap & ov)} (excluded); candidates {len(want)}", flush=True)
    api, fs = HfApi(token=tok), HfFileSystem(token=tok)
    found = set()
    for repo in a.repos.split(","):
        try:
            files = [f for f in api.list_repo_tree(repo, repo_type="dataset", recursive=True) if hasattr(f, "size")]
        except Exception as e:  # noqa: BLE001
            print(f"\n## {repo}: listing failed: {type(e).__name__}: {str(e)[:200]}", flush=True); continue
        print(f"\n## {repo}: {len(files)} files, {sum(f.size for f in files) / 1e9:.1f} GB", flush=True)
        for f in sorted(files, key=lambda f: f.path):
            p = f.path.lower()
            if not re.search(r"video|mercaption|caption", p):
                continue
            split = bool(re.search(r"\.(z\d\d|\d{3})$", p))
            note = ""
            if p.endswith(".zip") and not split:
                try:
                    t = time.time()
                    with fs.open(f"datasets/{repo}/{f.path}", "rb", block_size=2 ** 20) as fh:
                        names = zipfile.ZipFile(fh).namelist()
                    stems = {os.path.splitext(os.path.basename(n))[0] for n in names if not n.endswith("/")}
                    hit = stems & want; found |= hit
                    note = f"zip entries {len(names)}; MER-Caption+ clips {len(hit)} ({time.time() - t:.0f}s)"
                except Exception as e:  # noqa: BLE001
                    note = f"zip listing failed: {type(e).__name__}: {str(e)[:120]}"
            elif p.endswith(".7z") and not split:
                if f.size > a.max_bytes_7z:
                    note = "7z, larger than --max_bytes_7z: not opened"
                else:
                    try:
                        import py7zr
                        t = time.time()
                        with fs.open(f"datasets/{repo}/{f.path}", "rb", block_size=2 ** 20) as fh:
                            names = py7zr.SevenZipFile(fh, mode="r").getnames()
                        stems = {os.path.splitext(os.path.basename(n))[0] for n in names}
                        hit = stems & want; found |= hit
                        note = f"7z entries {len(names)}; MER-Caption+ clips {len(hit)} ({time.time() - t:.0f}s)"
                    except Exception as e:  # noqa: BLE001
                        note = f"7z listing failed: {type(e).__name__}: {str(e)[:120]}"
            elif split:
                note = "part of a split archive: not opened"
            print(f"- {f.path} | {f.size / 1e9:.2f} GB | {note}", flush=True)
    print(f"\nMER-Caption+ clips (excluding the OV-MERD+ names) found in listed archives: {len(found)} of {len(want)}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--affectgpt", required=True); ap.add_argument("--repos", default="MERChallenge/MER2026,MERChallenge/MER2025")
    ap.add_argument("--max_bytes_7z", type=float, default=3e10)
    main(ap.parse_args())
