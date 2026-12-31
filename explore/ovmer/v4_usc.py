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
Family (2026-12-29): --family gemma4 runs USC-self with Gemma 4 E4B (v1_vllm_omni.build_gemma4: frames, the USC text, then the audio). For this
family only a prompt that is too long falls back to Response 0; any other failure is written with ok False, so that the clip is run again, and a
dead engine ends the process (exit code 5) instead of filling the remaining clips with Response 0.
--needle 1 (gemma4) checks that long prompts reach the model intact instead of selecting. (a) A password, one of 15 nouns that occur in no stored answer, is added
to the end of one response (Response 0, 3, 7, 11 or 15) and asked for at the end of the full prompt with video and audio. (b) --ref FILE: the text-only
prompts of g4_reference.jsonl (ids of the prompts by hash, answers and top-5 log-probabilities of the reference implementation, transformers in bf16 on a
CPU, written by g4_reference.py) are answered by this engine and compared. Output lines hold numbers only, no text.
Amendment A3: in self mode, if the engine cannot start at --max_model_len, it retries at 16,320 tokens (fits one T4 for Omni-3B).
Output lines: {key, ds, ok, mode, model, choice, parsed, too_long, raw, prompt_tokens, sec}.
Usage: python v4_usc.py --mode self|text --descs desc_a.jsonl,desc_b.jsonl --items items.jsonl --out usc.jsonl
        [--model Qwen/Qwen2.5-Omni-3B] [--tp 1] [--shard i/n] [--limit N] [--hours H] [--batch 4] [--max_model_len 24576]
"""
import argparse, hashlib, json, os, re, sys, tempfile, time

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


ASK = "One of the responses above ends with a password. Output only that password."
WORDS = "avocado broccoli cactus cathedral flamingo giraffe hippopotamus igloo kangaroo octopus pineapple saxophone submarine tractor zeppelin".split()
SPOTS = (0, 3, 7, 11, 15)


def password(key):
    return WORDS[int(hashlib.sha256(key.encode()).hexdigest(), 16) % len(WORDS)]


def password_text(question, responses, key, j):
    """USC prompt with the clip's password at the end of response j and a question for it in place of the selection."""
    return usc_text(question, [r + (f" Password: {password(key)}." if i == j else "") for i, r in enumerate(responses)]).replace(TAIL, ASK)


def ids_hash(ids):
    return hashlib.sha256(json.dumps(list(ids)).encode()).hexdigest()[:16]


