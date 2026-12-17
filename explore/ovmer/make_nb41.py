"""Builds notebook 41: end-to-end latency from the raw mp4 for both systems, in one Kaggle session, on the same 48 OV-MERD+ clips.
AffectGPT-RL: ffmpeg audio + OpenFace faces (as the MER tools), then the released model and the official extractor.
CONSTRUCT (Qwen2.5-Omni-7B, prompt matched to AffectGPT-RL): media read from the mp4, generation N = 8 and 16, extraction, decision.
Usage: python make_nb41.py 41_v29_e2e_latency.ipynb"""
import json, sys
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Notebook 41: độ trễ đầu-cuối từ video thô, cả hai hệ trong cùng một phiên. Kaggle **GPU T4 ×2**, **Internet ON**, secret **HF_TOKEN**
**Input cần gắn (Add Input):** dataset `ptrnghieu/affectgpt-rl` (checkpoint `checkpoint_000060_reward_0.592.pth`).

Mục tiêu: đo như khi đưa vào **một video hoàn toàn mới** (chỉ có file mp4 và phụ đề), trên cùng 48 clip OV-MERD+ của notebook 30–35 (seed 0), một clip mỗi lần, máy như nhau.
- **AffectGPT-RL**: tách audio bằng ffmpeg (16 kHz mono) và cắt mặt bằng **OpenFace 2.2 FeatureExtraction**, đúng lệnh của MERTools mà nhóm tác giả dùng để tạo dữ liệu phát hành; rồi encoder, sinh câu trả lời (code chính thức) và trích nhãn. Model đọc file vừa tạo, không đọc file cắt sẵn.
- **CONSTRUCT** (Qwen2.5-Omni-7B, cùng prompt trả lời ngắn với AffectGPT-RL): đọc frame và audio từ mp4, sinh N = 8 và 16 câu trả lời (và greedy), trích nhãn, quyết định tập.
- Cả hai chạy eager (không CUDA graphs). Phụ đề cho sẵn ở cả hai hệ.

Notebook không chấm điểm. Output chỉ có thời gian và số đếm (`v29_out.tar`): câu trả lời và ảnh mặt nằm trong `/tmp`, không ra output. Dự kiến khoảng 1,5–2 giờ. Gửi Claude `v29_out.tar`.""")

code("""CLIPS, BUDGET_H = 48, 10.5
M7, MX = 'Qwen/Qwen2.5-Omni-7B', 'Qwen/Qwen2.5-7B-Instruct'
KOUT, WORK = '/kaggle/working', '/tmp/v29'
import os, sys, time, json, glob, random, subprocess
T0 = time.time(); os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {WORK}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {WORK}/icme', shell=True, check=True)
COMMIT = subprocess.run(f'git -C {WORK}/icme log -1 --format=%h_%cd', shell=True, capture_output=True, text=True).stdout.strip(); print('code commit:', COMMIT)
OV = f'{WORK}/icme/explore/ovmer'; sys.path.insert(0, OV)
import kaggle_t1 as K
os.environ['HF_HOME'] = f'{WORK}/hf'
print(K.setup(WORK)); K.secrets()
left = lambda: BUDGET_H - (time.time() - T0) / 3600
CKPT = sorted(p for p in glob.glob('/kaggle/input/**/checkpoint_000060*.pth', recursive=True) if 'r1stage1' not in p)
assert CKPT, 'attach the Kaggle dataset ptrnghieu/affectgpt-rl (Add Input)'
CKPT = CKPT[0]; print('checkpoint:', CKPT)
K.sh('nvidia-smi --query-gpu=name,memory.total --format=csv; nproc; lscpu | grep "Model name"')
for pat in ('timing41_*.jsonl',):
    K.restore(KOUT, pat)""")

code("""# OV-MERD+ media and subtitles (labels are never read), the 48 timing clips (seed 0), model files of AffectGPT-RL,
# and the released pre-extracted faces/audio of these clips (used only for a label-free check of the fresh OpenFace output)
from huggingface_hub import snapshot_download
ITEMS = K.prepare(WORK, models=(M7, MX), sets='OV-MERD+')
items = [json.loads(l) for l in open(ITEMS)]
pick = sorted(random.Random(0).sample(range(len(items)), CLIPS))
TITEMS = f'{WORK}/items_timing.jsonl'
with open(TITEMS, 'w') as f:
    for i in pick: f.write(json.dumps(items[i]) + '\\n')
