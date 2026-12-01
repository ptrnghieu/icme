"""Efficiency measurement (pre-registered 2026-12-01): GPU time per clip of each stage of the pipeline, on one Kaggle T4,
Qwen2.5-Omni-3B float16, the exact generation path of t1_describe.py (S2 sampling, EOS fix, stop strings, batch rule start_chunk).

Clips: --n clips of the items file drawn with numpy default_rng(0) (no label is read). Per clip, in this order, each stage timed
with torch.cuda.synchronize() around it:
  prep      media reading and processor (process_mm_info, audio, processor call, copy to GPU)
  greedy    one greedy description (do_sample=False)
  N4/N8/N16 4, 8, 16 sampled descriptions (S2), generated with num_return_sequences in batches of start_chunk; seeds as t1_describe
  prep_direct, Dgreedy, D4/D8/D16  the same with PROMPT_DIRECT (label list, max_new_tokens 64; tier 9, added 2026-12-01
            before notebook 17 was run)
  verify    P(yes) of --n_verify fixed candidate labels as t4_verify.py (media read once, one forward per candidate);
            reported as time per candidate (media reading included, divided over the candidates)
plus generated tokens per stage and peak GPU memory per stage (torch.cuda.max_memory_allocated, reset before each stage).
A warm-up clip (not reported) runs every stage once first. A clip that runs out of memory at batch 1 is retried at the next
PIXEL_LEVELS level for every stage (stored).
Extraction (text LLM) is not timed here: it is measured in the production run (vLLM, 2 T4, prompts per second in log_extract.txt).
Output lines: {key, ok, max_pixels, prompt_tokens, sec: {stage: s}, tok: {stage: n}, mem_gb: {stage: GB}}.
Usage: python t8_timing.py --items items.jsonl --out timing_0of2.jsonl [--shard i/n] [--n 60] [--n_verify 8]
"""
import argparse, json, os, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p13_mbr import PROMPT_OFFICIAL, SYSTEM  # noqa: E402
from p17_describe import load_audio  # noqa: E402
from t1_describe import CFGS, END_TOKENS, MAX_NEW, PIXEL_LEVELS, PROMPT_DIRECT, STOPS, start_chunk  # noqa: E402
from t4_verify import NO, QUESTION, YES  # noqa: E402

VERIFY_LABELS = ["happy", "sad", "angry", "worried", "surprised", "calm", "frustrated", "nervous"]


