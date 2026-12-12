"""Cost of CONSTRUCT as a function of the crowd size N (descriptive, 2026-12-09; same pipeline as the frozen config of
ideas/F1_config_frozen_2026-12-06.md: vLLM 0.34, official description prompt, S2 sampling, official extractor, CONSTRUCT K=12, M=6).

Phases (one engine per process, so the two models never share a GPU):
  gen     : Qwen2.5-Omni-{3B,7B}. Media of each clip is built once (timed: sec_media). For each batch mode B (clips per generate call)
            and each N in --ns, the same clips are sent with SamplingParams(n=N); greedy (n=1, temperature 0) is timed the same way.
            The order of the N values is shuffled per batch (seeded) so drift (thermal, fragmentation) does not line up with N.
            Prefix caching is ON as in the main runs (the N child requests of one call share the prefill), and the prefix and multimodal
            caches are cleared before every timed call, so no call reuses work of an earlier one.
            One warm-up request is excluded. A request with max_tokens=1 ('prefill') measures the time to the first token (multimodal
            input processing, encoders and prompt prefill); decoding time = time(N) - time(prefill). Output: per (B, N) and batch, wall seconds, clips, output tokens, prompt tokens.
            The descriptions of the largest N (and greedy) are written to --texts (scratch, NOT the notebook output) for phase extract.
  extract : Qwen2.5-7B-Instruct (official prompt, temperature 0.7), tensor parallel. Two modes, both timed after a warm-up:
            per-clip (one generate call with the first N descriptions of one clip, for each N) and bulk (all prompts of the largest N
            in chunks of --bulk_clips clips: throughput, seconds per description). Then, on CPU, the CONSTRUCT decode time per clip for
            each N (first N label sets of the clip), and greedy extraction for the single-answer reference.
Additions for the cost tables (2026-12-12, notebook 34; defaults keep the earlier behaviour):
  gen --family minicpmo   MiniCPM-o-2.6 with v1_vllm_omni.build_minicpmo and minicpmo_engine_kwargs (prereg 4, amendment A1).
  gen --joint 1           'joint': the greedy request and the n=max(ns) request of a clip in ONE generate call (MBR needs both).
  gen --usc_self 1        after the timed loop, per clip: the backbone with the clip and the USC prompt over the max(ns) descriptions
                          (v4_usc.usc_text, greedy, at most 32 tokens), timed as 'usc_self'.
  extract --usc_text 1    per clip: Qwen2.5-7B-Instruct with the USC prompt over the descriptions, greedy, 32 tokens ('usc_text').
  extract --decoders 1    CPU time per clip of every decision rule on the extracted label sets: CONSTRUCT, MBR (with greedy), Top-k,
                          Majority, k-of-N (k = 2), Threshold (MultiMER, tau = 0.10; needs --multimer_src), as kind 'dec'.
Only timings and counts are written to --out (no text, no labels): aggregate-safe under the MER terms.
GPU-seconds = wall seconds x number of GPUs used by the engine (--tp).
Usage:
  python v11_timing_n.py gen --model Qwen/Qwen2.5-Omni-3B --tp 1 --items items.jsonl --limit 48 --ns 1,2,4,8,16,32 --batches 1,4
         --out timing_gen_3B.jsonl --texts /tmp/texts_3B.jsonl
  python v11_timing_n.py extract --texts /tmp/texts_3B.jsonl --tp 2 --ns 1,2,4,8,16,32 --mapping wheel_mapping.npz
         --out timing_ext_3B.jsonl
"""
import argparse, json, os, random, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

END_TOKENS = ["<|im_end|>", "<|endoftext|>"]


def make_llm(LLM, **kw):
    """vLLM engine with the defaults of the main runs (prefix caching ON). A request with n=N is fanned out into N child requests
    that share the prompt's prefill only through the prefix cache (vllm 0.34 v1/engine/llm_engine.py add_request), so turning the
    cache off would charge N prefills per clip (amendment 2026-12-09: the first Kaggle run did that; its timings are discarded)."""
    return LLM(**kw), ["prefix_cache_on", "reset_before_each_timed_call"]


