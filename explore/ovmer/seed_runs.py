"""Driver of the parallel Kaggle notebooks nb42/42_01 ... 42_11 (plan: ideas/F1_seed_runs_plan_2026-12-23.md): the extra runs that give the
missing standard deviations of Table 1 (MiniCPM-o-2.6, every decoder; LLM fusion with Omni-7B) and Table 2 (BALANCE with A+T and V+T).

Each part is independent of the others, is sized for one Kaggle session (GPU T4 x2) and resumes by clip from its own earlier output.
Nothing is scored here and no reference label is read by any model. Outputs hold MER-derived text: notebooks and outputs stay private.

Parts
  MCr2_AB, MCr2_D, MCr2_C1, MCr2_C2 (and MCr3_*): MiniCPM-o-2.6 with sampling seed 2000 (3000) on MER2025-FG + OV-MERD+ (AB), MER2026-FG (D)
      and the two halves of EmoS-MELD (C1, C2): 16 sampled answers + greedy, extraction, USC-text, USC-self, LLM fusion;
  T2  Omni-7B with A+T and V+T on OV-MERD+, seeds 2000 and 3000: 16 sampled answers + greedy, extraction;
  F1  LLM fusion of the stored Omni-7B runs 2 and 3 (text only; needs desc_O7r2_*.jsonl and desc_O7r3_*.jsonl as notebook input);
  F2  LLM fusion of the stored MiniCPM-o run 1 (text only; needs desc_MCavt_*.jsonl as notebook input);
  G4_A, G4_B, G4_D  Gemma 4 E4B, run 1 (seed 1000), on MER2025-FG, OV-MERD+, MER2026-FG: 16 sampled answers + greedy, extraction (notebooks 44;
      plan: ideas/F1_gemma4_plan_2026-12-27.md); G4r2_A, G4r2_D, G4r3_A, G4r3_D and G4r23_B (both runs): seeds 2000 and 3000;
      G4_C1, G4_C2: run 1 on the two halves of EmoS-MELD (open data, no gated access). Items, subtitles, labels and example answers stay out of the output folder and the log.
  F1_C, F2_C  the same two fusion jobs on EmoS-MELD (notebooks 46)
  G4T1, G4T2, G4T3, G4T_C  LLM fusion and USC-text (Qwen2.5-7B-Instruct, text only) on the stored Gemma answers of runs 1 to 3 (three benchmarks) and
      of run 1 on EmoS-MELD; G4S1, G4S2, G4S3, G4S_C  USC-self: Gemma 4 E4B selects one of its 16 answers with the same video and audio (notebooks 45).
      Input of both: the private dataset fusion_input_gemma (desc_G4r*_*.jsonl, items_G4text.jsonl).
All settings other than the seed are those of run 1 (notebooks 33, 38, 40), and the Python packages are resolved as of run 1.

Gate before the full run: clips and subtitles identical to run 1 (fingerprint), frames and audio of the first clips (n3_qa_inputs.py), a smoke
generation and extraction (v15_smoke_qa.py), and the prompt length of the smoke clips against run 1.

Notebook cells: J = start(PART); prepare(J); gate(J); run(J); finish(J)
"""
import glob, hashlib, json, os, shutil, signal, subprocess, sys, tarfile, time, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
KIN = os.environ.get("NB42_KIN", "/kaggle/input")
KOUT = os.environ.get("NB42_KOUT", "/kaggle/working")
WORK = os.environ.get("NB42_WORK", "/tmp/nb42")
BUDGET_H = float(os.environ.get("NB42_BUDGET_H", "10.3"))  # Kaggle ends a session later than this; outputs are packed before
POLL = float(os.environ.get("NB42_POLL", "30")); REPORT = float(os.environ.get("NB42_REPORT", "600"))

MC, MC_REV = "openbmb/MiniCPM-o-2_6", "cf0b69a6118cd3b2c90bb37f3f4366e2fba802ab"
G4, G4_REV = "google/gemma-4-E4B-it", "4ecc2ba63bcac23ba4a767fc87025b1450f84c9c"
M7, MX = "Qwen/Qwen2.5-Omni-7B", "Qwen/Qwen2.5-7B-Instruct"
AGPT = ("https://github.com/zeroQiaoba/AffectGPT", "95b9257758df29fa6481c138252cdd317cce1735")
EMOS = ("https://github.com/NLP2CT/EmoS", "4fd2d8cf287ac28282d7c5525738647b404d4a75")
MELD_TAR = "https://huggingface.co/datasets/declare-lab/MELD/resolve/main/MELD.Raw.tar.gz"
MER_REPO, HUMAN_ZIP = "MERChallenge/MER2026", "video_7z/video_track2_train_human/video_split.zip"
ENV_DATE = "2026-12-12T06:00:00Z"  # run 1 of these conditions was started on 2026-12-12
PKGS = '"vllm==0.34.0" "qwen-omni-utils==0.0.9" audioread wrapt librosa soundfile av decord torchcodec openpyxl'  # notebooks 33, 40
SMOKE, LONG_LEN = 6, 24576

SETS = {  # data set, clips, fingerprint of (clip key, subtitle) in run 1
    "A": ("MER2025-FG", 1000, "c073b8f6fb929722"), "B": ("OV-MERD+", 532, "7de6ebd8f050d478"),
    "C": ("EmoS-MELD", 1932, "0cd30fa584136b7f"), "D": ("MER2026-FG", 998, "f34b14117ddf4417")}


def _mc(run, seed):
    c = lambda ref: [dict(tag=f"MC{run}", model=MC, family="minicpmo", mod="avt", seed=seed, ref=ref)]  # noqa: E731
    base = dict(usc=True, fuse=True)
    return {f"MC{run}_AB": dict(sets="AB", shard=None, conds=c([448, 433, 426, 604, 763, 596]), **base),
            f"MC{run}_D": dict(sets="D", shard=None, conds=c([1402, 433, 447, 442, 437, 617]), **base),
            f"MC{run}_C1": dict(sets="C", shard=(0, 2), conds=c([1412, 749, 593, 447, 436, 746]), **base),
            f"MC{run}_C2": dict(sets="C", shard=(1, 2), conds=c([448, 431, 457, 451, 444, 1093]), **base)}


