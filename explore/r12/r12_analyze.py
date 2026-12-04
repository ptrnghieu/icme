"""R12-H exploratory analysis (process v5; not pre-registered; not a paper result).
Question: across speakers, is the expression of each emotion by an LLM-based TTS less varied than across human actors?
Design: same 11 CREMA-D sentences (IEO excluded: it has intensity levels), 6 emotions, 8 speakers per side.
  synthetic: 8 TTS voices (prompted by 8 CREMA-D actors' neutral takes); human: random 8-actor subsets (4 M / 4 F) drawn
  from the other 83 actors.
Features are z-scored within speaker (each speaker's 66 utterances), which removes voice/loudness baselines.
D(e) = mean over sentences of the mean pairwise distance among the 8 speakers' utterances of emotion e.
Usage: python -I r12_analyze.py human_feats.npz syn_feats.npz demographics.csv REPORT.md [--B 500]"""
import sys, csv, json, itertools, numpy as np
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler
H, S, DEM, REP = sys.argv[1:5]; B = int(sys.argv[sys.argv.index('--B') + 1]) if '--B' in sys.argv else 500
PROMPT = {'1001', '1005', '1011', '1014', '1002', '1003', '1004', '1006'}
EMO = ['NEU', 'HAP', 'SAD', 'ANG', 'FEA', 'DIS']
sex = {r['ActorID']: r['Sex'] for r in csv.DictReader(open(DEM))}
def load(p, human):
    d = np.load(p, allow_pickle=True)
    keep = np.array([s != 'IEO' and (l == 'XX') and (not human or k not in PROMPT) for k, s, l in zip(d['spk'], d['sent'], d['lvl'])])
    return {k: d[k][keep] for k in ('P', 'E6', 'E12', 'spk', 'sent', 'emo')}
h, s = load(H, True), load(S, False)
def spk_norm(X, spk):
    X = X.astype(np.float64).copy()
    for k in np.unique(spk):
        m = spk == k; mu, sd = X[m].mean(0), X[m].std(0) + 1e-6; X[m] = (X[m] - mu) / sd
    return X
spaces = {}
for name, key, ncomp in [('prosody', 'P', None), ('wavlm_l6', 'E6', 32), ('wavlm_l12', 'E12', 32)]:
    Xh, Xs = spk_norm(h[key], h['spk']), spk_norm(s[key], s['spk'])
    if ncomp:  # PCA fitted on human only (not whitened: keeps variance ordering)
        pca = PCA(ncomp, whiten=False, random_state=0).fit(Xh); Xh, Xs = pca.transform(Xh), pca.transform(Xs)
    spaces[name] = (Xh, Xs)
def index(d):
    return {(k, se, e): i for i, (k, se, e) in enumerate(zip(d['spk'], d['sent'], d['emo']))}
ih, is_ = index(h), index(s)
sents = sorted(set(s['sent']))
syn_spk = sorted(set(s['spk']))
males = sorted({k for k in set(h['spk']) if sex.get(k) == 'Male'}); females = sorted({k for k in set(h['spk']) if sex.get(k) == 'Female'})
def D(X, idx, spks, e):
    vals = []
    for se in sents:
        rows = [idx[(k, se, e)] for k in spks if (k, se, e) in idx]
        if len(rows) < 4: continue
        Z = X[rows]; dd = [np.linalg.norm(Z[i] - Z[j]) for i, j in itertools.combinations(range(len(Z)), 2)]
        vals.append(np.mean(dd))
    return np.mean(vals) if vals else np.nan
rng = np.random.default_rng(0)
subsets = [list(rng.choice(males, 4, replace=False)) + list(rng.choice(females, 4, replace=False)) for _ in range(B)]
L = ["# R12-H exploratory report: within-emotion expressive spread, CosyVoice2 vs human (CREMA-D)", "",
     "Exploratory (process v5): not pre-registered; not a paper result.", "",
     f"Human actors available: {len(set(h['spk']))} ({len(males)} M / {len(females)} F; 8 prompt actors excluded); synthetic voices: {len(syn_spk)}; "
     f"sentences: {len(sents)}; human 8-actor subsets: {B}.", ""]
summary = {}
for name, (Xh, Xs) in spaces.items():
    L += [f"## Space: {name}", "", "| emotion | D synthetic | D human (mean) | human 2.5–97.5% | ratio syn/hum | share of human subsets below synthetic |", "|---|---|---|---|---|---|"]
    rat = []
    for e in EMO:
        ds = D(Xs, is_, syn_spk, e); dh = np.array([D(Xh, ih, sub, e) for sub in subsets])
        r = ds / np.nanmean(dh); rat.append(r) if e != 'NEU' else None
        L.append(f"| {e} | {ds:.3f} | {np.nanmean(dh):.3f} | [{np.nanpercentile(dh, 2.5):.3f}; {np.nanpercentile(dh, 97.5):.3f}] | {r:.2f} | {np.mean(dh < ds):.3f} |")
    summary[name] = float(np.mean(rat)); L += ["", f"Mean ratio over the 5 non-neutral emotions: {np.mean(rat):.2f}", ""]
# recognisability: classifier trained on human (speaker-normalised prosody + wavlm_l6), tested on synthetic
Xh = np.hstack([spaces['prosody'][0], spaces['wavlm_l6'][0]]); Xs = np.hstack([spaces['prosody'][1], spaces['wavlm_l6'][1]])
yh, ys = np.array(h['emo']), np.array(s['emo']); gh = np.array(h['spk'])
accs = []
for tr, te in GroupKFold(5).split(Xh, yh, gh):
    sc = StandardScaler().fit(Xh[tr]); clf = LogisticRegression(max_iter=3000, C=0.5).fit(sc.transform(Xh[tr]), yh[tr])
    accs.append(np.mean(clf.predict(sc.transform(Xh[te])) == yh[te]))
sc = StandardScaler().fit(Xh); clf = LogisticRegression(max_iter=3000, C=0.5).fit(sc.transform(Xh), yh)
ps = clf.predict(sc.transform(Xs))
L += ["## Recognisability (classifier trained on human speech, speaker-normalised prosody + WavLM-L6 PCA)", "",
      f"- Human, 5-fold cross-validation grouped by actor: accuracy {100 * np.mean(accs):.1f} (chance 16.7)",
      f"- Synthetic (CosyVoice2), same classifier trained on all human actors: accuracy {100 * np.mean(ps == ys):.1f}",
      "- Synthetic per-emotion recall: " + ", ".join(f"{e} {100 * np.mean(ps[ys == e] == e):.0f}" for e in EMO), ""]
L.append("Summary (mean syn/hum ratio, non-neutral): " + json.dumps({k: round(v, 3) for k, v in summary.items()}))
open(REP, 'w').write("\n".join(L) + "\n"); print("\n".join(L))
