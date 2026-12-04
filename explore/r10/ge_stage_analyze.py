"""Summarise ge_stage_probe outputs (exploratory, process v5). Usage: python -I ge_stage_analyze.py DIR"""
import sys, json, glob, os, numpy as np
from scipy.stats import spearmanr
L = ['admiration','amusement','anger','annoyance','approval','caring','confusion','curiosity','desire','disappointment','disapproval','disgust','embarrassment','excitement','fear','gratitude','grief','joy','love','nervousness','optimism','pride','realization','relief','remorse','sadness','surprise','neutral']
POS = {'admiration','amusement','approval','caring','desire','excitement','gratitude','joy','love','optimism','pride','relief'}
NEG = {'anger','annoyance','disappointment','disapproval','disgust','embarrassment','fear','grief','nervousness','remorse','sadness'}
def H(p): p = np.clip(p, 1e-12, 1); return float(-(p * np.log2(p)).sum())
def jsd(p, q): m = (p + q) / 2; return 0.5 * (H(m) * 2 - H(p) - H(q))
def eff(c): p = c / c.sum(); p = p[p > 0]; return float(2 ** -(p * np.log2(p)).sum())
rows = {}
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.jsonl'))):
    if 'smoke' in f: continue
    R = [json.loads(x) for x in open(f)]
    if len(R) < 50: continue
    rows[os.path.basename(f)[:-6]] = R
ids = set.intersection(*[{r['id'] for r in R} for R in rows.values()])
print(f"common items: {len(ids)}")
hum = None
print(f"{'stage':16s} {'H_model':>7s} {'H_hum':>6s} {'JSD':>6s} {'top1=maj':>8s} {'eff#argmax':>10s} {'rho(H)':>7s} {'posmass':>7s} {'negmass':>7s} {'neutral':>7s} {'lblmass':>7s}")
for k, R in rows.items():
    R = sorted([r for r in R if r['id'] in ids], key=lambda r: r['id'])
    Hm = np.array([r['human'] for r in R]); Qm = np.array([r['model'] for r in R])
    hn = Hm / Hm.sum(1, keepdims=True)
    hm, hh = [H(q) for q in Qm], [H(h) for h in hn]
    top = np.mean([np.argmax(q) == np.argmax(h) for q, h in zip(Qm, hn)])
    am = np.bincount(Qm.argmax(1), minlength=len(L)).astype(float)
    if hum is None:
        hum = np.bincount(hn.argmax(1), minlength=len(L)).astype(float)
        print(f"{'HUMAN(majority)':16s} {'':>7s} {np.mean(hh):6.2f} {'':>6s} {'':>8s} {eff(hum):10.1f} {'':>7s} "
              f"{hn[:, [L.index(x) for x in POS]].sum(1).mean():7.2f} {hn[:, [L.index(x) for x in NEG]].sum(1).mean():7.2f} {hn[:, L.index('neutral')].mean():7.2f}")
    print(f"{k:16s} {np.mean(hm):7.2f} {np.mean(hh):6.2f} {np.mean([jsd(q, h) for q, h in zip(Qm, hn)]):6.3f} {top:8.2f} {eff(am):10.1f} "
          f"{spearmanr(hm, hh)[0]:7.2f} {Qm[:, [L.index(x) for x in POS]].sum(1).mean():7.2f} {Qm[:, [L.index(x) for x in NEG]].sum(1).mean():7.2f} "
          f"{Qm[:, L.index('neutral')].mean():7.2f} {np.mean([r['label_mass'] for r in R]):7.2f}")
    print('   top argmax labels:', [(L[i], int(am[i])) for i in np.argsort(-am)[:6]])