# ref = prompt tokens of the smoke clips in run 1
_AT, _VT = [210, 235, 203, 230, 159, 234], [1225, 1471, 1218, 1079, 803, 1589]
# opts: engine settings in the order tried by the gate; the first that passes is used for the whole part
_G4OPT = ["--max_model_len 8192 --joint 1 --batch 8 --max_num_seqs 136", "--max_model_len 8192 --joint 1 --batch 4 --max_num_seqs 68",
          "--max_model_len 8192 --batch 4 --max_num_seqs 64"]


def _g4(s, *runs, shard=None):
    return dict(sets=s, shard=shard, usc=False, fuse=False, quiet=True, smoke=16,
                conds=[dict(tag=f"G4{r}", model=G4, rev=G4_REV, family="gemma4", mod="avt", seed=seed, ref=None, max_new=768, opts=_G4OPT) for r, seed in runs])


# USC with Gemma itself. The gate tries the settings in this order and keeps the first that passes its long-prompt checks: prompts read in pieces of 4,096 tokens; prompts read in one
# piece; one prompt at a time, in one piece, with a plain cache. All three compute the same model
_G4USC = ["--max_model_len 16384 --gpu_util 0.90", "--max_model_len 16384 --gpu_util 0.90 --batched 16384 --batch 2",
          "--max_model_len 16384 --gpu_util 0.90 --batched 16384 --batch 1 --max_num_seqs 1 --plain 1"]


def _g4s(s, r):  # USC-self on stored answers: nothing is generated or extracted
    return dict(sets=s, shard=None, usc=True, fuse=False, quiet=True, smoke=9, self_only=f"desc_G4r{r}_{{}}.jsonl",
                conds=[dict(tag=f"G4r{r}", model=G4, rev=G4_REV, family="gemma4", mod="avt", usc_args=_G4USC[0], usc_opts=_G4USC)])


PARTS = {**_mc("r2", 2000), **_mc("r3", 3000),
         "T2": dict(sets="B", shard=None, usc=False, fuse=False,
                    conds=[dict(tag=f"O7{m}{r}", model=M7, family="qwen_omni", mod=m, seed=s, ref=ref)
                           for r, s in (("r2", 2000), ("r3", 3000)) for m, ref in (("at", _AT), ("vt", _VT))]),
         **{f"G4_{s}": _g4(s, ("r1", 1000)) for s in "ABD"}, **{f"G4{r}_{s}": _g4(s, (r, seed)) for r, seed in (("r2", 2000), ("r3", 3000)) for s in "AD"},
         "G4r23_B": _g4("B", ("r2", 2000), ("r3", 3000)), "G4_C1": _g4("C", ("r1", 1000), shard=(0, 2)), "G4_C2": _g4("C", ("r1", 1000), shard=(1, 2)),
         **{f"G4T{r}": dict(fusion={f"G4r{r}": f"desc_G4r{r}_{{}}.jsonl"}, kinds=("fuse", "usc_text"), text_items="items_G4text.jsonl", quiet=True) for r in (1, 2, 3)},
         "G4T_C": dict(fusion={"G4r1": "desc_G4r1_{}.jsonl"}, fsets="C", kinds=("fuse", "usc_text"), text_items="items_G4text.jsonl", quiet=True),
         **{f"G4S{x}": _g4s(s, r) for x, s, r in (("1", "ABD", 1), ("2", "ABD", 2), ("3", "ABD", 3), ("_C", "C", 1))},
         "F1": dict(fusion={"O7r2": "desc_O7r2_{}.jsonl", "O7r3": "desc_O7r3_{}.jsonl"}),
         "F2": dict(fusion={"MCr1": "desc_MCavt_{}.jsonl"}),
         "F2_C": dict(fusion={"MCr1": "desc_MCavt_{}.jsonl"}, fsets="C", quiet=True),
         "F1_C": dict(fusion={"O7r2": "desc_O7r2_{}.jsonl", "O7r3": "desc_O7r3_{}.jsonl"}, fsets="C", quiet=True)}
REF_GAP, REF_DELTA = 1.0, 0.5  # gate of USC with Gemma itself: clear cases of the reference, and the largest median difference in log-probability
FUSE_SETS = "ABD"  # the three benchmarks of the paper
FUSE_INPUT = {  # file: clips, fingerprint of the clip keys and the 16 answers (the runs scored for the paper)
    "desc_O7r2_A.jsonl": (1000, "b582a413216c516f"), "desc_O7r2_B.jsonl": (532, "49b2eda20e5988f0"),
    "desc_O7r2_C.jsonl": (1932, "e5d53846e5cb1b46"), "desc_O7r2_D.jsonl": (998, "69fcf873bfeff8f3"),
    "desc_O7r3_A.jsonl": (1000, "2b6d29e59f401117"), "desc_O7r3_B.jsonl": (532, "bed9cb401080a2a7"),
    "desc_O7r3_C.jsonl": (1932, "8d924803ccb4921c"), "desc_O7r3_D.jsonl": (998, "f118bba4e403e1c6"),
    "desc_MCavt_A.jsonl": (1000, "698ab5ad8721978d"), "desc_MCavt_B.jsonl": (532, "67ff07beebb68252"),
    "desc_MCavt_C.jsonl": (1932, "45d3f5cc50221b8b"), "desc_MCavt_D.jsonl": (998, "cd03035b20cc3d9f"),
    "desc_G4r1_A.jsonl": (1000, "06e97f4ffe0d821c"), "desc_G4r1_B.jsonl": (532, "eb8dc7faea4cd8a5"),
    "desc_G4r1_C.jsonl": (1932, "c464ef844254a72a"), "desc_G4r1_D.jsonl": (998, "9879cc3abd53e78e"),
    "desc_G4r2_A.jsonl": (1000, "3460fdb280b59a2e"), "desc_G4r2_B.jsonl": (532, "e1d626506e5b3fa5"), "desc_G4r2_D.jsonl": (998, "1dc4f00a981208d9"),
    "desc_G4r3_A.jsonl": (1000, "698d2a2a0d6fb53b"), "desc_G4r3_B.jsonl": (532, "0a49f2cfb27f70d2"), "desc_G4r3_D.jsonl": (998, "dd812b6252d8fe00")}


