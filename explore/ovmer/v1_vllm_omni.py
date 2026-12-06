"""vLLM smoke test for Qwen2.5-Omni (thinker only) on a Kaggle T4 (exploratory, process v5; not a registered run).

Question: can vLLM replace the transformers generate loop for the inner crowd, with the multimodal prefill computed once per clip
(one request with n samples) instead of once per sample, and is its output comparable?
Inputs are built exactly as in t1_describe.py: qwen-omni-utils frames (default sampling and size; the PIXEL_LEVELS fallback is not
used here), the video's audio track via p17_describe.load_audio (ffmpeg -> librosa 16 kHz), official system prompt, the official
description prompt or PROMPT_DIRECT, English subtitle. The chat text comes from the Qwen2.5-Omni processor's chat template.
Sampling = S2 of t1_describe.py (temperature 1.0, min_p 0.05, no top-p, no top-k); stop at <|im_end|> / <|endoftext|>;
per-request seed 1000 (as block 0 of t1_describe.py; draws differ from transformers, so samples are not identical by design).
Per clip: optional greedy request, then one request with n samples. Clips are sent in batches of --batch clips per generate call.
Output lines: {key, ds, ok, engine, prompt, greedy, greedy_n_tok, greedy_ended, samples, n_tok, ended, prompt_tokens, frames, sec_media,
               sec_greedy, sec_samples (batch generate times divided by the clips in the batch), max_pixels}.
If a batch fails (for example a prompt longer than --max_model_len), its clips are retried one by one, stepping down the frame
resolution as t1_describe.py does after an OOM (PIXEL_LEVELS); the level used is recorded as max_pixels.
Usage: python v1_vllm_omni.py --items items.jsonl --out vllm_official.jsonl --prompt official|direct [--limit N (0 = all)] [--shard i/n]
        [--n 16] [--greedy 1] [--max_new 512] [--batch 4] [--model Qwen/Qwen2.5-Omni-3B] [--max_model_len 16384] [--gpu_util 0.90]
"""
import argparse, json, os, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p13_mbr import PROMPT_OFFICIAL, SYSTEM  # noqa: E402
from p17_describe import load_audio  # noqa: E402

PROMPT_DIRECT = ("Subtitle content of the video: {sub} Please recognize all possible emotional states of the character. "
                 "Answer with a comma-separated list of English emotion words. Output only the list.")  # = t1_describe.PROMPT_DIRECT
END_TOKENS = ["<|im_end|>", "<|endoftext|>"]


PIXEL_LEVELS = [None, 256 * 28 * 28, 128 * 28 * 28]  # = t1_describe.PIXEL_LEVELS


def build(it, prompt, proc, tmp, max_pixels=None, text_turn=None):
    """(vLLM input dict, seconds, frame shape). Frames are the qwen-omni-utils output converted to uint8 (T, H, W, 3).
    text_turn replaces the prompt text (used by v2_verify.py); the chat text is then built by the caller from inp['conv']."""
    from qwen_omni_utils import process_mm_info
    t = time.time()
    video = {"type": "video", "video": it["video"]}
    if max_pixels:
        video["max_pixels"] = max_pixels
    turn = text_turn if text_turn is not None else (PROMPT_DIRECT if prompt == "direct" else PROMPT_OFFICIAL).format(sub=it.get("sub", ""))
    content = [video, {"type": "text", "text": turn}]
    conv = [{"role": "system", "content": [{"type": "text", "text": SYSTEM}]}, {"role": "user", "content": content}]
    text = proc.apply_chat_template(conv, add_generation_prompt=True, tokenize=False)
    _, _, vids = process_mm_info(conv, use_audio_in_video=False)
    v = vids[0]
    frames = v.permute(0, 2, 3, 1).clamp(0, 255).round().to("cpu").numpy().astype("uint8")
    audio = load_audio(it["video"], tmp)
    inp = {"prompt": text, "multi_modal_data": {"video": frames, "audio": (audio, 16000)},
           "mm_processor_kwargs": {"use_audio_in_video": True}}
    if text_turn is not None:
        inp["conv"] = conv
    return inp, time.time() - t, tuple(frames.shape)


