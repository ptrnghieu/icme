"""Builds notebook 35 (CONSTRUCT with the prompt matched to AffectGPT-RL: EW-F on OV-MERD+ and latency on the 48 timing clips).
Usage: python make_nb35.py 35_v19_agrl_prompt.ipynb"""
import json, sys
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Notebook 35: CONSTRUCT với prompt khớp AffectGPT-RL (câu trả lời ngắn). Kaggle **GPU T4 ×2**, **Internet ON**, secret **HF_TOKEN**
Đăng ký trước: `ideas/F1_prereg5_2026-12-12.md` (thí nghiệm mô tả, không có cổng quyết định). Notebook **không chấm điểm**.

Prompt: câu hỏi `ovlabel` của AffectGPT-RL ("Please recognize all possible emotional states of the character.") kèm phụ đề và dạng câu trả lời
AffectGPT-RL được huấn luyện ("The character's emotional state is ..."), `max_new = 64`. Hai backbone: **Qwen2.5-Omni-7B** và **MiniCPM-o-2.6** (2 T4, tensor parallel).
1. Cổng QA: input + smoke 6 clip mỗi backbone (câu trả lời tự kết thúc ≥ 95%, trung vị 3–48 token, ≥ 80% mẫu có nhãn). Không đạt thì notebook dừng.
2. Sinh 16 mẫu + greedy trên **532 clip OV-MERD+**, trích nhãn bằng extractor chính thức (Claude chấm EW-F sau).
3. Đo thời gian trên **48 clip** như notebook 34 (B = 1, N = 4, 8, 16, greedy, prefill, joint; trích nhãn và luật quyết định).

Dự kiến khoảng 3–4 giờ. Hết giờ thì gắn output làm Input và chạy lại (chạy tiếp theo clip). Output có câu trả lời và nhãn dẫn xuất từ MER: **để notebook private**.
Gửi Claude file `v19_out.tar`.""")

code("""CLIPS, NS, SMOKE, BUDGET_H, MAX_NEW = 48, '4,8,16', 6, 10.3, 64
M7, MC, MX = 'Qwen/Qwen2.5-Omni-7B', 'openbmb/MiniCPM-o-2_6', 'Qwen/Qwen2.5-7B-Instruct'
MC_REV = 'cf0b69a6118cd3b2c90bb37f3f4366e2fba802ab'
KOUT, WORK = '/kaggle/working', '/tmp/v19'
import os, sys, time, json, glob, random, subprocess
T0 = time.time(); os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {WORK}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {WORK}/icme', shell=True, check=True)
COMMIT = subprocess.run(f'git -C {WORK}/icme log -1 --format=%h_%cd', shell=True, capture_output=True, text=True).stdout.strip(); print('code commit:', COMMIT)
OV = f'{WORK}/icme/explore/ovmer'; sys.path.insert(0, OV)
import kaggle_t1 as K
os.environ['HF_HOME'] = f'{WORK}/hf'
print(K.setup(WORK)); K.secrets()
left = lambda: BUDGET_H - (time.time() - T0) / 3600
RUNS = [('O7a', M7, 'qwen_omni'), ('MCa', MC, 'minicpmo')]   # 'a' = AffectGPT-matched prompt""")

code("""# data (OV-MERD+; labels go to the items file for Claude's scorer, never read here), models, earlier outputs of this notebook
from huggingface_hub import snapshot_download
ITEMS = K.prepare(WORK, models=(M7, MX), sets='OV-MERD+')
snapshot_download(MC, revision=MC_REV)
items = [json.loads(l) for l in open(ITEMS)]
K.sh(f'cp {ITEMS} {KOUT}/items_v19.jsonl')
pick = sorted(random.Random(0).sample(range(len(items)), CLIPS))      # the same 48 clips as notebooks 30, 31 and 34
TITEMS = f'{WORK}/items_timing.jsonl'
with open(TITEMS, 'w') as f:
    for i in pick: f.write(json.dumps(items[i]) + '\\n')
MAPPING = f'{WORK}/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz'; assert os.path.exists(MAPPING), MAPPING
for pat in ('desc_*_v19.jsonl', 'labels_*_v19.jsonl', 'qa35.md', 'smoke35_*.jsonl', 'timing35_*.jsonl', 'retry35_*.done'):
    K.restore(KOUT, pat)
print('OV-MERD+ items', len(items), '| timing clips', len(pick))""")