class Job:
    pass


def sh(cmd, check=True):
    print("$", cmd if len(cmd) < 180 else cmd[:180] + " ...", flush=True)
    return subprocess.run(cmd, shell=True, check=check)


def read(p):
    out = []
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            try:
                out.append(json.loads(l))
            except json.JSONDecodeError:
                pass
    return out


def keys(p, ok_only=True):
    return {r["key"] for r in read(p) if r.get("ok") or not ok_only}


def fp_items(items):
    return hashlib.sha256("\n".join(f"{r['key']}\t{r.get('sub', '')}" for r in sorted(items, key=lambda r: r["key"])).encode()).hexdigest()[:16]


def fp_descs(path):
    best = {r["key"]: r for r in read(path) if r.get("ok") and len(r.get("samples", [])) >= 16}
    h = hashlib.sha256()
    for k in sorted(best):
        h.update((k + "\x1e" + "\x1e".join(best[k]["samples"][:16]) + "\n").encode())
    return len(best), h.hexdigest()[:16]


def left(J):
    return BUDGET_H - (time.time() - J.t0) / 3600


def out(J, kind, tag):
    return f"{KOUT}/{kind}_{J.part}_{tag}.jsonl"


# ---------------------------------------------------------------- set-up
def start(part):
    """Fast checks first, so that a wrong setting stops the notebook within a minute."""
    assert part in PARTS, f"unknown part {part}"
    J = Job(); J.part, J.p, J.t0, J.ok = part, PARTS[part], time.time(), False
    os.makedirs(WORK, exist_ok=True); os.makedirs(KOUT, exist_ok=True)
    J.commit = subprocess.run(f"git -C {HERE} log -1 --format=%h", shell=True, capture_output=True, text=True).stdout.strip() or (open(f"{HERE}/VERSION").read().strip() if os.path.exists(f"{HERE}/VERSION") else "")
    g = subprocess.run("nvidia-smi -L", shell=True, capture_output=True, text=True).stdout.strip().splitlines()
    print(f"part {part} | code {J.commit} | GPUs {len(g)}", flush=True)
    if len(g) != 2:
        raise SystemExit("Cần đúng 2 GPU: Settings -> Accelerator -> GPU T4 x2, rồi chạy lại.")
    sys.path.insert(0, HERE)
    import kaggle_t1 as K
    mer = set(J.p.get("sets", "")) & set("ABD")  # EmoS-MELD, the models and the fusion parts need no gated access
    try:
        K.secrets()  # HF_TOKEN; MER2026_ZIP_PW when the account has it
    except SystemExit:
        if mer:
            raise SystemExit("Phần này cần secret HF_TOKEN có quyền với " + MER_REPO + ": Add-ons -> Secrets -> bật HF_TOKEN, rồi chạy lại.") from None
        print("no HF_TOKEN: not needed for this part", flush=True)
    os.environ["HF_HOME"] = f"{WORK}/hf"
    sh(f"{sys.executable} -m pip -q install 'huggingface_hub==2.7.0' openpyxl", check=False)
    if mer:
        code = ("import os,sys,zipfile\n"
                "from huggingface_hub import HfApi, HfFileSystem\n"
                "t=os.environ['HF_TOKEN']\n"
                f"HfApi(token=t).auth_check('{MER_REPO}', repo_type='dataset')\n"
                "print('MER2026 access ok')\n"
                "if 'human' in sys.argv:\n"
                f"    z=zipfile.ZipFile(HfFileSystem(token=t).open('datasets/{MER_REPO}/{HUMAN_ZIP}','rb'))\n"
                "    e=any(i.flag_bits & 1 for i in z.infolist()[:20]); print('zip encrypted', e)\n"
                "    sys.exit(3 if e and not os.environ.get('MER2026_ZIP_PW') else 0)\n")
        r = subprocess.run([sys.executable, "-c", code] + (["human"] if mer & set("AB") else []), capture_output=True, text=True)
        print(r.stdout.strip(), flush=True)
        if r.returncode == 3:
            raise SystemExit("File video của MER2026 có mật khẩu: thêm secret MER2026_ZIP_PW (Add-ons -> Secrets), rồi chạy lại.")
        if "access ok" not in r.stdout:
            print(r.stderr[-900:])
            raise SystemExit(f"HF_TOKEN chưa có quyền với {MER_REPO}: dùng token của tài khoản HF đã được duyệt, rồi chạy lại.")
    return J


def clone(name, url, sha):
    d = f"{WORK}/{name}"
    if not os.path.isdir(d + "/.git"):
        sh(f"git init -q {d} && git -C {d} remote add origin {url}")
    for i in range(3):
        if sh(f"git -C {d} fetch -q --depth 1 origin {sha} && git -C {d} checkout -q FETCH_HEAD", check=False).returncode == 0:
            return d
        time.sleep(10 * (i + 1))
    raise SystemExit(f"cannot fetch {url} at {sha[:7]}")