def main(a):
    from vllm import LLM, SamplingParams
    from transformers import AutoProcessor
    items = [json.loads(l) for l in open(a.items)]
    if a.shard:
        i, n = map(int, a.shard.split("/")); items = items[i::n]
    items = items[: (a.limit or None)]
    done = set()
    if os.path.exists(a.out):
        done = {json.loads(l)["key"] for l in open(a.out) if json.loads(l).get("ok")}
    todo = [it for it in items if it["key"] not in done]
    print(f"vLLM smoke | prompt {a.prompt} | clips {len(items)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    proc = AutoProcessor.from_pretrained(a.model)
    tk = proc.tokenizer
    stop_ids = [tk.convert_tokens_to_ids(t) for t in END_TOKENS]
    assert all(isinstance(x, int) and x >= 0 for x in stop_ids), stop_ids
    llm = LLM(model=a.model, dtype="half", max_model_len=a.max_model_len, max_num_seqs=a.max_num_seqs,
              gpu_memory_utilization=a.gpu_util, limit_mm_per_prompt={"audio": 1, "video": 1}, enforce_eager=bool(a.eager),
              seed=0, trust_remote_code=False, tensor_parallel_size=a.tp, disable_custom_all_reduce=True)
    sp_samp = SamplingParams(n=a.n, temperature=1.0, top_p=1.0, min_p=0.05, max_tokens=a.max_new, stop_token_ids=stop_ids, seed=1000)
    sp_greedy = SamplingParams(n=1, temperature=0.0, max_tokens=a.max_new, stop_token_ids=stop_ids)
    tmp = tempfile.mkdtemp(); t0 = time.time()

    def unpack(outs):
        txt = [o.text for o in outs]; ntok = [len(o.token_ids) for o in outs]
        ended = [o.finish_reason == "stop" for o in outs]
        return txt, ntok, ended

    with open(a.out, "a") as fo:
        for b in range(0, len(todo), a.batch):
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached", flush=True); break
            batch, inps, recs = todo[b:b + a.batch], [], []
            for it in batch:
                try:
                    inp, sm, shape = build(it, a.prompt, proc, tmp)
                    inps.append(inp); recs.append(dict(key=it["key"], ds=it["ds"], ok=True, cfg=a.cfg, engine="vllm", prompt=a.prompt, model=a.model,
                                                       sec_media=round(sm, 2), frames=list(shape)))
                except Exception as e:  # noqa: BLE001
                    fo.write(json.dumps(dict(key=it["key"], ds=it["ds"], ok=False, engine="vllm", err=f"{type(e).__name__}: {str(e)[:300]}")) + "\n")
            if not inps:
                continue
            def run(inps_):
                tg = time.time()
                g_ = llm.generate(inps_, sampling_params=sp_greedy, use_tqdm=False) if a.greedy else None
                tgr = time.time() - tg; ts = time.time()
                s_ = llm.generate(inps_, sampling_params=sp_samp, use_tqdm=False)
                return g_, s_, tgr, time.time() - ts

            def write(r, g_, s_, j, tgr, tsa, k):
                txt, nt, en = unpack(s_[j].outputs)
                r.update(samples=txt, n_tok=nt, ended=en, prompt_tokens=len(s_[j].prompt_token_ids),
                         sec_greedy=round(tgr / k, 2), sec_samples=round(tsa / k, 2))
                if g_ is not None:
                    gt, gn, ge = unpack(g_[j].outputs)
                    r.update(greedy=gt[0], greedy_n_tok=gn[0], greedy_ended=ge[0])
                fo.write(json.dumps(r, ensure_ascii=False) + "\n")

            try:
                g, s, t_greedy, t_samp = run(inps)
                for j, r in enumerate(recs):
                    write(r, g, s, j, t_greedy, t_samp, len(recs))
            except Exception as e:  # noqa: BLE001  -> retry clip by clip, stepping down the resolution
                print("batch failed:", type(e).__name__, str(e)[:300], "-> one clip at a time", flush=True)
                for r in recs:
                    it = next(x for x in batch if x["key"] == r["key"]); err = ""
                    for mp in PIXEL_LEVELS:
                        try:
                            inp, sm, shape = build(it, a.prompt, proc, tmp, mp)
                            g, s, t_greedy, t_samp = run([inp])
                            r.update(sec_media=round(sm, 2), frames=list(shape), max_pixels=mp)
                            write(r, g, s, 0, t_greedy, t_samp, 1); err = ""; break
                        except Exception as e2:  # noqa: BLE001
                            err = f"{type(e2).__name__}: {str(e2)[:300]}"
                            print("clip failed:", r["key"], "max_pixels", mp, err[:200], flush=True)
                    if err:
                        r.update(ok=False, err=err); fo.write(json.dumps(r) + "\n")
            fo.flush()
            el = time.time() - t0; nd = min(b + a.batch, len(todo))
            print(f"{nd}/{len(todo)} clips, {el:.0f}s, {el / nd:.1f} s/clip (incl. media)", flush=True)
    print("vllm smoke finished", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--items"); ap.add_argument("--out"); ap.add_argument("--prompt", choices=["official", "direct"], default="official")
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--shard", default=""); ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--greedy", type=int, default=1); ap.add_argument("--max_new", type=int, default=512); ap.add_argument("--batch", type=int, default=4)
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--max_model_len", type=int, default=16384)
    ap.add_argument("--max_num_seqs", type=int, default=64); ap.add_argument("--gpu_util", type=float, default=0.90)
    ap.add_argument("--eager", type=int, default=1); ap.add_argument("--hours", type=float, default=3)
    ap.add_argument("--cfg", default="S2", help="tag written to every line (t1_extract.py keeps it)")
    ap.add_argument("--tp", type=int, default=1, help="tensor parallel GPUs (Omni-7B on two T4)")
    main(ap.parse_args())