def fresh(llm):
    """Clear what an earlier timed call left in the prefix and multimodal caches (not timed), so each call starts cold."""
    llm.reset_prefix_cache()
    if hasattr(llm, "reset_mm_cache"):
        llm.reset_mm_cache()


def gen_phase(a):
    from vllm import LLM, SamplingParams
    from transformers import AutoProcessor
    import v1_vllm_omni
    from v1_vllm_omni import build, build_minicpmo, minicpmo_engine_kwargs, MINICPMO_REV
    if a.prompt_suffix:  # efficiency screen (v14): a shorter-answer instruction appended to the official description prompt
        v1_vllm_omni.PROMPT_OFFICIAL = v1_vllm_omni.PROMPT_OFFICIAL + a.prompt_suffix
    ns = [int(x) for x in a.ns.split(",")]; bs = [int(x) for x in a.batches.split(",")]; nmax = max(ns)
    items = [json.loads(l) for l in open(a.items)][: a.limit]
    if a.family == "minicpmo":
        from transformers import AutoTokenizer
        proc = tk = AutoTokenizer.from_pretrained(a.model, trust_remote_code=True, revision=MINICPMO_REV)
        bld = lambda it, tmp_, mp=None, tt=None: build_minicpmo(it, a.prompt, tk, tmp_, mp, text_turn=tt)  # noqa: E731
        ekw = dict(minicpmo_engine_kwargs("avt"), trust_remote_code=True)
    else:
        proc = AutoProcessor.from_pretrained(a.model); tk = proc.tokenizer
        bld = lambda it, tmp_, mp=None, tt=None: build(it, a.prompt, proc, tmp_, mp, text_turn=tt)  # noqa: E731
        ekw = dict(limit_mm_per_prompt={"audio": 1, "video": 1}, trust_remote_code=False)
    stop_ids = [tk.convert_tokens_to_ids(t) for t in END_TOKENS]
    llm, off = make_llm(LLM, model=a.model, dtype="half", max_model_len=a.max_model_len, max_num_seqs=a.max_num_seqs,
                        gpu_memory_utilization=a.gpu_util, enforce_eager=bool(a.eager),
                        seed=0, tensor_parallel_size=a.tp, disable_custom_all_reduce=True, **ekw)
    sp = {n: SamplingParams(n=n, temperature=1.0, top_p=1.0, min_p=0.05, max_tokens=a.max_new, stop_token_ids=stop_ids, seed=1000)
          for n in ns}
    sp["greedy"] = SamplingParams(n=1, temperature=0.0, max_tokens=a.max_new, stop_token_ids=stop_ids)
    sp["prefill"] = SamplingParams(n=1, temperature=0.0, max_tokens=1)  # time to the first token: input processing, encoders, prefill
    sp_usc = SamplingParams(n=1, temperature=0.0, max_tokens=32, stop_token_ids=stop_ids)
    tmp = tempfile.mkdtemp(); inps, keep = [], []
    fo = open(a.out, "a")
    meta = dict(phase="gen", model=a.model, family=a.family, joint=bool(a.joint), usc_self=bool(a.usc_self), tp=a.tp, cache_off=off, clips=len(items), ns=ns, batches=bs, max_new=a.max_new,
                eager=bool(a.eager), max_pixels=a.max_pixels or None, prompt_suffix=a.prompt_suffix, prompt=a.prompt, tag=a.tag)
    fo.write(json.dumps(dict(kind="meta", **meta)) + "\n")
    for it in items:  # media once per clip
        try:
            inp, sm, shape = bld(it, tmp, a.max_pixels or None)
            inps.append(inp); keep.append(it["key"])
            fo.write(json.dumps(dict(kind="media", sec=round(sm, 3), frames=list(shape))) + "\n")
        except Exception as e:  # noqa: BLE001
            fo.write(json.dumps(dict(kind="media_fail", err=f"{type(e).__name__}: {str(e)[:200]}")) + "\n")
    fo.flush()
    assert inps, "no clip could be read"
    llm.generate(inps[:1], sampling_params=sp[min(ns)], use_tqdm=False)  # warm-up, excluded
    subs = {it["key"]: it.get("sub", "") for it in items}
    texts = {k: {} for k in keep}; rng = random.Random(7); t_start = time.time(); complete = True
    for B in bs:
        for b in range(0, len(inps), B):
            if (time.time() - t_start) / 3600 > a.hours:
                print("time budget reached", flush=True); complete = False; break
            order = ns + ["greedy", "prefill"] + (["joint"] if a.joint else []); rng.shuffle(order)
            for n in order:
                batch = inps[b:b + B]
                try:
                    if n == "joint":  # greedy + the largest N in one call, as MBR needs both (outputs are not kept)
                        fresh(llm); t = time.time()
                        outs = llm.generate(batch + batch, sampling_params=[sp["greedy"]] * len(batch) + [sp[nmax]] * len(batch), use_tqdm=False)
                        w = time.time() - t
                    else:
                        fresh(llm); t = time.time(); outs = llm.generate(batch, sampling_params=sp[n], use_tqdm=False); w = time.time() - t
                except Exception as e:  # noqa: BLE001  (for example a prompt longer than max_model_len)
                    fo.write(json.dumps(dict(kind="gen_fail", B=B, N=n, err=f"{type(e).__name__}: {str(e)[:200]}")) + "\n"); continue
                otok = sum(len(c.token_ids) for o in outs for c in o.outputs)
                ended = sum(c.finish_reason == "stop" for o in outs for c in o.outputs)
                fo.write(json.dumps(dict(kind="gen", B=B, N=n, clips=len(batch), wall=round(w, 4), out_tok=otok, ended=ended,
                                         samples=sum(len(o.outputs) for o in outs),
                                         prompt_tok=sum(len(o.prompt_token_ids) for o in outs))) + "\n")
                if B == bs[-1] and n in (nmax, "greedy"):
                    for k, o in zip(keep[b:b + B], outs):
                        texts[k][str(n)] = [c.text for c in o.outputs]
            fo.flush()
            print(f"B={B}: {min(b + B, len(inps))}/{len(inps)} clips, {time.time() - t_start:.0f}s", flush=True)
    if a.usc_self and complete:  # USC-self: the backbone chooses among the max(ns) descriptions of the clip, with the clip as input
        from v4_usc import usc_text
        from p17_extract_vllm import cut
        from p13_mbr import PROMPT_OFFICIAL
        for it in items:
            k = it["key"]
            if k not in texts or str(nmax) not in texts[k]:
                continue
            tt = usc_text(PROMPT_OFFICIAL.format(sub=it.get("sub", "")), [cut(x, "turn") for x in texts[k][str(nmax)]])
            try:
                inp, _, _ = bld(it, tmp, None, tt); inp.pop("conv", None)
                fresh(llm); t = time.time(); o = llm.generate([inp], sampling_params=sp_usc, use_tqdm=False); w = time.time() - t
                fo.write(json.dumps(dict(kind="usc_self", B=1, wall=round(w, 4), prompt_tok=len(o[0].prompt_token_ids))) + "\n")
            except Exception as e:  # noqa: BLE001
                fo.write(json.dumps(dict(kind="usc_self_fail", err=f"{type(e).__name__}: {str(e)[:200]}")) + "\n")
        fo.flush()
    with open(a.texts, "w") as ft:  # scratch only
        for k in keep:
            if str(nmax) in texts[k]:
                ft.write(json.dumps(dict(key=k, samples=texts[k][str(nmax)], greedy=(texts[k].get("greedy") or [None])[0], sub=subs.get(k, "")),
                                    ensure_ascii=False) + "\n")
    fo.write(json.dumps(dict(kind="done" if complete else "partial", sec_total=round(time.time() - t_start, 1))) + "\n"); fo.close()
    print("gen timing finished" if complete else "gen timing PARTIAL (time budget)", flush=True)


