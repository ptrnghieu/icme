"""Checklist item 03 (addendum 7): LLM generative fusion. The official extractor LLM (Qwen2.5-7B-Instruct) reads the 16 sampled
descriptions of a clip (stored order, cut as before extraction) and WRITES one emotion-label list; words outside the 16 answers are
allowed. Greedy decoding, at most 128 new tokens, post-processed like the official extraction (post_official, to_list).
Also times single-clip calls on the first --time_n clips (batch 1, prefix cache reset per call) for the extra cost.
Output lines: {key, ds, ok, labels (string), raw, prompt_tokens, too_long}. Resumable.
Usage: python v24_fusion.py --descs desc.jsonl[,..] --out fusion.jsonl [--tp 2] [--hours H] [--time_n 48 --time_out t.json]
"""
import argparse, json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p17_extract_vllm import cut, post_official, to_list  # noqa: E402

MID = "Qwen/Qwen2.5-7B-Instruct"; N_RESP = 16
FUSE = ("Please assume the role of an expert in the field of emotions. Below are {n} descriptions of the same video clip, written "
        "independently by different observers. Based on all of them, please identify the emotional states of the main character. The "
        "main character is the one with the most detailed clues. You may combine emotions mentioned in different descriptions. Please "
        "separate different emotional categories with commas and output only the clearly identifiable emotional categories in a list "
        "format. If none are identified, please output an empty list. Example output: [happy, sad, angry]\n\n{body}\n\nOutput: ")


def fuse_prompt(samples):
    body = "\n\n".join(f"Description {i + 1}: {cut(s, 'turn').strip()}" for i, s in enumerate(samples[:N_RESP]))
    return FUSE.format(n=min(len(samples), N_RESP), body=body)


def load_descs(paths):
    recs = {}
    for p in paths.split(","):
        for l in open(p):
            r = json.loads(l)
            if r.get("ok") and len(r.get("samples", [])) >= N_RESP:
                recs[r["key"]] = r
    return [recs[k] for k in sorted(recs)]


def main(a):
    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    tok = AutoTokenizer.from_pretrained(MID)
    recs = load_descs(a.descs)
    done = {json.loads(l)["key"] for l in open(a.out)} if os.path.exists(a.out) else set()
    todo = [r for r in recs if r["key"] not in done]
    print(f"clips {len(recs)} | done {len(done)} | to do {len(todo)}", flush=True)
    llm = LLM(model=MID, dtype="float16", tensor_parallel_size=a.tp, seed=0, gpu_memory_utilization=a.gpu_mem,
              max_model_len=a.max_model_len, enable_prefix_caching=True, disable_custom_all_reduce=True)  # as t1_extract (T4, TP 2)
    sp = SamplingParams(temperature=0.0, max_tokens=128)
    chat = lambda r: tok.apply_chat_template([{"role": "user", "content": fuse_prompt(r["samples"])}], tokenize=False,  # noqa: E731
                                             add_generation_prompt=True)
    if a.time_n and a.time_out and not os.path.exists(a.time_out):  # single-clip latency (B = 1), as Table 4
        T = []
        for r in recs[: a.time_n + 1]:
            p = chat(r)
            if len(tok(p).input_ids) > a.max_model_len - 130:
                continue
            llm.reset_prefix_cache(); t0 = time.time(); llm.generate([p], sp, use_tqdm=False); T.append(time.time() - t0)
        T = T[1:]  # first call is warm-up
        json.dump({"n": len(T), "mean_s": sum(T) / max(len(T), 1), "per_clip": T}, open(a.time_out, "w"))
        print(f"fusion latency: {sum(T) / max(len(T), 1):.2f} s/clip over {len(T)} clips", flush=True)
    t0 = time.time()
    with open(a.out, "a") as fo:
        for b in range(0, len(todo), a.batch):
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached; rerun to resume", flush=True); break
            chunk = todo[b: b + a.batch]; P, keep = [], []
            for r in chunk:
                p = chat(r); n_tok = len(tok(p).input_ids)
                if n_tok > a.max_model_len - 130:
                    fo.write(json.dumps(dict(key=r["key"], ds=r["ds"], ok=True, labels="", raw="", prompt_tokens=n_tok, too_long=True)) + "\n")
                else:
                    P.append(p); keep.append((r, n_tok))
            outs = llm.generate(P, sp, use_tqdm=False) if P else []
            for (r, n_tok), o in zip(keep, outs):
                raw = o.outputs[0].text
                fo.write(json.dumps(dict(key=r["key"], ds=r["ds"], ok=True, labels=", ".join(to_list(post_official(raw))), raw=raw[:300],
                                         prompt_tokens=n_tok, too_long=False), ensure_ascii=False) + "\n")
            fo.flush()
            print(f"fused {min(b + a.batch, len(todo))}/{len(todo)} clips", flush=True)
    print("fusion finished", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--descs"); ap.add_argument("--out"); ap.add_argument("--tp", type=int, default=2)
    ap.add_argument("--gpu_mem", type=float, default=0.85); ap.add_argument("--max_model_len", type=int, default=12288)
    ap.add_argument("--batch", type=int, default=64); ap.add_argument("--hours", type=float, default=10.0)
    ap.add_argument("--time_n", type=int, default=0); ap.add_argument("--time_out", default="")
    main(ap.parse_args())
