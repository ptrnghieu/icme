"""P21 data preparation (CPU): media and the unit list for p21_extract.py.

PRE-REGISTERED 2026-12-03 with explore/icme/p21_prereg.md.
CREMA-D (github.com/CheyneyComputerScience/CREMA-D, ODbL/DbCL): every clip of sentence IEO (91 actors x {ANG, DIS, FEA, HAP,
  SAD} x {LO, MD, HI} + IEO_NEU_XX) and each actor's DFA_NEU_XX (control source for injections); VideoFlash .flv -> mp4.
RAVDESS (Zenodo record 1188976, CC BY-NC-SA 4.0): Video_Speech_Actor_01..24.zip, video-only files '02-*' (1,440 clips);
  name fields modality-vocal-emotion-intensity-statement-repetition-actor; intensity 01 normal, 02 strong (neutral: normal only).
Pilot actors (CPU pilot used to estimate variance before registration; EXCLUDED from every confirmatory test): PILOT_ACTORS.
Usage: python -I p21_units.py <work> [--sets cremad,ravdess] [--actors N]   (--actors: smoke test / pilot subset)
"""
import argparse, json, os, re, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "acl"))
CREMA_EMO = ["ANG", "DIS", "FEA", "HAP", "SAD"]
RAV_EMO = {1: "neutral", 2: "calm", 3: "happy", 4: "sad", 5: "angry", 6: "fearful", 7: "disgust", 8: "surprised"}
RAV_URL = "https://zenodo.org/api/records/1188976/files/Video_Speech_Actor_{:02d}.zip/content"
PILOT_ACTORS = [1001, 1023, 1045, 1067, 1079, 1091]  # CREMA-D actor ids used by the CPU pilot (fixed before any output)


def cremad_units(work, n_actors):
    import p19_data as D
    actors = list(range(1001, 1092))
    if n_actors:
        actors = PILOT_ACTORS[:n_actors]
    names = []
    for a in actors:
        names += [f"{a}_IEO_{e}_{l}" for e in CREMA_EMO for l in ("LO", "MD", "HI")] + [f"{a}_IEO_NEU_XX", f"{a}_DFA_NEU_XX"]

    def get(n):
        try:
            return n, D.crema_clip(work, n)
        except Exception as e:  # noqa: BLE001
            print("missing", n, type(e).__name__, flush=True); return n, None
    have = dict(D.pmap(get, names))
    U = []
    for n, p in sorted(have.items()):
        if p is None or "_DFA_" in n:
            continue
        a, _, e, l = n.split("_")
        U.append(dict(key=f"cremad_{n}", kind="clip", ds="cremad", path=p, actor=int(a), emotion=e, level=l, pilot=int(a) in PILOT_ACTORS))
    for a in actors:
        base, ctl = have.get(f"{a}_IEO_NEU_XX"), have.get(f"{a}_DFA_NEU_XX")
        if not base or not ctl:
            continue
        for k in (2, 4, 8, 16):
            U.append(dict(key=f"inj_{a}_ctl_{k}", kind="inj", ds="cremad", base=base, src=ctl, k=k, cond="ctl", actor=a, emotion="NEU", pilot=a in PILOT_ACTORS))
            for e in CREMA_EMO:
                src = have.get(f"{a}_IEO_{e}_HI")
                if src:
                    U.append(dict(key=f"inj_{a}_{e}_{k}", kind="inj", ds="cremad", base=base, src=src, k=k, cond="emo", actor=a, emotion=e, pilot=a in PILOT_ACTORS))
    return U


def ravdess_units(work, n_actors):
    d = os.path.join(work, "ravdess"); os.makedirs(d, exist_ok=True); U = []
    for a in range(1, 25 if not n_actors else 1 + n_actors):
        vd = os.path.join(d, f"Actor_{a:02d}")
        if not (os.path.isdir(vd) and len([f for f in os.listdir(vd) if f.startswith("02-")]) == 60):
            z = os.path.join(d, f"a{a:02d}.zip")
            subprocess.run(f"curl -sSL --retry 4 --max-time 3600 -o '{z}' '{RAV_URL.format(a)}'", shell=True, check=True)
            with zipfile.ZipFile(z) as zz:
                for m in zz.namelist():
                    if os.path.basename(m).startswith("02-") and m.endswith(".mp4"):
                        zz.extract(m, d)
            os.remove(z)
        for f in sorted(os.listdir(vd)):
            m = re.match(r"02-01-(\d\d)-(\d\d)-(\d\d)-(\d\d)-(\d\d)\.mp4$", f)
            if not m:
                continue
            emo, inten, st, rep, act = (int(x) for x in m.groups())
            U.append(dict(key=f"ravdess_{f[:-4]}", kind="clip", ds="ravdess", path=os.path.join(vd, f), actor=act, emotion=RAV_EMO[emo],
                          level={1: "normal", 2: "strong"}[inten], statement=st, rep=rep, pilot=False))
    return U


def main(a):
    w = os.path.abspath(a.work); os.makedirs(f"{w}/p21", exist_ok=True); U = []
    if "cremad" in a.sets:
        U += cremad_units(w, a.actors)
    if "ravdess" in a.sets:
        U += ravdess_units(w, a.actors)
    with open(f"{w}/p21/units.jsonl", "w") as f:
        for u in U:
            f.write(json.dumps(u) + "\n")
    import collections
    print(collections.Counter((u["ds"], u["kind"]) for u in U), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("work")
    ap.add_argument("--sets", default="cremad,ravdess"); ap.add_argument("--actors", type=int, default=0)
    main(ap.parse_args())
