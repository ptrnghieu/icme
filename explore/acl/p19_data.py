"""P19 data preparation (CPU). Builds, for four open multi-rater datasets, the probe items (media + text) and the per-unit
lists of individual human ratings used by p19_score.py.

PRE-REGISTERED 2026-12-02 together with p19_probe.py, p19_score.py and explore/acl/p19_prereg.md, before any model output exists.

Units and human data (all public; nothing derived from MER data):
  VEATIC_Psych   83 videos (ids 0-82) with per-rater continuous valence/arousal in [-1, 1] at 25 fps (ratings_subj.zip).
                 Unit = non-overlapping 5-s segment (125 frames) of a video; the FIRST segment of every video is dropped
                 (start-up: raters begin at the grid centre). Rater value = mean of that rater's frames in the segment.
                 Media: the silent segment (ffmpeg cut of VEATIC.zip/<id>.mp4) + the official target-character image
                 (red circle; target_character.zip). Sound was removed in the original release, so no audio is used.
  AFFEC          84-88 CREMA-D stimuli; every participant rated perceived (p_) and felt (f_) valence/arousal on 9-point scales
                 (core.zip, sub-*/beh/*_beh.tsv). Unit = stimulus with >= 30 ratings. Media: the CREMA-D clip (VideoFlash .flv
                 -> mp4 with audio). The textual priming scenario shown to participants is not released and is not used.
  CREMA-D        audio-visual crowd votes (finishedResponses.csv, queryType == 3) over 6 classes. Unit = clip; random sample of
                 2,000 clips (numpy seed 0) among clips with >= 6 AV votes, excluding the AFFEC stimuli. Media: the clip with audio.
  M3ED           official TEST split (11 TV series, 4,201 utterances), labels of the 3 annotators (EmoAnnotator1..3; a cell
                 holding several emotions contributes each with weight 1/k). Media: utterance wav (HF mirror) + Chinese transcript.

Outputs in <work>/p19/: items.jsonl ({key, ds, video?, image?, audio?, text?, tasks}) and human.jsonl ({key, ds, cluster, dims:
{dim: [rater values]}} for continuous dims, or {votes: {class: weight}, raters: [[class, ...], ...]} for categorical).
Usage: python -I p19_data.py <work> [--sets veatic,affec,cremad,m3ed] [--limit N]   (--limit: smoke test, N units per set)
"""
import argparse, csv, glob, json, os, re, shutil, subprocess, tarfile, zipfile
from concurrent.futures import ThreadPoolExecutor

GD = "https://drive.usercontent.google.com/download?id={}&export=download&confirm=t"
VEATIC_IDS = {"videos": "1HZIw8RGsRwwENhJlhNJRL88YyfiE442N", "ratings": "1UJ2A5ZJxOzKLW63T_S8DvZ1C8NrSrMgI",
              "target": "1V7jHbeVTSBN8M0IG7-CeHKAWG6b6W4AB"}
AFFEC_CORE = "https://zenodo.org/records/19408373/files/core.zip?download=1"
CREMA = "https://media.githubusercontent.com/media/CheyneyComputerScience/CREMA-D/master/"
CREMA_RAW = "https://raw.githubusercontent.com/CheyneyComputerScience/CREMA-D/master/finishedResponses.csv"
M3ED_REPO = "https://github.com/AIM3-RUC/RUCM3ED"
M3ED_TAR = ("UnFaZeD07/M3ED", "m3ed_raw_utts_audio.tar.gz")
SEG_FRAMES, FPS = 125, 25
CREMA_CLASSES = {"A": "anger", "D": "disgust", "F": "fear", "H": "happy", "N": "neutral", "S": "sad"}
M3ED_CLASSES = {"Neutral": "neutral", "Happy": "happy", "Sad": "sad", "Anger": "anger", "Disgust": "disgust",
                "Fear": "fear", "Surprise": "surprise"}


def sh(cmd):
    print("+", cmd, flush=True); subprocess.run(cmd, shell=True, check=True)


def fetch(url, dst):
    if os.path.exists(dst) and os.path.getsize(dst) > 0:
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    sh(f"curl -sSL --retry 4 --retry-delay 5 --max-time 3600 -o '{dst}.part' '{url}'")
    with open(dst + ".part", "rb") as fh:
        head = fh.read(512).lower()
    if b"<html" in head or b"<!doctype html" in head:
        raise SystemExit(f"{url} returned an HTML page instead of the file (Drive quota or consent page); retry later")
    os.replace(dst + ".part", dst)
    return dst


def pmap(fn, xs, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(fn, xs))


def to_mp4(src, dst, audio=True):
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        a = "-c:a aac -b:a 128k -ar 16000" if audio else "-an"
        subprocess.run(f"ffmpeg -loglevel error -y -i '{src}' -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p {a} '{dst}'",
                       shell=True, check=True, timeout=300)
    return dst


