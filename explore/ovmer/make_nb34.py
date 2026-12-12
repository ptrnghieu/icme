"""Builds notebook 34 (cost measurement for the three-block cost table). Usage: python make_nb34.py 34_v18_cost.ipynb"""
import json, sys
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Notebook 34: chi phí suy luận cho bảng chi phí ba khối. Kaggle **GPU T4 ×2**, **Internet ON**, secret **HF_TOKEN**
Thí nghiệm mô tả (không đọc nhãn). Cùng 48 clip OV-MERD+ như notebook 30 và 31 (chọn ngẫu nhiên, seed 0), một clip mỗi lần gọi (B = 1), cache xóa trước mỗi lần đo.

Đo cho **Qwen2.5-Omni-7B** và **MiniCPM-o-2.6** (cả hai tensor parallel trên 2 T4, mỗi engine chạy một mình):
- sinh N = 4, 8, 16 mẫu, greedy, prefill, và **joint** (greedy + 16 mẫu trong cùng một lần gọi, như MBR cần);
- **USC-self**: backbone đọc lại clip cùng 16 mô tả và chọn một;
- trích nhãn theo clip, **USC-text** (extractor chọn một trong 16 mô tả), và thời gian CPU của mọi luật quyết định (CONSTRUCT, MBR, Top-k/Majority, k-of-N, Threshold);
- cuối cùng (nếu còn giờ): cùng phép đo với **CUDA graphs** (bỏ chế độ eager) trên 24 clip, N = 16 và greedy.

Output chỉ gồm thời gian và số đếm (`timing34_*.jsonl`, `v18_report.md`). Thời gian dự kiến khoảng 4–5 giờ. Gửi Claude file `v18_out.tar`. Nếu hết giờ, gắn output làm Input và chạy lại: phần đã xong được giữ.""")

code("""CLIPS, NS, N_GRAPH_CLIPS, BUDGET_H = 48, '4,8,16', 24, 10.5
M7, MC, MX = 'Qwen/Qwen2.5-Omni-7B', 'openbmb/MiniCPM-o-2_6', 'Qwen/Qwen2.5-7B-Instruct'
MC_REV = 'cf0b69a6118cd3b2c90bb37f3f4366e2fba802ab'
KOUT, WORK = '/kaggle/working', '/tmp/v18'
import os, sys, time, json, glob, random, subprocess
T0 = time.time(); os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {WORK}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {WORK}/icme', shell=True, check=True)
COMMIT = subprocess.run(f'git -C {WORK}/icme log -1 --format=%h_%cd', shell=True, capture_output=True, text=True).stdout.strip(); print('code commit:', COMMIT)
OV = f'{WORK}/icme/explore/ovmer'; sys.path.insert(0, OV)
import kaggle_t1 as K
os.environ['HF_HOME'] = f'{WORK}/hf'
print(K.setup(WORK)); K.secrets()
left = lambda: BUDGET_H - (time.time() - T0) / 3600
K.sh('nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv')""")

code("""# data: OV-MERD+ media and subtitles (labels are never read), the same 48 clips as notebooks 30-31 (seed 0); model weights;
# the released MultiMER source (public GitHub) for timing the Threshold rule
from huggingface_hub import snapshot_download
ITEMS_ALL = K.prepare(WORK, models=(M7, MX), sets='OV-MERD+')
snapshot_download(MC, revision=MC_REV)
items = [json.loads(l) for l in open(ITEMS_ALL)]
pick = sorted(random.Random(0).sample(range(len(items)), CLIPS))
ITEMS = f'{WORK}/items_timing.jsonl'
with open(ITEMS, 'w') as f:
    for i in pick: f.write(json.dumps(items[i]) + '\\n')
print('items', len(items), '-> timing clips', len(pick))
MAPPING = f'{WORK}/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz'; assert os.path.exists(MAPPING), MAPPING
if not os.path.isdir(f'{WORK}/multimer'):
    K.sh(f'git clone -q --depth 1 https://github.com/14H034160212/MultiMER {WORK}/multimer', check=False)
MM_SRC = f'{WORK}/multimer/track2/build_ensemble_v16.py'
print('MultiMER source', os.path.exists(MM_SRC))
for pat in ('timing34_*.jsonl',):
    K.restore(KOUT, pat)""")

code("""# vLLM 0.34 venv (as notebooks 24-33) + torchaudio matching its torch (MiniCPM-o's processor), input check
K.sh('pip -q install uv', check=False)
VPY = f'{WORK}/vv/bin/python'
if not os.path.exists(VPY):
    K.sh(f'uv venv -q -p {sys.executable} {WORK}/vv && uv pip install -q -p {VPY} "vllm==0.34.0" "qwen-omni-utils==0.0.9" audioread wrapt librosa soundfile av decord torchcodec openpyxl', check=True)
tv = subprocess.run([VPY, '-c', 'import torch; print(torch.__version__.split("+")[0])'], capture_output=True, text=True).stdout.strip()
if subprocess.run([VPY, '-c', 'import torchaudio'], capture_output=True).returncode:
    K.sh(f'uv pip install -q -p {VPY} "torchaudio=={tv}"', check=False)
