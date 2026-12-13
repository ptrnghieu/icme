"""N sampled answers per clip from a released AffectGPT-family checkpoint on OV-MERD+ (v21, 2026-12-13; derived from v13_agrl_timing.py).
Used for the label-free diversity probe (notebook 36) and the single-answer reproduction: --n 16 for the probe, --n 1 for reproduction.
Each answer is one call of the official Chat.answer_sample with the official sampling settings (top-p 0.9, temperature 1, do_sample),
seed = 1000 * clip index + answer index; the encoders run once per clip. Sample 0 is the official single answer.
--cfg chooses the release config: the Stage-2 (RL) config for AffectGPT-RL, the Stage-1 config (arch affectgpt) for AffectGPT.
Original header of v13 follows.
Latency of the released AffectGPT-RL Stage-2 model on OV-MERD+ clips, on two T4 GPUs (descriptive, 2026-12-09).
Runs in a Python 3.10 venv with the versions validated by the authors (torch 2.8.0, transformers 4.53.2, peft 0.15.2, trl 0.19.1).
Follows inference_hybird.py of zeroQiaoba/AffectGPT (AffectGPT-RL) for one checkpoint, with three stated deviations forced by the T4:
  - the LLM (Qwen2.5-7B-Instruct + LoRA r=16, unmerged as released) is loaded in float16 instead of bfloat16 (T4 has no bfloat16)
    and split over the two GPUs (device_map auto); the encoders, Q-Formers and projections stay on GPU 0;
  - nothing else changes: face_or_frame 'multiface_audio_face_text', 8 OpenFace face frames, 8 audio clips, the official prompt
    ('Please recognize all possible emotional states of the character.'), sampling do_sample=True, top_p 0.9, temperature 1,
    max_new_tokens 1200, max_length 2000, autocast float16 as in the released Chat.
Per clip (after one warm-up clip): t_load (face npy, wav and the one video frame the official loop decodes; CPU), t_encode (audio,
face and multimodal Q-Formers), t_prefill (answer_sample with max_new_tokens=1: prompt embedding + prefill + first token),
t_generate (the official answer_sample call), output tokens. torch.cuda.synchronize() around every timed block.
Writes timings to --out (no text) and the responses to --texts ({key, samples: [response]}, for extraction timing / scoring).
Usage: python v13_agrl_timing.py --repo AffectGPT-RL --ckpt ckpt.pth --names names.txt --models_dir models --out t.jsonl
       --texts texts.jsonl [--warmup 1] [--qa 3] [--hours 8]
"""
import argparse, contextlib, io, json, os, sys, time