def build_items(sets):
    """Items of the given sets, prepared by the scripts of run 1; checked against run 1. Returns {set letter: items sorted by key}."""
    got = {}

    def accept(letters, path):
        for s in letters:
            name, n, fp = SETS[s]; R = [r for r in read(path) if r["ds"] == name]; same = len(R) == n and fp_items(R) == fp
            print(f"{name}: {len(R)}/{n} clips | clips and subtitles {'identical to' if same else 'DIFFER FROM'} run 1", flush=True)
            if same:
                got[s] = R

    human = [s for s in sets if s in "AB"]
    if human:
        code = ("import os;from huggingface_hub import hf_hub_download;"
                f"print(hf_hub_download('{MER_REPO}','{HUMAN_ZIP}',repo_type='dataset',local_dir='{WORK}/MER2026',token=os.environ['HF_TOKEN']))")
    for attempt in range(3):  # the scripts skip clips that are already extracted
        if human and not all(s in got for s in human):
            z = subprocess.run([sys.executable, "-c", code], stdout=subprocess.PIPE, text=True).stdout.strip().splitlines()
            f = f"{WORK}/items_human.jsonl"
            if z:
                sh(f"{sys.executable} {HERE}/p17_prepare.py --affectgpt {clone('affectgpt', *AGPT)} --mer26zip {z[-1]} --work {WORK}/media "
                   f"--out {f} --sets {','.join(SETS[s][0] for s in human)}", check=False)
                accept(human, f)
        if "D" in sets and "D" not in got:
            f = f"{WORK}/items_D.jsonl"
            sh(f"{sys.executable} {HERE}/p18_prepare_new.py --sets MER2026-FG --affectgpt {clone('affectgpt', *AGPT)} --work {WORK}/media --out {f}", check=False)
            accept("D", f)
        if "C" in sets and "C" not in got:
            f, e = f"{WORK}/items_C.jsonl", clone("emos", *EMOS)
            sh(f"{sys.executable} {HERE}/p17_prepare.py --emos {e} --meld_tar {os.environ.get('NB42_MELD_TAR', MELD_TAR)} --work {WORK}/media --out {f}.all --sets EmoS-MELD "
               f"&& {sys.executable} {HERE}/v2_emos_split.py --emos {e} --items {f}.all --out {f}", check=False)
            accept("C", f)
        if all(s in got for s in sets):
            return {s: sorted(got[s], key=lambda r: r["key"]) for s in sets}
        print(f"data attempt {attempt + 1}: missing {[s for s in sets if s not in got]}", flush=True)
    raise SystemExit("Dữ liệu không khớp lượt 1 sau 3 lần thử: gửi phần in ra ở trên cho Claude.")


def make_venv():
    """vLLM 0.34 environment of notebooks 33/40, packages resolved as of run 1; the first video reader that decodes a clip is kept."""
    vpy = f"{WORK}/vv/bin/python"
    if not os.path.exists(vpy):
        sh(f"{sys.executable} -m pip -q install uv", check=False)
        inst = f"uv pip install -q -p {vpy}"
        sh(f"uv venv -q -p {sys.executable} {WORK}/vv")
        if sh(f"{inst} --exclude-newer {ENV_DATE} {PKGS}", check=False).returncode:
            print("dated install failed: installing without the date", flush=True); sh(f"{inst} {PKGS}")
        ver = lambda m: subprocess.run([vpy, "-c", f"import {m}; print({m}.__version__.split('+')[0])"], capture_output=True, text=True)  # noqa: E731
        if ver("torchaudio").returncode:
            sh(f"{inst} 'torchaudio=={ver('torch').stdout.strip()}'", check=False)
    return vpy


def versions(vpy):
    c = ("import importlib.metadata as m;print(' '.join(f'{p}=={m.version(p)}' for p in "
         "('vllm','torch','torchaudio','transformers','qwen-omni-utils','librosa','av','torchcodec','decord')))")
    return subprocess.run([vpy, "-c", c], capture_output=True, text=True).stdout.strip()


def restore(J, patterns, to=None):
    """Bring files of earlier sessions or attached datasets (plain or inside .tar/.tar.gz/.zip) into KOUT. The file with more valid lines
    wins; a half-written last line is dropped."""
    roots = [KIN]
    for a in sorted(glob.glob(f"{KIN}/**/*", recursive=True)):
        b = os.path.basename(a)
        if b.startswith("._") or not os.path.isfile(a) or not (J.part in b or "fusion_input" in b):
            continue
        d = f"{WORK}/unpacked/{hashlib.md5(a.encode()).hexdigest()[:8]}"
        if b.endswith((".tar", ".tar.gz", ".tgz")):
            with tarfile.open(a) as t:
                t.extractall(d, filter="data")
            roots.append(d)
        elif b.endswith(".zip"):
            with zipfile.ZipFile(a) as z:
                z.extractall(d)
            roots.append(d)
    for pat in patterns:
        for p in sorted({p for r in roots for p in glob.glob(f"{r}/**/{pat}", recursive=True)}):
            b = os.path.basename(p); dst = f"{to or KOUT}/{b}"
            if b.startswith("._") or not os.path.isfile(p):
                continue
            if b.endswith(".jsonl"):
                R, old = read(p), len(read(dst)) if os.path.exists(dst) else -1
                if len(R) > old:
                    with open(dst, "w", encoding="utf-8") as f:
                        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in R)
                    print(f"restored {b}: {len(R)} lines", flush=True)
            elif not os.path.exists(dst):
                shutil.copy(p, dst); print(f"restored {b}", flush=True)


def stored_answers(J, template, sets):
    """Answers of an earlier run from the attached dataset, checked by fingerprint. Parts with quiet=True keep them out of the output folder."""
    d = f"{WORK}/in" if J.p.get("quiet") else KOUT; os.makedirs(d, exist_ok=True); files = [template.format(s) for s in sets]
    restore(J, files, d)
    for f in files:
        n, fp = fp_descs(f"{d}/{f}"); print(f"{f}: {n} clips, fingerprint {fp}", flush=True)
        if (n, fp) != FUSE_INPUT[f]:
            raise SystemExit(f"Thiếu hoặc sai input {f} (cần {FUSE_INPUT[f][0]} clip): gắn dataset {'fusion_input_gemma' if 'G4' in f else 'fusion_input_emos' if f.endswith('_C.jsonl') else 'fusion_input'} vào notebook, rồi chạy lại.")
    return ",".join(f"{d}/{f}" for f in files)


