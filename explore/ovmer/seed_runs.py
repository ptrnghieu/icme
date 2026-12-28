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


PARTS = {**_mc("r2", 2000), **_mc("r3", 3000),
         "T2": dict(sets="B", shard=None, usc=False, fuse=False,
                    conds=[dict(tag=f"O7{m}{r}", model=M7, family="qwen_omni", mod=m, seed=s, ref=ref)
                           for r, s in (("r2", 2000), ("r3", 3000)) for m, ref in (("at", _AT), ("vt", _VT))]),
         **{f"G4_{s}": _g4(s, ("r1", 1000)) for s in "ABD"}, **{f"G4{r}_{s}": _g4(s, (r, seed)) for r, seed in (("r2", 2000), ("r3", 3000)) for s in "AD"},
         "G4r23_B": _g4("B", ("r2", 2000), ("r3", 3000)), "G4_C1": _g4("C", ("r1", 1000), shard=(0, 2)), "G4_C2": _g4("C", ("r1", 1000), shard=(1, 2)),
         "F1": dict(fusion={"O7r2": "desc_O7r2_{}.jsonl", "O7r3": "desc_O7r3_{}.jsonl"}),
         "F2": dict(fusion={"MCr1": "desc_MCavt_{}.jsonl"})}
FUSE_SETS = "ABD"  # the three benchmarks of the paper
FUSE_INPUT = {  # file: clips, fingerprint of the clip keys and the 16 answers (the runs scored for the paper)
    "desc_O7r2_A.jsonl": (1000, "b582a413216c516f"), "desc_O7r2_B.jsonl": (532, "49b2eda20e5988f0"),
    "desc_O7r2_C.jsonl": (1932, "e5d53846e5cb1b46"), "desc_O7r2_D.jsonl": (998, "69fcf873bfeff8f3"),
    "desc_O7r3_A.jsonl": (1000, "2b6d29e59f401117"), "desc_O7r3_B.jsonl": (532, "bed9cb401080a2a7"),
    "desc_O7r3_C.jsonl": (1932, "8d924803ccb4921c"), "desc_O7r3_D.jsonl": (998, "f118bba4e403e1c6"),
    "desc_MCavt_A.jsonl": (1000, "698ab5ad8721978d"), "desc_MCavt_B.jsonl": (532, "67ff07beebb68252"),
    "desc_MCavt_C.jsonl": (1932, "45d3f5cc50221b8b"), "desc_MCavt_D.jsonl": (998, "cd03035b20cc3d9f")}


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
    J.commit = subprocess.run(f"git -C {HERE} log -1 --format=%h", shell=True, capture_output=True, text=True).stdout.strip()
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


def restore(J, patterns):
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
            b = os.path.basename(p); dst = f"{KOUT}/{b}"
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


def prepare(J):
    p = J.p
    if "fusion" in p:
        restore(J, [t.format(s) for t in p["fusion"].values() for s in FUSE_SETS] + [f"*_{J.part}_*.jsonl", f"qa_{J.part}.md"])
        J.descs = {}
        for tag, t in p["fusion"].items():
            files = [t.format(s) for s in FUSE_SETS]
            for f in files:
                n, fp = fp_descs(f"{KOUT}/{f}"); print(f"{f}: {n} clips, fingerprint {fp}", flush=True)
                if (n, fp) != FUSE_INPUT[f]:
                    raise SystemExit(f"Thiếu hoặc sai input {f} (cần {FUSE_INPUT[f][0]} clip): gắn dataset fusion_input vào notebook, rồi chạy lại.")
            J.descs[tag] = ",".join(f"{KOUT}/{f}" for f in files)
        models = [(MX, None)]
    else:
        restore(J, [f"*_{J.part}_*.jsonl", f"qa_{J.part}.md", f"opts_{J.part}.md", f"retry_{J.part}_*.done"])
        got = build_items(p["sets"])
        J.items = [it for s in p["sets"] for it in got[s]]
        if p["shard"]:
            i, n = p["shard"]; J.items = J.items[i::n]
        J.n_smoke = p.get("smoke", SMOKE); per = J.n_smoke // len(p["sets"])
        if p.get("quiet"):  # no model or script of this part reads the reference
            J.items = [{k: v for k, v in it.items() if k != "gt"} for it in J.items]
        J.smoke = [it for s in p["sets"] for it in [x for x in J.items if x["ds"] == SETS[s][0]][:per]]
        J.items_path, J.smoke_path = f"{WORK}/items_{J.part}.jsonl" if p.get("quiet") else out(J, "items", "all"), f"{WORK}/items_smoke.jsonl"
        for path, R in ((J.items_path, J.items), (J.smoke_path, J.smoke)):
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in R)
        print(f"items {len(J.items)} | with subtitle {sum(1 for r in J.items if r.get('sub'))}", flush=True)
        models = [(MX, None)] + sorted({(c["model"], MC_REV if c["model"] == MC else c.get("rev")) for c in p["conds"]}, key=str)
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


def usc_cmd(J, mode, c, d, u):
    m = "--mode text" if mode == "text" else f"--mode self --model {c['model']} --family {c['family']}"
    return f"{J.vpy} {HERE}/v4_usc.py {m} --tp 2 --descs {d} --items {J.items_path} --out {u}"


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


def gate(J):
    """Automatic QA gate; J.ok = True lets run() start the full job. The printed answers are MER-derived: keep the notebook private."""
    qa = f"{KOUT}/qa_{J.part}.md"
    if os.path.exists(qa) and open(qa).read().strip().endswith("PASS"):
        if os.path.exists(f"{KOUT}/opts_{J.part}.md"):
            for c in J.p["conds"]:
                c["args"] = open(f"{KOUT}/opts_{J.part}.md").read().strip()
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
                g.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in [r for r in read(d.split(",")[1]) if r.get("ok")][:3])
            rc = call(fuse_cmd(J, small, f), f, 3); R = read(f)
            for r in R:
                print(f"[{tag}]", r["prompt_tokens"], "tokens ->", r["labels"])
            good = len(R) == 3 and not any(r["too_long"] for r in R) and sum(1 for r in R if r["labels"]) >= 2 and all(500 < r["prompt_tokens"] < 12000 for r in R)
            lines.append(f"smoke fusion {tag}: rc {rc}, clips {len(R)}/3, prompt tokens {[r['prompt_tokens'] for r in R]} -> {'PASS' if good else 'FAIL'}"); oks.append(good)
    else:
        q = subprocess.run([J.vpy, f"{HERE}/n3_qa_inputs.py", "--items", J.smoke_path, "--n", str(J.n_smoke)], capture_output=True, text=True, env=J.env)
        lines += q.stdout.strip().splitlines(); oks.append("INPUT QA PASS" in q.stdout); done = set()
        for c in J.p["conds"]:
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
            for tag, d in J.descs.items():
                N = len(set().union(*(keys(f) for f in d.split(",")))); f = out(J, "fuse", tag)
                J.status[f"fuse {tag}"] = stage(J, f"fuse_{tag}", fuse_cmd(J, d, f), f, N)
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
            extra = f" | parsed {100 * sum(bool(r.get('parsed')) for r in R) / max(1, len(R)):.1f}%"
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
