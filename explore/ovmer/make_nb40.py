import json, sys
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Notebook 40: hai lượt lấy mẫu độc lập mới của Qwen2.5-Omni-7B (checklist mục 06; addendum 7)
Kaggle **GPU T4 ×2**, **Internet ON**, secret **HF_TOKEN**. Notebook **không chấm điểm**.
Cùng prompt, cùng cấu hình với Bảng 1 (16 mẫu + greedy, vLLM 0.34, tensor parallel 2), chỉ khác seed lấy mẫu: lượt `r2` seed 2000, lượt `r3` seed 3000
(mọi lượt trước dùng seed 1000).

| `NAME` | Tập |
|---|---|
| `'A'` | MER2025-FG (1.000 clip) |
| `'B'` | OV-MERD+ (532 clip) |
| `'C'` | EmoS-MELD (1.931 clip) |
| `'D'` | MER2026-FG test (998 clip) |

Lần chạy đầu của mỗi `NAME`: `RUN_FULL = False` (cổng QA + smoke 6 clip), gửi `v27_out_<NAME>.tar` cho Claude. Sau khi Claude xác nhận: `RUN_FULL = True`,
gắn output cũ làm Input, chạy lại (mỗi `NAME` cần 1–3 session; dòng cuối `NOT DONE` thì chạy thêm). Output dẫn xuất từ MER: **để notebook private**.

**USC (thêm 2026-12-19):** sau khi mô tả và nhãn của một lượt xong, notebook chạy USC cho lượt đó, cùng cấu hình như Bảng 1: USC-text
(Qwen2.5-7B-Instruct chọn từ văn bản) rồi USC-self (Omni-7B chọn, có video và audio). Với `'A'`, `'B'` (sinh mẫu đã xong) và `'C'`, `'D'` (đang chạy):
đặt `RUN_FULL = True`, gắn **toàn bộ output cũ của notebook 40 cho `NAME` đó** làm Input, chạy lại; phần sinh mẫu tự bỏ qua, chỉ chạy USC
(resume theo clip; USC-self cho EmoS-MELD cần nhiều session). Dòng cuối `ALL DONE` khi cả sinh mẫu và USC của hai lượt đều đủ.""")

code("""NAME = 'B'                                    # 'A' MER2025-FG ; 'B' OV-MERD+ ; 'C' EmoS-MELD-2 ; 'D' MER2026-FG test
RUN_FULL = False                              # True only after Claude has checked the smoke outputs of this NAME
RUN_USC = True                                # USC-text and USC-self for every finished run (needs RUN_FULL)
BUDGET_H, SMOKE = 10.3, 6
M7, MX = 'Qwen/Qwen2.5-Omni-7B', 'Qwen/Qwen2.5-7B-Instruct'
KOUT, WORK = '/kaggle/working', '/tmp/v27'
import os, sys, time, json, glob, subprocess
T0 = time.time(); os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {WORK}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {WORK}/icme', shell=True, check=True)
COMMIT = subprocess.run(f'git -C {WORK}/icme log -1 --format=%h_%cd', shell=True, capture_output=True, text=True).stdout.strip(); print('code commit:', COMMIT)
OV = f'{WORK}/icme/explore/ovmer'; sys.path.insert(0, OV)
import kaggle_t1 as K
os.environ['HF_HOME'] = f'{WORK}/hf'
print(K.setup(WORK)); K.secrets()
left = lambda: BUDGET_H - (time.time() - T0) / 3600
# conditions: (tag, model, family, modalities); the seed is part of the tag
CONDS = [('O7r2', M7, 'qwen_omni', 'avt'), ('O7r3', M7, 'qwen_omni', 'avt')]
SEED = {'O7r2': 2000, 'O7r3': 3000}
print('conditions', [c[0] for c in CONDS])""")

code("""# data (labels are written to the items file for Claude's scorer but never read here), models, earlier outputs of this notebook
from huggingface_hub import snapshot_download
SETS = {'A': 'MER2025-FG', 'B': 'OV-MERD+', 'C': 'EmoS-MELD', 'D': 'MER2026-FG'}[NAME]
if NAME == 'D':
    if not os.path.isdir(f'{WORK}/affectgpt'):
        K.sh(f'git clone -q --depth 1 https://github.com/zeroQiaoba/AffectGPT {WORK}/affectgpt')
    K.sh(f'{sys.executable} {OV}/p18_prepare_new.py --sets MER2026-FG --affectgpt {WORK}/affectgpt --work {WORK}/media --out {WORK}/items.jsonl')
    ITEMS = f'{WORK}/items.jsonl'
