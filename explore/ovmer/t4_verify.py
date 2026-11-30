"""Tier 4 (P18): self-verification. For every candidate label of a clip, ask the same MLLM, with the same video, audio and subtitle,
whether the person feels that emotion, and store P(yes) = softmax over the first answer token restricted to {yes, no}.

PRE-REGISTERED 2026-11-30 together with t4_score.py, before any verification score exists.
Model and input: as t1_describe.py (Qwen2.5-Omni-3B thinker, float16 on a T4; frames by qwen-omni-utils defaults; audio of the
video track interleaved; official Qwen2.5-Omni system prompt; English subtitle). Only the text turn differs:
  QUESTION = 'Subtitle content of the video: {sub} Based on the video, the audio and the subtitle, does the person in the video feel
              "{label}"? Answer with yes or no.'
Candidates per clip: every distinct in-vocabulary label (emotion-wheel vocabulary) in the clip's sampled label lists of the given
label file (tier-3 configuration S2/X0), ranked by the number of samples that contain it, at most --max_cands (24).
One forward pass per (clip, candidate), batch 1, logits of the first generated position only. P(yes) = e^{l_yes}/(e^{l_yes}+e^{l_no}),
l_yes = logsumexp over the single-token ids of "Yes"/"yes"/"YES", l_no likewise for "No"/"no"/"NO".
A clip that runs out of memory is retried at lower video resolution (t1_describe.PIXEL_LEVELS); the level is stored.
Output lines: {key, ds, ok, cands, p_yes, max_pixels, sec}. Resume by key.
Usage: python t4_verify.py --items items.jsonl --labels labels_S2_X0.jsonl --mapping wheel_mapping.npz --out verify_0of2.jsonl
        [--shard i/n] [--hours H] [--model ...] [--dtype float16] [--max_cands 24]
"""
import argparse, json, os, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p13_mbr import SYSTEM, parse  # noqa: E402
from p17_describe import load_audio  # noqa: E402
from t1_describe import PIXEL_LEVELS  # noqa: E402

QUESTION = ('Subtitle content of the video: {sub} Based on the video, the audio and the subtitle, does the person in the video feel '
            '"{label}"? Answer with yes or no.')
YES, NO = ("Yes", "yes", "YES"), ("No", "no", "NO")


def candidates(samples, ew, cap):
    cnt = {}
    for t in samples:
        for x in set(parse(t)):
            if ew.in_vocab(x):
                cnt[x] = cnt.get(x, 0) + 1
    return [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0]))][:cap]


def main(a):
    import numpy as np
    import torch
    from transformers import Qwen2_5OmniThinkerForConditionalGeneration, Qwen2_5OmniProcessor
    from qwen_omni_utils import process_mm_info
    from ew_metric import EW
    ew = EW(a.mapping); dt = getattr(torch, a.dtype)
    items = {json.loads(l)["key"]: json.loads(l) for l in open(a.items)}
    labs = [json.loads(l) for l in open(a.labels)]
    labs = [r for r in labs if r.get("ok") and r["key"] in items]
    labs.sort(key=lambda r: r["key"])
    if a.shard:
        i, n = map(int, a.shard.split("/")); labs = labs[i::n]
    done = {json.loads(l)["key"] for l in open(a.out) if json.loads(l).get("ok")} if os.path.exists(a.out) else set()
    todo = [r for r in labs if r["key"] not in done]
    print(f"clips {len(labs)} | done {len(labs) - len(todo)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    proc = Qwen2_5OmniProcessor.from_pretrained(a.model)
    model = Qwen2_5OmniThinkerForConditionalGeneration.from_pretrained(a.model, dtype=dt, attn_implementation="sdpa").to("cuda").eval()
    tk = proc.tokenizer

    def ids(words):
        out = []
        for w in words:
            t = tk.encode(w, add_special_tokens=False)
            if len(t) == 1:
                out.append(t[0])
        return sorted(set(out))
    yes_ids, no_ids = ids(YES), ids(NO)
    assert yes_ids and no_ids, (yes_ids, no_ids)
    print("yes ids", yes_ids, "no ids", no_ids, flush=True)
    tmp = tempfile.mkdtemp(); t0 = time.time(); n = 0

    def verify(it, cands, mp):
        video = {"type": "video", "video": it["video"]}
        if mp:
            video["max_pixels"] = mp
        conv0 = [{"role": "system", "content": [{"type": "text", "text": SYSTEM}]},
                 {"role": "user", "content": [video, {"type": "text", "text": "x"}]}]
        _, img, vid = process_mm_info(conv0, use_audio_in_video=False); aud = [load_audio(it["video"], tmp)]
        out = []
        for lab in cands:
            conv = [conv0[0], {"role": "user", "content": [video, {"type": "text", "text": QUESTION.format(sub=it.get("sub", ""), label=lab)}]}]
            text = proc.apply_chat_template(conv, add_generation_prompt=True, tokenize=False)
            inp = proc(text=text, audio=aud, images=img, videos=vid, return_tensors="pt", padding=True,
                       load_audio_from_video=True, audio_from_video_indices=[0])
            inp = {k: (v.to("cuda").to(dt) if torch.is_floating_point(v) else v.to("cuda")) for k, v in inp.items()}
            with torch.no_grad():
                lg = model(**inp, use_audio_in_video=True, logits_to_keep=1).logits[0, -1].float()
            ly = torch.logsumexp(lg[yes_ids], 0); ln = torch.logsumexp(lg[no_ids], 0)
            out.append(round(float(torch.sigmoid(ly - ln)), 5))
            del inp, lg
        return out

    with open(a.out, "a") as fo:
        for r in todo:
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached; rerun to resume", flush=True); break
            it = items[r["key"]]; cands = candidates(r["samples"], ew, a.max_cands); t1 = time.time(); rec = None
            for mp in PIXEL_LEVELS:
                try:
                    rec = dict(key=r["key"], ds=r["ds"], ok=True, cands=cands, p_yes=verify(it, cands, mp), max_pixels=mp); break
                except torch.cuda.OutOfMemoryError as e:
                    torch.cuda.empty_cache(); print("OOM:", r["key"], "max_pixels", mp, "-> next level", flush=True)
                    rec = dict(key=r["key"], ds=r["ds"], ok=False, err=f"OutOfMemoryError: {str(e)[:200]}")
                except Exception as e:  # noqa: BLE001
                    rec = dict(key=r["key"], ds=r["ds"], ok=False, err=f"{type(e).__name__}: {str(e)[:300]}"); break
            rec["sec"] = round(time.time() - t1, 1)
            if not rec["ok"]:
                print("fail", r["key"], rec["err"], flush=True)
            fo.write(json.dumps(rec, ensure_ascii=False) + "\n"); fo.flush(); n += 1; torch.cuda.empty_cache()
            if n % 10 == 0 or n == len(todo):
                el = time.time() - t0; print(f"{n}/{len(todo)} clips, {el:.0f}s, {el / n:.1f} s/clip", flush=True)
    print("verify finished", n, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("items", "labels", "mapping", "out"):
        ap.add_argument("--" + k)
    ap.add_argument("--shard", default=""); ap.add_argument("--hours", type=float, default=99)
    ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B"); ap.add_argument("--dtype", default="float16")
    ap.add_argument("--max_cands", type=int, default=24)
    main(ap.parse_args())
