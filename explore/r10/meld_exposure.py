"""R10-C exploratory: per-utterance verbatim exposure of the MELD test set in OLMo-2's pretraining mix (olmo-mix-1124),
via the public infini-gram count API. Output: CSV with derived counts only (MELD is GPL-3.0, text not copied).
Usage: python -I meld_exposure.py test_sent_emo.csv OUT_CSV"""
import sys, csv, json, re, time, urllib.request, os
SRC, OUT = sys.argv[1:3]
IDX = "v4_olmo-mix-1124_llama"
def norm(t):
    for a, b in [('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('—', '--'), ('–', '-'), ('…', '...'), ('\x92', "'"), ('\x97', '--'), ('\x85', '...')]:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()
def count(text):
    req = urllib.request.Request('https://api.infini-gram.io/', data=json.dumps({"index": IDX, "query_type": "count", "query": text}).encode(),
                                 headers={'Content-Type': 'application/json'})
    for t in range(5):
        try: return json.loads(urllib.request.urlopen(req, timeout=60).read()).get('count')
        except Exception: time.sleep(2 * (t + 1))
    return ''
R = list(csv.DictReader(open(SRC, encoding='utf-8', errors='replace')))
done = set()
if os.path.exists(OUT):
    done = {(r['Dialogue_ID'], r['Utterance_ID']) for r in csv.DictReader(open(OUT))}
new = not os.path.exists(OUT)
with open(OUT, 'a', newline='') as f:
    w = csv.writer(f)
    if new: w.writerow(['Dialogue_ID', 'Utterance_ID', 'n_words', 'count', 'count_speaker_prefix'])
    for i, r in enumerate(R):
        k = (r['Dialogue_ID'], r['Utterance_ID'])
        if k in done: continue
        t = norm(r['Utterance']); n = len(t.split())
        c = count(t) if n >= 4 else ''
        cs = count(f"{r['Speaker']}: {t}") if n >= 4 else ''
        w.writerow([*k, n, c, cs]); f.flush()
        if i % 200 == 0: print(i, flush=True)
print('done')
