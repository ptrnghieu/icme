"""R12-H exploratory: utterance-level features for human CREMA-D and synthetic speech.
Prosody (8): F0 median and interquartile range (p75-p25) in semitones re 100 Hz, voiced fraction, RMS dB mean and std (after peak
normalisation), articulation rate (words / trimmed duration), HNR mean, spectral centroid median.
Embedding: WavLM-base-plus, mean-pooled hidden states of layer 6 (and layer 12), 768-d each.
Usage: python r12_features.py WAV_DIR OUT_NPZ [--manifest MANIFEST.jsonl (synthetic) | --cremad (human)] [--limit N]"""
import sys, os, json, argparse, re, numpy as np, librosa, parselmouth, torch
from transformers import AutoFeatureExtractor, WavLMModel
ap = argparse.ArgumentParser(); ap.add_argument('wavdir'); ap.add_argument('out')
ap.add_argument('--manifest'); ap.add_argument('--cremad', action='store_true'); ap.add_argument('--limit', type=int, default=0)
a = ap.parse_args()
WORDS = {'IEO': 3, 'TIE': 5, 'IOM': 7, 'IWW': 6, 'TAI': 5, 'MTI': 6, 'IWL': 7, 'ITH': 7, 'DFA': 4, 'ITS': 6, 'TSI': 4, 'WSI': 7}
rows = []
if a.manifest:
    for l in open(a.manifest):
        j = json.loads(l); rows.append(dict(file=j['file'], spk='syn' + j['voice'], sent=j['sent'], emo=j['emo'], lvl='XX'))
else:
    for f in sorted(os.listdir(a.wavdir)):
        m = re.match(r'(\d{4})_([A-Z]{3})_([A-Z]{3})_([A-Z]{2})\.wav$', f)
        if m: rows.append(dict(file=f, spk=m.group(1), sent=m.group(2), emo=m.group(3), lvl=m.group(4)))
if a.limit: rows = rows[:a.limit]
torch.set_num_threads(os.cpu_count())
fe = AutoFeatureExtractor.from_pretrained('microsoft/wavlm-base-plus'); wm = WavLMModel.from_pretrained('microsoft/wavlm-base-plus').eval()
P, E6, E12, keep = [], [], [], []
for i, r in enumerate(rows):
    y, sr = librosa.load(os.path.join(a.wavdir, r['file']), sr=16000)
    if len(y) < 1600 or not np.isfinite(y).all() or np.abs(y).max() < 1e-4:
        print('skip', r['file']); continue
    y = y / np.abs(y).max() * 0.9                       # peak normalisation (synthetic output is ~10 dB louder)
    yt, _ = librosa.effects.trim(y, top_db=35)
    snd = parselmouth.Sound(y, sampling_frequency=16000)
    f0 = snd.to_pitch(time_step=0.01, pitch_floor=60, pitch_ceiling=500).selected_array['frequency']
    v = f0[f0 > 0]; st = 12 * np.log2(v / 100.0) if len(v) else np.array([0.0])
    rms = librosa.feature.rms(y=yt)[0]; db = 20 * np.log10(rms + 1e-6)
    hnr = snd.to_harmonicity(time_step=0.01, minimum_pitch=60).values; hnr = hnr[hnr > -100]
    cen = librosa.feature.spectral_centroid(y=yt, sr=16000)[0]
    P.append([np.median(st), np.percentile(st, 75) - np.percentile(st, 25), len(v) / max(1, len(f0)), db.mean(), db.std(),
              WORDS[r['sent']] / (len(yt) / 16000), hnr.mean() if len(hnr) else 0.0, np.median(cen)])
    with torch.no_grad():
        h = wm(**fe(yt, sampling_rate=16000, return_tensors='pt'), output_hidden_states=True).hidden_states
    E6.append(h[6][0].mean(0).numpy()); E12.append(h[12][0].mean(0).numpy()); keep.append(r)
    if i % 200 == 0: print(i, len(rows), flush=True)
P = np.array(P, dtype=np.float32); assert np.isfinite(P).all()
np.savez_compressed(a.out, P=P, E6=np.array(E6, np.float32), E12=np.array(E12, np.float32),
                    spk=[r['spk'] for r in keep], sent=[r['sent'] for r in keep], emo=[r['emo'] for r in keep], lvl=[r['lvl'] for r in keep],
                    fname=[r['file'] for r in keep])
print('saved', a.out, len(keep))
