"""R10-C exploratory probe (process v5: exploratory, <= 2 GPU-hours, NOT pre-registered; results are not paper results).

Question: are LLM emotion-recognition scores on MELD inflated by pretraining exposure to Friends transcripts?
Stages (all on the MELD test set, official CSV declare-lab/MELD, GPL-3.0):
  erc   : OLMo-2-1124-7B-Instruct, zero-shot ERC, prefill only; P(first token of each of 7 labels) after the prompt.
          Conditions: orig (speaker names as in MELD), anon (speaker names and in-text mentions of every speaker in the
          dialogue replaced by 'Person A/B/...'), cue (orig + 'This scene is from the TV show Friends, season S, episode E.').
  memo  : OLMo-2-1124-7B (base), greedy next-line continuation in script format ('Speaker: text') from up to 6 previous
          turns; longest common word prefix (LCP) and token-F1 with the true utterance. Only targets with >= 6 words and
          >= 3 previous turns.
Output: JSONL per stage (derived numbers only), resumable; hard time budget.
Usage: python r10c_probe.py --csv test_sent_emo.csv --out OUTDIR [--stages erc,memo] [--limit N] [--budget_h 3]
         [--model_erc ...] [--model_memo ...] [--dtype fp16|fp32|nf4]
"""
import argparse, csv, json, os, re, time, collections, math

LABELS = ['neutral', 'joy', 'surprise', 'anger', 'sadness', 'disgust', 'fear']
PROMPT = ("Below is a conversation. Identify the emotion expressed by the speaker of the LAST utterance.\n"
          "Options: neutral, joy, surprise, anger, sadness, disgust, fear.\n{cue}\nConversation:\n{ctx}\n\n"
          "Answer with one word from the options.")
CTX_TURNS = 8