# ---------------------------------------------------------------------------------------------------------------- VEATIC
def veatic(work, out, limit):
    import numpy as np, pandas as pd
    d = os.path.join(work, "veatic"); os.makedirs(d, exist_ok=True)
    rz = fetch(GD.format(VEATIC_IDS["ratings"]), f"{d}/ratings_subj.zip")
    tz = fetch(GD.format(VEATIC_IDS["target"]), f"{d}/target_character.zip")
    with zipfile.ZipFile(rz) as z:
        z.extractall(f"{d}/ratings")
    with zipfile.ZipFile(tz) as z:
        z.extractall(f"{d}/target")
    rfiles = {os.path.basename(p): p for p in glob.glob(f"{d}/ratings/**/*_valence.csv", recursive=True) +
              glob.glob(f"{d}/ratings/**/*_arousal.csv", recursive=True)}
    tgt = {int(re.match(r"(\d+)f\.", os.path.basename(p)).group(1)): p
           for p in glob.glob(f"{d}/target/**/*f.jp*g", recursive=True)}
    vids = sorted(int(k.split("_")[0]) for k in rfiles if k.endswith("_valence.csv"))
    assert vids == list(range(83)), vids
    if limit:
        vids = vids[:max(1, limit // 10)]
    vz = fetch(GD.format(VEATIC_IDS["videos"]), f"{d}/VEATIC.zip")
    assert zipfile.is_zipfile(vz), vz
    with zipfile.ZipFile(vz) as z:
        names = {re.sub(r"\.mp4$", "", os.path.basename(n)): n for n in z.namelist() if n.endswith(".mp4")}
        for v in vids:
            dst = f"{d}/videos/{v}.mp4"
            if not os.path.exists(dst):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with z.open(names[str(v)]) as s, open(dst + ".part", "wb") as o:
                    shutil.copyfileobj(s, o, 1 << 22)
                os.replace(dst + ".part", dst)
    n_units = 0; jobs = []; os.makedirs(f"{d}/segments", exist_ok=True)
    for v in vids:
        V = pd.read_csv(rfiles[f"{v}_valence.csv"], index_col=0); A = pd.read_csv(rfiles[f"{v}_arousal.csv"], index_col=0)
        assert list(V.columns) == list(A.columns) and len(V) == len(A), v
        nseg = len(V) // SEG_FRAMES
        for s in range(1, nseg):  # segment 0 dropped (pre-registered)
            if limit and n_units >= limit:
                break
            a, b = s * SEG_FRAMES, (s + 1) * SEG_FRAMES
            key = f"veatic_{v}_{s}"; seg = f"{d}/segments/{key}.mp4"
            if not os.path.exists(seg):
                jobs.append(f"ffmpeg -loglevel error -y -ss {a / FPS:.3f} -i '{d}/videos/{v}.mp4' -t {SEG_FRAMES / FPS:.3f} -an "
                            f"-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p '{seg}'")
            vals = {dim: [round(float(x), 5) for x in np.nanmean(T.values[a:b], 0) if np.isfinite(x)]
                    for dim, T in (("V", V), ("A", A))}
            out["items"].append(dict(key=key, ds="veatic", video=seg, image=tgt[v], tasks=["veatic_V", "veatic_A"]))
            out["human"].append(dict(key=key, ds="veatic", cluster=f"veatic_{v}", dims=vals))
            n_units += 1
    pmap(lambda c: subprocess.run(c, shell=True, check=True, timeout=300), jobs)
    print("veatic units", n_units, "videos", len(vids), "segments cut", len(jobs), flush=True)


# ---------------------------------------------------------------------------------------------------------------- CREMA-D
def crema_clip(work, name):
    flv = fetch(CREMA + f"VideoFlash/{name}.flv", f"{work}/cremad/flv/{name}.flv")
    return to_mp4(flv, f"{work}/cremad/mp4/{name}.mp4", audio=True)


def affec(work, out, limit):
    d = os.path.join(work, "affec"); z = fetch(AFFEC_CORE, f"{d}/core.zip")
    with zipfile.ZipFile(z) as zz:
        zz.extractall(d)
    rat = {}
    for f in sorted(glob.glob(f"{d}/**/beh/*_beh.tsv", recursive=True)):
        for r in csv.DictReader(open(f), delimiter="\t"):
            m = re.search(r"/(\d+_\w+?)\.mp4", r["stim_file"])
            try:
                v = {k: float(r[k]) for k in ("p_emotion_v", "p_emotion_a", "f_emotion_v", "f_emotion_a")}
            except (ValueError, KeyError):
                continue
            rat.setdefault(m.group(1).upper(), []).append(v)
    keys = sorted(k for k, v in rat.items() if len(v) >= 30)
    if limit:
        keys = keys[:limit]
    vids = pmap(lambda k: crema_clip(work, k), keys)
    for k, vid in zip(keys, vids):
        dims = {"pV": [r["p_emotion_v"] for r in rat[k]], "pA": [r["p_emotion_a"] for r in rat[k]],
                "fV": [r["f_emotion_v"] for r in rat[k]], "fA": [r["f_emotion_a"] for r in rat[k]]}
        out["items"].append(dict(key=f"affec_{k}", ds="affec", video=vid, tasks=["affec_pV", "affec_pA", "affec_fV", "affec_fA"]))
        out["human"].append(dict(key=f"affec_{k}", ds="affec", cluster=f"affec_{k}", dims=dims))
    print("affec units", len(keys), "of", len(rat), "stimuli", flush=True)
    return set(keys)


def cremad(work, out, limit, exclude):
    import numpy as np
    f = fetch(CREMA_RAW, f"{work}/cremad/finishedResponses.csv")
    if open(f).read(200).startswith("version https://git-lfs"):
        os.remove(f); f = fetch(CREMA + "finishedResponses.csv", f"{work}/cremad/finishedResponses.csv")
    votes = {}
    for r in csv.DictReader(open(f)):
        if r["queryType"] == "3" and r["respEmo"] in CREMA_CLASSES:
            votes.setdefault(r["clipName"], []).append(CREMA_CLASSES[r["respEmo"]])
    pool = sorted(k for k, v in votes.items() if len(v) >= 6 and k not in exclude)
    rng = np.random.default_rng(0); pick = sorted(rng.choice(len(pool), min(2000, len(pool)), replace=False))
    keys = [pool[i] for i in pick][: limit or None]
    vids = pmap(lambda k: crema_clip(work, k), keys)
    for k, vid in zip(keys, vids):
        vs = votes[k]
        out["items"].append(dict(key=f"cremad_{k}", ds="cremad", video=vid, tasks=["cremad_cat"]))
        out["human"].append(dict(key=f"cremad_{k}", ds="cremad", cluster=f"cremad_{k}",
                                 votes={c: vs.count(c) for c in sorted(set(vs))}, raters=[[c] for c in vs]))
    print("cremad units", len(keys), "pool", len(pool), flush=True)


# ---------------------------------------------------------------------------------------------------------------- M3ED
def m3ed(work, out, limit):
    d = os.path.join(work, "m3ed")
    if not os.path.exists(f"{d}/repo/annotation.json"):
        sh(f"git clone -q --depth 1 {M3ED_REPO} {d}/repo")
    A = json.load(open(f"{d}/repo/annotation.json"))
    test = [l.strip() for l in open(f"{d}/repo/splitInfo/movie_list_test.txt") if l.strip()]
    rows = []
    for mv in test:
        for did, dia in A[mv].items():
            for uid, u in dia["Dialog"].items():
                rows.append((mv, did, uid, u))
    if limit:
        rows = rows[:limit]
    want = {f"{u['Speaker']}_{uid}.wav" for _, _, uid, u in rows}
    wdir = f"{d}/wav"
    if not all(os.path.exists(f"{wdir}/{w}") for w in want):
        from huggingface_hub import hf_hub_download
        tar = hf_hub_download(M3ED_TAR[0], M3ED_TAR[1], repo_type="dataset", cache_dir=f"{work}/hf")
        os.makedirs(wdir, exist_ok=True)
        with tarfile.open(tar) as t:
            for m in t:
                b = os.path.basename(m.name)
                if m.isfile() and b in want:
                    with t.extractfile(m) as s, open(f"{wdir}/{b}", "wb") as o:
                        shutil.copyfileobj(s, o)
    n = 0
    for mv, did, uid, u in rows:
        wav = f"{wdir}/{u['Speaker']}_{uid}.wav"
        if not os.path.exists(wav):
            continue
        e = u["EmoAnnotation"]; raters = []
        for k in ("EmoAnnotator1", "EmoAnnotator2", "EmoAnnotator3"):
            cs = [M3ED_CLASSES[x.strip()] for x in re.split(r"[,，/;]", e[k]) if x.strip() in M3ED_CLASSES]
            if cs:
                raters.append(cs)
        if len(raters) < 3:
            continue
        votes = {}
        for cs in raters:
            for c in cs:
                votes[c] = votes.get(c, 0) + 1 / len(cs)
        out["items"].append(dict(key=f"m3ed_{uid}", ds="m3ed", audio=wav, text=u.get("Text", ""), tasks=["m3ed_cat"]))
        out["human"].append(dict(key=f"m3ed_{uid}", ds="m3ed", cluster=f"m3ed_{mv}_{did}", votes=votes, raters=raters))
        n += 1
    print("m3ed units", n, "of", len(rows), "test utterances", flush=True)


def main(a):
    w = os.path.abspath(a.work); os.makedirs(f"{w}/p19", exist_ok=True); sets = a.sets.split(",")
    out = {"items": [], "human": []}; excl = set()
    if "veatic" in sets:
        veatic(w, out, a.limit)
    if "affec" in sets or "cremad" in sets:
        excl = affec(w, out if "affec" in sets else {"items": [], "human": []}, a.limit)
    if "cremad" in sets:
        cremad(w, out, a.limit, excl)
    if "m3ed" in sets:
        m3ed(w, out, a.limit)
    for k in ("items", "human"):
        with open(f"{w}/p19/{k}.jsonl", "w") as f:
            for r in out[k]:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print({ds: sum(1 for r in out["items"] if r["ds"] == ds) for ds in ("veatic", "affec", "cremad", "m3ed")}, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("work")
    ap.add_argument("--sets", default="veatic,affec,cremad,m3ed"); ap.add_argument("--limit", type=int, default=0)
    main(ap.parse_args())