else:
    ITEMS = K.prepare(WORK, models=(MX, M7), sets=SETS)
    if NAME == 'C':
        from v2_emos_split import EMOS_COMMIT
        head = subprocess.run(f'git -C {WORK}/emos log -1 --format=%h', shell=True, capture_output=True, text=True).stdout.strip()
        assert head.startswith(EMOS_COMMIT), f'EmoS repository at {head}, pre-registered {EMOS_COMMIT}'
        K.sh(f'{sys.executable} {OV}/v2_emos_split.py --emos {WORK}/emos --items {ITEMS} --out {WORK}/items_emos2.jsonl'); ITEMS = f'{WORK}/items_emos2.jsonl'
K.sh(f'cp {ITEMS} {KOUT}/items_v27_{NAME}.jsonl')
snapshot_download(MX); snapshot_download(M7)
for pat in (f'desc_O7r*_{NAME}.jsonl', f'labels_O7r*_{NAME}.jsonl', f'qa40_{NAME}.md', f'smoke40_*_{NAME}_*.jsonl', f'retry40_*_{NAME}.done',
            f'usc40_*_{NAME}.jsonl'):
    K.restore(KOUT, pat)
items = [json.loads(l) for l in open(ITEMS)]
print(SETS, 'items', len(items), '| with subtitle', sum(1 for it in items if it.get('sub')))
K.sh(f'df -h {WORK} | tail -1')""")

code("""# vLLM 0.34 venv (as notebooks 24-33)
K.sh('pip -q install uv', check=False)
VPY = f'{WORK}/vv/bin/python'
if not os.path.exists(VPY):
    K.sh(f'uv venv -q -p {sys.executable} {WORK}/vv && uv pip install -q -p {VPY} "vllm==0.34.0" "qwen-omni-utils==0.0.9" audioread wrapt librosa soundfile av decord torchcodec openpyxl', check=True)
tv = subprocess.run([VPY, '-c', 'import torch; print(torch.__version__.split("+")[0])'], capture_output=True, text=True).stdout.strip()
ta = subprocess.run([VPY, '-c', 'import torchaudio; print(torchaudio.__version__)'], capture_output=True, text=True)
if ta.returncode:
    K.sh(f'uv pip install -q -p {VPY} "torchaudio=={tv}"', check=False)
print('torch', tv, '| torchaudio', subprocess.run([VPY, '-c', 'import torchaudio; print(torchaudio.__version__)'], capture_output=True, text=True).stdout.strip(),
      '| torch after', subprocess.run([VPY, '-c', 'import torch; print(torch.__version__)'], capture_output=True, text=True).stdout.strip())