def main(a):
    import numpy as np
    import torch
    from transformers import Qwen2_5OmniThinkerForConditionalGeneration, Qwen2_5OmniProcessor
    from qwen_omni_utils import process_mm_info
    dt = getattr(torch, a.dtype)
    items = [json.loads(l) for l in open(a.items)]
    pick = np.random.default_rng(0).permutation(len(items))[: a.n + 1]
    warm, chosen = items[pick[0]], [items[i] for i in sorted(pick[1:])]
    if a.shard:
        i, n = map(int, a.shard.split("/")); chosen = chosen[i::n]
    done = {json.loads(l)["key"] for l in open(a.out) if json.loads(l).get("ok")} if os.path.exists(a.out) else set()
    todo = [it for it in chosen if it["key"] not in done]
    print(f"clips {len(chosen)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    proc = Qwen2_5OmniProcessor.from_pretrained(a.model)
    model = Qwen2_5OmniThinkerForConditionalGeneration.from_pretrained(a.model, dtype=dt, attn_implementation="sdpa").to("cuda").eval()
    tk = proc.tokenizer
    eos = [tk.convert_tokens_to_ids(t) for t in END_TOKENS]; pad = tk.convert_tokens_to_ids("<|endoftext|>")
    gen = dict(max_new_tokens=MAX_NEW, eos_token_id=eos, pad_token_id=pad, stop_strings=STOPS, tokenizer=tk)
    yes_ids = sorted({t[0] for t in (tk.encode(w, add_special_tokens=False) for w in YES) if len(t) == 1})
    no_ids = sorted({t[0] for t in (tk.encode(w, add_special_tokens=False) for w in NO) if len(t) == 1})
    tmp = tempfile.mkdtemp()

    def ntok(rows):
        out = 0
        for r in rows:
            r = [int(x) for x in r]; idx = [i for i, x in enumerate(r) if x in eos]; out += idx[0] if idx else len(r)
        return out

    def stage(fn):
        torch.cuda.synchronize(); torch.cuda.reset_peak_memory_stats(); t = time.time(); v = fn(); torch.cuda.synchronize()
        return v, time.time() - t, torch.cuda.max_memory_allocated() / 2 ** 30

    def media(it, mp):
        video = {"type": "video", "video": it["video"]}
        if mp:
            video["max_pixels"] = mp
        conv0 = [{"role": "system", "content": [{"type": "text", "text": SYSTEM}]},
                 {"role": "user", "content": [video, {"type": "text", "text": "x"}]}]
        _, img, vid = process_mm_info(conv0, use_audio_in_video=False)
        return video, img, vid, [load_audio(it["video"], tmp)]

    def build(md, text_turn):
        video, img, vid, aud = md
        conv = [{"role": "system", "content": [{"type": "text", "text": SYSTEM}]},
                {"role": "user", "content": [video, {"type": "text", "text": text_turn}]}]
        text = proc.apply_chat_template(conv, add_generation_prompt=True, tokenize=False)
        inp = proc(text=text, audio=aud, images=img, videos=vid, return_tensors="pt", padding=True,
                   load_audio_from_video=True, audio_from_video_indices=[0])
        return {k: (v.to("cuda").to(dt) if torch.is_floating_point(v) else v.to("cuda")) for k, v in inp.items()}

    def run(it, mp):
        rec = dict(key=it["key"], ok=True, max_pixels=mp, sec={}, tok={}, mem_gb={})
        inp, s, m = stage(lambda: build(media(it, mp), PROMPT_OFFICIAL.format(sub=it.get("sub", ""))))
        rec["sec"]["prep"], rec["mem_gb"]["prep"] = s, m
        L0 = inp["input_ids"].shape[1]; rec["prompt_tokens"] = L0
        with torch.no_grad():
            g, s, m = stage(lambda: model.generate(**inp, use_audio_in_video=True, do_sample=False, **gen))
            rec["sec"]["greedy"], rec["mem_gb"]["greedy"], rec["tok"]["greedy"] = s, m, ntok(g[:, L0:]); del g
            def sample_stage(inp, L0, N, gk, tag):
                def sample():
                    torch.manual_seed(1000); got, chunk = 0, start_chunk(L0, a)
                    while got < N:
                        k = min(chunk, N - got)
                        try:
                            o = model.generate(**inp, use_audio_in_video=True, do_sample=True, num_return_sequences=k, **CFGS["S2"], **gk)
                        except torch.cuda.OutOfMemoryError:
                            torch.cuda.empty_cache()
                            if chunk == 1:
                                raise
                            chunk = max(1, chunk // 2); continue
                        rec["tok"][tag] = rec["tok"].get(tag, 0) + ntok(o[:, L0:]); got += k; del o
                _, s, m = stage(sample); rec["sec"][tag], rec["mem_gb"][tag] = s, m
            for N in (4, 8, 16):
                sample_stage(inp, L0, N, gen, f"N{N}")
            # direct label sampling (tier 9): PROMPT_DIRECT, max_new_tokens 64; same media
            gd = dict(gen, max_new_tokens=64)
            dinp, s, m = stage(lambda: build(media(it, mp), PROMPT_DIRECT.format(sub=it.get("sub", ""))))
            rec["sec"]["prep_direct"], rec["mem_gb"]["prep_direct"] = s, m
            L1 = dinp["input_ids"].shape[1]
            g, s, m = stage(lambda: model.generate(**dinp, use_audio_in_video=True, do_sample=False, **gd))
            rec["sec"]["Dgreedy"], rec["mem_gb"]["Dgreedy"], rec["tok"]["Dgreedy"] = s, m, ntok(g[:, L1:]); del g
            for N in (4, 8, 16):
                sample_stage(dinp, L1, N, gd, f"D{N}")
            del dinp
            del inp; torch.cuda.empty_cache()

            def verify():  # as t4_verify.py: media read once per clip, then one forward pass per candidate
                md = media(it, mp)
                for lab in VERIFY_LABELS[: a.n_verify]:
                    vi = build(md, QUESTION.format(sub=it.get("sub", ""), label=lab))
                    lg = model(**vi, use_audio_in_video=True, logits_to_keep=1).logits[0, -1].float()
                    float(torch.logsumexp(lg[yes_ids], 0) - torch.logsumexp(lg[no_ids], 0)); del vi, lg
            _, s, m = stage(verify)
            rec["sec"]["verify_per_cand"], rec["mem_gb"]["verify"] = s / a.n_verify, m
        rec["sec"] = {k: round(v, 2) for k, v in rec["sec"].items()}; rec["mem_gb"] = {k: round(v, 2) for k, v in rec["mem_gb"].items()}
        return rec

    def attempt(it):
        for mp in PIXEL_LEVELS:
            try:
                return run(it, mp)
            except torch.cuda.OutOfMemoryError as e:
                torch.cuda.empty_cache(); last = f"OutOfMemoryError: {str(e)[:200]}"
            except Exception as e:  # noqa: BLE001
                return dict(key=it["key"], ok=False, err=f"{type(e).__name__}: {str(e)[:300]}")
        return dict(key=it["key"], ok=False, err=last)

    print("warm-up:", attempt(warm).get("ok"), flush=True)
    with open(a.out, "a") as fo:
        for j, it in enumerate(todo, 1):
            rec = attempt(it); fo.write(json.dumps(rec) + "\n"); fo.flush(); torch.cuda.empty_cache()
            print(f"{j}/{len(todo)}", rec.get("sec") if rec["ok"] else rec["err"], flush=True)
    print("timing finished", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--items"); ap.add_argument("--out"); ap.add_argument("--shard", default="")
    ap.add_argument("--n", type=int, default=60); ap.add_argument("--n_verify", type=int, default=8)
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--dtype", default="float16")
    ap.add_argument("--chunk", type=int, default=8); ap.add_argument("--chunk_by_len", type=int, default=1)
    main(ap.parse_args())
