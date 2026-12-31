"""Reference answers of Gemma 4 E4B on long USC prompts, from an implementation that shares nothing with the notebooks' engine: transformers on a CPU, text
only, greedy. The gate of notebooks 45 (USC with Gemma itself) compares vLLM on two T4 GPUs with them (v4_usc.py --ref).
Prompts: USC on ten EmoS-MELD clips spread over the length distribution (run 1 of Gemma 4). Output g4_reference.jsonl holds ids and numbers, no text.
Usage: python g4_reference.py make MODEL_DIR DESCS ITEMS OUT [bf16|fp16] [N] reference (fp16: same prompts with the layers in fp16, to see the rounding noise)
       python g4_reference.py number MODEL_DIR DESCS ITEMS OUT bf16 [N]    can the model find the file number of v4_usc.number_text in such prompts?
The model folder holds config, tokenizer and model.safetensors of google/gemma-4-E4B-it, revision 4ecc2ba6...; weights stay memory-mapped (15 GB of RAM are enough)."""
import json, os, sys, time

import torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p13_mbr import PROMPT_OFFICIAL  # noqa: E402
from p17_extract_vllm import cut  # noqa: E402
from v4_usc import file_number, ids_hash, number_text, parse_choice, SPOTS, usc_text  # noqa: E402

QUANT = [.5, .999, .02, .9, .3, .97, .1, .7, .8, .6]


def load(path, fp16=False):
    import transformers
    from safetensors import safe_open
    cfg = transformers.AutoConfig.from_pretrained(path); cls = getattr(transformers, cfg.architectures[0]); old = torch.nn.Module.register_parameter

    def reg(s, n, p):
        old(s, n, p)
        if p is not None:
            s._parameters[n] = torch.nn.Parameter(p.detach().to("meta"), requires_grad=False)
    torch.nn.Module.register_parameter = reg; torch.set_default_dtype(torch.bfloat16)
    try:
        m = cls(cfg)
    finally:
        torch.nn.Module.register_parameter = old; torch.set_default_dtype(torch.float32)
    f = safe_open(f"{path}/model.safetensors", "pt"); r = m.load_state_dict({k: f.get_tensor(k) for k in f.keys()}, strict=False, assign=True); m.tie_weights()
    left = [k for k, v in m.named_parameters() if v.is_meta]
    # the last layers reuse the keys and values of earlier ones, so their own copies in the checkpoint are not used
    assert not left and r.missing_keys == ["lm_head.weight"] and all(".self_attn." in k for k in r.unexpected_keys), (left[:3], r.missing_keys[:3], r.unexpected_keys[:3])
    if fp16:
        L = m.model.language_model
        for x in L.layers:
            x.to(torch.float16)
        up = lambda a: tuple(up(v) for v in a) if isinstance(a, tuple) else a.half() if torch.is_tensor(a) and a.dtype == torch.bfloat16 else a  # noqa: E731
        for x in L.layers:
            x.register_forward_pre_hook(lambda mod, a, k: (up(a), {n: up(v) for n, v in k.items()}), with_kwargs=True)
        L.norm.register_forward_pre_hook(lambda mod, a: tuple(v.to(torch.bfloat16) for v in a))
    return m.eval()


if __name__ == "__main__":
    mode, path, descs, items, out = sys.argv[1:6]; fp16 = sys.argv[6:7] == ["fp16"]; n = int((sys.argv[7:8] or [len(QUANT)])[0]); torch.set_num_threads(os.cpu_count())
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(path); sub = {r["key"]: r["sub"] for r in map(json.loads, open(items))}
    R = sorted(map(json.loads, open(descs)), key=lambda r: (sum(r["n_tok"]), r["key"])); R = [R[int(q * (len(R) - 1))] for q in QUANT[:n]]
    done = {json.loads(l)["key"] for l in open(out)} if os.path.exists(out) else set(); m = load(path, fp16); print("loaded", flush=True)
    for i, r in enumerate(R):
        if r["key"] in done:
            continue
        q, resp, j = PROMPT_OFFICIAL.format(sub=sub[r["key"]]), [cut(s, "turn") for s in r["samples"][:16]], SPOTS[i % len(SPOTS)]
        text = usc_text(q, resp) if mode == "make" else number_text(q, resp, r["key"], j)
        ids = tok(tok.apply_chat_template([{"role": "user", "content": text}], tokenize=False, add_generation_prompt=True), add_special_tokens=False, return_tensors="pt").input_ids
        t = time.time()
        with torch.inference_mode():
            o = m.generate(input_ids=ids, max_new_tokens=14, do_sample=False, eos_token_id=[1, 106, 50], output_logits=True, return_dict_in_generate=True)
        g = o.sequences[0, ids.shape[1]:].tolist(); txt = tok.decode(g, skip_special_tokens=True)
        if mode == "make":
            pos = next((p for p, x in enumerate(g) if tok.decode([x]).strip().isdigit()), None); assert pos is not None, txt
            end = next(p for p in range(pos, len(g)) if p + 1 == len(g) or not tok.decode([g[p]]).strip().isdigit())  # the token after the number
            top = [[[int(k), round(float(v), 3)] for v, k in zip(*torch.log_softmax(x[0].float(), -1).topk(5))] for x in o.logits]
            rec = dict(key=r["key"], sha=ids_hash(ids[0].tolist()), prompt_tokens=ids.shape[1], tokens=g, choice=parse_choice(txt)[0], pos=pos, gap=round(min(x[0][1] - x[1][1] for x in top[pos:end + 1]), 3), top=top)
        else:
            rec = dict(key=r["key"], prompt_tokens=ids.shape[1], spot=j, number=file_number(r["key"]), got=txt[:12])
        with open(out, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(i, ids.shape[1], repr(txt[:50]), f"{time.time() - t:.0f}s", flush=True)