name = lambda it: os.path.splitext(os.path.basename(it['video']))[0]
N48 = f'{WORK}/names48.txt'; open(N48, 'w').write('\\n'.join(name(items[i]) for i in pick) + '\\n')
R = f'{WORK}/affectgpt/AffectGPT-RL'; assert os.path.isdir(R), R
pat = ['*.json', '*.txt', '*.model', '*.safetensors', 'merges.txt', 'vocab*']
os.makedirs(f'{R}/models', exist_ok=True)
for rid, d, extra in (('openai/clip-vit-large-patch14', 'clip-vit-large-patch14', []), ('TencentGameMate/chinese-hubert-large', 'chinese-hubert-large', ['*.bin']),
                      ('google-bert/bert-base-uncased', 'bert-base-uncased', []), (MX, 'Qwen2.5-7B-Instruct', [])):
    p = snapshot_download(rid, allow_patterns=pat + extra)
    if not os.path.exists(f'{R}/models/{d}'): os.symlink(p, f'{R}/models/{d}')
K.sh(f'{sys.executable} {OV}/v13_agrl_prepare.py --items {ITEMS} --names {N48} --root {R}/dataset')
ready = set(open(f'{R}/dataset/ready_names.txt').read().split())
keep = [n for n in open(N48).read().split() if n in ready]
open(N48, 'w').write('\\n'.join(keep) + '\\n'); print('timing clips', len(pick), '| with released face and audio', len(keep))
MAPPING = f'{WORK}/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz'; assert os.path.exists(MAPPING), MAPPING""")

code("""# OpenFace 2.2 FeatureExtraction (build ~3-10 min) and a check on the first timing clip: fresh faces vs the released ones
OFBIN = subprocess.run(['bash', f'{OV}/v29_openface_setup.sh', f'{WORK}/openface'], capture_output=True, text=True)
print(OFBIN.stderr[-1500:]); OFBIN = OFBIN.stdout.strip().splitlines()[-1]; assert os.path.exists(OFBIN), OFBIN
import numpy as np
v = f'{R}/dataset/video/{keep[0]}.mp4'; od = f'{WORK}/of_check'
t = time.time(); subprocess.run([OFBIN, '-f', v, '-out_dir', od], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); t = time.time() - t
n_fresh = sum(len(os.listdir(d)) for d in glob.glob(od + '/*_aligned'))
n_rel = len(np.load(f'{R}/dataset/openface_face/{keep[0]}/{keep[0]}.npy'))
print(f'OpenFace check: {t:.1f} s | aligned faces fresh {n_fresh} / released {n_rel}')
assert n_fresh > 0, 'OpenFace found no face on the first clip: send this output to Claude'
subprocess.run(f'rm -rf {od}', shell=True)""")

code("""# venv 1: AffectGPT-RL with the authors' validated versions (as notebook 31); venv 2: vLLM 0.34 (as notebooks 24-35)
K.sh('pip -q install uv', check=False)
APY = f'{WORK}/av/bin/python'
if not os.path.exists(APY):
    K.sh(f'uv venv -q -p 3.10 {WORK}/av', check=True)
    K.sh(f'uv pip install -q -p {APY} torch==2.8.0 torchvision==0.23.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cu128', check=True)
    K.sh(f'uv pip install -q -p {APY} transformers==4.53.2 tokenizers==0.21.4 trl==0.19.1 peft==0.15.2 "accelerate>=1.0,<1.11" decord einops omegaconf '
         'webdataset timm opencv-python-headless pandas scikit-learn scipy openpyxl tqdm iopath ftfy regex PyYAML sentencepiece protobuf soundfile '
         'openai fire matplotlib "pytorchvideo @ git+https://github.com/facebookresearch/pytorchvideo.git"', check=True)
