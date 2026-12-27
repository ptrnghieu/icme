"""First engine test of Gemma 4 E4B on two T4 GPUs (plan: ideas/F1_gemma4_plan_2026-12-27.md, gates 1-3). No reference label is read.
One engine, four greedy probes:
  text   three questions with a known answer;
  audio  the clip's audio alone (no subtitle in the prompt): transcribe in Chinese, translate into English (prompt of the model card);
  video  the clip's frames alone: describe people, clothing and setting;
  full   the official description prompt with frames, subtitle and audio (24 tokens): checks the prompt tokens only.
Every output line holds the token counts of the expanded prompt and the log-probabilities' mean and finiteness.
summary(): engine and log-probability checks; one <bos> per prompt; visual tokens > 0 and at most 70 per frame; audio tokens = 25 per second;
audio match: share of clips whose translation is closer (F1 of content words) to their own subtitle than to the subtitle of any other clip.
Usage: python g4_probe.py --items smoke.jsonl --out probe.jsonl [--gpu_util 0.9] [--max_num_batched_tokens 0] [--max_num_seqs 64]
       python g4_probe.py --items smoke.jsonl --out probe.jsonl --summary"""
import argparse, json, math, os, re, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
QUESTIONS = [("What is the capital of France? Answer with one word.", "paris"), ("Compute 17 + 25. Answer with the number only.", "42"),
             ("Name the opposite of 'hot' in one word.", "cold")]
ASR = ("Transcribe the following speech segment in Chinese, then translate it into English.\nWhen formatting the answer, first output the "
       "transcription in Chinese, then one newline, then output the string 'English: ', then the translation in English.")
SCENE = "Describe the people, their clothing and the setting in this video in three sentences."
STOP = set("a an the and or but if so of to in on at for with from by as is are was were be been am do does did have has had i you he she it we they "
           "me him her us them my your his its our their this that these those not no yes oh ah well just then what who how why when where "
           "will would can could should shall may might must let s t re ll ve d m don didn isn".split())


def words(t):
    return {w for w in re.findall(r"[a-z]+", t.lower()) if w not in STOP and len(w) > 1}


def f1(a, b):
    return 2 * len(a & b) / (len(a) + len(b)) if a and b else 0.0


def main(a):
    from vllm import LLM, SamplingParams
    from transformers import AutoTokenizer
    import v1_vllm_omni as V
    items = [json.loads(l) for l in open(a.items)]; tmp = tempfile.mkdtemp()
    tok = AutoTokenizer.from_pretrained(a.model, revision=V.GEMMA4_REV)
    t0 = time.time()
    llm = LLM(model=a.model, dtype="half", max_model_len=a.max_model_len, max_num_seqs=a.max_num_seqs, gpu_memory_utilization=a.gpu_util,
              enforce_eager=True, seed=0, tensor_parallel_size=2, disable_custom_all_reduce=True,
              **V.gemma4_engine_kwargs("avt", a.max_num_batched_tokens))
    print(f"engine ready after {time.time() - t0:.0f} s", flush=True)
    jobs = [("text", str(i), V.gemma4_request(q, tok), 0, 0.0) for i, (q, _) in enumerate(QUESTIONS)]
    for i, it in enumerate(items):
        frames, meta, audio, sec = V.gemma4_media(it, tmp); s = min(sec, V.GEMMA4_MAX_AUDIO_S)
        jobs.append(("audio", it["key"], V.gemma4_request(ASR, tok, audio=audio), 0, s))
        if i < a.n_video:
            jobs.append(("video", it["key"], V.gemma4_request(SCENE, tok, frames, meta), len(frames), 0.0))
        jobs.append(("full", it["key"], V.gemma4_request(V.PROMPT_OFFICIAL.format(sub=it.get("sub", "")), tok, frames, meta, audio), len(frames), s))
    with open(a.out, "w", encoding="utf-8") as fo:
        for kind, n in (("text", 128), ("audio", 256), ("video", 200), ("full", 24)):
            J = [j for j in jobs if j[0] == kind]; sp = SamplingParams(temperature=0.0, max_tokens=n, stop_token_ids=V.GEMMA4_STOP, logprobs=1)
            for b in range(0, len(J), 8):
                for j, o in zip(J[b:b + 8], llm.generate([x[2] for x in J[b:b + 8]], sp, use_tqdm=False)):
                    c, ids = o.outputs[0], list(o.prompt_token_ids); lp = [next(iter(p.values())).logprob for p in (c.logprobs or [])]
                    fo.write(json.dumps(dict(kind=kind, key=j[1], text=c.text, ended=c.finish_reason == "stop", n_tok=len(c.token_ids), prompt_tokens=len(ids),
                                             bos=ids.count(V.GEMMA4_BOS), video_tokens=ids.count(V.GEMMA4_VIDEO), audio_tokens=ids.count(V.GEMMA4_AUDIO),
                                             frames=j[3], audio_s=round(j[4], 2), logprob=sum(lp) / len(lp) if lp and all(map(math.isfinite, lp)) else None),
                                        ensure_ascii=False) + "\n")
            print(f"{kind}: {len(J)} requests, {time.time() - t0:.0f} s", flush=True)
    print("probe finished", flush=True)


