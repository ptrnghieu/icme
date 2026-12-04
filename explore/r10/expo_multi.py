"""Exploratory (process v5): verbatim exposure of affect-benchmark test utterances in open pretraining corpora,
via the public infini-gram API (count of exact token sequence). Prints only aggregate rates.
Usage: python -I expo_multi.py SCRATCH_DIR N MINWORDS"""
import sys, os, csv, json, random, time, re, urllib.request
import pandas as pd
SP, N, MINW = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
IDX = ["v4_olmo-mix-1124_llama", "v4_dolma-v1_7_llama"]
def norm(t):
    for a, b in [('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('\x92', "'"), ('\u0092', "'"), (' ’ ', "'"), (" ' ", "'")]:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()
def q(index, text):
    req = urllib.request.Request('https://api.infini-gram.io/', data=json.dumps({"index": index, "query_type": "count", "query": text}).encode(),
                                 headers={'Content-Type': 'application/json'})
    for t in range(4):
        try: return json.loads(urllib.request.urlopen(req, timeout=60).read()).get('count')
        except Exception: time.sleep(2 * (t + 1))
    return None
D = {}
D['MELD-test'] = [r['text'] for r in csv.DictReader(open(SP + '/d1/meld_full_manifest.csv')) if r['mode'] == 'test']
E = json.load(open(SP + '/r10/contam/data/emorynlp_test.json'))
D['EmoryNLP-test'] = [u['transcript'] for ep in E['episodes'] for sc in ep['scenes'] for u in sc['utterances']]
D['DailyDialog-test'] = [u.strip() for l in open(SP + '/r10/contam/data/dd/test/dialogues_test.txt') for u in l.split('__eou__') if u.strip()]
g = pd.read_parquet(SP + '/r10/ge/raw.parquet', columns=['id', 'text']).drop_duplicates('id')
D['GoEmotions'] = g.text.tolist()
res = {}
for name, U in D.items():
    U = [norm(u) for u in U if len(norm(u).split()) >= MINW]
    random.seed(0); S = random.sample(U, min(N, len(U)))
    for idx in IDX:
        c = [q(idx, s) for s in S]; ok = [x for x in c if x is not None]
        res[(name, idx)] = (len(S), sum(1 for x in ok if x > 0) / max(1, len(ok)), sorted(ok)[len(ok) // 2] if ok else None, len(ok))
        print(f"{name:18s} {idx:24s} n={len(S)} answered={len(ok)} exposed(count>0)={res[(name, idx)][1]:.2f} median_count={res[(name, idx)][2]}", flush=True)