def compare(ref, tokens, lps, choice):
    """This engine against the reference on one prompt. lps: one {token id: log-probability} per output token. ref["pos"]: the first output
    token that is a digit; ref["gap"]: the smallest lead of the chosen token from there to the end of the number, since numbers above 9 take two tokens; delta: mean absolute
    difference at that position over the reference's top-5 tokens."""
    same = 0
    while same < min(len(tokens), len(ref["tokens"])) and tokens[same] == ref["tokens"][same]:
        same += 1
    p = ref["pos"]; d = None
    if same >= p and p < len(lps):
        x = [abs(lps[p][t] - v) for t, v in ref["top"][p] if t in lps[p]]
        d = round(sum(x) / len(x), 3) if x else None
    return dict(choice=choice, ref_choice=ref["choice"], gap=ref["gap"], same_tokens=same, delta=d)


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
    if not todo and not a.ref:
        return
    kw = dict(model=model, dtype="half", max_model_len=a.max_model_len, gpu_memory_utilization=a.gpu_util, enforce_eager=True, seed=0,
              tensor_parallel_size=a.tp, disable_custom_all_reduce=True)
    if a.mode == "self":
        from v1_vllm_omni import (build, build_gemma4, build_minicpmo, GEMMA4_REV, GEMMA4_STOP, gemma4_engine_kwargs, MINICPMO_REV,
                                  minicpmo_engine_kwargs)
        mm_lim = {"audio": 1, "video": 1}
        if a.family == "minicpmo":
            from transformers import AutoTokenizer
            proc = tok = AutoTokenizer.from_pretrained(model, trust_remote_code=True, revision=MINICPMO_REV)
            ek = minicpmo_engine_kwargs("avt"); mm_lim = ek.pop("limit_mm_per_prompt")
            kw.update(trust_remote_code=True, **ek)
        elif a.family == "gemma4":
            from transformers import AutoTokenizer
            proc = tok = AutoTokenizer.from_pretrained(model, revision=GEMMA4_REV)
            ek = gemma4_engine_kwargs("avt", a.batched or None); mm_lim = ek.pop("limit_mm_per_prompt"); kw.update(ek)
            if a.plain:  # no sliding-window cache, no reuse of prefixes: every layer keeps every token
                kw.update(disable_hybrid_kv_cache_manager=True, enable_prefix_caching=False)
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
    strict = a.mode == "self" and a.family == "gemma4"
    if strict:
        stop = GEMMA4_STOP
    sp = SamplingParams(n=1, temperature=0.0, max_tokens=32, stop_token_ids=stop)
    tmp = tempfile.mkdtemp(); t0 = time.time(); n_done = 0
    asked = {k: SPOTS[i % len(SPOTS)] for i, k in enumerate(keys)}

    def make(k):
        it = items[k]; q = PROMPT_OFFICIAL.format(sub=it.get("sub", ""))
        R = [cut(s, "turn") for s in D[k]["samples"][:N_RESP]]
        text = password_text(q, R, k, asked[k]) if a.needle else usc_text(q, R)
        if a.mode == "self":
            if a.family == "minicpmo":
                inp, _, _ = build_minicpmo(it, "official", tok, tmp, None, text_turn=text)
            elif a.family == "gemma4":
                inp, _, _ = build_gemma4(it, "official", tok, tmp, None, text_turn=text)
            else:
                inp, _, _ = build(it, "official", proc, tmp, None, text_turn=text)
            inp.pop("conv", None)
            return inp
        return {"prompt": tok.apply_chat_template([{"role": "user", "content": text}], tokenize=False, add_generation_prompt=True)}

    def rec(k, out=None, err=""):
        if a.needle:
            got = [w for w in WORDS if w in out.outputs[0].text.lower()] if out else []
            return dict(key=k, ds=items[k]["ds"], ok=True, needle=True, asked=asked[k], word=password(k), got=got, found=got == [password(k)],
                        prompt_tokens=len(out.prompt_token_ids) if out else None, err=err[:200])
        if out is None and strict and "maximum" not in err.lower():
            return dict(key=k, ds=items[k]["ds"], ok=False, mode=a.mode, model=model, err=err[:200])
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
                if strict and type(e).__name__ == "EngineDeadError":
                    fo.close(); print("engine dead: leaving", flush=True); os._exit(5)
                print("batch failed:", type(e).__name__, str(e)[:200], "-> one clip at a time", flush=True)
                for k in ks:
                    try:
                        recs.append(rec(k, llm.generate([make(k)], sampling_params=sp, use_tqdm=False)[0]))
                    except Exception as e2:  # noqa: BLE001
                        if strict and type(e2).__name__ == "EngineDeadError":
                            fo.close(); print("engine dead: leaving", flush=True); os._exit(5)
                        recs.append(rec(k, None, f"{type(e2).__name__}: {e2}"))
            for r in recs:
                r["sec"] = round((time.time() - tb) / len(ks), 2); fo.write(json.dumps(r, ensure_ascii=False) + "\n")
            fo.flush(); n_done += len(ks); el = time.time() - t0
            print(f"{n_done}/{len(todo)} clips, {el:.0f}s, {el / n_done:.2f} s/clip", flush=True)
    if a.ref:
        from v1_vllm_omni import gemma4_request
        C = load_descs(a.ref_descs); sub = {r["key"]: r["sub"] for r in map(json.loads, open(a.ref_items))}
        rs = SamplingParams(n=1, temperature=0.0, max_tokens=14, stop_token_ids=stop, logprobs=20)
        with open(a.out, "a") as fo:
            for r in [r for r in map(json.loads, open(a.ref)) if "ref:" + r["key"] not in done]:
                req = gemma4_request(usc_text(PROMPT_OFFICIAL.format(sub=sub[r["key"]]), [cut(s, "turn") for s in C[r["key"]]["samples"][:N_RESP]]), tok)
                o = llm.generate([req], sampling_params=rs, use_tqdm=False)[0].outputs[0]; ids = req["prompt_token_ids"]
                x = compare(r, list(o.token_ids), [{t: v.logprob for t, v in p.items()} for p in o.logprobs], parse_choice(o.text)[0])
                fo.write(json.dumps(dict(key="ref:" + r["key"], ds="ref", ok=True, ref=True, same_prompt=ids_hash(ids) == r["sha"], prompt_tokens=len(ids), **x)) + "\n"); fo.flush()
    print("usc finished", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["self", "text"], required=True)
    for k in ("descs", "items", "out"):
        ap.add_argument("--" + k)
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--tp", type=int, default=1)
    ap.add_argument("--family", choices=["qwen_omni", "minicpmo", "gemma4"], default="qwen_omni")
    ap.add_argument("--shard", default=""); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--hours", type=float, default=99)
    ap.add_argument("--batch", type=int, default=4); ap.add_argument("--max_model_len", type=int, default=24576)
    ap.add_argument("--needle", type=int, default=0); ap.add_argument("--batched", type=int, default=0); ap.add_argument("--plain", type=int, default=0)
    for k in ("ref", "ref_descs", "ref_items"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--max_num_seqs", type=int, default=16); ap.add_argument("--gpu_util", type=float, default=0.95)
    main(ap.parse_args())
