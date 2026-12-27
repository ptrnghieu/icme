"""Driver of nb43/43_gemma4_smoke.ipynb: does Gemma 4 E4B run on Kaggle's two T4 GPUs with video, audio and subtitle, and at what speed?
Plan and gates (written before any output): ideas/F1_gemma4_plan_2026-12-27.md. 40 clips of OV-MERD+; no reference label is read, nothing is
scored. Data, environment and process handling are those of seed_runs.py (notebooks 42). Outputs hold MER-derived text: keep them private.
Notebook cells: J = start(); prepare(J); engine(J); answers(J); finish(J). A failure in one step is reported and packed, never hidden."""
import glob, json, os, statistics, subprocess, sys, tarfile, time, traceback

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g4_probe as P  # noqa: E402
import seed_runs as S  # noqa: E402
import v15_smoke_qa as Q  # noqa: E402

PART, N = "G4S", int(os.environ.get("NB43_N", "40"))
G4, REV = "google/gemma-4-E4B-it", "4ecc2ba63bcac23ba4a767fc87025b1450f84c9c"
S.PARTS[PART] = dict(sets="B")
# engine settings tried in this order until one works: patch level, GPU share, largest batch in tokens (0 = 4096), parallel sequences
TRIES = [(1, 0.90, 0, 64), (2, 0.90, 0, 64), (2, 0.82, 2560, 32)]
MAX_NEW, LIMITS, TOTAL = 1024, (512, 768, 1024), 2530
STEP_H = float(os.environ.get("NB43_STEP_H", "3.0"))


def start():
    return S.start(PART)