VENV_ENV = dict(os.environ, PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True', VLLM_WORKER_MULTIPROC_METHOD='spawn')
for reader in ('torchcodec', 'decord'):
    VENV_ENV['FORCE_QWENVL_VIDEO_READER'] = reader
    r = subprocess.run([VPY, f'{OV}/n3_qa_inputs.py', '--items', ITEMS, '--n', '1'], capture_output=True, text=True, env=VENV_ENV)
    print(reader, 'rc', r.returncode, '|', r.stdout.strip()[-300:], '|', r.stderr.strip()[-600:] if r.returncode else '')
    if r.returncode == 0 and 'PASS' in r.stdout: break
assert r.returncode == 0, 'vLLM venv failed'

def run(gpus, cmds, log):
    e = dict(VENV_ENV, CUDA_VISIBLE_DEVICES=gpus)
    return subprocess.Popen(['bash', '-c', ' && '.join(cmds)], env=e, stdout=open(f'{KOUT}/{log}', 'a'), stderr=subprocess.STDOUT)

def wait(procs, every=300, watch=()):
    while any(p.poll() is None for p in procs):
        time.sleep(every)
        print(f'{(time.time() - T0) / 60:.0f} min | rc', [p.poll() for p in procs], '|',
              {os.path.basename(f): sum(1 for _ in open(f)) for pat in watch for f in glob.glob(f'{KOUT}/{pat}')}, flush=True)
    return [p.returncode for p in procs]

def keys_in(pat, ok_only=True):
    return {json.loads(l)['key'] for p in glob.glob(f'{KOUT}/{pat}') for l in open(p) if (json.loads(l).get('ok') or not ok_only)}
G1, U, LONG_LEN = f'{OV}/v1_vllm_omni.py', f'{OV}/v4_usc.py', 24576

def gen_cmd(model, family, mod, items_path, out, extra='', tag=None):
    return (f'{VPY} {G1} --model {model} --family {family} --modalities {mod} --tp 2 --items {items_path} --out {out} '
            f'--prompt official --max_new 512 --cfg S2 --seed {SEED[tag]} {extra}')

def retry_failed(tag, model, family, mod, out):
    # amendment A1 of prereg 3 (kept by prereg 4): one retry at LONG_LEN for clips that failed at 16,384 tokens; still failing -> excluded
    mark = f'{KOUT}/retry40_{tag}_{NAME}.done'
    if os.path.exists(mark): return
    b = os.path.basename(out); failed = keys_in(b, ok_only=False) - keys_in(b)
    if failed:
        RI = f'{WORK}/items_retry_{tag}.jsonl'
        with open(RI, 'w') as f:
            for it in items:
                if it['key'] in failed: f.write(json.dumps(it) + '\\n')
        wait([run('0,1', [gen_cmd(model, family, mod, RI, out, f'--max_model_len {LONG_LEN} --batch 1', tag)], f'log_retry_{tag}.txt')], 60)
    still = failed - keys_in(b)
    open(mark, 'w').write(f'retried {len(failed)}, still failing {len(still)}\\n')
    print(f'retry {tag}: {len(failed)} retried at {LONG_LEN} tokens, {len(still)} still failing (excluded)')""")

code("""# QA gate (prereg 4 section 3): (a) input content of the first SMOKE clips; (b) smoke generation + extraction per condition.
QA = f'{KOUT}/qa40_{NAME}.md'
if os.path.exists(QA) and not open(QA).read().strip().endswith('PASS'):
    os.rename(QA, QA.replace('.md', f'_fail_{int(time.time())}.md'))   # rerun the gate; smoke conditions already complete resume by clip
if not os.path.exists(QA):
    S = f'{WORK}/items_smoke.jsonl'
    with open(S, 'w') as f:
        for it in items[:SMOKE]: f.write(json.dumps(it) + '\\n')
    qi = subprocess.run([VPY, f'{OV}/n3_qa_inputs.py', '--items', S, '--n', str(SMOKE)], capture_output=True, text=True, env=VENV_ENV)
    print(qi.stdout, qi.stderr[-800:] if qi.returncode else '')
    lines, oks = [f'commit {COMMIT}', qi.stdout.strip()], ['INPUT QA PASS' in qi.stdout]
    for tag, model, fam, mod in CONDS:
        sd, sl = f'{KOUT}/smoke40_{tag}_{NAME}_desc.jsonl', f'{KOUT}/smoke40_{tag}_{NAME}_labels.jsonl'
        wait([run('0,1', [gen_cmd(model, fam, mod, S, sd, '', tag)], 'log_smoke.txt')], 60)
        if os.path.exists(sd):
            wait([run('0,1', [f'{VPY} {OV}/t1_extract.py --descs {sd} --out {sl} --engine vllm --tp 2 --mode official'], 'log_smoke.txt')], 60)
            q = subprocess.run([sys.executable, f'{OV}/v15_smoke_qa.py', '--descs', sd, '--labels', sl, '--n_clips', str(SMOKE), '--examples', '3', '--name', tag],
                               capture_output=True, text=True)
            print(q.stdout)                   # descriptions shown here are MER-derived: keep the notebook private
            lines.append(q.stdout.splitlines()[0] if q.stdout else f'smoke {tag}: no output'); oks.append(q.stdout.splitlines()[0].endswith('PASS') if q.stdout else False)
        else:
            lines.append(f'smoke {tag}: no description file'); oks.append(False)
    lines.append('PASS' if all(oks) else 'FAIL')
    open(QA, 'w').write('\\n'.join(lines) + '\\n')
    print(open(f'{KOUT}/log_smoke.txt').read()[-3000:])
print(open(QA).read())
QA_OK = open(QA).read().strip().endswith('PASS')
K.snapshot(KOUT, f'v27_out_{NAME}.tar')""")

code("""# full runs, one condition after another (both GPUs, tensor parallel), resumable by clip
DONE = {}
for tag, model, fam, mod in CONDS:
    D, L = f'{KOUT}/desc_{tag}_{NAME}.jsonl', f'{KOUT}/labels_{tag}_{NAME}.jsonl'; b = os.path.basename(D)
    if RUN_FULL and QA_OK:
        if len(keys_in(b, ok_only=False)) < len(items) and left() > 1.0:
            wait([run('0,1', [gen_cmd(model, fam, mod, ITEMS, D, f'--hours {max(0.3, left() - 0.9):.2f}', tag)], f'log_gen_{tag}.txt')], 300, (b,))
        if len(keys_in(b, ok_only=False)) == len(items) and left() > 0.5:
            retry_failed(tag, model, fam, mod, D)
        if os.path.exists(D) and left() > 0.4:
            wait([run('0,1', [f'{VPY} {OV}/t1_extract.py --descs {D} --out {L} --engine vllm --tp 2 --mode official --hours {left() - 0.3:.2f}'], f'log_extract_{tag}.txt')], 120)
    DONE[tag] = (len(keys_in(b, ok_only=False)) == len(items) and os.path.exists(f'{KOUT}/retry40_{tag}_{NAME}.done')
                 and len(keys_in(os.path.basename(L))) == len(keys_in(b)))
    print(tag, '| descriptions', len(keys_in(b)), '| labels', len(keys_in(os.path.basename(L))), '| attempted', len(keys_in(b, ok_only=False)), '/', len(items), '| done', DONE[tag])
    K.snapshot(KOUT, f'v27_out_{NAME}.tar')
if not (RUN_FULL and QA_OK):
    print('full runs skipped:', 'RUN_FULL is False (smoke only)' if not RUN_FULL else 'QA gate FAILED: send qa40_*.md and the logs to Claude')""")

code("""# USC for every finished run (config of Table 1: text = Qwen2.5-7B-Instruct, self = Omni-7B with the clip; v4_usc.py), resumable by clip
def usc_summary(pat):
    ok = [json.loads(l) for p in glob.glob(f'{KOUT}/{pat}') for l in open(p) if json.loads(l).get('ok')]
    if ok: print(pat, '| records', len(ok), '| parsed', f"{100 * sum(r['parsed'] for r in ok) / len(ok):.1f}%", '| too long', sum(r['too_long'] for r in ok),
                 '| choice histogram', [sum(r['choice'] == i for r in ok) for i in range(16)])
USC_OUT = {}
for mode in ('text', 'self'):                      # all text jobs first (fast), then self
    for tag, *_ in CONDS:
        D = f'{KOUT}/desc_{tag}_{NAME}.jsonl'; out = f'usc40_{mode}_{tag}_{NAME}.jsonl'; USC_OUT[out] = len(keys_in(os.path.basename(D)))
        if RUN_FULL and RUN_USC and DONE.get(tag) and len(keys_in(out)) < USC_OUT[out] and left() > 0.4:
            cmd = f'{U} --mode text --tp 2' if mode == 'text' else f'{U} --mode self --model {M7} --tp 2'
            wait([run('0,1', [f'{VPY} {cmd} --descs {D} --items {ITEMS} --out {KOUT}/{out} --hours {left() - 0.3:.2f}'], f'log_usc_{mode}_{tag}.txt')], 120, (out,))
        usc_summary(out)
        K.snapshot(KOUT, f'v27_out_{NAME}.tar')
USC_DONE = all(len(keys_in(o)) >= n > 0 for o, n in USC_OUT.items())
print('USC', {o: f'{len(keys_in(o))}/{n}' for o, n in USC_OUT.items()}, '| done', USC_DONE)""")

code("""# label-free summary and the archive to send back
F = [p for tag, *_ in CONDS for p in (f'{KOUT}/desc_{tag}_{NAME}.jsonl', f'{KOUT}/labels_{tag}_{NAME}.jsonl') if os.path.exists(p)]
if F: subprocess.run([sys.executable, f'{OV}/v2_qa.py', 'files', '--files', ','.join(F), '--examples', '0'], check=False)
print('items', len(items), '| done', DONE, '| USC done', USC_DONE)
print('excluded after retry:', {t: open(p).read().strip() for t, *_ in CONDS for p in [f'{KOUT}/retry40_{t}_{NAME}.done'] if os.path.exists(p)})
all_done = RUN_FULL and all(DONE.values()) and (USC_DONE or not RUN_USC)
print('ALL DONE' if all_done else ('SMOKE ONLY: send v27_out_%s.tar to Claude' % NAME if not RUN_FULL else 'NOT DONE: attach this output as Input and run again'))
K.snapshot(KOUT, f'v27_out_{NAME}.tar'); print('total', round((time.time() - T0) / 3600, 2), 'h')""")

md("Gửi lại `/kaggle/working/v27_out_<NAME>.tar` cho Claude.")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
