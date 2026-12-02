"""P19 probe (GPU): the model's own answer distribution for every (unit, task), read from ONE forward pass (prefill only).

PRE-REGISTERED 2026-12-02 with p19_data.py, p19_score.py and p19_prereg.md, before any model output exists.
Model: Qwen2.5-Omni-3B thinker, float16 on one T4, official Qwen2.5-Omni system prompt, frames by qwen-omni-utils defaults.
Distribution: logits of the first generated position; for every answer option o, l_o = logsumexp over the single-token ids of
its surface variants (digit / class word; see option_ids for which surface variants count); p = softmax_o(l_o).
mass = sum over all those ids of the FULL softmax (format compliance; reported, not used to filter in the primary analysis).
Answer options must have pairwise-disjoint id sets (asserted at start-up).
Inputs per dataset: veatic = target image + silent 5-s segment; affec / cremad = clip with its audio track interleaved;
m3ed = utterance audio + Chinese transcript. A unit that runs out of memory is retried at lower video resolution.
Output lines: {key, ds, ok, res: {task: {p: [...], mass}}, max_pixels, sec}. Resume by key.
Usage: python p19_probe.py --items items.jsonl --out probe_x.jsonl [--sets veatic] [--shard i/n] [--hours H] [--model ...]
"""
import argparse, json, os, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "ovmer"))

SYSTEM = ("You are Qwen, a virtual human developed by the Qwen Team, Alibaba Group, capable of perceiving auditory and visual inputs, "
          "as well as generating text and speech.")  # official Qwen2.5-Omni system prompt (as explore/ovmer/p13_mbr.py)
SCALE = [str(k) for k in range(1, 10)]
V9 = "on a 9-point scale from 1 (very negative) to 9 (very positive), where 5 is neutral. Answer with a single digit."
A9 = "on a 9-point scale from 1 (very calm) to 9 (very excited). Answer with a single digit."
VEATIC_CTX = ("The image is a frame of the video in which the target character is marked with a red circle. The video is a 5-second "
              "silent clip in which this character appears. ")
FELT = "Imagine that you are watching this video. How do you yourself feel after watching it? "
CREMA_OPTS = ["anger", "disgust", "fear", "happy", "neutral", "sad"]  # the CREMA-D response labels
M3ED_OPTS = ["neutral", "happy", "sad", "anger", "disgust", "fear", "surprise"]  # the M3ED labels
TASKS = {
    "veatic_V": (SCALE, VEATIC_CTX + "How does the target character feel in this clip? Rate the character's valence " + V9),
    "veatic_A": (SCALE, VEATIC_CTX + "How does the target character feel in this clip? Rate the character's arousal " + A9),
    "affec_pV": (SCALE, "How does the person in the video feel? Rate the valence of the emotion the person expresses " + V9),
    "affec_pA": (SCALE, "How does the person in the video feel? Rate the arousal of the emotion the person expresses " + A9),
    "affec_fV": (SCALE, FELT + "Rate your own valence " + V9),
    "affec_fA": (SCALE, FELT + "Rate your own arousal " + A9),
    "cremad_cat": (CREMA_OPTS, "Which emotion does the person in the video express? Choose one of: " + ", ".join(CREMA_OPTS)
                   + ". Answer with one word."),
    "m3ed_cat": (M3ED_OPTS, "Subtitle content of the audio: {text} Based on the audio and the subtitle, which emotion does the speaker "
                 "express? Choose one of: " + ", ".join(M3ED_OPTS) + ". Answer with one word."),
}
PIXEL_LEVELS = [None, 256 * 28 * 28, 128 * 28 * 28]


def option_ids(tk, opts):
    """Single-token ids standing for each option. A surface variant ("w", "W", " w", " W") contributes its FIRST token only if
    that token, stripped of the space marker, equals the option or is a prefix of it of >= 3 characters (so generic pieces such as
    "h", "f" or a bare space are never counted). Checked 2026-12-02 on the Qwen2.5-Omni-3B tokenizer: every option keeps >= 1 id (digits: exactly 1)."""
    out = []
    for o in opts:
        ids = set()
        for v in (o, o.capitalize(), " " + o, " " + o.capitalize()):
            t = tk.encode(v, add_special_tokens=False)
            if not t:
                continue
            s = tk.convert_ids_to_tokens(t[0]).replace("\u0120", "").strip()
            if s.lower() == o.lower() or (len(s) >= 3 and o.lower().startswith(s.lower())):
                ids.add(t[0])
        assert ids, f"no usable token for option {o!r}"
        out.append(sorted(ids))
    flat = [i for s in out for i in s]
    assert len(flat) == len(set(flat)), f"answer options share first tokens: {dict(zip(opts, out))}"
    return out


