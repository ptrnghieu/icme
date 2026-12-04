"""Exploratory (process v5, not pre-registered): does post-training narrow an LLM's emotion-label distribution
relative to human rater distributions? GoEmotions raw (per-rater labels, Apache-2.0) x OLMo-2 stages (Base/SFT/DPO/Instruct).
Prefill only: P(first token of each of 28 labels) after a fixed prompt, renormalised over the 28 labels.
Usage: python -I ge_stage_probe.py RAW_PARQUET OUT_JSONL MODEL [N=400] [mode=plain|chat]"""
import sys, json, os, numpy as np, pandas as pd, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
raw, out, model = sys.argv[1:4]; N = int(sys.argv[4]) if len(sys.argv) > 4 else 400; mode = sys.argv[5] if len(sys.argv) > 5 else "plain"
d = pd.read_parquet(raw)
L = [c for c in d.columns if c not in ('text','id','author','subreddit','link_id','parent_id','created_utc','rater_id','example_very_unclear')]
d = d[~d.example_very_unclear]
g = d.groupby('id'); ids = [i for i, n in g.size().items() if n >= 3]
rng = np.random.default_rng(0); ids = sorted(rng.choice(ids, N, replace=False).tolist())
torch.set_num_threads(os.cpu_count())
tok = AutoTokenizer.from_pretrained(model); m = AutoModelForCausalLM.from_pretrained(model, torch_dtype=torch.float32).eval()
first = [tok.encode(' ' + l, add_special_tokens=False)[0] for l in L]
assert len(set(first)) == len(L)
Q = ("Read the Reddit comment and choose the single emotion the writer expresses.\nOptions: " + ", ".join(L) +
     "\nComment: \"{t}\"\nEmotion:")
done = set()
if os.path.exists(out):
    done = {json.loads(x)['id'] for x in open(out)}
with open(out, 'a') as f:
    for k, i in enumerate(ids):
        if i in done: continue
        r = g.get_group(i); text = r.text.iloc[0]
        hum = r[L].values.astype(float); hum = hum / np.clip(hum.sum(1, keepdims=True), 1, None); hum = hum.mean(0)
        p = Q.format(t=text.replace('"', "'"))
        if mode == "chat":
            p = tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False, add_generation_prompt=True) + "Emotion:"
        x = tok(p, return_tensors='pt', add_special_tokens=(mode != "chat"))
        with torch.no_grad():
            lp = torch.log_softmax(m(**x).logits[0, -1].float(), -1)
        s = lp[first].numpy(); mass = float(np.exp(s).sum()); q = np.exp(s - s.max()); q = q / q.sum()
        f.write(json.dumps({"id": i, "n_raters": int(len(r)), "human": hum.round(5).tolist(), "model": q.round(6).tolist(), "label_mass": mass}) + "\n"); f.flush()
        if k % 50 == 0: print(model, mode, k, flush=True)
print("done", model, mode)