def seconds(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip()
    try:
        return float(r)
    except ValueError:
        return 0.0


def pick(items, n):
    """n clips: the two longest and n - 2 spread evenly over the rest in name order."""
    d = {it["key"]: seconds(it["video"]) for it in items}
    long = sorted(items, key=lambda it: (-d[it["key"]], it["key"]))[:2]; rest = [it for it in items if it not in long]
    m = n - len(long); out = [rest[round(i * (len(rest) - 1) / max(1, m - 1))] for i in range(m)] + long
    print(f"smoke clips {len(out)} | seconds: median {statistics.median(d[i['key']] for i in out):.1f}, longest {max(d[i['key']] for i in out):.1f} | all clips over 30 s: "
          f"{sum(v > 30 for v in d.values())}/{len(d)}", flush=True)
    return out


def prepare(J):
    items = S.build_items("B")["B"]; J.items = pick(items, N); J.path = S.out(J, "items", "smoke")
    with open(J.path, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in J.items)
    for m, rev in ((G4, REV), (S.MX, None)):
        c = f"from huggingface_hub import snapshot_download; snapshot_download('{m}'" + (f", revision='{rev}')" if rev else ")")
        if not any(subprocess.run([sys.executable, "-c", c]).returncode == 0 for _ in range(3)):
            raise SystemExit(f"cannot download {m}")
        print("model ready:", m, flush=True)
    J.vpy = S.make_venv()
    J.env = dict(os.environ, PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", VLLM_WORKER_MULTIPROC_METHOD="spawn", CUDA_VISIBLE_DEVICES="0,1", MPLBACKEND="Agg")
    J.versions = S.versions(J.vpy); print(J.versions, flush=True)
    for reader in ("torchcodec", "decord"):
        J.env["FORCE_QWENVL_VIDEO_READER"] = reader
        r = subprocess.run([J.vpy, f"{HERE}/n3_qa_inputs.py", "--items", J.path, "--n", "6"], capture_output=True, text=True, env=J.env)
        print(f"video reader {reader}: rc {r.returncode}", r.stderr[-300:] if r.returncode else "", flush=True)
        if r.returncode == 0 and "INPUT QA PASS" in r.stdout:
            print(r.stdout.strip(), flush=True); J.versions += f" | reader {reader}"; break
    else:
        raise SystemExit("no video reader works: send the lines above to Claude")
    J.lines, J.gates, J.cfg = [f"part {PART} | code {J.commit} | {J.versions}", r.stdout.strip().splitlines()[-1]], {}, None
    S.sh(f"df -h {S.WORK} | tail -1", check=False); S.sh("nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader", check=False)
    print(f"set-up done after {(time.time() - J.t0) / 3600:.1f} h", flush=True)


def call(J, cmd, log, hours):
    """Runs cmd on both GPUs, prints a sign of life, stops it at the time limit; returns the exit code (None when stopped)."""
    p = S.launch(J, cmd, log); t = tr = time.time(); f = f"{S.KOUT}/{log}"
    while p.poll() is None:
        time.sleep(min(S.POLL, 5))
        if time.time() - t > hours * 3600:
            print("time limit of this step: stopping", flush=True); S.stop(p); return None
        if time.time() - tr > 300:
            tr = time.time(); L = [l for l in open(f, errors="ignore").read().replace("\r", "\n").splitlines() if l.strip()]
            print(f"  {(tr - t) / 60:.0f} min | {L[-1][:160] if L else ''}", flush=True)
    return p.returncode


def tail(log, n=25):
    L = [l for l in open(f"{S.KOUT}/{log}", errors="ignore").read().replace("\r", "\n").splitlines() if l.strip()]
    key = [l for l in L if any(w in l for w in ("Error", "error:", "OutOf", "Required", "out of memory"))]
    return "\n".join(["-- error lines"] + [l[:300] for l in key[-12:]] + ["-- last lines"] + [l[:300] for l in L[-n:]])


def args(cfg):
    return f"--gpu_util {cfg[1]} --max_num_batched_tokens {cfg[2]} --max_num_seqs {cfg[3]}"


def engine(J):
    """Gates 1-3 with the first engine settings that work."""
    probe = S.out(J, "probe", "all")
    for i, cfg in enumerate(TRIES, 1):
        log = f"log_{PART}_probe{i}.txt"; t = time.time()
        r = subprocess.run([J.vpy, f"{HERE}/patch_vllm_t4.py", "--level", str(cfg[0])], capture_output=True, text=True); print(r.stdout.strip() or r.stderr[-400:], flush=True)
        rc = call(J, f"{J.vpy} {HERE}/g4_probe.py --items {J.path} --out {probe} {args(cfg)}", log, 0.8) if r.returncode == 0 else "patch failed"
        ok = rc == 0 and len(S.read(probe)) > 0
        J.lines.append(f"engine try {i} (patch level {cfg[0]}, GPU share {cfg[1]}, batch {cfg[2] or 4096}, sequences {cfg[3]}): rc {rc}, {(time.time() - t) / 60:.0f} min -> {'works' if ok else 'does not work'}")
        print(J.lines[-1], flush=True); pack(J)
        if ok:
            J.cfg = cfg; break
        if os.path.exists(f"{S.KOUT}/{log}"):
            print(tail(log), flush=True)
    if J.cfg is None:
        J.gates["engine"] = False; return
    R = S.read(probe); L, g = P.summary(J.items, R); J.lines += L; J.gates.update(g); print("\n".join(L), flush=True)
    sub = {it["key"]: it.get("sub", "") for it in J.items}
    for r in [r for r in R if r["kind"] == "text"] + [r for r in R if r["kind"] == "audio"][:8] + [r for r in R if r["kind"] == "video"][:8]:
        print(f"[{r['kind']}]", repr(r["text"][:420]), f"| subtitle: {sub[r['key']]!r}" if r["kind"] == "audio" else "", flush=True)
    pack(J)


def answers(J):
    """Gates 4-6: 16 sampled answers and a greedy one per clip with the official prompt, then the official extractor."""
    if J.cfg is None:
        print("no working engine settings: this step is skipped"); return
    d, l = S.out(J, "desc", "G4"), S.out(J, "labels", "G4"); t = time.time()
    rc = call(J, f"{J.vpy} {HERE}/v1_vllm_omni.py --model {G4} --family gemma4 --modalities avt --tp 2 --items {J.path} --out {d} --prompt official "
                 f"--max_new {MAX_NEW} --cfg S2 --seed 1000 --max_model_len 8192 --hours {STEP_H} {args(J.cfg)}", f"log_{PART}_gen.txt", STEP_H + 0.2)
    D = [r for r in S.read(d) if r.get("ok")]; print(f"answers: rc {rc}, clips {len(D)}/{len(J.items)}, {(time.time() - t) / 60:.0f} min", flush=True); pack(J)
    if len(D) < len(J.items):
        print(tail(f"log_{PART}_gen.txt"), flush=True)
    if not D:
        J.gates.update(answers=False); return
    t = time.time(); rc = call(J, S.ext_cmd(J, d, l), f"log_{PART}_extract.txt", 1.0); ext = time.time() - t
    if rc != 0:
        print(tail(f"log_{PART}_extract.txt"), flush=True)
    s, R, L = Q.stats(D, S.read(l), len(J.items), 30, MAX_NEW)
    good = s["clips_ok"] == s["n_clips"] and 30 <= s["med_tok"] <= MAX_NEW and s["cjk"] < 0.05 and s["nonempty"] >= 0.80
    J.gates["answers"] = good
    J.lines.append(f"answers: clips {s['clips_ok']}/{s['n_clips']} | median tokens {s['med_tok']} | CJK {100 * s['cjk']:.2f}% | answers with >= 1 word {100 * s['nonempty']:.1f}% -> "
                   f"{'PASS' if good else 'FAIL'}")
    n = [(x if e else MAX_NEW + 1) for r in R.values() for x, e in zip(r["n_tok"], r["ended"])]
    share = {m: sum(x <= m for x in n) / max(1, len(n)) for m in LIMITS}; J.max_new = next((m for m in LIMITS if share[m] >= 0.95), None); J.gates["length"] = J.max_new is not None
    J.lines.append("length: ended by themselves within " + ", ".join(f"{m} tokens {100 * v:.1f}%" for m, v in share.items()) + f" | limit to use: {J.max_new} -> {'PASS' if J.max_new else 'FAIL'}")
    gen = [r["sec_media"] + r["sec_greedy"] + r["sec_samples"] for r in D]; per = sum(gen) / len(gen); ex = ext / max(1, len(D)); h = TOTAL * per / 3600 + 0.75
    J.gates["speed"] = h <= 30
    J.lines.append(f"speed: {per:.1f} s per clip for the answers (extraction here {ex:.1f} s per clip with its start-up) | about {h:.1f} h for {TOTAL} clips -> {'PASS' if h <= 30 else 'FAIL'}")
    W = {k: [{w.strip().lower() for w in x.split(",") if w.strip()} for x in r["samples"][:16]] for k, r in L.items()}; w = [len(x) for v in W.values() for x in v]
    rep = [len(set(x.lower().split())) / max(1, len(x.split())) for r in R.values() for x in r["samples"]]
    J.lines.append(f"for information: words per answer {sum(w) / max(1, len(w)):.2f} | distinct words of a clip's 16 answers {statistics.mean([len(set().union(*v)) for v in W.values()] or [0]):.1f} | "
                   f"median share of distinct words in a description {statistics.median(rep or [0]):.2f}, lowest {min(rep or [0]):.2f}")
    print("\n".join(J.lines[-4:]), flush=True)
    for k in list(R)[:4]:
        print(f"[{k}] greedy:", repr((R[k].get("greedy") or "")[:700])); print("   labels:", L[k]["samples"][:6] if k in L else None, flush=True)


def pack(J):
    open(f"{S.KOUT}/qa_{PART}.md", "w", encoding="utf-8").write("\n".join(J.lines) + "\n"); dst = f"{S.KOUT}/nb43_{PART}.tar.gz"
    with tarfile.open(dst + ".tmp", "w:gz", compresslevel=4) as t:
        for p in sorted(glob.glob(f"{S.KOUT}/*_{PART}_*") + glob.glob(f"{S.KOUT}/qa_{PART}.md")):
            if not p.endswith((".tar.gz", ".tmp")):
                t.add(p, arcname=os.path.basename(p))
    os.replace(dst + ".tmp", dst)


def step(J, f):
    """Runs one step; an exception is printed and recorded, so that the notebook still packs what it has."""
    try:
        f(J)
    except (Exception, SystemExit) as e:  # noqa: BLE001
        J.gates[f.__name__] = False
        J.lines.append(f"{f.__name__}: stopped by {type(e).__name__}: {str(e)[:300]}"); print(traceback.format_exc()[-1800:], flush=True)
    finally:
        pack(J)


def finish(J):
    need = ("engine", "tokens", "audio", "answers", "length", "speed"); ok = all(J.gates.get(k) for k in need)
    J.lines.append("gates: " + ", ".join(f"{k} {'PASS' if J.gates.get(k) else 'FAIL' if k in J.gates else 'not reached'}" for k in need) + f" -> {'PASS' if ok else 'FAIL'}")
    pack(J); print("\n".join(J.lines)); print(f"\nSMOKE DONE ({'PASS' if ok else 'FAIL'}, {(time.time() - J.t0) / 3600:.1f} h): gửi nb43_{PART}.tar.gz cho Claude, dù đạt hay không.", flush=True)