def prepare(J):
    p = J.p
    if "fusion" in p:
        sets = p.get("fsets", FUSE_SETS); restore(J, [f"*_{J.part}_*.jsonl", f"qa_{J.part}.md"])
        J.descs = {tag: stored_answers(J, t, sets) for tag, t in p["fusion"].items()}
        if "text_items" in p:  # subtitles for the USC question
            restore(J, [p["text_items"]], f"{WORK}/in"); J.items_path = f"{WORK}/in/{p['text_items']}"; R = read(J.items_path)
            for s in sets:
                if fp_items([r for r in R if r["ds"] == SETS[s][0]]) != SETS[s][2]:
                    raise SystemExit(f"Thiếu hoặc sai {p['text_items']} ({SETS[s][0]}): gắn dataset fusion_input_gemma vào notebook, rồi chạy lại.")
            print("subtitles identical to run 1", flush=True)
        models = [(MX, None)]
    else:
        restore(J, [f"*_{J.part}_*.jsonl", f"qa_{J.part}.md", f"opts_{J.part}.md", f"retry_{J.part}_*.done"])
        if "self_only" in p:
            J.stored = stored_answers(J, p["self_only"], p["sets"])
            J.ref_descs = stored_answers(J, "desc_G4r1_{}.jsonl", "C"); J.ref_items = f"{WORK}/in/items_G4text.jsonl"; restore(J, ["items_G4text.jsonl"], f"{WORK}/in")
            if fp_items([r for r in read(J.ref_items) if r["ds"] == SETS["C"][0]]) != SETS["C"][2]:
                raise SystemExit("Thiếu hoặc sai items_G4text.jsonl: gắn dataset fusion_input_gemma vào notebook, rồi chạy lại.")
        got = build_items(p["sets"])
        J.items = [it for s in p["sets"] for it in got[s]]
        if p["shard"]:
            i, n = p["shard"]; J.items = J.items[i::n]
        J.n_smoke = p.get("smoke", SMOKE); per = J.n_smoke // len(p["sets"])
        if p.get("quiet"):  # no model or script of this part reads the reference
            J.items = [{k: v for k, v in it.items() if k != "gt"} for it in J.items]
        J.smoke = [it for s in p["sets"] for it in [x for x in J.items if x["ds"] == SETS[s][0]][:per]]
        if "self_only" in p:  # the two longest prompts are part of the smoke test
            z = {r["key"]: r["prompt_tokens"] + sum(r["n_tok"]) for f in J.stored.split(",") for r in read(f)}; have = {it["key"] for it in J.smoke}
            J.smoke += sorted([it for it in J.items if it["key"] not in have], key=lambda it: -z[it["key"]])[:2]; J.n_smoke = len(J.smoke)
        J.items_path, J.smoke_path = f"{WORK}/items_{J.part}.jsonl" if p.get("quiet") else out(J, "items", "all"), f"{WORK}/items_smoke.jsonl"
        for path, R in ((J.items_path, J.items), (J.smoke_path, J.smoke)):
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in R)
        print(f"items {len(J.items)} | with subtitle {sum(1 for r in J.items if r.get('sub'))}", flush=True)
        models = ([] if "self_only" in p else [(MX, None)]) + sorted({(c["model"], MC_REV if c["model"] == MC else c.get("rev")) for c in p["conds"]}, key=str)
    for m, rev in models:
        c = f"from huggingface_hub import snapshot_download; snapshot_download('{m}'" + (f", revision='{rev}')" if rev else ")")
        for i in range(3):
            if subprocess.run([sys.executable, "-c", c]).returncode == 0:
                break
        else:
            raise SystemExit(f"cannot download {m}")
        print("model ready:", m, flush=True)
    J.vpy = make_venv()
    J.env = dict(os.environ, PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", VLLM_WORKER_MULTIPROC_METHOD="spawn", CUDA_VISIBLE_DEVICES="0,1",
                 MPLBACKEND="Agg")
    J.versions = versions(J.vpy); print(J.versions, flush=True)
    if any(c["family"] == "gemma4" for c in p.get("conds", [])):
        sh(f"{J.vpy} {HERE}/patch_vllm_t4.py --level 1")
    if "fusion" not in p:
        for reader in ("torchcodec", "decord"):
            J.env["FORCE_QWENVL_VIDEO_READER"] = reader
            r = subprocess.run([J.vpy, f"{HERE}/n3_qa_inputs.py", "--items", J.smoke_path, "--n", "1"], capture_output=True, text=True, env=J.env)
            print("video reader", reader, "rc", r.returncode, r.stderr[-300:] if r.returncode else "", flush=True)
            if r.returncode == 0 and "PASS" in r.stdout:
                J.versions += f" | reader {reader}"; break
        else:
            raise SystemExit("no video reader works: send the lines above to Claude")
    sh(f"df -h {WORK} | tail -1", check=False)
    print(f"set-up done, {left(J):.1f} h left", flush=True)


# ---------------------------------------------------------------- GPU stages
def launch(J, cmd, log):
    return subprocess.Popen(["bash", "-c", cmd], env=J.env, stdout=open(f"{KOUT}/{log}", "a"), stderr=subprocess.STDOUT, start_new_session=True)


def stop(p):
    for s in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(p.pid, s)
        except ProcessLookupError:
            return
        for _ in range(30):
            if p.poll() is not None:
                break
            time.sleep(1)


def stage(J, name, cmd, path, target, min_h=0.4, reserve_h=0.25, ok_only=True, attempts=2):
    """Run cmd (both GPUs) until `path` holds `target` clips; a process that dies early is started once more; the time limit is passed to the
    script and enforced here, so that the outputs are always packed before Kaggle ends the session. Returns True when complete."""
    log = f"log_{J.part}_{name}.txt"
    n0 = n = len(keys(path, ok_only))
    for _ in range(attempts):
        if n >= target or left(J) < min_h:
            break
        h = left(J) - reserve_h; p = launch(J, f"{cmd} --hours {h:.2f}", log); t0 = t_rep = time.time(); n1 = n
        print(f"[{name}] start at {n}/{target} | {left(J):.1f} h left", flush=True)
        while p.poll() is None:
            time.sleep(POLL)
            if left(J) < 0.12:
                print(f"[{name}] session budget reached: stopping", flush=True); stop(p); break
            if time.time() - t_rep >= REPORT:
                t_rep = time.time(); n = len(keys(path, ok_only)); v = (n - n1) / (time.time() - t0)
                print(f"[{name}] {n}/{target}" + (f" | about {(target - n) / v / 3600:.1f} h to go" if v > 0 else "") + f" | {left(J):.1f} h left", flush=True)
        n = len(keys(path, ok_only)); print(f"[{name}] rc {p.returncode} | {n}/{target}", flush=True)
        if n < target and p.returncode not in (0, None) and left(J) > min_h:
            print("".join(open(f"{KOUT}/{log}", errors="ignore").readlines()[-12:])[-1500:], flush=True); time.sleep(min(POLL, 20))
    if n > n0:
        pack(J)
    return n >= target


def gen_cmd(J, c, items_path, dst, extra=""):
    return (f"{J.vpy} {HERE}/v1_vllm_omni.py --model {c['model']} --family {c['family']} --modalities {c['mod']} --tp 2 --items {items_path} "
            f"--out {dst} --prompt official --max_new {c.get('max_new', 512)} --cfg S2 --seed {c['seed']} {c.get('args', '')} {extra}")


