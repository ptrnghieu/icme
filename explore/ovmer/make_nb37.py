"""Builds notebook 37 (from make_nb36.py; probe 6 amendment A2): 16 answers of AffectGPT on all 532 OV-MERD+ clips.
Original note: Builds notebook 36: label-free diversity probe of AffectGPT and AffectGPT-RL inner crowds (16 answers on 48 OV-MERD+ clips) and the
single-answer reproduction of AffectGPT on all 532 clips. Usage: python make_nb36.py 36_v21_agpt_probe.ipynb"""
import json, sys
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Notebook 37: AffectGPT + CONSTRUCT trên đủ 532 clip OV-MERD+ (amendment A2 của thăm dò 6). Kaggle **GPU T4 ×2**, **Internet ON**, secret **HF_TOKEN**
Không cần gắn Input. Checkpoint AffectGPT MER-Caption+ (face) epoch 35 tải từ Hugging Face `MERChallenge/AffectGPT` (như lượt 2 của notebook 36).
16 câu trả lời mỗi clip bằng code suy luận chính thức (prompt `ovlabel`, top-p 0,9, temperature 1; seed = 1000 × chỉ số clip + chỉ số câu, nên câu
số 0 trùng cấu hình với lượt tái lập), rồi trích nhãn bằng extractor chính thức. Claude chấm (mô tả, phụ lục).

Dự kiến khoảng 3–3,5 giờ. Hết giờ thì gắn output làm Input và chạy lại (chạy tiếp theo clip). Output dẫn xuất từ MER: **để notebook private**.
Gửi Claude `v22_out.tar`.""")

code("""N, CLIPS, BUDGET_H = 16, 48, 10.3
MX = 'Qwen/Qwen2.5-7B-Instruct'
AGPT_REPO = 'MERChallenge/AffectGPT'
# amendment A1 (probe 6): the MER-Caption+ face checkpoint whose tensors all match the Stage-1 config (only epoch 35 is released for it);
# the emercoarse epoch-60 checkpoint left 2 projection tensors unloaded (410/412) and reproduced 53.74 instead of 62.52
AGPT_FILE = 'mercaptionplus_outputhybird_bestsetup_bestfusion_face_lz/mercaptionplus_outputhybird_bestsetup_bestfusion_face_lz_20250408184/checkpoint_000035_loss_0.716.pth'
CFG1 = 'train_configs/mercaptionplus_outputhybird_bestsetup_bestfusion_face_r1stage1.yaml'   # arch affectgpt (AffectGPT)
CFG2 = 'train_configs/mercaptionplus_outputhybird_bestsetup_bestfusion_face_r1stage2_mer25ov1000_continue60_g4_formatbeta00_ovlabel_numrestrict3.yaml'
KOUT, WORK = '/kaggle/working', '/tmp/v22'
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
for pat_ in ('v22_*.jsonl', 'labels_v22_*.jsonl', 'qa37.md'):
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
QA = f'{KOUT}/qa37.md'
if not os.path.exists(QA) or not open(QA).read().strip().endswith('PASS'):
    lines, oks = [f'commit {COMMIT}'], []
    for tag, ck, cfg in MODELS:
        tx = f'{WORK}/qa_{tag}.jsonl'
        if os.path.exists(tx): os.remove(tx)
        sample(f'qa_{tag}', ck, cfg, NQA, 2, tx, f'log37_qa_{tag}.txt', 0.5)
        log = open(f'{KOUT}/log37_qa_{tag}.txt').read()
        print('\\n'.join(l for l in log.splitlines() if 'checkpoint tensors' in l or 'model ready' in l or '[QA' in l))
        R_ = [json.loads(l) for l in open(tx)] if os.path.exists(tx) else []
        ok = len(R_) == 2 and all(len(r['samples']) == 2 and all(s.strip() for s in r['samples']) for r in R_) and 'checkpoint not applied' not in log
        lines.append(f'{tag}: clips {len(R_)}/2, answers non-empty {ok}'); oks.append(ok)
    lines.append('PASS' if all(oks) else 'FAIL'); open(QA, 'w').write('\\n'.join(lines) + '\\n')
print(open(QA).read()); QA_OK = open(QA).read().strip().endswith('PASS')
K.snapshot(KOUT, 'v22_out.tar')""")

code("""# 2) 16 answers on all clips, then extraction (resumable by clip)
tag, ck, cfg = MODELS[0]
tx, lb = f'{KOUT}/v22_texts_all16_{tag}.jsonl', f'{KOUT}/labels_v22_all16_{tag}.jsonl'
if QA_OK and nlines(tx) < nlines(NALL) and left() > 0.7:
    sample(f'all16_{tag}', ck, cfg, NALL, N, tx, f'log37_all16_{tag}.txt', max(0.3, left() - 0.6))
if QA_OK and os.path.exists(tx) and nlines(lb) < nlines(tx) and left() > 0.2:
    extract(tx, lb, f'log37_ext_{tag}.txt')
print(tag, '| answered clips', nlines(tx), '/', nlines(NALL), '| labelled', nlines(lb))
open(f'{KOUT}/v22_commit.md', 'w').write(f'commit {COMMIT}\\n{tag} {os.path.basename(ck)}\\n')
print('ALL DONE' if QA_OK and nlines(lb) == nlines(NALL) else 'NOT DONE: attach this output as Input and run again')
K.snapshot(KOUT, 'v22_out.tar'); print('total', f'{(time.time() - T0) / 3600:.2f} h')""")

md("Gửi lại `/kaggle/working/v22_out.tar` cho Claude.")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
