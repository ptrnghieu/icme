"""vLLM smoke test for Qwen2.5-Omni (thinker only) on a Kaggle T4 (exploratory, process v5; not a registered run).

Question: can vLLM replace the transformers generate loop for the inner crowd, with the multimodal prefill computed once per clip
(one request with n samples) instead of once per sample, and is its output comparable?
Inputs are built exactly as in t1_describe.py: qwen-omni-utils frames (default sampling and size; the PIXEL_LEVELS fallback is not
used here), the video's audio track via p17_describe.load_audio (ffmpeg -> librosa 16 kHz), official system prompt, the official
description prompt or PROMPT_DIRECT, English subtitle. The chat text comes from the Qwen2.5-Omni processor's chat template.
Sampling = S2 of t1_describe.py (temperature 1.0, min_p 0.05, no top-p, no top-k); stop at <|im_end|> / <|endoftext|>;
per-request seed 1000 (as block 0 of t1_describe.py; draws differ from transformers, so samples are not identical by design).
Per clip: optional greedy request, then one request with n samples. Clips are sent in batches of --batch clips per generate call.
Output lines: {key, ds, ok, seed (since 2026-12-23), engine, prompt, greedy, greedy_n_tok, greedy_ended, samples, n_tok, ended, prompt_tokens, frames, sec_media,
               sec_greedy, sec_samples (batch generate times divided by the clips in the batch), max_pixels}.
If a batch fails (for example a prompt longer than --max_model_len), its clips are retried one by one, stepping down the frame
resolution as t1_describe.py does after an OOM (PIXEL_LEVELS); the level used is recorded as max_pixels.
Modalities (--modalities, added 2026-12-12 for the A+T / V+T cells of the published-systems table): avt (default, unchanged:
frames + the video's audio track + subtitle, use_audio_in_video), at (audio track + subtitle, no frames; the official OV-MER audio prompt
PROMPT_AUDIO of OV-MER/Qwen-Audio/main-audio.py), vt (frames + subtitle, no audio; the official video prompt). Written as 'modalities'.
Family (--family, added 2026-12-12): qwen_omni (default, unchanged) or minicpmo (openbmb/MiniCPM-o-2_6, pinned revision MINICPMO_REV;
the same qwen-omni-utils frames, at most 16 uniformly kept because vLLM's MiniCPM-V/O processor caps a video at 16 frames, the same 16 kHz
audio track and the same prompts; the user turn is '(<video>./</video>)\n(<audio>./</audio>)\n' + prompt as in vLLM's MiniCPM examples,
rendered with the model's own tokenizer chat template; trust_remote_code=True, which vLLM requires for this model).
gemma4 (google/gemma-4-E4B-it, pinned revision GEMMA4_REV, added 2026-12-27; plan ideas/F1_gemma4_plan_2026-12-27.md): the same frames (at
most 32, the number vLLM plans for), their real time stamps, the same 16 kHz audio (at most 30 s, the limit of the model) and the same prompt;
frames before and audio after the text, as the model card asks; no system prompt, thinking off (the default). On a T4, vLLM 0.34 first needs
patch_vllm_t4.py.
Usage: python v1_vllm_omni.py --items items.jsonl --out vllm_official.jsonl --prompt official|direct [--limit N (0 = all)] [--shard i/n]
        [--n 16] [--greedy 1] [--max_new 512] [--batch 4] [--model Qwen/Qwen2.5-Omni-3B] [--max_model_len 16384] [--gpu_util 0.90]
"""
import argparse, json, os, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p13_mbr import PROMPT_OFFICIAL, SYSTEM  # noqa: E402
from p17_describe import load_audio  # noqa: E402

PROMPT_DIRECT = ("Subtitle content of the video: {sub} Please recognize all possible emotional states of the character. "
                 "Answer with a comma-separated list of English emotion words. Output only the list.")  # = t1_describe.PROMPT_DIRECT