def summary(items, R):
    """(lines, {gate: passed}); no clip text."""
    by = {k: [r for r in R if r["kind"] == k] for k in ("text", "audio", "video", "full")}
    right = sum(QUESTIONS[int(r["key"])][1] in r["text"].lower() for r in by["text"]); fin = sum(r["logprob"] is not None for r in R)
    g1 = right == 3 and fin == len(R) and len(by["full"]) == len(items) == len(by["audio"])
    bad = [r for r in R if r["bos"] != 1 or not (r["video_tokens"] == 0 if not r["frames"] else 0 < r["video_tokens"] <= 70 * r["frames"])
           or abs(r["audio_tokens"] - 25 * r["audio_s"]) > 2 + 0.02 * 25 * r["audio_s"]]
    sub = {it["key"]: words(it.get("sub", "")) for it in items}
    hyp = {r["key"]: words(r["text"].split("English:")[-1] if "English:" in r["text"] else "") for r in by["audio"]}
    use = [k for k in hyp if len(sub[k]) >= 2]; best = 0; own = other = 0.0
    for k in use:
        o = [f1(hyp[k], sub[m]) for m in sub if m != k and sub[m]]; mine = f1(hyp[k], sub[k]); best += mine > max(o, default=0.0)
        own += mine / len(use); other += sum(o) / max(1, len(o)) / len(use)
    share = best / len(use) if use else 0.0
    return ([f"engine: {right}/3 questions right, finite log-probabilities {fin}/{len(R)}, clips {len(by['full'])}/{len(items)} -> {'PASS' if g1 else 'FAIL'}",
             f"prompt tokens: {len(R) - len(bad)}/{len(R)} prompts with one <bos> and the expected video and audio tokens -> {'PASS' if R and not bad else 'FAIL'}",
             f"audio alone: own subtitle matched best on {best}/{len(use)} clips ({100 * share:.0f}%; chance {100 / max(1, len(items)):.1f}%), mean F1 own {own:.2f}, "
             f"other clips {other:.2f} -> {'PASS' if share >= 0.25 else 'FAIL'}"], {"engine": g1, "tokens": bool(R) and not bad, "audio": share >= 0.25})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--items"); ap.add_argument("--out"); ap.add_argument("--summary", action="store_true")
    ap.add_argument("--model", default="google/gemma-4-E4B-it"); ap.add_argument("--gpu_util", type=float, default=0.9); ap.add_argument("--n_video", type=int, default=8)
    ap.add_argument("--max_num_batched_tokens", type=int, default=0); ap.add_argument("--max_num_seqs", type=int, default=64); ap.add_argument("--max_model_len", type=int, default=8192)
    a = ap.parse_args()
    if a.summary:
        print("\n".join(summary([json.loads(l) for l in open(a.items)], [json.loads(l) for l in open(a.out)])[0]))
    else:
        main(a)