code("""# vLLM 0.34 venv (as notebooks 24-34) + torchaudio matching its torch (MiniCPM-o's processor), input check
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
    r = subprocess.run([VPY, f'{OV}/n3_qa_inputs.py', '--items', ITEMS, '--n', '1'], capture_output=True, text=True, env=VENV_ENV)
    print(reader, 'rc', r.returncode, '|', r.stdout.strip()[-300:], '|', r.stderr.strip()[-600:] if r.returncode else '')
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

def keys_in(path, ok_only=True):
    return {json.loads(l)['key'] for l in open(path) if (json.loads(l).get('ok') or not ok_only)} if os.path.exists(path) else set()
def done(path):
    return os.path.exists(path) and any(json.loads(l).get('kind') == 'done' for l in open(path))
G1, TM, LONG_LEN = f'{OV}/v1_vllm_omni.py', f'{OV}/v11_timing_n.py', 24576
def gen_cmd(model, fam, items_path, out, extra=''):
    return (f'{VPY} {G1} --model {model} --family {fam} --modalities avt --tp 2 --items {items_path} --out {out} '
            f'--prompt agrl --max_new {MAX_NEW} --cfg S2 {extra}')
def ext_cmd(descs, out, extra=''):
    return f'{VPY} {OV}/t1_extract.py --descs {descs} --out {out} --engine vllm --tp 2 --mode official {extra}'""")

code("""# QA gate (prereg 5 section 3): input content of the first SMOKE clips, then a smoke run per backbone
QA = f'{KOUT}/qa35.md'
if os.path.exists(QA) and not open(QA).read().strip().endswith('PASS'):
    os.rename(QA, QA.replace('.md', f'_fail_{int(time.time())}.md'))
if not os.path.exists(QA):
    S = f'{WORK}/items_smoke.jsonl'
    with open(S, 'w') as f:
        for it in items[:SMOKE]: f.write(json.dumps(it) + '\\n')
    qi = subprocess.run([VPY, f'{OV}/n3_qa_inputs.py', '--items', S, '--n', str(SMOKE)], capture_output=True, text=True, env=VENV_ENV)
    print(qi.stdout, qi.stderr[-800:] if qi.returncode else '')
    lines, oks = [f'commit {COMMIT}', qi.stdout.strip()], ['INPUT QA PASS' in qi.stdout]
    for tag, model, fam in RUNS:
        sd, sl = f'{KOUT}/smoke35_{tag}_desc.jsonl', f'{KOUT}/smoke35_{tag}_labels.jsonl'
        run('0,1', gen_cmd(model, fam, S, sd), 'log35_smoke.txt', 60)
        if os.path.exists(sd):
            run('0,1', ext_cmd(sd, sl), 'log35_smoke.txt', 60)
            q = subprocess.run([sys.executable, f'{OV}/v15_smoke_qa.py', '--descs', sd, '--labels', sl, '--n_clips', str(SMOKE), '--examples', '3',
                                '--name', tag, '--min_tok', '3', '--max_tok', '48'], capture_output=True, text=True)
            print(q.stdout)                   # answers shown here are MER-derived: keep the notebook private
            first = q.stdout.splitlines()[0] if q.stdout else f'smoke {tag}: no output'
            lines.append(first); oks.append(first.endswith('PASS'))
        else:
            lines.append(f'smoke {tag}: no answer file'); oks.append(False)
    lines.append('PASS' if all(oks) else 'FAIL')
    open(QA, 'w').write('\\n'.join(lines) + '\\n')
print(open(QA).read())
QA_OK = open(QA).read().strip().endswith('PASS')
K.snapshot(KOUT, 'v19_out.tar')""")