STUB = f'{WORK}/stub'; os.makedirs(f'{STUB}/vllm', exist_ok=True)
open(f'{STUB}/vllm/__init__.py', 'w').write('class LLM: pass\\nclass SamplingParams: pass\\n')
AENV = dict(os.environ, PYTHONPATH=STUB, PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True', MPLBACKEND='Agg')
VPY = f'{WORK}/vv/bin/python'
if not os.path.exists(VPY):
    K.sh(f'uv venv -q -p {sys.executable} {WORK}/vv && uv pip install -q -p {VPY} "vllm==0.34.0" "qwen-omni-utils==0.0.9" audioread wrapt librosa soundfile av decord torchcodec openpyxl', check=True)
VENV = dict(os.environ, PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True', VLLM_WORKER_MULTIPROC_METHOD='spawn', MPLBACKEND='Agg')
for reader in ('torchcodec', 'decord'):
    VENV['FORCE_QWENVL_VIDEO_READER'] = reader
    r = subprocess.run([VPY, f'{OV}/n3_qa_inputs.py', '--items', TITEMS, '--n', '3'], capture_output=True, text=True, env=VENV)
    print(reader, 'rc', r.returncode, '|', r.stdout.strip()[-400:], '|', r.stderr.strip()[-600:] if r.returncode else '')
    if r.returncode == 0 and 'PASS' in r.stdout: break
assert r.returncode == 0 and 'PASS' in r.stdout, 'input check failed: send the printed lines to Claude'

def run(py, args, log, env, every=300):
    p = subprocess.Popen([py] + args, env=env, stdout=open(f'{KOUT}/{log}', 'a'), stderr=subprocess.STDOUT)
    while p.poll() is None:
        time.sleep(every)
        tail = [l for l in open(f'{KOUT}/{log}').read().splitlines() if l.strip()][-1:]
        print(f'{(time.time() - T0) / 60:.0f} min | {log} | {tail[0][-160:] if tail else ""}', flush=True)
    print(log, 'rc', p.returncode, f'| {(time.time() - T0) / 60:.0f} min'); return p.returncode
def done(path, key='kind'):
    return os.path.exists(path) and any(json.loads(l).get(key) == 'done' for l in open(path))""")

code("""# 1) AffectGPT-RL from the raw mp4: ffmpeg + OpenFace + released model (one warm-up clip excluded), then extraction timing
G, X, E = f'{KOUT}/timing41_agrl.jsonl', f'{WORK}/agrl_texts48.jsonl', f'{KOUT}/timing41_agrl_ext.jsonl'
if not done(G):
    for f in (G, X):
        if os.path.exists(f): os.rename(f, f + f'.discarded_{int(time.time())}')
    run(APY, [f'{OV}/v13_agrl_timing.py', '--repo', R, '--ckpt', CKPT, '--names', N48, '--out', G, '--texts', X, '--warmup', '1', '--qa', '3',
              '--openface', OFBIN, '--raw_tmp', f'{WORK}/agrl_raw', '--hours', f'{max(0.5, left() - 2.0):.2f}'], 'log41_agrl.txt', AENV)
print(subprocess.run(f'grep -E "checkpoint tensors|model ready|\\\\[QA" {KOUT}/log41_agrl.txt | tail -6', shell=True, capture_output=True, text=True).stdout)
if os.path.exists(X) and not done(E):
    if os.path.exists(E): os.remove(E)
    run(VPY, [f'{OV}/v11_timing_n.py', 'extract', '--texts', X, '--tp', '2', '--ns', '1', '--mapping', MAPPING, '--out', E], 'log41_agrl_ext.txt', VENV)
if done(G):
    K.sh(f'{sys.executable} {OV}/v13_summary.py --gen {G}' + (f' --ext {E}' if os.path.exists(E) else '') + f' --out {KOUT}/v29_agrl_report.md', check=False)
else:
    print('AffectGPT-RL timing not finished: see log41_agrl.txt'); print(open(f'{KOUT}/log41_agrl.txt').read()[-3000:])
K.snapshot(KOUT, 'v29_out.tar')""")

code("""# 2) CONSTRUCT on Qwen2.5-Omni-7B from the raw mp4, prompt matched to AffectGPT-RL (as notebook 35): N = 8, 16, greedy, prefill;
#    then extraction and the decision rule
g, e, texts = f'{KOUT}/timing41_gen_O7a.jsonl', f'{KOUT}/timing41_ext_O7a.jsonl', f'{WORK}/texts41_O7a.jsonl'
TM = f'{OV}/v11_timing_n.py'
if not (done(g) and os.path.exists(texts)):
    if os.path.exists(g): os.rename(g, g + f'.discarded_{int(time.time())}')
    run(VPY, [TM, 'gen', '--model', M7, '--family', 'qwen_omni', '--tp', '2', '--items', TITEMS, '--limit', str(CLIPS), '--ns', '8,16', '--batches', '1',
              '--prompt', 'agrl', '--max_new', '64', '--out', g, '--texts', texts, '--hours', f'{max(0.4, left() - 0.5):.2f}'], 'log41_gen.txt', VENV)
if done(g) and os.path.exists(texts) and not done(e):
    if os.path.exists(e): os.remove(e)
    run(VPY, [TM, 'extract', '--texts', texts, '--tp', '2', '--ns', '8,16', '--mapping', MAPPING, '--decoders', '1', '--out', e], 'log41_ext.txt', VENV)
if done(g) and done(e):
    K.sh(f'{sys.executable} {OV}/v18_cost_summary.py --run O7a:{g}:{e}:2 --out {KOUT}/v29_construct_report.md --json {KOUT}/v29_construct_report.json', check=False)
open(f'{KOUT}/v29_commit.md', 'w').write(f'commit {COMMIT}\\ncheckpoint {os.path.basename(CKPT)}\\nopenface {OFBIN}\\n')
K.snapshot(KOUT, 'v29_out.tar'); print('total', f'{(time.time() - T0) / 3600:.2f} h')
for f in ('v29_agrl_report.md', 'v29_construct_report.md'):
    if os.path.exists(f'{KOUT}/{f}'): print(open(f'{KOUT}/{f}').read())
print('ALL DONE' if done(G) and done(g) and done(e) else 'NOT DONE: attach this output as Input and run again')""")

md("Gửi lại `/kaggle/working/v29_out.tar` cho Claude.")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
