"""USC baseline (config amendment A1, ideas/F1_config_frozen_2026-12-06.md; pre-registered in ideas/F1_prereg2_2026-12-06.md).
Universal Self-Consistency (Chen et al., arXiv 2311.17311, prompt of Figures 6-7): the 16 sampled descriptions of a clip, numbered
Response 0..15 in stored order and cut as before extraction (p17_extract_vllm.cut, mode 'turn'), are given to an LLM that selects the
most consistent one. The USC prediction of the clip is the extracted label list (X0) of the selected description (scored elsewhere).
Modes:
  self : the backbone that sampled (Qwen2.5-Omni-3B or -7B) selects, with the same video, audio and system prompt as when sampling
         (v1_vllm_omni.build with the USC text as the user turn). {Q} = the official description prompt with the subtitle.
  text : Qwen2.5-7B-Instruct (the extractor model) selects from text only; same {Q}.
Greedy decoding, at most 32 new tokens. Choice = the first 'Response <i>' with 0 <= i < 16 in the output; if none, or if the prompt
does not fit the max_model_len in use, the choice is 0 and the record says why (parsed False / too_long True).
Family (2026-12-12): --family minicpmo runs USC-self with MiniCPM-o-2.6 (v1_vllm_omni.build_minicpmo, same frames/audio as sampling).
Amendment A3: in self mode, if the engine cannot start at --max_model_len, it retries at 16,320 tokens (fits one T4 for Omni-3B).
Output lines: {key, ds, ok, mode, model, choice, parsed, too_long, raw, prompt_tokens, sec}.
Usage: python v4_usc.py --mode self|text --descs desc_a.jsonl,desc_b.jsonl --items items.jsonl --out usc.jsonl
        [--model Qwen/Qwen2.5-Omni-3B] [--tp 1] [--shard i/n] [--limit N] [--hours H] [--batch 4] [--max_model_len 24576]
"""
import argparse, json, os, re, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p13_mbr import PROMPT_OFFICIAL  # noqa: E402
from p17_extract_vllm import cut  # noqa: E402

TEXT_MODEL = "Qwen/Qwen2.5-7B-Instruct"
N_RESP = 16
TAIL = ('Evaluate these responses.\nSelect the most consistent response based on majority consensus.\n'
        'Start your answer with "The most consistent response is Response X" (without quotes).')
PICK = re.compile(r"Response\s*(\d+)")
FALLBACK_LEN = (16320,)  # amendment A3 (ideas/F1_config_frozen_2026-12-06.md)


def usc_text(question, responses):
    body = "\n\n".join(f"Response {i}: {r}" for i, r in enumerate(responses))
    return f"I have generated the following responses to the question: {question}\n\n{body}\n\n{TAIL}"


def parse_choice(raw, n=N_RESP):
    for m in PICK.finditer(raw or ""):
        i = int(m.group(1))
        if 0 <= i < n:
            return i, True
    return 0, False


def load_descs(paths):
    best = {}
    for p in [x for x in paths.split(",") if x]:
        for l in open(p):
            r = json.loads(l)
            if r.get("ok") and len(r.get("samples", [])) >= N_RESP:
                best[r["key"]] = r
    return best


