"""Self-verification P(yes) with vLLM (the VF step of the method, ported from t4_verify.py; pre-registered 2026-12-05 in
ideas/F1_vllm_prereg_2026-12-05.md, before any vLLM verification output exists).

Unchanged from t4_verify.py (imported from it): QUESTION, the yes/no token sets, the candidate rule (every distinct in-vocabulary label
of the clip's 16 sampled label lists, ranked by the number of samples that contain it, at most --max_cands = 24).
Input of the model: as v1_vllm_omni.build (qwen-omni-utils frames, audio of the video track, official system prompt); only the text
turn is QUESTION. All candidates of a clip share the same multimodal input, so vLLM's prefix cache reuses the video/audio prefix.
P(yes): one generated position (max_tokens 1, temperature 0) with the top --logprobs (20) log-probabilities of that position;
  l_yes = logsumexp over the yes ids present, l_no likewise; P(yes) = sigmoid(l_yes - l_no).
  If only one side is present in the top 20, the absent side is below the 20th token: P(yes) is set to 1.0 or 0.0 and the case is
  counted (n_one_side); if neither side is present, P(yes) = None (the label is then never filtered).
If a batch fails, its clips are retried one by one, stepping down the resolution (PIXEL_LEVELS), as v1_vllm_omni.py.
Output lines: {key, ds, ok, cands, p_yes, n_one_side, n_none, max_pixels, sec}  (same keys as t4_verify.py plus the counts).
Usage: python v2_verify.py --items items.jsonl --labels labels_S2_X0.jsonl --mapping wheel_mapping.npz --out verify_v_0of2.jsonl
        [--shard i/n] [--limit N] [--hours H] [--batch 4] [--max_cands 24] [--logprobs 20] [--model Qwen/Qwen2.5-Omni-3B]
"""
import argparse, json, math, os, sys, tempfile, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4_verify import NO, QUESTION, YES, candidates  # noqa: E402
from v1_vllm_omni import PIXEL_LEVELS, build  # noqa: E402


def lse(v):
    m = max(v)
    return m + math.log(sum(math.exp(x - m) for x in v))


def p_yes_of(lp, yes_ids, no_ids):
    """(P(yes) or None, one_side flag) from a {token_id: Logprob} dict of one position."""
    ly = [lp[i].logprob for i in yes_ids if i in lp]; ln = [lp[i].logprob for i in no_ids if i in lp]
    if ly and ln:
        return 1 / (1 + math.exp(-(lse(ly) - lse(ln)))), False
    if ly:
        return 1.0, True
    if ln:
        return 0.0, True
    return None, False