code("""# EW-F run: 16 samples + greedy on all 532 clips, then extraction; resumable by clip; one retry at LONG_LEN for failed clips
DONE = {}
for tag, model, fam in RUNS:
    D, L, mark = f'{KOUT}/desc_{tag}_v19.jsonl', f'{KOUT}/labels_{tag}_v19.jsonl', f'{KOUT}/retry35_{tag}.done'
    if QA_OK:
        if len(keys_in(D, False)) < len(items) and left() > 1.0:
            run('0,1', gen_cmd(model, fam, ITEMS, D, f'--hours {max(0.3, left() - 1.5):.2f}'), f'log35_gen_{tag}.txt')
        if len(keys_in(D, False)) == len(items) and not os.path.exists(mark) and left() > 0.5:
            failed = keys_in(D, False) - keys_in(D)
            if failed:
                RI = f'{WORK}/items_retry_{tag}.jsonl'
                with open(RI, 'w') as f:
                    for it in items:
                        if it['key'] in failed: f.write(json.dumps(it) + '\\n')
                run('0,1', gen_cmd(model, fam, RI, D, f'--max_model_len {LONG_LEN} --batch 1'), f'log35_retry_{tag}.txt', 60)
            open(mark, 'w').write(f'retried {len(failed)}, still failing {len(failed - keys_in(D))}\\n')
        if os.path.exists(D) and len(keys_in(L)) < len(keys_in(D)) and left() > 0.4:
            run('0,1', ext_cmd(D, L, f'--hours {left() - 0.3:.2f}'), f'log35_extract_{tag}.txt', 120)
    DONE[tag] = len(keys_in(D, False)) == len(items) and os.path.exists(mark) and len(keys_in(L)) == len(keys_in(D))
    print(tag, '| answers', len(keys_in(D)), '| labels', len(keys_in(L)), '| attempted', len(keys_in(D, False)), '/', len(items), '| done', DONE[tag])
    K.snapshot(KOUT, 'v19_out.tar')
if not QA_OK: print('QA gate FAILED: send v19_out.tar to Claude')""")

code("""# latency on the 48 timing clips (as notebook 34): generation (B = 1, joint) then extraction and decision rules
for tag, model, fam in RUNS:
    g, e, texts = f'{KOUT}/timing35_gen_{tag}.jsonl', f'{KOUT}/timing35_ext_{tag}.jsonl', f'{WORK}/texts35_{tag}.jsonl'
    if not QA_OK or (done(g) and done(e)): continue
    if not (done(g) and os.path.exists(texts)):
        if os.path.exists(g): os.rename(g, g.replace('.jsonl', f'_discarded_{int(time.time())}.jsonl.old'))
        if left() < 0.8: print('not enough time for timing', tag); break
        run('0,1', f'{VPY} {TM} gen --model {model} --family {fam} --tp 2 --items {TITEMS} --limit {CLIPS} --ns {NS} --batches 1 --joint 1 '
                   f'--prompt agrl --max_new {MAX_NEW} --out {g} --texts {texts} --hours {max(0.4, left() - 0.5):.2f}', f'log35_tgen_{tag}.txt')
    if done(g) and os.path.exists(texts) and left() > 0.3:
        if os.path.exists(e): os.remove(e)
        run('0,1', f'{VPY} {TM} extract --texts {texts} --tp 2 --ns {NS} --mapping {MAPPING} --decoders 1 --out {e}', f'log35_text_{tag}.txt')
    K.snapshot(KOUT, 'v19_out.tar')""")

code("""# label-free summary and the archive to send back
args = [a for tag, _, _ in RUNS for a in ['--run', f"{tag}:{KOUT}/timing35_gen_{tag}.jsonl:{KOUT}/timing35_ext_{tag}.jsonl:2"]
        if done(f'{KOUT}/timing35_gen_{tag}.jsonl') and done(f'{KOUT}/timing35_ext_{tag}.jsonl')]
if args:
    K.sh(f'{sys.executable} {OV}/v18_cost_summary.py ' + ' '.join(args) + f' --out {KOUT}/v19_cost_report.md --json {KOUT}/v19_cost_report.json')
F = [p for tag, _, _ in RUNS for p in (f'{KOUT}/desc_{tag}_v19.jsonl', f'{KOUT}/labels_{tag}_v19.jsonl') if os.path.exists(p)]
if F: subprocess.run([sys.executable, f'{OV}/v2_qa.py', 'files', '--files', ','.join(F), '--examples', '0'], check=False)
open(f'{KOUT}/v19_commit.md', 'w').write(f'commit {COMMIT}\\n')
timing = {t: done(f'{KOUT}/timing35_gen_{t}.jsonl') and done(f'{KOUT}/timing35_ext_{t}.jsonl') for t, _, _ in RUNS}
print('EW-F runs', DONE, '| timing', timing)
print('ALL DONE' if QA_OK and all(DONE.values()) and all(timing.values()) else 'NOT DONE: attach this output as Input and run again')
K.snapshot(KOUT, 'v19_out.tar'); print('total', f'{(time.time() - T0) / 3600:.2f} h')""")

md("Gửi lại `/kaggle/working/v19_out.tar` cho Claude.")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