def ext_cmd(J, d, l):
    return f"{J.vpy} {HERE}/t1_extract.py --descs {d} --out {l} --engine vllm --tp 2 --mode official"


def usc_cmd(J, mode, c, d, u, items=None):
    m = "--mode text" if mode == "text" else f"--mode self --model {c['model']} --family {c['family']}"
    return f"{J.vpy} {HERE}/v4_usc.py {m} --tp 2 --descs {d} --items {items or J.items_path} --out {u} {(c or {}).get('usc_args', '') if mode == 'self' else ''}".rstrip()


def fuse_cmd(J, d, f):
    return f"{J.vpy} {HERE}/v24_fusion.py --descs {d} --out {f} --tp 2"


def pack(J):
    """nb42_<part>.tar.gz: outputs, items, QA record and logs of this part (written aside, then moved)."""
    dst = f"{KOUT}/nb42_{J.part}.tar.gz"
    with tarfile.open(dst + ".tmp", "w:gz", compresslevel=4) as t:
        for p in sorted(glob.glob(f"{KOUT}/*_{J.part}_*.jsonl") + glob.glob(f"{KOUT}/*_{J.part}*.md") + glob.glob(f"{KOUT}/*_{J.part}_*.done")
                        + glob.glob(f"{KOUT}/log_{J.part}_*.txt")):
            t.add(p, arcname=os.path.basename(p))
    os.replace(dst + ".tmp", dst)


