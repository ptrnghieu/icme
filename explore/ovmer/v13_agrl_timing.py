"""Latency of the released AffectGPT-RL Stage-2 model on OV-MERD+ clips, on two T4 GPUs (descriptive, 2026-12-09).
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
Raw-video mode (--openface BIN --raw_tmp DIR, 2026-12-17): before t_load, each clip is preprocessed from its mp4 exactly as the
MER tools do (toolkit/utils/functions.py func_split_audio_from_video_16k: ffmpeg -ar 16000 -ac 1; feature_extraction/visual/
extract_openface.py, 'videoOne': OpenFace FeatureExtraction -f <video> -out_dir <dir>, aligned faces packed into <name>.npy with
cv2.imread, temporary folder deleted), timed as t_audio and t_face, and the model reads these fresh files instead of the released
pre-extracted ones. Label-free checks per clip: face frames fresh / released, mean absolute pixel difference on common frames.
Writes timings to --out (no text) and the responses to --texts ({key, samples: [response]}, for extraction timing / scoring).
Usage: python v13_agrl_timing.py --repo AffectGPT-RL --ckpt ckpt.pth --names names.txt --models_dir models --out t.jsonl
       --texts texts.jsonl [--warmup 1] [--qa 3] [--hours 8]
"""
import argparse, contextlib, glob, io, json, os, shutil, subprocess, sys, time


def preprocess(video, name, tmp, of_bin):
    """MER-tools preprocessing of one raw clip; returns (wav or None, face_npy or None, t_audio, t_face, n_faces)."""
    import cv2
    import numpy as np
    wav = os.path.join(tmp, "audio", name + ".wav"); os.makedirs(os.path.dirname(wav), exist_ok=True)
    t = time.time()
    subprocess.run(["ffmpeg", "-loglevel", "quiet", "-y", "-i", video, "-ar", "16000", "-ac", "1", wav])
    t_audio = time.time() - t
    if not os.path.exists(wav) or os.path.getsize(wav) < 1000:  # no audio track: the caller falls back to the released wav
        wav = None
    t = time.time()
    od = os.path.join(tmp, "openface_tmp", name)
    subprocess.run([of_bin, "-f", video, "-out_dir", od], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    frames = []
    for d in glob.glob(od + "/*_aligned"):
        frames += [cv2.imread(os.path.join(d, f)) for f in sorted(os.listdir(d))]
    npy = os.path.join(tmp, "openface_face", name, name + ".npy"); os.makedirs(os.path.dirname(npy), exist_ok=True)
    np.save(npy, frames)
    shutil.rmtree(od, ignore_errors=True)
    t_face = time.time() - t
    return wav, (npy if frames else None), t_audio, t_face, len(frames)


def face_check(fresh, released):
    """Frame counts and mean absolute pixel difference on the common frames (label-free check of the preprocessing)."""
    import numpy as np
    a = np.load(fresh) if fresh else np.zeros((0,)); b = np.load(released) if os.path.exists(released) else np.zeros((0,))
    n = min(len(a), len(b))
    mad = float(np.abs(a[:n].astype(np.int16) - b[:n].astype(np.int16)).mean()) if n and a[0].shape == b[0].shape else None
    return int(len(b)), (round(mad, 2) if mad is not None else None)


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

    cfg_path = "train_configs/mercaptionplus_outputhybird_bestsetup_bestfusion_face_r1stage2_mer25ov1000_continue60_g4_formatbeta00_ovlabel_numrestrict3.yaml"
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
    assert cpu or (n_lora > 0 and len(hit) > 0.9 * len(sd)), "checkpoint not applied"
    del sd
    inner = model.model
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
    done = {json.loads(l)["name"] for l in open(a.out) if json.loads(l).get("kind") == "clip"} if os.path.exists(a.out) else set()
    fo, ft = open(a.out, "a"), open(a.texts, "a")
    fo.write(json.dumps(dict(kind="meta", raw_video=bool(a.openface), ckpt=os.path.basename(a.ckpt), torch=torch.__version__, transformers=transformers.__version__,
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
        extra, face_p, audio_p = {}, ds._get_face_path(s), ds._get_audio_path(s)
        if a.openface:  # raw-video mode: preprocess the mp4 now, timed; fall back to the released face file only if no face was found
            wav, npy, t_aud, t_face, n_face = preprocess(ds._get_video_path(s), name, a.raw_tmp, a.openface)
            n_rel, mad = face_check(npy, face_p)
            extra = dict(t_audio=round(t_aud, 4), t_face=round(t_face, 4), n_face=n_face, n_face_released=n_rel, face_mad=mad,
                         face_fallback=npy is None, audio_fallback=wav is None)
            audio_p, face_p = (wav or audio_p), (npy or face_p)
        sync(); t = time.time()
        sample = ds.read_frame_face_audio_text(ds._get_video_path(s), face_p, audio_p, ds._get_image_path(s))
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
        with torch.no_grad(), quiet:
            sync(); t = time.time()
            chat.answer_sample(prompt=prompt, img_list=img, num_beams=1, temperature=1, do_sample=True, top_p=0.9,
                               max_new_tokens=1, max_length=2000)
            sync(); t_pre = time.time() - t
            t = time.time()
            resp = chat.answer_sample(prompt=prompt, img_list=img, num_beams=1, temperature=1, do_sample=True, top_p=0.9,
                                      max_new_tokens=a.max_new, max_length=2000)
            sync(); t_gen = time.time() - t
        n_tok = len(tok(resp, add_special_tokens=False).input_ids)
        warm = n_run < a.warmup; n_run += 1
        fo.write(json.dumps(dict(kind="warmup" if warm else "clip", name=name, t_load=round(t_load, 4), t_encode=round(t_enc, 4),
                                 t_prefill=round(t_pre, 4), t_generate=round(t_gen, 4), out_tok=n_tok, **extra)) + "\n"); fo.flush()
        ft.write(json.dumps(dict(key=f"OV-MERD+:{name}", ds="OV-MERD+", ok=True, greedy=None, samples=[resp]), ensure_ascii=False) + "\n"); ft.flush()
        if n_run <= a.qa:  # QA: read the first answers (notebook output stays private)
            print(f"[QA {n_run}] {name} | {extra} | load {t_load:.2f}s enc {t_enc:.2f}s prefill {t_pre:.2f}s gen {t_gen:.2f}s tok {n_tok} | {resp[:300]!r}", flush=True)
        elif n_run % 25 == 0:
            print(f"{n_run} clips, {time.time() - t_start:.0f}s", flush=True)
    fo.write(json.dumps(dict(kind="done", sec=round(time.time() - t_start, 1))) + "\n"); fo.close(); ft.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo"); ap.add_argument("--ckpt"); ap.add_argument("--names"); ap.add_argument("--out"); ap.add_argument("--texts")
    ap.add_argument("--warmup", type=int, default=1); ap.add_argument("--qa", type=int, default=3); ap.add_argument("--hours", type=float, default=8)
    ap.add_argument("--mem0", default="7GiB"); ap.add_argument("--mem1", default="14GiB")
    ap.add_argument("--openface", default="", help="OpenFace FeatureExtraction binary: raw-video mode"); ap.add_argument("--raw_tmp", default="/tmp/agrl_raw")
    ap.add_argument("--device", default="cuda"); ap.add_argument("--max_new", type=int, default=1200, help="1200 = official; smaller only for tests")
    main(ap.parse_args())