def extract_phase(a):
    from vllm import LLM, SamplingParams
    from transformers import AutoTokenizer
    from p17_extract_vllm import PROMPT_RL, cut, post_official, to_list
    from ew_metric import EW
    from t3_score import Groups, construct_cell
    from p13_mbr import parse
    mid = "Qwen/Qwen2.5-7B-Instruct"; tok = AutoTokenizer.from_pretrained(mid)
    ns = [int(x) for x in a.ns.split(",")]
    R = [json.loads(l) for l in open(a.texts)]
    assert R, "no descriptions from the gen phase"
    P = lambda t: tok.apply_chat_template([{"role": "user", "content": PROMPT_RL.format(reason=cut(t, "turn"))}], tokenize=False,
                                          add_generation_prompt=True)
    llm, off = make_llm(LLM, model=mid, dtype="float16", tensor_parallel_size=a.tp, seed=0, gpu_memory_utilization=a.gpu_util,
                        max_model_len=4096, enforce_eager=bool(a.eager), disable_custom_all_reduce=True)
    sp = SamplingParams(temperature=0.7, top_p=0.8, repetition_penalty=1.05, max_tokens=512, seed=0)
    fo = open(a.out, "a")
    fo.write(json.dumps(dict(kind="meta", phase="extract", model=mid, tp=a.tp, cache_off=off, clips=len(R), ns=ns, tag=a.tag)) + "\n")
    llm.generate([P(R[0]["samples"][0])], sp, use_tqdm=False)  # warm-up
    labels, glabels = {}, {}
    for r in R:  # per-clip mode: one call with the first N descriptions, for each N (shuffled)
        order = ns[:]; random.Random(r["key"]).shuffle(order)
        for n in order:
            ps = [P(t) for t in r["samples"][:n]]
            fresh(llm); t = time.time(); outs = llm.generate(ps, sp, use_tqdm=False); w = time.time() - t
            fo.write(json.dumps(dict(kind="ext_clip", N=n, prompts=len(ps), wall=round(w, 4),
                                     out_tok=sum(len(o.outputs[0].token_ids) for o in outs))) + "\n")
            if n == max(ns):
                labels[r["key"]] = [", ".join(to_list(post_official(o.outputs[0].text))) for o in outs]
        if r.get("greedy") is not None:
            fresh(llm); t = time.time(); og = llm.generate([P(r["greedy"])], sp, use_tqdm=False); w = time.time() - t
            fo.write(json.dumps(dict(kind="ext_clip", N="greedy", prompts=1, wall=round(w, 4))) + "\n")
            glabels[r["key"]] = ", ".join(to_list(post_official(og[0].outputs[0].text)))
        if a.usc_text:  # USC-text: the extractor LLM chooses among the descriptions of the clip
            from v4_usc import usc_text
            from p13_mbr import PROMPT_OFFICIAL
            q = tok.apply_chat_template([{"role": "user", "content": usc_text(PROMPT_OFFICIAL.format(sub=r.get("sub", "")),
                                         [cut(x, "turn") for x in r["samples"][:max(ns)]])}], tokenize=False, add_generation_prompt=True)
            if len(tok(q).input_ids) < 4096 - 40:
                fresh(llm); t = time.time(); llm.generate([q], SamplingParams(temperature=0.0, max_tokens=32), use_tqdm=False); w = time.time() - t
                fo.write(json.dumps(dict(kind="usc_text", wall=round(w, 4))) + "\n")
            else:
                fo.write(json.dumps(dict(kind="usc_text_too_long")) + "\n")
        fo.flush()
    for b in range(0, len(R), a.bulk_clips):  # bulk mode: throughput
        ps = [P(t) for r in R[b:b + a.bulk_clips] for t in r["samples"]]
        fresh(llm); t = time.time(); llm.generate(ps, sp, use_tqdm=False); w = time.time() - t
        fo.write(json.dumps(dict(kind="ext_bulk", prompts=len(ps), wall=round(w, 4))) + "\n"); fo.flush()
    ew = EW(a.mapping); G = Groups(ew)  # CONSTRUCT decode on CPU
    for k, L in labels.items():
        S = [parse(x) for x in L]
        for n in ns:
            t = time.perf_counter(); y = construct_cell(S[:n], [], G, ew); w = time.perf_counter() - t
            fo.write(json.dumps(dict(kind="decode", N=n, sec=w, size=len(y))) + "\n")
    if a.decoders:  # every decision rule on the max(ns) label sets of each clip (CPU)
        from v7_addendum4 import kofn, mbr_pick
        from p13_mbr import decode as p13_decode
        NM = None
        if a.multimer_src:
            from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule
            NM = load_norm_map(a.multimer_src)
        for k, L in labels.items():
            S = [parse(x) for x in L]; g = parse(glabels.get(k, "") or "")
            rules = {"CONSTRUCT": lambda: construct_cell(S, [], G, ew), "MBR": lambda: mbr_pick(S, g, G),
                     "TOPK+VOTE": lambda: p13_decode({"greedy": glabels.get(k, ""), "samples": L}, ew), "KOFN": lambda: kofn(S, 2)}
            if NM is not None:
                rules["THR"] = lambda: multimer_rule([[y for y in (mm_normalize(x, NM) for x in s) if y] for s in S], 0.10)
            for name, f in rules.items():
                t = time.perf_counter(); f(); w = time.perf_counter() - t
                fo.write(json.dumps(dict(kind="dec", rule=name, sec=w)) + "\n")
    fo.write(json.dumps(dict(kind="done")) + "\n"); fo.close()
    print("extract timing finished", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("phase", choices=["gen", "extract"])
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--tp", type=int, default=1)
    ap.add_argument("--items"); ap.add_argument("--limit", type=int, default=48); ap.add_argument("--ns", default="1,2,4,8,16,32")
    ap.add_argument("--batches", default="1,4"); ap.add_argument("--out"); ap.add_argument("--texts")
    ap.add_argument("--max_new", type=int, default=512); ap.add_argument("--max_model_len", type=int, default=16384)
    ap.add_argument("--max_num_seqs", type=int, default=64); ap.add_argument("--gpu_util", type=float, default=0.90)
    ap.add_argument("--eager", type=int, default=1); ap.add_argument("--hours", type=float, default=4)
    ap.add_argument("--mapping"); ap.add_argument("--bulk_clips", type=int, default=12)
    ap.add_argument("--max_pixels", type=int, default=0, help="per-frame pixel cap for qwen-omni-utils (0 = default)")
    ap.add_argument("--prompt_suffix", default="", help="text appended to the official description prompt (efficiency screen)")
    ap.add_argument("--tag", default="")
    ap.add_argument("--prompt", choices=["official", "direct", "agrl"], default="official",
                    help="agrl = prompt matched to AffectGPT-RL (v1_vllm_omni.PROMPT_AGRL), for the cost-matched variant")
    ap.add_argument("--family", choices=["qwen_omni", "minicpmo"], default="qwen_omni")
    ap.add_argument("--joint", type=int, default=0); ap.add_argument("--usc_self", type=int, default=0)
    ap.add_argument("--usc_text", type=int, default=0); ap.add_argument("--decoders", type=int, default=0)
    ap.add_argument("--multimer_src", default="")
    a = ap.parse_args()
    (gen_phase if a.phase == "gen" else extract_phase)(a)