def long_prompts(R, n, m):
    """Two checks of long prompts with Gemma 4 (rows of v4_usc.py --needle 1 --ref): the password hidden in one answer is found, with video and audio in the
    prompt; and text-only prompts get the answers of the reference implementation (g4_reference.py). [(passed, line)]"""
    A, B = [r for r in R if r.get("needle")], [r for r in R if r.get("ref")]
    k = sum(r["found"] for r in A); good = len(A) == n and k >= n - 1
    out = [(good, f"long prompts: hidden password found at {k}/{n} clips, by place in the prompt {[(r['asked'], int(r['found'])) for r in A]} -> {'PASS' if good else 'FAIL'}")]
    d = sorted(9.9 if r["delta"] is None else r["delta"] for r in B); clear = [r for r in B if r["gap"] >= REF_GAP]; same = sum(r["choice"] == r["ref_choice"] for r in clear)
    med = d[len(d) // 2] if d else 9.9; good = len(B) == m > 0 and all(r["same_prompt"] for r in B) and same == len(clear) and med <= REF_DELTA
    out.append((good, f"against the reference: prompts {len(B)}/{m}, identical {sum(r['same_prompt'] for r in B)}, same choice {sum(r['choice'] == r['ref_choice'] for r in B)}/{len(B)} (clear cases {same}/{len(clear)}), "
                      f"log-probability differences median {med}, largest {d[-1] if d else None}, choices {[(r['choice'], r['ref_choice']) for r in B]} -> {'PASS' if good else 'FAIL'}"))
    return out


def gate(J):
    """Automatic QA gate; J.ok = True lets run() start the full job. The printed answers are MER-derived: keep the notebook private."""
    qa = f"{KOUT}/qa_{J.part}.md"
    if os.path.exists(qa) and open(qa).read().strip().endswith("PASS"):
        if os.path.exists(f"{KOUT}/opts_{J.part}.md"):
            for c in J.p["conds"]:
                c["usc_args" if "usc_opts" in c else "args"] = open(f"{KOUT}/opts_{J.part}.md").read().strip()
        print("gate already passed in an earlier session"); J.ok = True; return
    lines, oks = [f"part {J.part} | code {J.commit} | {J.versions}"], []
    S = f"{WORK}/smoke"; shutil.rmtree(S, ignore_errors=True); os.makedirs(S)
    log = f"log_{J.part}_smoke.txt"

    def call(cmd, path, n):
        """Run cmd until `path` holds n clips; one more start if the process dies (the scripts resume by clip)."""
        for _ in range(2):
            p = launch(J, cmd, log); t = time.time()
            while p.poll() is None:
                time.sleep(min(POLL, 5))
                if time.time() - t > 3000:
                    stop(p)
            if len(keys(path)) >= n:
                break
        return p.returncode

    if "fusion" in J.p:
        for tag, d in J.descs.items():
            small, f = f"{S}/desc_{tag}.jsonl", f"{S}/fuse_{tag}.jsonl"
            with open(small, "w", encoding="utf-8") as g:
                g.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in [r for r in read((d.split(",") * 2)[1]) if r.get("ok")][:3])
            if "usc_text" in J.p.get("kinds", ()):
                u = f"{S}/usc_text_{tag}.jsonl"; rc = call(usc_cmd(J, "text", None, small, u), u, 3); R = read(u)
                good = len(R) == 3 and not any(r["too_long"] for r in R) and sum(r["parsed"] for r in R) >= 2 and all(500 < r["prompt_tokens"] < 24000 for r in R)
                lines.append(f"smoke usc_text {tag}: rc {rc}, clips {len(R)}/3, parsed {sum(r['parsed'] for r in R)}, prompt tokens {[r['prompt_tokens'] for r in R]} -> {'PASS' if good else 'FAIL'}"); oks.append(good)
            rc = call(fuse_cmd(J, small, f), f, 3); R = read(f)
            for r in [] if J.p.get("quiet") else R:
                print(f"[{tag}]", r["prompt_tokens"], "tokens ->", r["labels"])
            good = len(R) == 3 and not any(r["too_long"] for r in R) and sum(1 for r in R if r["labels"]) >= 2 and all(500 < r["prompt_tokens"] < 12000 for r in R)
            lines.append(f"smoke fusion {tag}: rc {rc}, clips {len(R)}/3, prompt tokens {[r['prompt_tokens'] for r in R]} -> {'PASS' if good else 'FAIL'}"); oks.append(good)
    else:
        q = subprocess.run([J.vpy, f"{HERE}/n3_qa_inputs.py", "--items", J.smoke_path, "--n", str(J.n_smoke)], capture_output=True, text=True, env=J.env)
        lines += q.stdout.strip().splitlines(); oks.append("INPUT QA PASS" in q.stdout); done = set()
        for c in J.p["conds"] if "self_only" in J.p else []:
            n = J.n_smoke; u, v = f"{S}/usc_self_{c['tag']}.jsonl", f"{S}/needle_{c['tag']}.jsonl"; G = {r["key"]: r for f in J.stored.split(",") for r in read(f)}
            cmd = lambda o, x="": usc_cmd(J, "self", c, J.stored, o, J.smoke_path) + x  # noqa: E731,B023
            m = len(read(f"{HERE}/g4_reference.jsonl"))
            for o in c["usc_opts"]:
                c["usc_args"] = o
                if os.path.exists(v):
                    os.remove(v)
                rc = call(cmd(v, f" --needle 1 --ref {HERE}/g4_reference.jsonl --ref_descs {J.ref_descs} --ref_items {J.ref_items}"), v, n + m); L = long_prompts(read(v), n, m)
                lines += [f"settings [{o}], rc {rc}"] + [x for _, x in L]; print("\n".join(lines[-3:]), flush=True)
                if os.path.exists(v):  # numbers only, for a look at the cause if the gate stops here
                    shutil.copy(v, f"{KOUT}/gate_{J.part}_{c['tag']}_{c['usc_opts'].index(o)}.jsonl")
                if all(g for g, _ in L):
                    break
            oks.append(all(g for g, _ in L)); open(f"{KOUT}/opts_{J.part}.md", "w").write(c["usc_args"] + "\n")
            if not oks[-1]:
                continue
            call(cmd(u), u, n); R = [r for r in read(u) if r.get("ok")]; P = [r["prompt_tokens"] for r in R]
            # prompt = sampling prompt (media, instructions) + the 16 answers + the USC text; the last term is 91-127 tokens on 384 stored clips (103-124 on the clips used here), so that a
            # missing video (at least 4 x 66 tokens), audio track (25 tokens per second) or answer shows
            ex = [(r["prompt_tokens"] or 0) - G[r["key"]]["prompt_tokens"] - sum(G[r["key"]]["n_tok"]) for r in R]; full = all(90 < x < 140 for x in ex)
            good = len(R) == n and full and not any(r["too_long"] for r in R) and sum(r["parsed"] for r in R) >= 0.75 * n
            lines.append(f"smoke usc_self {c['tag']}: clips {len(R)}/{n}, parsed {sum(r['parsed'] for r in R)}, prompt tokens {min(P, default=0)}-{max(P, default=0)}, media and answers in full: {full} ({min(ex, default=0)} to {max(ex, default=0)} extra tokens), "
                         f"{sum(r['sec'] for r in R) / max(1, len(R)):.1f} s per clip -> {'PASS' if good else 'FAIL'}"); oks.append(good); print(lines[-1], flush=True)
        for c in J.p["conds"] if "self_only" not in J.p else []:
            if (c["model"], c["mod"]) in done:  # the second seed uses the same model, inputs and engine settings
                c["args"] = next(x.get("args", "") for x in J.p["conds"] if (x["model"], x["mod"]) == (c["model"], c["mod"])); continue
            done.add((c["model"], c["mod"])); d, l = f"{S}/desc_{c['tag']}.jsonl", f"{S}/labels_{c['tag']}.jsonl"
            for o in c.get("opts", [""]):
                c["args"] = o; t = time.time(); call(gen_cmd(J, c, J.smoke_path, d), d, J.n_smoke); n = len(keys(d))
                if "opts" in c:
                    r = read(d); lines.append(f"settings [{o}]: clips {n}/{J.n_smoke}, {sum(x.get('sec_media', 0) + x.get('sec_greedy', 0) + x.get('sec_samples', 0) for x in r if x.get('ok')) / max(1, n):.1f} s per clip, "
                                              f"{(time.time() - t) / 60:.0f} min with start-up"); print(lines[-1], flush=True)
                if n >= J.n_smoke:
                    break
                if "opts" in c and o != c["opts"][-1] and os.path.exists(d):
                    os.remove(d)
            if "opts" in c:
                open(f"{KOUT}/opts_{J.part}.md", "w").write(c["args"] + "\n")
            if os.path.exists(d):
                call(ext_cmd(J, d, l), l, J.n_smoke)
            s = subprocess.run([sys.executable, f"{HERE}/v15_smoke_qa.py", "--descs", d, "--labels", l, "--n_clips", str(J.n_smoke), "--examples", "0" if J.p.get("quiet") else "3", "--name", c["tag"]],
                               capture_output=True, text=True) if os.path.exists(d) else None
            print(s.stdout if s else f"smoke {c['tag']}: no output")
            lines.append(s.stdout.splitlines()[0] if s and s.stdout else f"smoke {c['tag']}: no output"); oks.append(lines[-1].endswith("PASS"))
            if c["ref"] is None:  # no earlier run: text and instructions 100-700, at most 70 tokens per frame, at most 750 for audio
                R = [r for r in read(d) if r.get("ok")]; same = len(R) == J.n_smoke and all(100 + 40 * r["frames"][0] < r["prompt_tokens"] < 700 + 70 * r["frames"][0] + 750 for r in R)
                lines.append(f"prompt tokens {c['tag']}: {min((r['prompt_tokens'] for r in R), default=0)}-{max((r['prompt_tokens'] for r in R), default=0)}, "
                             f"frames {min((r['frames'][0] for r in R), default=0)}-{max((r['frames'][0] for r in R), default=0)} -> {'PASS' if same else 'FAIL'}"); oks.append(same)
                continue
            tok = {r["key"]: r.get("prompt_tokens") for r in read(d) if r.get("ok")}; mine = [tok.get(it["key"]) for it in J.smoke]
            dev = max((abs((a or 0) - b) / b for a, b in zip(mine, c["ref"])), default=1.0); same = len(mine) == len(c["ref"]) and dev <= 0.02
            lines.append(f"prompt tokens {c['tag']}: {mine} | run 1: {c['ref']} | largest deviation {100 * dev:.1f}% -> {'PASS' if same else 'FAIL'}"); oks.append(same)
    J.ok = bool(oks) and all(oks); lines.append("PASS" if J.ok else "FAIL")
    if os.path.exists(qa):
        os.rename(qa, f"{KOUT}/qafail_{J.part}_{int(time.time())}.md")
    open(qa, "w").write("\n".join(lines) + "\n"); print("\n".join(lines), flush=True)
    if not J.ok:
        print("".join(open(f"{KOUT}/{log}", errors="ignore").readlines()[-40:])[-4000:] if os.path.exists(f"{KOUT}/{log}") else "")
        print(f"\nCỔNG QA TRƯỢT: không chạy tiếp. Gửi nb42_{J.part}.tar.gz cho Claude.")
    pack(J)


