"""Builds notebook 36: label-free diversity probe of AffectGPT and AffectGPT-RL inner crowds (16 answers on 48 OV-MERD+ clips) and the
single-answer reproduction of AffectGPT on all 532 clips. Usage: python make_nb36.py 36_v21_agpt_probe.ipynb"""
import json, sys
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Notebook 36: đám đông của AffectGPT và AffectGPT-RL (thăm dò, không đọc nhãn). Kaggle **GPU T4 ×2**, **Internet ON**, secret **HF_TOKEN**
**Lượt 2 (amendment A1):** chỉ chạy lại AffectGPT với checkpoint MER-Caption+ (face) epoch 35 trên Hugging Face `MERChallenge/AffectGPT`
(khớp đủ 412/412 tensor với config Stage-1). Không cần gắn Input. AffectGPT-RL đã xong ở lượt 1.

Cả hai model chạy bằng code suy luận chính thức của bản phát hành AffectGPT-RL (như notebook 31: float16, LLM chia 2 GPU), cùng prompt
`ovlabel` và cùng cách lấy mẫu chính thức (top-p 0,9, temperature 1); mỗi câu trả lời là một lần gọi chính thức.
1. **Cổng QA:** 2 clip × 2 câu trả lời mỗi model, in ra để Claude đọc.
2. **Thăm dò:** 16 câu trả lời trên 48 clip OV-MERD+ (cùng 48 clip như notebook 30–35) mỗi model, trích nhãn bằng extractor chính thức, rồi
   đo độ đa dạng **không dùng nhãn tham chiếu** (`v21_probe_stats.py`).
3. **Tái lập AffectGPT:** một câu trả lời trên đủ 532 clip, trích nhãn (Claude chấm EW-F, đối chiếu 62,52 đã công bố).

Dự kiến khoảng 2–3 giờ. Output có câu trả lời và nhãn dẫn xuất từ MER: **để notebook private**. Gửi Claude `v21_out.tar`.""")

code("""N, CLIPS, BUDGET_H = 16, 48, 10.3
MX = 'Qwen/Qwen2.5-7B-Instruct'
AGPT_REPO = 'MERChallenge/AffectGPT'
# amendment A1 (probe 6): the MER-Caption+ face checkpoint whose tensors all match the Stage-1 config (only epoch 35 is released for it);
# the emercoarse epoch-60 checkpoint left 2 projection tensors unloaded (410/412) and reproduced 53.74 instead of 62.52
AGPT_FILE = 'mercaptionplus_outputhybird_bestsetup_bestfusion_face_lz/mercaptionplus_outputhybird_bestsetup_bestfusion_face_lz_20250408184/checkpoint_000035_loss_0.716.pth'
CFG1 = 'train_configs/mercaptionplus_outputhybird_bestsetup_bestfusion_face_r1stage1.yaml'   # arch affectgpt (AffectGPT)
CFG2 = 'train_configs/mercaptionplus_outputhybird_bestsetup_bestfusion_face_r1stage2_mer25ov1000_continue60_g4_formatbeta00_ovlabel_numrestrict3.yaml'
KOUT, WORK = '/kaggle/working', '/tmp/v21'
import os, sys, time, json, glob, random, subprocess
T0 = time.time(); os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {WORK}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {WORK}/icme', shell=True, check=True)
COMMIT = subprocess.run(f'git -C {WORK}/icme log -1 --format=%h_%cd', shell=True, capture_output=True, text=True).stdout.strip(); print('code commit:', COMMIT)
OV = f'{WORK}/icme/explore/ovmer'; sys.path.insert(0, OV)
import kaggle_t1 as K
os.environ['HF_HOME'] = f'{WORK}/hf'
print(K.setup(WORK)); K.secrets()
left = lambda: BUDGET_H - (time.time() - T0) / 3600
from huggingface_hub import hf_hub_download
CK1 = hf_hub_download(AGPT_REPO, AGPT_FILE)
MODELS = [('AGPT35', CK1, CFG1)]   # AffectGPT-RL was probed in the first run (2.1% novel clips, below the 10% threshold)
print({m: os.path.basename(c) for m, c, _ in MODELS})
K.sh('nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv')""")

code("""# OV-MERD+ media (labels are not read here), encoders of the release, faces and audio (as notebook 31); the 48 clips of notebooks 30-35
ITEMS = K.prepare(WORK, models=(MX,), sets='OV-MERD+')
items = [json.loads(l) for l in open(ITEMS)]
pick = sorted(random.Random(0).sample(range(len(items)), CLIPS))
name = lambda it: os.path.splitext(os.path.basename(it['video']))[0]
N48, NALL, NQA = f'{WORK}/names48.txt', f'{WORK}/names_all.txt', f'{WORK}/names_qa.txt'
open(N48, 'w').write('\\n'.join(name(items[i]) for i in pick) + '\\n')
open(NALL, 'w').write('\\n'.join(name(it) for it in items) + '\\n')
R = f'{WORK}/affectgpt/AffectGPT-RL'
assert os.path.isdir(R), R
from huggingface_hub import snapshot_download
pat = ['*.json', '*.txt', '*.model', '*.safetensors', 'merges.txt', 'vocab*']
os.makedirs(f'{R}/models', exist_ok=True)
for rid, d, extra in (('openai/clip-vit-large-patch14', 'clip-vit-large-patch14', []), ('TencentGameMate/chinese-hubert-large', 'chinese-hubert-large', ['*.bin']),
                      ('google-bert/bert-base-uncased', 'bert-base-uncased', []), (MX, 'Qwen2.5-7B-Instruct', [])):
    p = snapshot_download(rid, allow_patterns=pat + extra)
    if not os.path.exists(f'{R}/models/{d}'): os.symlink(p, f'{R}/models/{d}')
