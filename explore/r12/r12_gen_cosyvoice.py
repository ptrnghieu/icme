"""R12-H exploratory generation (process v5, exploratory): CosyVoice2-0.5B instruct2 on the 12 CREMA-D sentences x 6 emotions x
voice prompts (neutral CREMA-D utterances of held-out actors). Resumable; writes 16 kHz wav + manifest.
Usage: python r12_gen_cosyvoice.py COSYVOICE_REPO MODEL_DIR CREMAD_WAV_DIR OUT_DIR [--voices 1001,1002,...] [--limit N] [--sentences ...]"""
import sys, os, json, argparse, time
ap = argparse.ArgumentParser()
ap.add_argument('repo'); ap.add_argument('model'); ap.add_argument('cremad'); ap.add_argument('out')
ap.add_argument('--voices', default='1001,1002,1003,1004,1005,1006,1007,1008'); ap.add_argument('--limit', type=int, default=0)
ap.add_argument('--sentences', default='IEO,TIE,IOM,IWW,TAI,MTI,IWL,ITH,DFA,ITS,TSI,WSI')
a = ap.parse_args()
sys.path.insert(0, a.repo); sys.path.insert(0, os.path.join(a.repo, 'third_party/Matcha-TTS'))
import torch, torchaudio
from cosyvoice.cli.cosyvoice import CosyVoice2
TEXT = {'IEO': "It's eleven o'clock.", 'TIE': "That is exactly what happened.", 'IOM': "I'm on my way to the meeting.",
        'IWW': "I wonder what this is about.", 'TAI': "The airplane is almost full.", 'MTI': "Maybe tomorrow it will be cold.",
        'IWL': "I would like a new alarm clock.", 'ITH': "I think I have a doctor's appointment.", 'DFA': "Don't forget a jacket.",
        'ITS': "I think I've seen this before.", 'TSI': "The surface is slick.", 'WSI': "We'll stop in a couple of minutes."}
EMO = {'NEU': '平静', 'HAP': '开心', 'SAD': '伤心', 'ANG': '生气', 'FEA': '害怕', 'DIS': '厌恶'}
INSTR = "You are a helpful assistant. 请用{}的语气说这句话。<|endofprompt|>"
os.makedirs(a.out, exist_ok=True); man = os.path.join(a.out, 'manifest.jsonl')
done = {json.loads(l)['file'] for l in open(man)} if os.path.exists(man) else set()
torch.set_num_threads(os.cpu_count())
cv = CosyVoice2(a.model, load_jit=False, load_trt=False, fp16=False)
jobs = [(v, s, e) for v in a.voices.split(',') for s in a.sentences.split(',') for e in EMO]
if a.limit: jobs = jobs[:a.limit]
t0 = time.time()
with open(man, 'a') as f:
    for i, (v, s, e) in enumerate(jobs):
        fn = f"cv2_{v}_{s}_{e}.wav"
        if fn in done: continue
        # voice prompt = the actor's NEUTRAL take of a DIFFERENT sentence (DFA, or IEO when the target is DFA), so the model
        # cannot copy the human prosody of the target sentence
        prompt = os.path.join(a.cremad, f"{v}_{'IEO' if s == 'DFA' else 'DFA'}_NEU_XX.wav")
        assert os.path.exists(prompt), prompt
        wav = torch.cat([o['tts_speech'] for o in cv.inference_instruct2(TEXT[s], INSTR.format(EMO[e]), prompt, stream=False)], dim=1)
        assert torch.isfinite(wav).all() and wav.abs().max() > 1e-3, f"silent/non-finite output {fn}"
        wav16 = torchaudio.functional.resample(wav, cv.sample_rate, 16000)
        torchaudio.save(os.path.join(a.out, fn), wav16, 16000)
        f.write(json.dumps({'file': fn, 'voice': v, 'sent': s, 'emo': e, 'dur': round(wav16.shape[1] / 16000, 3), 'prompt': os.path.basename(prompt)}) + "\n"); f.flush()
        if i % 20 == 0: print(i, '/', len(jobs), f'{time.time() - t0:.0f}s', flush=True)
print('done', f'{time.time() - t0:.0f}s')
