"""Are the answers that vLLM wrote on two T4 GPUs what Gemma 4 E4B itself would write? The reference (transformers in bf16 on a CPU, see g4_reference.py) reads the same prompt, frames and
audio, then scores a stored greedy answer token by token. A faithful engine picks the reference's first choice at almost every token and loses only near-ties.
Usage: python g4_check_answers.py MODEL_DIR CONFIG_DIR CLIP_DIR ANSWERS ITEMS
  CLIP_DIR: MELD clips dia<D>_utt<U>.mp4; ANSWERS: output lines of v1_vllm_omni.py (EmoS-MELD); ITEMS: subtitles {key, sub}. Prints numbers only."""
import glob, json, os, sys, tempfile

import torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v1_vllm_omni as V  # noqa: E402
from g4_reference import load  # noqa: E402


def media(proc, inp):
    """Prompt ids and model inputs from vLLM's own processor. It hands over raw 0-255 pixels and scales them on the GPU, so they are scaled here."""
    one = lambda x: x[0] if isinstance(x, list) else x  # noqa: E731
    o = proc(inp["prompt_token_ids"], proc.info.parse_mm_data(inp["multi_modal_data"])); d = {k: one(v) for k, v in o["mm_kwargs"].get_data().items()}
    p = d["pixel_values_videos"]; assert p.dtype == torch.uint8; p = p.reshape(-1, *p.shape[-2:]).float() / 255
    q = d["pixel_position_ids_videos"]; a = d["input_features_padded"]; m = d["input_features_mask"]
    return o["prompt_token_ids"], p.to(torch.bfloat16), q.reshape(-1, *q.shape[-2:]), a.reshape(1, -1, a.shape[-1]).to(torch.bfloat16), m.reshape(1, -1).bool()


if __name__ == "__main__":
    from transformers import AutoTokenizer
    from vllm.config import ModelConfig
    from vllm.multimodal import MULTIMODAL_REGISTRY
    weights, conf, clips, answers, items = sys.argv[1:6]; torch.set_num_threads(os.cpu_count()); tok = AutoTokenizer.from_pretrained(conf); tmp = tempfile.mkdtemp()
    proc = MULTIMODAL_REGISTRY.create_processor(ModelConfig(model=conf, tokenizer=conf, dtype="float32", seed=0, max_model_len=16384,
                                                            limit_mm_per_prompt=V.gemma4_engine_kwargs()["limit_mm_per_prompt"]))
    sub = {r["key"]: r["sub"] for r in map(json.loads, open(items))}; D = {r["key"]: r for f in answers.split(",") for r in map(json.loads, open(f)) if r.get("ok")}; m = load(weights); S = []
    for c in sorted(glob.glob(f"{clips}/dia*_utt*.mp4")):
        k = "meld:" + os.path.basename(c)[3:-4].replace("_utt", "_")
        if k not in D:
            continue
        P, pix, pos, aud, mask = media(proc, V.build_gemma4({"key": k, "ds": "EmoS-MELD", "video": c, "sub": sub[k]}, "official", tok, tmp)[0]); A = tok.encode(D[k]["greedy"], add_special_tokens=False)[:300]
        with torch.inference_mode():
            v = m.model.get_video_features(pix, pos, num_frames_per_video=torch.tensor([pix.shape[0]]), return_dict=True)
            L = m(input_ids=torch.tensor([P + A]), mm_encoder_outputs={"video": v}, input_features=aud, input_features_mask=mask, logits_to_keep=len(A) + 1).logits[0, :-1].float()
        lp = torch.log_softmax(L, -1); lost = lp.max(-1).values - lp[range(len(A)), torch.tensor(A)]; S.append((float((lost == 0).float().mean()), float(lost.max())))
        print(f"{k}: prompt {len(P)} tokens (T4 {D[k]['prompt_tokens']}), first choice of the reference at {100 * S[-1][0]:.1f}% of {len(A)} tokens, largest lead lost {S[-1][1]:.2f} nat", flush=True)
    print(f"clips {len(S)}, first choice {100 * min(s[0] for s in S):.1f}-{100 * max(s[0] for s in S):.1f}%, largest lead lost {max(s[1] for s in S):.2f} nat")
