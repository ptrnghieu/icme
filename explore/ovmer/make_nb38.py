"""Builds notebook 38: text-only GPU jobs of the checklist (addendum 7): item 03 (LLM generative fusion), item 09 (extractor
diversity: greedy extraction of the 16 descriptions; 16 stochastic extractions of the greedy description), item 16 (extractor
cardinality: prompt without the four-label limit; prompt with an eight-label limit). Inputs: the stored Omni-7B descriptions
(desc_V7_A/B/C.jsonl from notebook 25, desc_N7_D.jsonl from notebook 29), attached as notebook inputs."""
import json
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Notebook 38: checklist mục 03, 09, 16 (chỉ LLM văn bản, trên mô tả Omni-7B đã lưu)
Kaggle **GPU T4 ×2**, **Internet ON**, secret **HF_TOKEN**. Đăng ký trước: `ideas/F1_addendum7_checklist_2026-12-15.md`. Notebook **không chấm điểm**.

**Input cần gắn:** output của notebook 25 (các lượt có `desc_V7_A.jsonl`, `desc_V7_B.jsonl`, `desc_V7_C.jsonl`) và notebook 29 (`desc_N7_D.jsonl`).
Lần chạy sau: gắn thêm output của chính notebook này (chạy tiếp theo clip).

Việc làm (theo thứ tự): 03 fusion (4 tập, kèm đo độ trễ 48 clip OV-MERD+) → 16 prompt không giới hạn → 16 prompt tối đa 8 nhãn → 09 trích greedy → 09 một mô tả × 16 lần trích.
Dòng cuối `ALL DONE` là xong; `NOT DONE` thì chạy thêm session. Gửi Claude `x38_out.tar`.

Output có nhãn dẫn xuất từ MER: **để notebook private**.""")

code("""BUDGET_H, SMOKE = 10.5, 3
MX = 'Qwen/Qwen2.5-7B-Instruct'
KOUT, WORK = '/kaggle/working', '/tmp/x38'
import os, sys, time, json, glob, subprocess
T0 = time.time(); os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {WORK}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {WORK}/icme', shell=True, check=True)
COMMIT = subprocess.run(f'git -C {WORK}/icme log -1 --format=%h_%cd', shell=True, capture_output=True, text=True).stdout.strip(); print('code commit:', COMMIT)
OV = f'{WORK}/icme/explore/ovmer'; sys.path.insert(0, OV)
import kaggle_t1 as K
os.environ['HF_HOME'] = f'{WORK}/hf'
print(K.setup(WORK)); K.secrets()
left = lambda: BUDGET_H - (time.time() - T0) / 3600
DESC = {'A': 'desc_V7_A.jsonl', 'B': 'desc_V7_B.jsonl', 'C': 'desc_V7_C.jsonl', 'D': 'desc_N7_D.jsonl'}
for f in DESC.values(): K.restore(KOUT, f)
K.restore(KOUT, 'x38_*.jsonl'); K.restore(KOUT, 'x38_*.json'); K.restore(KOUT, 'qa38.md')
NEED = {'A': 1000, 'B': 532, 'C': 1931, 'D': 998}   # EmoS-MELD: the complete file is in the LAST session output of notebook 25 C (about 1,934 lines)
for s, f in DESC.items():
    assert os.path.exists(f'{KOUT}/{f}'), f'missing {f}: attach the outputs of notebooks 25 and 29'
    n = sum(1 for _ in open(f'{KOUT}/{f}')); print(s, f, n, 'lines')
    assert n >= NEED[s], f'{f} has {n} lines, expected >= {NEED[s]}: attach the output of the last session of that notebook'
from huggingface_hub import snapshot_download
snapshot_download(MX)""")

code("""# vLLM 0.34 venv (as notebooks 24-37)
K.sh('pip -q install uv', check=False)
VPY = f'{WORK}/vv/bin/python'
if not os.path.exists(VPY):
    K.sh(f'uv venv -q -p {sys.executable} {WORK}/vv && uv pip install -q -p {VPY} "vllm==0.34.0" "qwen-omni-utils==0.0.9" librosa soundfile', check=True)
VENV_ENV = dict(os.environ, PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True', VLLM_WORKER_MULTIPROC_METHOD='spawn', CUDA_VISIBLE_DEVICES='0,1',
                MPLBACKEND='Agg')

def run(cmd, log):
    p = subprocess.Popen(['bash', '-c', cmd], env=VENV_ENV, stdout=open(f'{KOUT}/{log}', 'a'), stderr=subprocess.STDOUT)
    while p.poll() is None:
        time.sleep(300); print(f'{(time.time() - T0) / 60:.0f} min | {log} |', open(f'{KOUT}/{log}').read().strip().splitlines()[-1:], flush=True)
    return p.returncode