# Prompt matched to AffectGPT-RL for the cost comparison (2026-12-12): the user turn of zeroQiaoba/AffectGPT AffectGPT-RL
# my_affectgpt/datasets/datasets/base_dataset.py get_prompt_for_multimodal (subtitle + 'Now, please answer my question ...') with the
# ovlabel question of func_get_qa_ovlabel (line 256) and its training answer form "The character's emotional state is {ovlabel}." (line 263)
# given as the answer format, so a frozen backbone answers as briefly as AffectGPT-RL. The modality placeholders come from each chat template.
PROMPT_AGRL = ("The subtitle of this video is: <Subtitle>{sub}</Subtitle>. Now, please answer my question based on all the provided "
               "information. Please recognize all possible emotional states of the character. Answer in one sentence of the form: "
               "The character's emotional state is <comma-separated emotion words>.")
PROMPTS = ("official", "direct", "agrl")
END_TOKENS = ["<|im_end|>", "<|endoftext|>"]
# Official OV-MER audio prompt (zeroQiaoba/AffectGPT, OV-MER/Qwen-Audio/main-audio.py line 67, subtitle_flag == 'subtitle'; read 2026-12-12)
PROMPT_AUDIO = ("Subtitle content of the audio: {sub}; As an expert in the field of emotions, please focus on the acoustic information and "
                "subtitle content in the audio to discern clues related to the emotions of the individual. Please provide a detailed "
                "description and ultimately predict the emotional state of the individual in the audio.")
MODALITIES = ("avt", "at", "vt")
MINICPMO_REV = "cf0b69a6118cd3b2c90bb37f3f4366e2fba802ab"  # openbmb/MiniCPM-o-2_6 main on 2026-12-12 (HF API)
MINICPMO_MAX_FRAMES = 16  # vllm/model_executor/models/minicpmv.py _MAX_FRAMES_PER_VIDEO (v0.34.0)


MINICPMO_BATCHED_TOKENS = 2048  # amendment A1 of prereg 4: the default 8192 makes vLLM profile 8 dummy 16-frame videos at once (OOM on T4)


def minicpmo_engine_kwargs(modalities="avt", max_num_batched_tokens=None):
    """Engine settings for MiniCPM-o-2.6 on two T4 GPUs (amendment A1 of prereg 4, 2026-12-12): pinned revision; the encoder profiling
    budget equals max_num_batched_tokens, so it is lowered to 2048 (two dummy videos of 16 x 64 tokens instead of eight); the video
    limit carries num_frames 16 so the dummy video matches the real cap. Longer prompts are prefilled in chunks."""
    lim = {"audio": int(modalities != "vt")}
    lim["video"] = {"count": 1, "num_frames": MINICPMO_MAX_FRAMES} if modalities != "at" else 0
    return {"revision": MINICPMO_REV, "tokenizer_revision": MINICPMO_REV, "limit_mm_per_prompt": lim,
            "max_num_batched_tokens": max_num_batched_tokens or MINICPMO_BATCHED_TOKENS}


def keep_frames(n, cap=MINICPMO_MAX_FRAMES):
    """Indices of at most cap frames spread uniformly over n frames (all frames when n <= cap)."""
    if n <= cap:
        return list(range(n))
    return sorted({round(i * (n - 1) / (cap - 1)) for i in range(cap)})