def main(a):
    from vllm import LLM, SamplingParams
    D = load_descs(a.descs)
    items = {json.loads(l)["key"]: json.loads(l) for l in open(a.items)}
    keys = sorted(k for k in D if k in items)
    if a.shard:
        i, n = map(int, a.shard.split("/")); keys = keys[i::n]
    keys = keys[: (a.limit or None)]
    done = {json.loads(l)["key"] for l in open(a.out) if json.loads(l).get("ok")} if os.path.exists(a.out) else set()
    todo = [k for k in keys if k not in done]
    model = a.model if a.mode == "self" else TEXT_MODEL
    print(f"USC {a.mode} | model {model} | clips {len(keys)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    kw = dict(model=model, dtype="half", max_model_len=a.max_model_len, gpu_memory_utilization=a.gpu_util, enforce_eager=True, seed=0,
              tensor_parallel_size=a.tp, disable_custom_all_reduce=True)
    if a.mode == "self":
        from v1_vllm_omni import build, build_minicpmo, MINICPMO_REV, minicpmo_engine_kwargs
        mm_lim = {"audio": 1, "video": 1}
        if a.family == "minicpmo":
            from transformers import AutoTokenizer
            proc = tok = AutoTokenizer.from_pretrained(model, trust_remote_code=True, revision=MINICPMO_REV)
            ek = minicpmo_engine_kwargs("avt"); mm_lim = ek.pop("limit_mm_per_prompt")
            kw.update(trust_remote_code=True, **ek)
        else:
            from transformers import AutoProcessor
            proc = AutoProcessor.from_pretrained(model); tok = proc.tokenizer
        llm = None
        # amendment A3: on one T4 the 3B engine cannot hold 24,576 tokens of KV cache; fall back to the longest length that fits.
        # Prompts longer than the length in use get Response 0 and too_long = True (rule of amendment A1).
        for L in [a.max_model_len] + [x for x in FALLBACK_LEN if x < a.max_model_len]:
            kw["max_model_len"] = L
            try:
                llm = LLM(limit_mm_per_prompt=mm_lim, max_num_seqs=a.max_num_seqs, **kw)
                break
            except Exception as e:  # noqa: BLE001 -> engine start-up failure (KV cache does not fit)
                print(f"engine start failed at max_model_len {L}: {type(e).__name__}: {str(e)[:200]}", flush=True)
                import gc; gc.collect()
        if llm is None:
            raise SystemExit("USC-self: the engine did not start at any max_model_len")
        print(f"USC-self running with max_model_len {kw['max_model_len']}", flush=True)
    else:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(model)
        llm = LLM(**kw)
    stop = [t for t in (tok.convert_tokens_to_ids("<|im_end|>"), tok.convert_tokens_to_ids("<|endoftext|>")) if isinstance(t, int) and t >= 0]
    sp = SamplingParams(n=1, temperature=0.0, max_tokens=32, stop_token_ids=stop)
    tmp = tempfile.mkdtemp(); t0 = time.time(); n_done = 0

    def make(k):
        it = items[k]; q = PROMPT_OFFICIAL.format(sub=it.get("sub", ""))
        text = usc_text(q, [cut(s, "turn") for s in D[k]["samples"][:N_RESP]])
        if a.mode == "self":
            if a.family == "minicpmo":
                inp, _, _ = build_minicpmo(it, "official", tok, tmp, None, text_turn=text)
            else:
                inp, _, _ = build(it, "official", proc, tmp, None, text_turn=text)
            inp.pop("conv", None)
            return inp
        return {"prompt": tok.apply_chat_template([{"role": "user", "content": text}], tokenize=False, add_generation_prompt=True)}

    def rec(k, out=None, err=""):
        r = dict(key=k, ds=items[k]["ds"], ok=True, mode=a.mode, model=model, max_model_len=kw["max_model_len"])
        if out is None:
            r.update(choice=0, parsed=False, too_long=True, raw="", prompt_tokens=None, err=err[:200])
        else:
            raw = out.outputs[0].text; c, ok = parse_choice(raw)
            r.update(choice=c, parsed=ok, too_long=False, raw=raw[:200], prompt_tokens=len(out.prompt_token_ids))
        return r

    with open(a.out, "a") as fo:
        for b in range(0, len(todo), a.batch):
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached; rerun to resume", flush=True); break
            ks = todo[b:b + a.batch]; tb = time.time(); recs = []
            try:
                outs = llm.generate([make(k) for k in ks], sampling_params=sp, use_tqdm=False)
                recs = [rec(k, o) for k, o in zip(ks, outs)]
            except Exception as e:  # noqa: BLE001 -> one clip at a time; a clip that still fails falls back to Response 0
                print("batch failed:", type(e).__name__, str(e)[:200], "-> one clip at a time", flush=True)
                for k in ks:
                    try:
                        recs.append(rec(k, llm.generate([make(k)], sampling_params=sp, use_tqdm=False)[0]))
                    except Exception as e2:  # noqa: BLE001
                        recs.append(rec(k, None, f"{type(e2).__name__}: {e2}"))
            for r in recs:
                r["sec"] = round((time.time() - tb) / len(ks), 2); fo.write(json.dumps(r, ensure_ascii=False) + "\n")
            fo.flush(); n_done += len(ks); el = time.time() - t0
            print(f"{n_done}/{len(todo)} clips, {el:.0f}s, {el / n_done:.2f} s/clip", flush=True)
    print("usc finished", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["self", "text"], required=True)
    for k in ("descs", "items", "out"):
        ap.add_argument("--" + k)
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--tp", type=int, default=1)
    ap.add_argument("--family", choices=["qwen_omni", "minicpmo"], default="qwen_omni")
    ap.add_argument("--shard", default=""); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--hours", type=float, default=99)
    ap.add_argument("--batch", type=int, default=4); ap.add_argument("--max_model_len", type=int, default=24576)
    ap.add_argument("--max_num_seqs", type=int, default=16); ap.add_argument("--gpu_util", type=float, default=0.95)
    main(ap.parse_args())