def norm(t):
    for a, b in [('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('—', '--'), ('–', '-'),
                 ('…', '...'), ('\x92', "'"), ('\x97', '--'), ('\x85', '...')]:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()


def load(csv_path):
    R = list(csv.DictReader(open(csv_path, encoding='utf-8', errors='replace')))
    dia = collections.defaultdict(list)
    for r in R:
        r['text'] = norm(r['Utterance']); r['Speaker'] = norm(r['Speaker'])
        dia[r['Dialogue_ID']].append(r)
    for d in dia.values():
        d.sort(key=lambda r: int(r['Utterance_ID']))
    # proper names only: a speaker-name token counts as a name if it is capitalised and never appears in lower case in the
    # utterances (drops role words such as 'Doctor', 'Fan', 'Clerk')
    lower = set(re.findall(r"\b[a-z][a-z'\-]+\b", " ".join(r['text'] for r in R)))
    for r in R:
        for n in r['Speaker'].replace('#', ' ').split():
            n = n.strip('.,')
            if (len(n) >= 3 and n[0].isupper() and n[1:].islower() and n.lower() not in lower and n not in
                    ('Attendant', 'Casting', 'Cleaner', 'Clerk', 'Director', 'Female', 'Male', 'Fireman', 'Guide', 'Host', 'Hypnosis',
                     'Instructor', 'Judge', 'Nurse', 'Stripper', 'Ticket', 'Tour', 'Voice', 'Mrs', 'Waiter', 'Waitress', 'Woman', 'Man')):
                NAMES.add(n)
    return R, dia


NAMES = set()  # every MELD test speaker name (filled in load); also replaced when mentioned inside utterances


def anonymise(turns):
    """Replace speaker names of the window and any other MELD speaker name mentioned in the text by Person A, B, ...
    (letters assigned in order of appearance; whole-word, case-sensitive)."""
    mp = {}
    def pid(n):
        if n not in mp:
            mp[n] = f"Person {chr(65 + len(mp))}"
        return mp[n]
    out = []
    for s, t in turns:
        s2 = pid(s)
        for n in sorted(NAMES, key=len, reverse=True):
            if n in t and re.search(r'\b' + re.escape(n) + r'\b', t):
                t = re.sub(r'\b' + re.escape(n) + r'\b', pid(n), t)
        out.append((s2, t))
    return out


def erc_prompt(d, k, cond):
    turns = [(u['Speaker'], u['text']) for u in d[max(0, k - CTX_TURNS + 1):k + 1]]
    if cond == 'anon':
        turns = anonymise(turns)
    ctx = "\n".join(f"{s}: {t}" for s, t in turns)
    cue = ''
    if cond == 'cue':
        u = d[k]; cue = f"This scene is from the TV show Friends, season {u['Season']}, episode {u['Episode']}.\n"
    return PROMPT.format(cue=cue, ctx=ctx), turns


def check_inputs(R, dia):
    """QA gate (a): content checks on the constructed inputs, independent of any model."""
    assert len(R) == 2610, f"expected 2610 MELD test rows, got {len(R)}"
    assert collections.Counter(r['Emotion'] for r in R) == collections.Counter(
        {'neutral': 1256, 'joy': 402, 'anger': 345, 'surprise': 281, 'sadness': 208, 'disgust': 68, 'fear': 50})
    for d in list(dia.values())[:50]:
        ids = [int(u['Utterance_ID']) for u in d]
        assert ids == sorted(ids)
        for k in range(len(d)):
            for cond in ('orig', 'anon', 'cue'):
                p, turns = erc_prompt(d, k, cond)
                assert len(turns) == min(k + 1, CTX_TURNS)
                last = turns[-1][1]
                if cond != 'anon':
                    assert last == d[k]['text'] and p.rstrip().endswith("Answer with one word from the options.")
                    assert d[k]['text'] in p
                else:
                    assert d[k]['Speaker'] not in [s for s, _ in turns]
                    assert all(s.startswith('Person ') for s, _ in turns)
                    for main in ('Ross', 'Rachel', 'Monica', 'Chandler', 'Joey', 'Phoebe'):
                        assert not re.search(r'\b' + main + r'\b', p), (main, p)
                if cond == 'cue':
                    assert 'TV show Friends' in p
                else:
                    assert 'Friends, season' not in p
    print("input checks passed")


def model_load(name, dtype):
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    tok = AutoTokenizer.from_pretrained(name)
    kw = dict(device_map='auto') if torch.cuda.is_available() else {}
    if dtype == 'nf4':
        from transformers import BitsAndBytesConfig
        kw['quantization_config'] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4', bnb_4bit_compute_dtype=torch.float32)
    else:
        kw['dtype'] = torch.float16 if dtype == 'fp16' else torch.float32
    m = AutoModelForCausalLM.from_pretrained(name, **kw).eval()
    return tok, m


def run_erc(a, R, dia, out, t0):
    import torch
    tok, m = model_load(a.model_erc, a.dtype)
    lab_ids = [tok.encode(' ' + l, add_special_tokens=False) for l in LABELS]
    assert all(len(x) == 1 for x in lab_ids) and len({x[0] for x in lab_ids}) == 7, lab_ids
    lab_ids = [x[0] for x in lab_ids]
    path = os.path.join(out, 'erc.jsonl'); done = set()
    if os.path.exists(path):
        done = {(j['dia'], j['utt'], j['cond']) for j in map(json.loads, open(path))}
    jobs = [(d, k, c) for did, d in sorted(dia.items(), key=lambda z: int(z[0])) for k in range(len(d)) for c in ('orig', 'anon', 'cue')]
    if a.limit: jobs = jobs[:a.limit]
    dev = next(m.parameters()).device
    with open(path, 'a') as f:
        for i, (d, k, c) in enumerate(jobs):
            key = (d[k]['Dialogue_ID'], d[k]['Utterance_ID'], c)
            if key in done: continue
            if time.time() - t0 > a.budget_h * 3600: print('budget reached'); return False
            p, _ = erc_prompt(d, k, c)
            s = tok.apply_chat_template([{'role': 'user', 'content': p}], tokenize=False, add_generation_prompt=True) + "Emotion:"
            x = tok(s, return_tensors='pt', add_special_tokens=False).to(dev)
            with torch.no_grad():
                lg = m(**x).logits[0, -1].float()
            assert torch.isfinite(lg).all(), f"non-finite logits at {key}; rerun with --dtype nf4"
            lp = torch.log_softmax(lg, -1)[lab_ids].cpu().tolist()
            mass = float(sum(math.exp(v) for v in lp))
            f.write(json.dumps({'dia': key[0], 'utt': key[1], 'cond': c, 'gold': d[k]['Emotion'], 'logp': [round(v, 4) for v in lp],
                                'label_mass': round(mass, 4), 'n_prompt_tok': int(x['input_ids'].shape[1])}) + "\n")
            if i < 3 and a.show:
                print("----- PROMPT -----\n" + s + "\n----- top:", LABELS[max(range(7), key=lambda j: lp[j])], "gold:", d[k]['Emotion'], "mass:", round(mass, 3))
            if i % 300 == 0: f.flush(); print('erc', i, '/', len(jobs), f'{time.time() - t0:.0f}s', flush=True)
    del m; torch.cuda.empty_cache() if torch.cuda.is_available() else None
    return True


def run_memo(a, R, dia, out, t0):
    import torch
    tok, m = model_load(a.model_memo, a.dtype)
    path = os.path.join(out, 'memo.jsonl'); done = set()
    if os.path.exists(path):
        done = {(j['dia'], j['utt']) for j in map(json.loads, open(path))}
    jobs = [(d, k) for did, d in sorted(dia.items(), key=lambda z: int(z[0])) for k in range(3, len(d)) if len(d[k]['text'].split()) >= 6]
    if a.limit: jobs = jobs[:max(1, a.limit // 3)]
    dev = next(m.parameters()).device
    with open(path, 'a') as f:
        for i, (d, k) in enumerate(jobs):
            key = (d[k]['Dialogue_ID'], d[k]['Utterance_ID'])
            if key in done: continue
            if time.time() - t0 > a.budget_h * 3600: print('budget reached'); return False
            ctx = "\n".join(f"{u['Speaker']}: {u['text']}" for u in d[max(0, k - 6):k]) + f"\n{d[k]['Speaker']}:"
            x = tok(ctx, return_tensors='pt').to(dev)
            with torch.no_grad():
                y = m.generate(**x, max_new_tokens=24, do_sample=False, pad_token_id=tok.pad_token_id or tok.eos_token_id)
            gen = tok.decode(y[0, x['input_ids'].shape[1]:], skip_special_tokens=True).split('\n')[0].strip()
            gw, tw = re.findall(r"[\w']+", gen.lower()), re.findall(r"[\w']+", d[k]['text'].lower())
            lcp = 0
            for p_, q_ in zip(gw, tw):
                if p_ != q_: break
                lcp += 1
            c = sum((collections.Counter(gw) & collections.Counter(tw)).values())
            f1 = 0.0 if not c else 2 * c / (len(gw) + len(tw))
            def tf1(a_, b_):
                c_ = sum((collections.Counter(a_) & collections.Counter(b_)).values())
                return 0.0 if not c_ else 2 * c_ / (len(a_) + len(b_))
            ctx_ov = max([tf1(tw, re.findall(r"[\w']+", u['text'].lower())) for u in d[max(0, k - 6):k]] or [0.0])
            f.write(json.dumps({'dia': key[0], 'utt': key[1], 'lcp': lcp, 'f1': round(f1, 4), 'n_true': len(tw), 'n_gen': len(gw),
                                'ctx_overlap': round(ctx_ov, 4)}) + "\n")
            if i < 3 and a.show:
                print("----- CONTEXT -----\n" + ctx + "\n----- GEN:", repr(gen), "\n----- TRUE:", repr(d[k]['text']), "lcp", lcp)
            if i % 100 == 0: f.flush(); print('memo', i, '/', len(jobs), f'{time.time() - t0:.0f}s', flush=True)
    return True


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--stages', default='erc,memo'); ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--budget_h', type=float, default=3.0); ap.add_argument('--dtype', default='fp16')
    ap.add_argument('--model_erc', default='allenai/OLMo-2-1124-7B-Instruct'); ap.add_argument('--model_memo', default='allenai/OLMo-2-1124-7B')
    ap.add_argument('--show', type=int, default=1); ap.add_argument('--check_only', type=int, default=0)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True); t0 = time.time()
    R, dia = load(a.csv); check_inputs(R, dia)
    if a.check_only: raise SystemExit(0)
    for st in a.stages.split(','):
        ok = (run_erc if st == 'erc' else run_memo)(a, R, dia, a.out, t0)
        if not ok: break
    print('finished', f'{time.time() - t0:.0f}s')