def main(a):
    os.chdir(a.repo); sys.path.insert(0, a.repo)
    import torch, transformers
    _orig = transformers.AutoModelForCausalLM.from_pretrained

    cpu = a.device == "cpu"  # CPU mode only for the pipeline test in the container (tiny LLM, no checkpoint)

    def _llm(*args, **kw):  # float16, split over two GPUs (T4); leave room on GPU 0 for the encoders
        kw["torch_dtype"] = torch.float32 if cpu else torch.float16
        if not cpu:
            kw.setdefault("device_map", "auto")
            kw.setdefault("max_memory", {0: a.mem0, 1: a.mem1})
        return _orig(*args, **kw)
    transformers.AutoModelForCausalLM.from_pretrained = _llm

    import config  # noqa: F401  (paths: models/ and dataset/ inside the repo, linked by the notebook)
    from my_affectgpt.common.config import Config
    from my_affectgpt.common.registry import registry
    from my_affectgpt.conversation.conversation_video import Chat
    from my_affectgpt.processors import BaseProcessor
    import importlib
    for mod in ("my_affectgpt.tasks", "my_affectgpt.models", "my_affectgpt.processors", "my_affectgpt.datasets.builders"):
        importlib.import_module(mod)  # registers models, processors and datasets, as the star imports of inference_hybird.py
    from my_affectgpt.datasets.datasets.ovmerdplus_dataset import OVMERDPlus_Dataset

    cfg_path = a.cfg
    cfg = Config(argparse.Namespace(cfg_path=cfg_path, options=None))
    model_cfg, inference_cfg = cfg.model_cfg, cfg.inference_cfg
    model_cfg.bf16_llm = False
    model_cfg.ckpt_3 = a.ckpt
    dev = "cpu" if cpu else "cuda:0"
    t0 = time.time()
    model = registry.get_model_class(model_cfg.arch).from_config(model_cfg)
    # check that the checkpoint really overwrote LoRA and Q-Former weights
    sd = torch.load(a.ckpt, map_location="cpu", weights_only=True)["model"] if a.ckpt else {"lora_none": None}
    own = dict(model.named_parameters()); own.update({k[len("model."):]: v for k, v in model.named_parameters() if k.startswith("model.")})
    hit = [k for k in sd if k in own or ("model." + k) in own]
    n_lora = sum("lora_" in k for k in hit)
    print(f"checkpoint tensors {len(sd)} | matched in model {len(hit)} | LoRA tensors matched {n_lora}", flush=True)
    assert cpu or len(hit) == len(sd), f"checkpoint not applied: {len(sd) - len(hit)} tensors not in the model"  # amendment A1 of probe 6
    del sd
    inner = model.model if hasattr(model, "model") else model  # RL wrapper (Stage 2) vs plain AffectGPT (Stage 1)
    for n, m in inner.named_children():  # everything except the dispatched LLM goes to GPU 0
        if n != "llama_model":
            m.to(dev)
    for n, p in list(inner.named_parameters(recurse=False)):
        p.data = p.data.to(dev)
    for n, b in list(inner.named_buffers(recurse=False)):
        setattr(inner, n, b.to(dev))
    model.eval()
    chat = Chat(inner, model_cfg, device=dev)
    print(f"model ready in {time.time() - t0:.0f}s | LLM device map: {sorted(set(str(v) for v in getattr(inner.llama_model, 'hf_device_map', {}).values()))}", flush=True)

    ds = OVMERDPlus_Dataset()
    face_or_frame = "multiface_audio_face_text"
    ds.needed_data = ds.get_needed_data(face_or_frame)
    ds.vis_processor = BaseProcessor(); ds.img_processor = BaseProcessor()
    vpc, ipc = inference_cfg.get("vis_processor"), inference_cfg.get("img_processor")
    if vpc is not None:
        ds.vis_processor = registry.get_processor_class(vpc.train.name).from_config(vpc.train)
    if ipc is not None:
        ds.img_processor = registry.get_processor_class(ipc.train.name).from_config(ipc.train)
    ds.n_frms = model_cfg.vis_processor.train.n_frms
    user_message = "Please recognize all possible emotional states of the character."
    names = [l.strip() for l in open(a.names) if l.strip()]
    done = {json.loads(l)["key"].split(":", 1)[1] for l in open(a.texts)} if os.path.exists(a.texts) else set()
    fo, ft = open(a.out, "a"), open(a.texts, "a")
    fo.write(json.dumps(dict(kind="meta", ckpt=os.path.basename(a.ckpt), torch=torch.__version__, transformers=transformers.__version__,
                             gpus=[] if cpu else [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())], dtype="float16",
                             clips=len(names), warmup=a.warmup)) + "\n")
    sync = (lambda: None) if cpu else torch.cuda.synchronize
    tok = inner.llama_tokenizer
    t_start = time.time(); n_run = 0
    for i, name in enumerate(names):
        if name in done:
            continue
        if (time.time() - t_start) / 3600 > a.hours:
            print("time budget reached", flush=True); break
        torch.manual_seed(i)
        s = {"name": name}
        sync(); t = time.time()
        sample = ds.read_frame_face_audio_text(ds._get_video_path(s), ds._get_face_path(s), ds._get_audio_path(s), ds._get_image_path(s))
        t_load = time.time() - t
        sync(); t = time.time()
        with torch.no_grad():
            ah, al = chat.postprocess_audio(sample)
            fh, fl = chat.postprocess_face(sample)
            _, il = chat.postprocess_image(sample)
            _, ml = chat.postprocess_multi(fh, ah)
        sync(); t_enc = time.time() - t
        img = {"audio": al, "frame": None, "face": fl, "image": il, "multi": ml}
        prompt = ds.get_prompt_for_multimodal(face_or_frame, ds.name2subtitle[name], user_message)
        quiet = contextlib.redirect_stdout(io.StringIO())
        resps, ntoks = [], []
        sync(); t = time.time()
        for j in range(a.n):
            torch.manual_seed(1000 * i + j)
            with torch.no_grad(), quiet:
                r = chat.answer_sample(prompt=prompt, img_list=img, num_beams=1, temperature=1, do_sample=True, top_p=0.9,
                                       max_new_tokens=a.max_new, max_length=2000)
            resps.append(r); ntoks.append(len(tok(r, add_special_tokens=False).input_ids))
        sync(); t_gen = time.time() - t
        n_run += 1
        fo.write(json.dumps(dict(kind="clip", name=name, n=a.n, t_load=round(t_load, 4), t_encode=round(t_enc, 4), t_generate=round(t_gen, 4),
                                 out_tok=ntoks)) + "\n"); fo.flush()
        ft.write(json.dumps(dict(key=f"OV-MERD+:{name}", ds="OV-MERD+", ok=True, greedy=None, samples=resps,
                                 n_tok=ntoks, ended=[n < a.max_new for n in ntoks]), ensure_ascii=False) + "\n"); ft.flush()
        if n_run <= a.qa:  # QA: read the first answers (notebook output stays private)
            print(f"[QA {n_run}] {name} | gen {t_gen:.1f}s for {a.n} | tok {ntoks[:4]} | {[x[:120] for x in resps[:3]]!r}", flush=True)
        elif n_run % 25 == 0:
            print(f"{n_run} clips, {time.time() - t_start:.0f}s", flush=True)
    fo.write(json.dumps(dict(kind="done", sec=round(time.time() - t_start, 1))) + "\n"); fo.close(); ft.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo"); ap.add_argument("--ckpt"); ap.add_argument("--cfg", required=True); ap.add_argument("--n", type=int, default=16); ap.add_argument("--names"); ap.add_argument("--out"); ap.add_argument("--texts")
    ap.add_argument("--warmup", type=int, default=1); ap.add_argument("--qa", type=int, default=3); ap.add_argument("--hours", type=float, default=8)
    ap.add_argument("--mem0", default="7GiB"); ap.add_argument("--mem1", default="14GiB")
    ap.add_argument("--device", default="cuda"); ap.add_argument("--max_new", type=int, default=1200, help="1200 = official; smaller only for tests")
    main(ap.parse_args())