K.sh(f'{sys.executable} {OV}/v13_agrl_prepare.py --items {ITEMS} --names {NALL} --root {R}/dataset')
ready = set(open(f'{R}/dataset/ready_names.txt').read().split())
for f in (N48, NALL):
    keep = [n for n in open(f).read().split() if n in ready]
    print(os.path.basename(f), 'ready', len(keep)); open(f, 'w').write('\\n'.join(keep) + '\\n')
open(NQA, 'w').write('\\n'.join(open(N48).read().split()[:2]) + '\\n')
for pat_ in ('v21_*AGPT35*.jsonl', 'labels_v21_*AGPT35*.jsonl'):
    K.restore(KOUT, pat_)""")

code("""# venvs as notebook 31: the authors' versions (Python 3.10) for the models; vLLM 0.34 for the extraction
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
MAPPING = f'{R}/emotion_wheel/wheel_mapping.npz'
SAMP = f'{OV}/v21_agpt_sample.py'

def run(py, args, log, env, every=300):
    p = subprocess.Popen([py] + args, env=env, stdout=open(f'{KOUT}/{log}', 'a'), stderr=subprocess.STDOUT)
    while p.poll() is None:
        time.sleep(every)
        tail = [l for l in open(f'{KOUT}/{log}').read().splitlines() if l.strip()][-1:]
        print(f'{(time.time() - T0) / 60:.0f} min | {log} | {tail[0][-160:] if tail else ""}', flush=True)
    print(log, 'rc', p.returncode, f'| {(time.time() - T0) / 60:.0f} min'); return p.returncode

def nlines(p):
    return sum(1 for _ in open(p)) if os.path.exists(p) else 0

def sample(tag, ck, cfg, names, n, texts, log, hours):
    return run(APY, [SAMP, '--repo', R, '--ckpt', ck, '--cfg', cfg, '--names', names, '--n', str(n), '--out', f'{WORK}/t_{tag}.jsonl',
                     '--texts', texts, '--qa', '3', '--hours', f'{hours:.2f}'], log, AENV)

