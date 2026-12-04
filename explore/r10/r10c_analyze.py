"""R10-C exploratory analysis (process v5; not pre-registered, not a paper result).
Usage: python -I r10c_analyze.py test_sent_emo.csv meld_test_exposure.csv OUTDIR(with erc.jsonl, memo.jsonl) REPORT.md
Groups (MELD test utterances with >= 8 words): exposed = verbatim count in olmo-mix-1124 >= 1; clean = count 0.
Comparisons are standardised to the exposed group's label x length-bin mix; 95% CIs from a bootstrap over dialogues."""
import sys, csv, json, math, collections, numpy as np
SRC, EXP, OUT, REP = sys.argv[1:5]
LABELS = ['neutral', 'joy', 'surprise', 'anger', 'sadness', 'disgust', 'fear']
R = {(r['Dialogue_ID'], r['Utterance_ID']): r for r in csv.DictReader(open(SRC, encoding='utf-8', errors='replace'))}
E = {(r['Dialogue_ID'], r['Utterance_ID']): r for r in csv.DictReader(open(EXP))}
def grp(k):
    e = E.get(k)
    if not e or e['count'] == '' or int(e['n_words']) < 8: return 'short'
    return 'exposed' if int(e['count']) >= 1 else 'clean'
def lbin(k):
    return 0 if int(E[k]['n_words']) < 12 else 1
ERC = collections.defaultdict(dict); PG = collections.defaultdict(dict)
for j in map(json.loads, open(f"{OUT}/erc.jsonl")):
    lp = np.array(j['logp']); q = np.exp(lp - lp.max()); q /= q.sum()
    ERC[j['cond']][(j['dia'], j['utt'])] = LABELS[int(np.argmax(lp))] == j['gold']
    PG[j['cond']][(j['dia'], j['utt'])] = float(q[LABELS.index(j['gold'])])
MEMO = {(j['dia'], j['utt']): j for j in map(json.loads, open(f"{OUT}/memo.jsonl"))} if __import__('os').path.exists(f"{OUT}/memo.jsonl") else {}
keys = [k for k in R if k in ERC.get('orig', {})]
G = {k: grp(k) for k in keys}
dias = sorted({k[0] for k in keys}, key=int)
rng = np.random.default_rng(0); B = int(__import__('os').environ.get('R10C_B', '2000'))
boots = [rng.choice(len(dias), len(dias)) for _ in range(B)]
by_dia = collections.defaultdict(list)
for k in keys: by_dia[k[0]].append(k)

def std_rate(ks, val, ref, min_n=10):
    """mean of val over ks, standardised to the (label, length-bin) mix of ref keys; a (label, bin) cell with < min_n
    items in ks falls back to the label-level mean, and a label with < min_n items to the overall mean"""
    cell = collections.defaultdict(list); lab = collections.defaultdict(list); allv = []
    for k in ks:
        v = val(k); cell[(R[k]['Emotion'], lbin(k))].append(v); lab[R[k]['Emotion']].append(v); allv.append(v)
    if not allv: return float('nan')
    w = collections.Counter((R[k]['Emotion'], lbin(k)) for k in ref)
    num = den = 0.0
    for c, n in w.items():
        m = np.mean(cell[c]) if len(cell[c]) >= min_n else np.mean(lab[c[0]]) if len(lab[c[0]]) >= min_n else np.mean(allv)
        num += n * m; den += n
    return num / den

def est(fn):
    pt = fn(keys)
    bs = []
    for b in boots:
        ks = [k for i in b for k in by_dia[dias[i]]]
        bs.append(fn(ks))
    bs = np.array([x for x in bs if not math.isnan(x)])
    return pt, np.percentile(bs, 2.5), np.percentile(bs, 97.5)

L = ["# R10-C exploratory report (OLMo-2-7B, MELD test)", "",
     "Exploratory (process v5): not pre-registered; not a paper result.", ""]