def build_minicpmo(it, prompt, tok, tmp, max_pixels=None, modalities="avt", text_turn=None):
    """MiniCPM-o-2.6 input with the same frames, audio and prompt text as build(); text_turn replaces the prompt (USC-self)."""
    from qwen_omni_utils import process_mm_info
    assert modalities in MODALITIES, modalities
    t = time.time()
    if text_turn is not None:
        turn = text_turn
    elif prompt == "direct":
        turn = PROMPT_DIRECT.format(sub=it.get("sub", ""))
    elif prompt == "agrl":
        turn = PROMPT_AGRL.format(sub=it.get("sub", ""))
    else:
        turn = (PROMPT_AUDIO if modalities == "at" else PROMPT_OFFICIAL).format(sub=it.get("sub", ""))
    mm, shape, ph = {}, (0, 0, 0, 0), []
    if modalities != "at":
        video = {"type": "video", "video": it["video"]}
        if max_pixels:
            video["max_pixels"] = max_pixels
        _, _, vids = process_mm_info([{"role": "user", "content": [video]}], use_audio_in_video=False)
        frames = vids[0].permute(0, 2, 3, 1).clamp(0, 255).round().to("cpu").numpy().astype("uint8")
        frames = frames[keep_frames(len(frames))]
        mm["video"] = frames; shape = tuple(frames.shape); ph.append("(<video>./</video>)")
    if modalities != "vt":
        mm["audio"] = (load_audio(it["video"], tmp), 16000); ph.append("(<audio>./</audio>)")
    msgs = [{"role": "user", "content": "\n".join(ph) + "\n" + turn}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    return {"prompt": text, "multi_modal_data": mm}, time.time() - t, shape


GEMMA4_REV = "4ecc2ba63bcac23ba4a767fc87025b1450f84c9c"  # google/gemma-4-E4B-it main on 2026-12-27 (HF API)
GEMMA4_MAX_FRAMES = 32  # vllm/model_executor/models/gemma4_mm.py _VIDEO_MAX_FRAMES (v0.34.0); 70 visual tokens per frame
GEMMA4_MAX_AUDIO_S = 30  # model card, "Audio and Video Length"
GEMMA4_STOP = [1, 106, 50]  # eos_token_id of generation_config.json: <eos>, <turn|>, <|tool_response>
GEMMA4_BOS, GEMMA4_VIDEO, GEMMA4_AUDIO = 2, 258884, 258881  # <bos>, <|video|>, <|audio|> (config.json)
GEMMA4_BATCHED_TOKENS = 4096  # above the largest video item (32 frames x 78 tokens = 2496)


def gemma4_engine_kwargs(modalities="avt", max_num_batched_tokens=None):
    """Engine settings for Gemma 4 E4B on two T4 GPUs: pinned revision, one video of at most 32 frames and one audio track per request, and the
    only attention backend that takes its 512-wide heads there (Triton, with patch_vllm_t4.py). The checkpoint's config asks for bfloat16 in the
    audio and vision encoders; vLLM builds their linear layers in fp16 and the rest as configured, and the audio encoder then stops with a type
    error, so both encoders are set to fp16 as a whole (embeddings within 0.4% and 1.7% of fp32 on three CREMA-D clips; bfloat16: 2.7%, 6.5%)."""
    return {"revision": GEMMA4_REV, "tokenizer_revision": GEMMA4_REV, "attention_backend": "TRITON_ATTN",
            "hf_overrides": {"audio_config": {"dtype": "float16"}, "vision_config": {"dtype": "float16"}},
            "max_num_batched_tokens": max_num_batched_tokens or GEMMA4_BATCHED_TOKENS,
            "limit_mm_per_prompt": {"image": 0, "audio": int(modalities != "vt"),
                                    "video": {"count": 1, "num_frames": GEMMA4_MAX_FRAMES} if modalities != "at" else 0}}


def gemma4_media(it, tmp, max_pixels=None, modalities="avt"):
    """(frames uint8 (T, H, W, 3), video metadata, audio at 16 kHz, seconds of audio before the 30 s cut); None for a modality left out.
    Frames are those of the other families; the time stamp of frame i is i / sampled frames per second."""
    from qwen_omni_utils import process_mm_info
    frames = meta = audio = None; sec = 0.0
    if modalities != "at":
        video = {"type": "video", "video": it["video"]}
        if max_pixels:
            video["max_pixels"] = max_pixels
        _, _, vids, kw = process_mm_info([{"role": "user", "content": [video]}], use_audio_in_video=False, return_video_kwargs=True)
        frames = vids[0].permute(0, 2, 3, 1).clamp(0, 255).round().to("cpu").numpy().astype("uint8")
        n, fps = len(frames), float(kw["fps"][0]); keep = keep_frames(n, GEMMA4_MAX_FRAMES)
        frames = frames[keep]
        meta = {"fps": fps, "duration": n / fps, "total_num_frames": n, "frames_indices": keep, "video_backend": "opencv", "do_sample_frames": False}
    if modalities != "vt":
        audio = load_audio(it["video"], tmp); sec = len(audio) / 16000
        audio = audio[: GEMMA4_MAX_AUDIO_S * 16000]
    return frames, meta, audio, sec


def gemma4_request(turn, tok, frames=None, meta=None, audio=None):
    """vLLM input: frames, then the text, then the audio, in one user turn of the model's chat template (thinking off)."""
    content = ([{"type": "video"}] if frames is not None else []) + [{"type": "text", "text": turn}] + ([{"type": "audio"}] if audio is not None else [])
    text = tok.apply_chat_template([{"role": "user", "content": content}], tokenize=False, add_generation_prompt=True)
    mm = {}
    if frames is not None:
        mm["video"] = [(frames, meta)]
    if audio is not None:
        mm["audio"] = [(audio, 16000)]
    ids = tok.encode(text, add_special_tokens=False)  # token ids, so that the prompt has exactly one <bos> whatever the engine adds to a string
    assert ids.count(GEMMA4_BOS) == 1 and ids[0] == GEMMA4_BOS, "one <bos> at the start expected"
    return {"prompt_token_ids": ids, **({"multi_modal_data": mm} if mm else {})}


def build_gemma4(it, prompt, tok, tmp, max_pixels=None, modalities="avt", text_turn=None):
    """Gemma 4 input with the same frames, audio and prompt text as build()."""
    assert modalities in MODALITIES, modalities
    t = time.time()
    if text_turn is not None:
        turn = text_turn
    elif prompt == "direct":
        turn = PROMPT_DIRECT.format(sub=it.get("sub", ""))
    elif prompt == "agrl":
        turn = PROMPT_AGRL.format(sub=it.get("sub", ""))
    else:
        turn = (PROMPT_AUDIO if modalities == "at" else PROMPT_OFFICIAL).format(sub=it.get("sub", ""))
    frames, meta, audio, _ = gemma4_media(it, tmp, max_pixels, modalities)
    return gemma4_request(turn, tok, frames, meta, audio), time.time() - t, tuple(frames.shape) if frames is not None else (0, 0, 0, 0)


PIXEL_LEVELS = [None, 256 * 28 * 28, 128 * 28 * 28]  # = t1_describe.PIXEL_LEVELS


def build(it, prompt, proc, tmp, max_pixels=None, text_turn=None, modalities="avt"):
    """(vLLM input dict, seconds, frame shape). Frames are the qwen-omni-utils output converted to uint8 (T, H, W, 3).
    text_turn replaces the prompt text (used by v2_verify.py); the chat text is then built by the caller from inp['conv'].
    modalities: avt (default, unchanged), at (audio + subtitle, PROMPT_AUDIO), vt (frames + subtitle, no audio)."""
    from qwen_omni_utils import process_mm_info
    assert modalities in MODALITIES, modalities
    t = time.time()
    if text_turn is not None:
        turn = text_turn
    elif prompt == "direct":
        turn = PROMPT_DIRECT.format(sub=it.get("sub", ""))
    elif prompt == "agrl":
        turn = PROMPT_AGRL.format(sub=it.get("sub", ""))
    else:
        turn = (PROMPT_AUDIO if modalities == "at" else PROMPT_OFFICIAL).format(sub=it.get("sub", ""))
    if modalities == "at":
        content = [{"type": "audio", "audio": it["video"]}, {"type": "text", "text": turn}]
    else:
        video = {"type": "video", "video": it["video"]}
        if max_pixels:
            video["max_pixels"] = max_pixels
        content = [video, {"type": "text", "text": turn}]
    conv = [{"role": "system", "content": [{"type": "text", "text": SYSTEM}]}, {"role": "user", "content": content}]
    text = proc.apply_chat_template(conv, add_generation_prompt=True, tokenize=False)
    mm, shape = {}, (0, 0, 0, 0)
    if modalities != "at":
        _, _, vids = process_mm_info(conv, use_audio_in_video=False)
        frames = vids[0].permute(0, 2, 3, 1).clamp(0, 255).round().to("cpu").numpy().astype("uint8")
        mm["video"] = frames; shape = tuple(frames.shape)
    if modalities != "vt":
        mm["audio"] = (load_audio(it["video"], tmp), 16000)
    inp = {"prompt": text, "multi_modal_data": mm}
    if modalities == "avt":
        inp["mm_processor_kwargs"] = {"use_audio_in_video": True}
    if text_turn is not None:
        inp["conv"] = conv
    return inp, time.time() - t, shape


def main(a):
    from vllm import LLM, SamplingParams
    from transformers import AutoProcessor
    tmp = tempfile.mkdtemp()
    items = [json.loads(l) for l in open(a.items)]
    if a.shard:
        i, n = map(int, a.shard.split("/")); items = items[i::n]
    items = items[: (a.limit or None)]
    done = set()
    if os.path.exists(a.out):
        done = {json.loads(l)["key"] for l in open(a.out) if json.loads(l).get("ok")}
    tried = {json.loads(l)["key"] for l in open(a.out)} - done if os.path.exists(a.out) else set()
    todo = sorted([it for it in items if it["key"] not in done], key=lambda it: it["key"] in tried)  # clips that failed before come last
    print(f"vLLM smoke | prompt {a.prompt} | modalities {a.modalities} | clips {len(items)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    if a.family == "minicpmo":
        from transformers import AutoTokenizer
        proc = tk = AutoTokenizer.from_pretrained(a.model, trust_remote_code=True, revision=MINICPMO_REV)
        bld = lambda it, mp=None: build_minicpmo(it, a.prompt, tk, tmp, mp, modalities=a.modalities)  # noqa: E731
    elif a.family == "gemma4":
        from transformers import AutoTokenizer
        proc = tk = AutoTokenizer.from_pretrained(a.model, revision=GEMMA4_REV)
        bld = lambda it, mp=None: build_gemma4(it, a.prompt, tk, tmp, mp, modalities=a.modalities)  # noqa: E731
    else:
        proc = AutoProcessor.from_pretrained(a.model)
        tk = proc.tokenizer
        bld = lambda it, mp=None: build(it, a.prompt, proc, tmp, mp, modalities=a.modalities)  # noqa: E731
    stop_ids = GEMMA4_STOP if a.family == "gemma4" else [tk.convert_tokens_to_ids(t) for t in END_TOKENS]
    assert all(isinstance(x, int) and x >= 0 for x in stop_ids), stop_ids
    llm = LLM(model=a.model, dtype="half", max_model_len=a.max_model_len, max_num_seqs=a.max_num_seqs,
              gpu_memory_utilization=a.gpu_util, enforce_eager=bool(a.eager),
              **({} if a.family in ("minicpmo", "gemma4") else {"limit_mm_per_prompt": {"audio": int(a.modalities != "vt"), "video": int(a.modalities != "at")}}),
              seed=0, trust_remote_code=a.family == "minicpmo", tensor_parallel_size=a.tp, disable_custom_all_reduce=True,
              **(minicpmo_engine_kwargs(a.modalities, a.max_num_batched_tokens) if a.family == "minicpmo" else
                 gemma4_engine_kwargs(a.modalities, a.max_num_batched_tokens) if a.family == "gemma4" else {}))
    sp_samp = SamplingParams(n=a.n, temperature=1.0, top_p=1.0, min_p=0.05, max_tokens=a.max_new, stop_token_ids=stop_ids, seed=a.seed)
    sp_greedy = SamplingParams(n=1, temperature=0.0, max_tokens=a.max_new, stop_token_ids=stop_ids)
    t0 = time.time()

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
                    inp, sm, shape = bld(it)
                    inps.append(inp); recs.append(dict(key=it["key"], ds=it["ds"], ok=True, cfg=a.cfg, seed=a.seed, engine="vllm", prompt=a.prompt, model=a.model, family=a.family, modalities=a.modalities,
                                                       sec_media=round(sm, 2), frames=list(shape)))
                except Exception as e:  # noqa: BLE001
                    fo.write(json.dumps(dict(key=it["key"], ds=it["ds"], ok=False, engine="vllm", err=f"{type(e).__name__}: {str(e)[:300]}")) + "\n")
            if not inps:
                continue
            def run(inps_):
                tg = time.time()
                if a.joint and a.greedy:  # one call: a decoding step costs the same for 4 and for 64 sequences; the time is booked under samples
                    o_ = llm.generate([dict(x) for x in inps_] + [dict(x) for x in inps_], sampling_params=[sp_greedy] * len(inps_) + [sp_samp] * len(inps_), use_tqdm=False)
                    assert len(o_) == 2 * len(inps_) and all(len(o.outputs) == 1 for o in o_[:len(inps_)]) and all(len(o.outputs) == a.n for o in o_[len(inps_):])
                    return o_[:len(inps_)], o_[len(inps_):], 0.0, time.time() - tg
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
                if type(e).__name__ == "EngineDeadError":  # nothing can run in this process any more: the caller starts a new one
                    for r in recs:
                        fo.write(json.dumps(dict(key=r["key"], ds=r["ds"], ok=False, engine="vllm", err="EngineDeadError")) + "\n")
                    fo.close(); print("engine dead: leaving", flush=True); os._exit(5)
                print("batch failed:", type(e).__name__, str(e)[:300], "-> one clip at a time", flush=True)
                for r in recs:
                    it = next(x for x in batch if x["key"] == r["key"]); err = ""
                    for mp in PIXEL_LEVELS:
                        try:
                            inp, sm, shape = bld(it, mp)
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
    ap.add_argument("--seed", type=int, default=1000)  # per-request sampling seed (1000 = all earlier runs; addendum 7 item 06 uses 2000, 3000)
    ap.add_argument("--items"); ap.add_argument("--out"); ap.add_argument("--prompt", choices=PROMPTS, default="official")
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--shard", default=""); ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--joint", type=int, default=0, help="1: greedy and sampled requests in one engine call"); ap.add_argument("--greedy", type=int, default=1); ap.add_argument("--max_new", type=int, default=512); ap.add_argument("--batch", type=int, default=4)
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--max_model_len", type=int, default=16384)
    ap.add_argument("--max_num_seqs", type=int, default=64); ap.add_argument("--gpu_util", type=float, default=0.90)
    ap.add_argument("--eager", type=int, default=1); ap.add_argument("--hours", type=float, default=3)
    ap.add_argument("--cfg", default="S2", help="tag written to every line (t1_extract.py keeps it)")
    ap.add_argument("--tp", type=int, default=1, help="tensor parallel GPUs (Omni-7B on two T4)")
    ap.add_argument("--family", choices=["qwen_omni", "minicpmo", "gemma4"], default="qwen_omni")
    ap.add_argument("--max_num_batched_tokens", type=int, default=0, help="MiniCPM-o and Gemma 4 only; 0 = the default of the family")
    ap.add_argument("--modalities", choices=MODALITIES, default="avt", help="avt (default), at (audio + subtitle), vt (frames + subtitle)")
    main(ap.parse_args())