def main(a):
    from vllm import LLM, SamplingParams
    from transformers import AutoProcessor
    from ew_metric import EW
    ew = EW(a.mapping)
    items = {json.loads(l)["key"]: json.loads(l) for l in open(a.items)}
    labs = [json.loads(l) for l in open(a.labels)]
    labs = sorted([r for r in labs if r.get("ok") and r["key"] in items], key=lambda r: r["key"])
    if a.shard:
        i, n = map(int, a.shard.split("/")); labs = labs[i::n]
    labs = labs[: (a.limit or None)]
    done = {json.loads(l)["key"] for l in open(a.out) if json.loads(l).get("ok")} if os.path.exists(a.out) else set()
    todo = [r for r in labs if r["key"] not in done]
    print(f"verify (vLLM) | clips {len(labs)} | done {len(labs) - len(todo)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    proc = AutoProcessor.from_pretrained(a.model); tk = proc.tokenizer

    def ids(words):
        return sorted({t[0] for t in (tk.encode(w, add_special_tokens=False) for w in words) if len(t) == 1})
    yes_ids, no_ids = ids(YES), ids(NO)
    assert yes_ids and no_ids, (yes_ids, no_ids)
    print("yes ids", yes_ids, "no ids", no_ids, flush=True)
    llm = LLM(model=a.model, dtype="half", max_model_len=a.max_model_len, max_num_seqs=a.max_num_seqs, gpu_memory_utilization=a.gpu_util,
              limit_mm_per_prompt={"audio": 1, "video": 1}, enforce_eager=True, seed=0, max_logprobs=max(20, a.logprobs))
    sp = SamplingParams(n=1, temperature=0.0, max_tokens=1, logprobs=a.logprobs)
    tmp = tempfile.mkdtemp(); t0 = time.time(); n_done = 0

    def inputs(it, cands, mp):
        """One vLLM input per candidate; the multimodal data object is shared."""
        base, sm, _ = build(it, "official", proc, tmp, mp, text_turn="x")
        out = []
        for lab in cands:
            conv = [base["conv"][0], {"role": "user", "content": [base["conv"][1]["content"][0],
                                                                  {"type": "text", "text": QUESTION.format(sub=it.get("sub", ""), label=lab)}]}]
            out.append({"prompt": proc.apply_chat_template(conv, add_generation_prompt=True, tokenize=False),
                        "multi_modal_data": base["multi_modal_data"], "mm_processor_kwargs": base["mm_processor_kwargs"]})
        return out, sm

    def score(outs):
        ps, one, none = [], 0, 0
        for o in outs:
            p, flag = p_yes_of(o.outputs[0].logprobs[0], yes_ids, no_ids)
            ps.append(None if p is None else round(p, 5)); one += int(flag); none += int(p is None)
        return ps, one, none

    with open(a.out, "a") as fo:
        for b in range(0, len(todo), a.batch):
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached; rerun to resume", flush=True); break
            batch = todo[b:b + a.batch]; P, owner, recs = [], [], {}
            tb = time.time()
            for r in batch:
                it = items[r["key"]]; cands = candidates(r["samples"][:16], ew, a.max_cands)
                recs[r["key"]] = dict(key=r["key"], ds=r["ds"], ok=True, cands=cands, max_pixels=None)
                if not cands:
                    recs[r["key"]].update(p_yes=[], n_one_side=0, n_none=0); continue
                try:
                    inp, _ = inputs(it, cands, None); P += inp; owner += [r["key"]] * len(inp)
                except Exception as e:  # noqa: BLE001
                    recs[r["key"]].update(ok=False, err=f"{type(e).__name__}: {str(e)[:300]}")
            try:
                outs = llm.generate(P, sampling_params=sp, use_tqdm=False) if P else []
                grouped = {}
                for k, o in zip(owner, outs):
                    grouped.setdefault(k, []).append(o)
                for k, os_ in grouped.items():
                    ps, one, none = score(os_); recs[k].update(p_yes=ps, n_one_side=one, n_none=none)
                sec = (time.time() - tb) / len(batch)
                for r in recs.values():
                    r["sec"] = round(sec, 2)
            except Exception as e:  # noqa: BLE001  -> clip by clip, stepping down the resolution
                print("batch failed:", type(e).__name__, str(e)[:300], "-> one clip at a time", flush=True)
                for k in dict.fromkeys(owner):
                    it = items[k]; err = ""; t1 = time.time()
                    for mp in PIXEL_LEVELS:
                        try:
                            inp, _ = inputs(it, recs[k]["cands"], mp)
                            ps, one, none = score(llm.generate(inp, sampling_params=sp, use_tqdm=False))
                            recs[k].update(p_yes=ps, n_one_side=one, n_none=none, max_pixels=mp); err = ""; break
                        except Exception as e2:  # noqa: BLE001
                            err = f"{type(e2).__name__}: {str(e2)[:300]}"; print("clip failed:", k, "max_pixels", mp, err[:200], flush=True)
                    recs[k]["sec"] = round(time.time() - t1, 2)
                    if err:
                        recs[k].update(ok=False, err=err)
            for r in recs.values():
                if r["ok"] and "p_yes" not in r:
                    r.update(ok=False, err="no output")
                fo.write(json.dumps(r, ensure_ascii=False) + "\n")
            fo.flush(); n_done += len(batch); el = time.time() - t0
            print(f"{n_done}/{len(todo)} clips, {el:.0f}s, {el / n_done:.2f} s/clip", flush=True)
    print("verify finished", n_done, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("items", "labels", "mapping", "out"):
        ap.add_argument("--" + k)
    ap.add_argument("--shard", default=""); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--hours", type=float, default=99)
    ap.add_argument("--batch", type=int, default=4); ap.add_argument("--max_cands", type=int, default=24)
    ap.add_argument("--logprobs", type=int, default=20); ap.add_argument("--model", default="Qwen/Qwen2.5-Omni-3B")
    ap.add_argument("--max_model_len", type=int, default=16384); ap.add_argument("--max_num_seqs", type=int, default=64)
    ap.add_argument("--gpu_util", type=float, default=0.90)
    main(ap.parse_args())