VENV_ENV = dict(os.environ, PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True', VLLM_WORKER_MULTIPROC_METHOD='spawn')
for reader in ('torchcodec', 'decord'):
    VENV_ENV['FORCE_QWENVL_VIDEO_READER'] = reader
    r = subprocess.run([VPY, f'{OV}/n3_qa_inputs.py', '--items', ITEMS, '--n', '3'], capture_output=True, text=True, env=VENV_ENV)
    print(reader, 'rc', r.returncode, '|', r.stdout.strip()[-400:], '|', r.stderr.strip()[-600:] if r.returncode else '')
    if r.returncode == 0 and 'PASS' in r.stdout: break
assert r.returncode == 0 and 'PASS' in r.stdout, 'input check failed: send the printed lines to Claude'

def run(gpus, cmd, log, every=300):
    e = dict(VENV_ENV, CUDA_VISIBLE_DEVICES=gpus)
    p = subprocess.Popen(['bash', '-c', cmd], env=e, stdout=open(f'{KOUT}/{log}', 'a'), stderr=subprocess.STDOUT)
    while p.poll() is None:
        time.sleep(every)
        tail = [l for l in open(f'{KOUT}/{log}').read().splitlines() if l.strip()][-1:]
        print(f'{(time.time() - T0) / 60:.0f} min | {log} | {tail[0][-160:] if tail else ""}', flush=True)
    print(log, 'rc', p.returncode, f'| {(time.time() - T0) / 60:.0f} min'); return p.returncode

def done(path):
    return os.path.exists(path) and any(json.loads(l).get('kind') == 'done' for l in open(path))
TM = f'{OV}/v11_timing_n.py'""")

code("""# main measurements, in priority order: per backbone, generation (B = 1, joint, USC-self) then extraction (USC-text, decision rules)
RUNS = [('O7', M7, 'qwen_omni'), ('MC', MC, 'minicpmo')]
for name, model, fam in RUNS:
    g, e, texts = f'{KOUT}/timing34_gen_{name}.jsonl', f'{KOUT}/timing34_ext_{name}.jsonl', f'{WORK}/texts34_{name}.jsonl'
    if done(g) and done(e):
        print(name, 'already done'); continue
    if not (done(g) and os.path.exists(texts)):
        if os.path.exists(g): os.rename(g, g.replace('.jsonl', f'_discarded_{int(time.time())}.jsonl.old'))
        if left() < 1.0: print('not enough time for', name); break
        run('0,1', f'{VPY} {TM} gen --model {model} --family {fam} --tp 2 --items {ITEMS} --limit {CLIPS} --ns {NS} --batches 1 '
                   f'--joint 1 --usc_self 1 --out {g} --texts {texts} --hours {max(0.5, left() - 0.8):.2f}', f'log34_gen_{name}.txt')
        K.snapshot(KOUT, 'v18_out.tar')
    if done(g) and os.path.exists(texts) and left() > 0.4:
        if os.path.exists(e): os.remove(e)
        run('0,1', f'{VPY} {TM} extract --texts {texts} --tp 2 --ns {NS} --mapping {MAPPING} --usc_text 1 --decoders 1 '
                   f'--multimer_src {MM_SRC if os.path.exists(MM_SRC) else ""} --out {e}', f'log34_ext_{name}.txt')
        K.snapshot(KOUT, 'v18_out.tar')""")

code("""# CUDA graphs (no eager mode): N = 16 and greedy on the first 24 clips, both backbones, if time is left
for name, model, fam in RUNS:
    g = f'{KOUT}/timing34_graphs_{name}.jsonl'
    if done(g) or left() < 0.6: continue
    if os.path.exists(g): os.rename(g, g.replace('.jsonl', f'_discarded_{int(time.time())}.jsonl.old'))
    run('0,1', f'{VPY} {TM} gen --model {model} --family {fam} --tp 2 --items {ITEMS} --limit {N_GRAPH_CLIPS} --ns 16 --batches 1 '
               f'--eager 0 --out {g} --texts {WORK}/texts34_graphs_{name}.jsonl --hours {max(0.3, left() - 0.3):.2f}', f'log34_graphs_{name}.txt')
    K.snapshot(KOUT, 'v18_out.tar')""")

code("""# summary (aggregate only) -> v18_report.md; send v18_out.tar to Claude
args = []
for name, _, _ in RUNS:
    g, e, gg = f'{KOUT}/timing34_gen_{name}.jsonl', f'{KOUT}/timing34_ext_{name}.jsonl', f'{KOUT}/timing34_graphs_{name}.jsonl'
    if done(g) and done(e): args += ['--run', f'{name}:{g}:{e}:2']
    if done(gg) and done(g): args += ['--graphs', f'{name}:{gg}']
if args:
    K.sh(f'{sys.executable} {OV}/v18_cost_summary.py ' + ' '.join(args) + f' --out {KOUT}/v18_report.md --json {KOUT}/v18_report.json')
open(f'{KOUT}/v18_commit.md', 'w').write(f'commit {COMMIT}\\n')
K.snapshot(KOUT, 'v18_out.tar'); print('total', f'{(time.time() - T0) / 3600:.2f} h')
status = {n: (done(f'{KOUT}/timing34_gen_{n}.jsonl'), done(f'{KOUT}/timing34_ext_{n}.jsonl'), done(f'{KOUT}/timing34_graphs_{n}.jsonl')) for n, _, _ in RUNS}
print('status (gen, extract, graphs):', status)
print('ALL DONE' if all(all(v) for v in status.values()) else 'NOT DONE: attach this output as Input and run again')
for f in sorted(glob.glob(f'{KOUT}/log34_*.txt')): print(f, '|', open(f).read()[-300:].replace('\\n', ' | '))""")

md("Gửi lại `/kaggle/working/v18_out.tar` cho Claude.")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
