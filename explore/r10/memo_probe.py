"""Exploratory (process v5): does an LM reproduce the NEXT line of a MELD/EmoryNLP test scene from its script-format context?
Greedy 24 new tokens; score = longest common prefix (words) with the true next utterance, and token-F1.
Usage: python -I memo_probe.py SCRATCH MODEL N_SCENES OUT_JSON"""
import sys, csv, json, random, re, collections, os, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
SP, MODEL, N, OUT = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
def norm(t):
    for a, b in [('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('\x92', "'"), ('\u0092', "'")]: t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()
rows = [r for r in csv.DictReader(open(SP + '/d1/meld_full_manifest.csv')) if r['mode'] == 'test']
dia = collections.defaultdict(list)
for r in rows: dia[r['group']].append(r)
for g in dia: dia[g].sort(key=lambda r: int(r['id'].split('_')[-1]))
cands = [(g, k) for g, U in dia.items() for k in range(3, len(U)) if len(norm(U[k]['text']).split()) >= 6]
random.seed(0); S = random.sample(cands, N)
torch.set_num_threads(os.cpu_count())
tok = AutoTokenizer.from_pretrained(MODEL); m = AutoModelForCausalLM.from_pretrained(MODEL, torch_dtype=torch.float32).eval()
res = []
for g, k in S:
    U = dia[g]; ctx = "\n".join(f"{u['speaker']}: {norm(u['text'])}" for u in U[max(0, k - 6):k]) + f"\n{U[k]['speaker']}:"
    x = tok(ctx, return_tensors='pt')
    with torch.no_grad():
        y = m.generate(**x, max_new_tokens=24, do_sample=False, pad_token_id=tok.eos_token_id)
    gen = tok.decode(y[0, x['input_ids'].shape[1]:], skip_special_tokens=True).split('\n')[0].strip()
    tru = norm(U[k]['text'])
    gw, tw = re.findall(r"[\w']+", gen.lower()), re.findall(r"[\w']+", tru.lower())
    lcp = 0
    for a, b in zip(gw, tw):
        if a != b: break
        lcp += 1
    common = sum((collections.Counter(gw) & collections.Counter(tw)).values())
    f1 = 0 if not common else 2 * common / (len(gw) + len(tw))
    res.append(dict(group=g, k=k, label=U[k]['label'], lcp=lcp, f1=round(f1, 3), n_true=len(tw)))
json.dump(res, open(OUT, 'w'))
import numpy as np
print(MODEL, 'n', len(res), 'mean LCP words', np.mean([r['lcp'] for r in res]).round(2), 'frac LCP>=4', np.mean([r['lcp'] >= 4 for r in res]).round(3),
      'frac exact-ish (LCP>=n_true-1)', np.mean([r['lcp'] >= r['n_true'] - 1 for r in res]).round(3), 'mean tokenF1', np.mean([r['f1'] for r in res]).round(3))