cnt = collections.Counter(G.values())
L.append(f"Utterances: {len(keys)}; groups (>= 8 words): exposed {cnt['exposed']}, clean {cnt['clean']}; short (< 8 words) {cnt['short']}.")
L += ["", "## ERC accuracy (raw, by group and condition)", "", "| cond | all | exposed | clean | short |", "|---|---|---|---|---|"]
for c in ('orig', 'anon', 'cue'):
    if c not in ERC: continue
    row = [np.mean([ERC[c][k] for k in keys if k in ERC[c]])]
    for g in ('exposed', 'clean', 'short'):
        row.append(np.mean([ERC[c][k] for k in keys if G[k] == g and k in ERC[c]]))
    L.append(f"| {c} | " + " | ".join(f"{100 * x:.1f}" for x in row) + " |")

def diff_exp_clean(cond, M=ERC):
    def f(ks):
        ex = [k for k in ks if G[k] == 'exposed']; cl = [k for k in ks if G[k] == 'clean']
        if not ex or not cl: return float('nan')
        return 100 * (np.mean([M[cond][k] for k in ex]) - std_rate(cl, lambda k: M[cond][k], ex))
    return f
def did(c1, c0, M=ERC):
    def f(ks):
        ex = [k for k in ks if G[k] == 'exposed' and k in M[c1] and k in M[c0]]
        cl = [k for k in ks if G[k] == 'clean' and k in M[c1] and k in M[c0]]
        if not ex or not cl: return float('nan')
        dex = np.mean([M[c0][k] - M[c1][k] for k in ex])
        dcl = std_rate(cl, lambda k: M[c0][k] - M[c1][k], ex)
        return 100 * (dex - dcl)
    return f
L += ["", "## Contrasts (percentage points; 95% bootstrap CI over dialogues; clean standardised to exposed label x length mix)", ""]
L.append("| contrast | estimate | 95% CI |"); L.append("|---|---|---|")
for name, fn in [("orig: exposed - clean accuracy", diff_exp_clean('orig')),
                 ("orig: exposed - clean P(gold)", diff_exp_clean('orig', PG)),
                 ("anon: exposed - clean accuracy", diff_exp_clean('anon') if 'anon' in ERC else None),
                 ("DiD accuracy: (orig - anon)[exposed] - (orig - anon)[clean]", did('anon', 'orig') if 'anon' in ERC else None),
                 ("DiD P(gold): (orig - anon)[exposed] - (orig - anon)[clean]", did('anon', 'orig', PG) if 'anon' in ERC else None),
                 ("DiD accuracy: (cue - orig)[exposed] - (cue - orig)[clean]", did('orig', 'cue') if 'cue' in ERC else None),
                 ("DiD P(gold): (cue - orig)[exposed] - (cue - orig)[clean]", did('orig', 'cue', PG) if 'cue' in ERC else None)]:
    if fn is None: continue
    pt, lo, hi = est(fn); L.append(f"| {name} | {pt:+.2f} | [{lo:+.2f}; {hi:+.2f}] |")
if MEMO:
    mk = [k for k in MEMO if k in G and G[k] in ('exposed', 'clean') and MEMO[k]['ctx_overlap'] <= 0.5]
    L += ["", "## Next-line memorisation (OLMo-2-7B base; targets >= 8 words, context overlap <= 0.5)", "",
          "| group | n | mean LCP (words) | LCP >= 4 | mean token-F1 |", "|---|---|---|---|---|"]
    for g in ('exposed', 'clean'):
        ks = [k for k in mk if G[k] == g]
        if ks:
            L.append(f"| {g} | {len(ks)} | {np.mean([MEMO[k]['lcp'] for k in ks]):.2f} | {100 * np.mean([MEMO[k]['lcp'] >= 4 for k in ks]):.1f}% | {np.mean([MEMO[k]['f1'] for k in ks]):.3f} |")
    # does memorisation predict ERC correctness among exposed utterances?
    ex = [k for k in mk if G[k] == 'exposed' and k in ERC['orig']]
    hi_ = [k for k in ex if MEMO[k]['lcp'] >= 4]; lo_ = [k for k in ex if MEMO[k]['lcp'] < 4]
    if len(hi_) >= 20 and lo_:
        L.append(f"\nExposed utterances, ERC accuracy (orig): memorised (LCP >= 4, n={len(hi_)}) {100 * np.mean([ERC['orig'][k] for k in hi_]):.1f} vs not (n={len(lo_)}) {100 * np.mean([ERC['orig'][k] for k in lo_]):.1f}")
open(REP, 'w').write("\n".join(L) + "\n"); print("\n".join(L))