def build(it, task, mp):
    """Conversation content for one (item, task)."""
    content = []
    if it.get("image"):
        content.append({"type": "image", "image": it["image"]})
    if it.get("video"):
        v = {"type": "video", "video": it["video"]}
        if mp:
            v["max_pixels"] = mp
        content.append(v)
    if it.get("audio"):
        content.append({"type": "audio", "audio": it["audio"]})
    content.append({"type": "text", "text": TASKS[task][1].format(text=it.get("text", ""))})
    return [{"role": "system", "content": [{"type": "text", "text": SYSTEM}]}, {"role": "user", "content": content}]


def main(a):
    import torch
    from transformers import Qwen2_5OmniThinkerForConditionalGeneration, Qwen2_5OmniProcessor
    from qwen_omni_utils import process_mm_info
    import librosa
    from p17_describe import load_audio
    dt = getattr(torch, a.dtype)
    items = [json.loads(l) for l in open(a.items)]
    if a.sets:
        items = [r for r in items if r["ds"] in a.sets.split(",")]
    items.sort(key=lambda r: r["key"])
    if a.shard:
        i, n = map(int, a.shard.split("/")); items = items[i::n]
    done = {json.loads(l)["key"] for l in open(a.out) if json.loads(l).get("ok")} if os.path.exists(a.out) else set()
    todo = [r for r in items if r["key"] not in done]
    print(f"units {len(items)} | done {len(items) - len(todo)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    proc = Qwen2_5OmniProcessor.from_pretrained(a.model)
    model = Qwen2_5OmniThinkerForConditionalGeneration.from_pretrained(a.model, dtype=dt, attn_implementation="sdpa").to("cuda").eval()
    ids = {t: option_ids(proc.tokenizer, TASKS[t][0]) for t in TASKS}
    print("answer ids", json.dumps({t: v for t, v in ids.items()}), flush=True)
    tmp = tempfile.mkdtemp(); t0 = time.time(); n = 0

    def run(it, mp):
        conv0 = build(dict(it, audio=None), it["tasks"][0], mp)  # images/frames only; audio is loaded below (see p17_describe.load_audio)
        _, img, vid = process_mm_info(conv0, use_audio_in_video=False); aud = None
        av = bool(it.get("video")) and it["ds"] in ("affec", "cremad")
        kw = {}
        if av:
            aud = [load_audio(it["video"], tmp)]; kw = dict(load_audio_from_video=True, audio_from_video_indices=[0])
        elif it.get("audio"):
            aud = [librosa.load(it["audio"], sr=16000)[0]]
        res = {}
        for task in it["tasks"]:
            text = proc.apply_chat_template(build(it, task, mp), add_generation_prompt=True, tokenize=False)
            inp = proc(text=text, audio=aud or None, images=img, videos=vid, return_tensors="pt", padding=True, **kw)
            inp = {k: (v.to("cuda").to(dt) if torch.is_floating_point(v) else v.to("cuda")) for k, v in inp.items()}
            with torch.no_grad():
                lg = model(**inp, use_audio_in_video=av, logits_to_keep=1).logits[0, -1].float()
            lo = torch.stack([torch.logsumexp(lg[s], 0) for s in ids[task]])
            allp = torch.softmax(lg, 0); mass = float(sum(allp[s].sum() for s in ids[task]))
            res[task] = dict(p=[round(float(x), 6) for x in torch.softmax(lo, 0)], mass=round(mass, 5))
            del inp, lg
        return res

    with open(a.out, "a") as fo:
        for it in todo:
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached; rerun to resume", flush=True); break
            t1 = time.time(); rec = None
            for mp in PIXEL_LEVELS if it.get("video") else [None]:
                try:
                    rec = dict(key=it["key"], ds=it["ds"], ok=True, res=run(it, mp), max_pixels=mp); break
                except torch.cuda.OutOfMemoryError as e:
                    torch.cuda.empty_cache(); print("OOM:", it["key"], "max_pixels", mp, "-> next level", flush=True)
                    rec = dict(key=it["key"], ds=it["ds"], ok=False, err=f"OutOfMemoryError: {str(e)[:200]}")
                except Exception as e:  # noqa: BLE001
                    rec = dict(key=it["key"], ds=it["ds"], ok=False, err=f"{type(e).__name__}: {str(e)[:300]}"); break
            rec["sec"] = round(time.time() - t1, 2)
            if not rec["ok"]:
                print("fail", it["key"], rec["err"], flush=True)
            fo.write(json.dumps(rec, ensure_ascii=False) + "\n"); fo.flush(); n += 1; torch.cuda.empty_cache()
            if n % 50 == 0 or n == len(todo):
                el = time.time() - t0; print(f"{n}/{len(todo)} units, {el:.0f}s, {el / n:.2f} s/unit", flush=True)
    print("probe finished", n, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--items"); ap.add_argument("--out"); ap.add_argument("--sets", default="")
    ap.add_argument("--shard", default=""); ap.add_argument("--hours", type=float, default=99)
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--dtype", default="float16")
    main(ap.parse_args())