def generate(J, c):
    """16 sampled answers + greedy for every clip, then one retry at 24,576 tokens for clips that failed (rule of prereg 3, kept)."""
    d, N = out(J, "desc", c["tag"]), len(J.items)
    o = c.get("opts", [c.get("args", "")]); o = o[o.index(c.get("args", "")):] if c.get("args", "") in o else o
    for x in o:  # a part with several engine settings goes on with the next, smaller one when the engine keeps dying
        c["args"] = x
        if len(keys(d, ok_only=False)) >= N or stage(J, f"gen_{c['tag']}", gen_cmd(J, c, J.items_path, d), d, N, min_h=0.7, reserve_h=0.6, ok_only=False):
            break
    mark = f"{KOUT}/retry_{J.part}_{c['tag']}.done"
    if len(keys(d, ok_only=False)) == N and not os.path.exists(mark) and left(J) > 0.4:
        bad = keys(d, ok_only=False) - keys(d)
        if bad:
            r = f"{WORK}/items_retry.jsonl"
            with open(r, "w", encoding="utf-8") as f:
                f.writelines(json.dumps(it, ensure_ascii=False) + "\n" for it in J.items if it["key"] in bad)
            stage(J, f"retry_{c['tag']}", gen_cmd(J, c, r, d, f"--max_model_len {LONG_LEN} --batch 1"), d, N, attempts=1)
        open(mark, "w").write(f"retried {len(bad)}, still failing {len(bad - keys(d))}\n")
    return os.path.exists(mark)


def run(J):
    """Full job in the order generation, extraction, USC-text, USC-self, fusion; a later stage is skipped until the earlier ones are complete."""
    J.status = {}
    if not J.ok:
        print("gate not passed: nothing to run"); return
    try:
        if "fusion" in J.p:
            for kind in J.p.get("kinds", ("fuse",)):
                for tag, d in J.descs.items():
                    N = len(set().union(*(keys(f) for f in d.split(",")))); f = out(J, kind, tag)
                    J.status[f"{kind} {tag}"] = stage(J, f"{kind}_{tag}", fuse_cmd(J, d, f) if kind == "fuse" else usc_cmd(J, "text", None, d, f), f, N)
            return
        if "self_only" in J.p:
            for c in J.p["conds"]:
                f = out(J, "usc_self", c["tag"]); J.status[f"usc_self {c['tag']}"] = stage(J, f"usc_self_{c['tag']}", usc_cmd(J, "self", c, J.stored, f), f, len(J.items), attempts=3)
            return
        for c in J.p["conds"]:
            d, l = out(J, "desc", c["tag"]), out(J, "labels", c["tag"])
            J.status[f"answers {c['tag']}"] = generate(J, c)
            if J.status[f"answers {c['tag']}"]:
                J.status[f"labels {c['tag']}"] = stage(J, f"extract_{c['tag']}", ext_cmd(J, d, l), l, len(keys(d)), min_h=0.3, reserve_h=0.2)
            else:
                J.status[f"labels {c['tag']}"] = False
        for kind in [k for k, on in (("usc_text", J.p["usc"]), ("usc_self", J.p["usc"]), ("fuse", J.p["fuse"])) if on]:
            for c in J.p["conds"]:
                d, u = out(J, "desc", c["tag"]), out(J, kind, c["tag"])
                cmd = fuse_cmd(J, d, u) if kind == "fuse" else usc_cmd(J, kind[4:], c, d, u)
                J.status[f"{kind} {c['tag']}"] = J.status[f"labels {c['tag']}"] and stage(J, f"{kind}_{c['tag']}", cmd, u, len(keys(d)))
    except Exception as e:  # noqa: BLE001 -> always reach finish(), so that the outputs are packed
        print("run stopped:", type(e).__name__, str(e)[:500], flush=True); J.status["no exception"] = False


def finish(J):
    """Counts per output (no scores), the archive to send back, and one final line: ALL DONE or NOT DONE."""
    for p in sorted(glob.glob(f"{KOUT}/*_{J.part}_*.jsonl")):
        R = read(p); by = {}
        for k, ds in {r["key"]: r.get("ds") for r in R if r.get("ok", True)}.items():
            by[ds] = by.get(ds, 0) + 1
        extra = ""
        if "/desc_" in p:
            en = [e for r in R if r.get("ok") for e in r["ended"]]; extra = f" | ended by themselves {100 * sum(en) / max(1, len(en)):.1f}%"
        if "/usc_" in p:
            V = [r for r in R if r.get("ok")]; extra = f" | parsed {100 * sum(bool(r.get('parsed')) for r in V) / max(1, len(V)):.1f}% | fallback to Response 0: {sum(bool(r.get('too_long')) for r in V)}"
        if "/fuse_" in p or "/labels_" in p:
            e = [r["labels"] for r in R] if "/fuse_" in p else [s for r in R for s in r["samples"]]
            extra = f" | empty {100 * sum(not x for x in e) / max(1, len(e)):.1f}%"
        print(f"{os.path.basename(p)}: {by}{extra}", flush=True)
    pack(J); done = J.ok and bool(J.status) and all(J.status.values())
    print({k: ("done" if v else "not done") for k, v in J.status.items()}, f"| {(time.time() - J.t0) / 3600:.1f} h")
    print(f"ALL DONE: gửi nb42_{J.part}.tar.gz cho Claude" if done else
          (f"NOT DONE: gắn output của lần chạy này làm Input (Add Input -> Your Work) rồi chạy lại đúng notebook này" if J.ok else
           f"GATE FAILED: gửi nb42_{J.part}.tar.gz cho Claude"), flush=True)
    return done