X = f'{VPY} {OV}/t1_extract.py --engine vllm --tp 2'
def jobs(s, src, hours):
    d = f'{KOUT}/{DESC[s]}' if src is None else src
    return [('fuse', f'{VPY} {OV}/v24_fusion.py --descs {d} --out {KOUT}/x38_fuse_{s}.jsonl --tp 2 --hours {hours}'
                     + (f' --time_n 48 --time_out {KOUT}/x38_fuse_time.json' if s == 'B' and src is None else '')),
            ('old', f'{X} --descs {d} --out {KOUT}/x38_old_{s}.jsonl --mode official --prompt old --hours {hours}'),
            ('max8', f'{X} --descs {d} --out {KOUT}/x38_max8_{s}.jsonl --mode official --prompt max8 --hours {hours}'),
            ('greedyX', f'{X} --descs {d} --out {KOUT}/x38_greedyX_{s}.jsonl --mode greedy --hours {hours}'),
            ('k16', f'{X} --descs {d} --out {KOUT}/x38_k16_{s}.jsonl --mode k --k 16 --only_greedy --hours {hours}')]""")

code("""# QA gate: every job on SMOKE clips of OV-MERD+; printed outputs are MER-derived (keep the notebook private)
QA = f'{KOUT}/qa38.md'
if not (os.path.exists(QA) and open(QA).read().strip().endswith('PASS')):
    S = f'{WORK}/smoke_desc.jsonl'
    with open(S, 'w') as f:
        for l in list(open(f'{KOUT}/{DESC["B"]}'))[:SMOKE]: f.write(l)
    lines, ok = [f'commit {COMMIT}'], True
    for name, cmd in jobs('B', S, 1.0):
        cmd = cmd.replace(f'{KOUT}/x38_', f'{WORK}/smoke_x38_').replace(f' --time_out {KOUT}/x38_fuse_time.json', '').replace(' --time_n 48', '')
        rc = run(cmd, 'log_smoke38.txt'); out = glob.glob(f'{WORK}/smoke_x38_{name}_B.jsonl')
        recs = [json.loads(l) for l in open(out[0])] if out else []
        if name == 'fuse':
            good = len(recs) == SMOKE and all(not r['too_long'] for r in recs) and sum(1 for r in recs if r['labels']) >= SMOKE - 1
            for r in recs: print('[fuse]', r['prompt_tokens'], 'tokens ->', r['labels'], '| raw:', r['raw'][:120])
        else:
            n_lab = [len(r['samples_k'][0]) if name == 'k16' else len(r['samples']) for r in recs]
            good = len(recs) == SMOKE and all(n == 16 for n in n_lab)
            for r in recs[:2]: print(f'[{name}]', (r['samples_k'][0] if name == 'k16' else r['samples'])[:4])
        lines.append(f'{name}: rc {rc}, records {len(recs)} -> {"ok" if good else "FAIL"}'); ok &= good
        if not good:
            print(f'--- {name} failed; last lines of log_smoke38.txt:'); print(open(f'{KOUT}/log_smoke38.txt').read()[-3000:])
    lines.append('PASS' if ok else 'FAIL'); open(QA, 'w').write('\\n'.join(lines) + '\\n')
print(open(QA).read()); QA_OK = open(QA).read().strip().endswith('PASS')
K.snapshot(KOUT, 'x38_out.tar')""")

code("""# full jobs, one after another on both GPUs; resumable by clip
assert QA_OK, 'QA gate failed: send x38_out.tar and log_smoke38.txt to Claude'
N = {s: sum(1 for l in open(f'{KOUT}/{f}') if json.loads(l).get('ok')) for s, f in DESC.items()}
def n_done(name, s):
    p = f'{KOUT}/x38_{name}_{s}.jsonl'
    return sum(1 for _ in open(p)) if os.path.exists(p) else 0
for name in ('fuse', 'old', 'max8', 'greedyX', 'k16'):
    for s in 'BCAD':
        if n_done(name, s) >= N[s] or left() < 0.4: continue
        cmd = dict(jobs(s, None, max(left() - 0.3, 0.1)))[name]
        print(name, s, 'start', n_done(name, s), '/', N[s], flush=True); run(cmd, f'log_{name}38.txt')
        K.snapshot(KOUT, 'x38_out.tar')
status = {f'{name}_{s}': f'{n_done(name, s)}/{N[s]}' for name in ('fuse', 'old', 'max8', 'greedyX', 'k16') for s in 'ABCD'}
print(status)
K.snapshot(KOUT, 'x38_out.tar')
print('ALL DONE' if all(n_done(nm, s) >= N[s] for nm in ('fuse', 'old', 'max8', 'greedyX', 'k16') for s in 'ABCD') else 'NOT DONE')""")

nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open("38_x38_text_jobs.ipynb", "w"), indent=1)
print("written 38_x38_text_jobs.ipynb", len(cells), "cells")