def extract(texts, labels, log):
    return run(VPY, [f'{OV}/t1_extract.py', '--descs', texts, '--out', labels, '--engine', 'vllm', '--tp', '2', '--mode', 'official'], log, VENV, 120)""")

code("""# 1) QA gate: 2 clips x 2 answers per model; checkpoint must be applied; answers printed for Claude (notebook stays private)
QA = f'{KOUT}/qa36b.md'
if not os.path.exists(QA) or not open(QA).read().strip().endswith('PASS'):
    lines, oks = [f'commit {COMMIT}'], []
    for tag, ck, cfg in MODELS:
        tx = f'{WORK}/qa_{tag}.jsonl'
        if os.path.exists(tx): os.remove(tx)
        sample(f'qa_{tag}', ck, cfg, NQA, 2, tx, f'log36_qa_{tag}.txt', 0.5)
        log = open(f'{KOUT}/log36_qa_{tag}.txt').read()
        print('\\n'.join(l for l in log.splitlines() if 'checkpoint tensors' in l or 'model ready' in l or '[QA' in l))
        R_ = [json.loads(l) for l in open(tx)] if os.path.exists(tx) else []
        ok = len(R_) == 2 and all(len(r['samples']) == 2 and all(s.strip() for s in r['samples']) for r in R_) and 'checkpoint not applied' not in log
        lines.append(f'{tag}: clips {len(R_)}/2, answers non-empty {ok}'); oks.append(ok)
    lines.append('PASS' if all(oks) else 'FAIL'); open(QA, 'w').write('\\n'.join(lines) + '\\n')
print(open(QA).read()); QA_OK = open(QA).read().strip().endswith('PASS')
K.snapshot(KOUT, 'v21_out.tar')""")

code("""# 2) probe: 16 answers on the 48 clips per model, extraction, label-free diversity statistics
for tag, ck, cfg in MODELS:
    tx, lb = f'{KOUT}/v21_texts48_{tag}.jsonl', f'{KOUT}/labels_v21_48_{tag}.jsonl'
    if QA_OK and nlines(tx) < nlines(N48) and left() > 1.0:
        sample(f'p_{tag}', ck, cfg, N48, N, tx, f'log36_probe_{tag}.txt', max(0.3, min(3.0, left() - 1.0)))
    if QA_OK and os.path.exists(tx) and nlines(lb) < nlines(tx) and left() > 0.3:
        extract(tx, lb, f'log36_ext48_{tag}.txt')
    print(tag, '| answered clips', nlines(tx), '/', nlines(N48), '| labelled', nlines(lb))
    K.snapshot(KOUT, 'v21_out.tar')
runs = [a for tag, _, _ in MODELS for a in ['--run', f'{tag}:{KOUT}/labels_v21_48_{tag}.jsonl'] if nlines(f'{KOUT}/labels_v21_48_{tag}.jsonl') == nlines(N48)]
if runs:
    K.sh(f'{sys.executable} {OV}/v21_probe_stats.py --mapping {MAPPING} --n {N} ' + ' '.join(runs) + f' --out {KOUT}/v21_probe.md')""")

code("""# 3) AffectGPT single-answer reproduction on all clips (Claude scores EW-F against the published 62.52)
tx, lb = f'{KOUT}/v21_texts_all_AGPT35.jsonl', f'{KOUT}/labels_v21_all_AGPT35.jsonl'
if QA_OK and nlines(tx) < nlines(NALL) and left() > 0.6:
    sample('all_AGPT35', CK1, CFG1, NALL, 1, tx, 'log36_all_AGPT35.txt', max(0.3, left() - 0.5))
if QA_OK and os.path.exists(tx) and nlines(lb) < nlines(tx) and left() > 0.2:
    extract(tx, lb, 'log36_extall_AGPT35.txt')
print('AffectGPT all clips | answered', nlines(tx), '/', nlines(NALL), '| labelled', nlines(lb))
open(f'{KOUT}/v21_commit.md', 'w').write(f'commit {COMMIT}\\n' + '\\n'.join(f'{t} {os.path.basename(c)}' for t, c, _ in MODELS) + '\\n')
done = QA_OK and all(nlines(f'{KOUT}/labels_v21_48_{t}.jsonl') == nlines(N48) for t, _, _ in MODELS) and nlines(lb) == nlines(NALL)
print('ALL DONE' if done else 'NOT DONE: attach this output as Input and run again')
K.snapshot(KOUT, 'v21_out.tar'); print('total', f'{(time.time() - T0) / 3600:.2f} h')
if os.path.exists(f'{KOUT}/v21_probe.md'): print(open(f'{KOUT}/v21_probe.md').read())""")

md("Gửi lại `/kaggle/working/v21_out.tar` cho Claude.")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
