"""Table 8, Figure 7b: seconds per clip, one clip at a time, with the prefix cache cleared before every call.

    python generation/latency.py --model omni7b --clips data/clips/OV.jsonl --out work/latency_omni7b.json

Backbone and extractor run one after the other in separate processes, since they share the GPUs.
"""

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from backbones import BACKBONES, load_backbone
from common import arguments, read, text_engine
from prompts import EXTRACTION, label_list, own_turn, user_prompt

SIZES = (4, 8, 16)


def timed(f):
    start = time.perf_counter()
    result = f()
    return result, time.perf_counter() - start


def generation(args):
    from vllm import LLM, SamplingParams

    backbone = load_backbone(args.model)
    engine = LLM(
        model=backbone.model,
        dtype="half",
        max_model_len=16384,
        max_num_seqs=64,
        gpu_memory_utilization=0.90,
        enforce_eager=True,
        seed=0,
        tensor_parallel_size=args.gpus,
        disable_custom_all_reduce=True,
        **backbone.engine(),
    )
    stop, out = dict(max_tokens=backbone.max_tokens, stop_token_ids=backbone.stop_ids()), []
    settings = {
        "greedy": SamplingParams(temperature=0.0, **stop),
        **{n: SamplingParams(n=n, temperature=1.0, min_p=0.05, seed=1000, **stop) for n in SIZES},
    }
    for clip in list(read(args.clips).values())[: args.n + 1]:
        request, media = timed(lambda: backbone.request(clip, user_prompt(args.prompt, clip["subtitle"])))
        record = dict(media=media, seconds={}, texts={})
        for name, sampling in settings.items():
            engine.reset_prefix_cache()
            answer, record["seconds"][str(name)] = timed(
                lambda: engine.generate([request], sampling, use_tqdm=False)
            )
            record["texts"][str(name)] = [o.text for o in answer[0].outputs]
        out.append(record)
    Path(args.stage_file).write_text(json.dumps(out[1:]))  # the first clip warms the engine up


def extraction(args):
    from vllm import SamplingParams

    engine, chat, _ = text_engine(args.gpus, 4096, enforce_eager=True)
    sampling, records = SamplingParams(
        temperature=0.7, top_p=0.8, repetition_penalty=1.05, max_tokens=512, seed=0
    ), json.loads(Path(args.stage_file).read_text())
    for r in records:
        r["extraction"], r["words"] = {}, {}
        for name, texts in r["texts"].items():
            engine.reset_prefix_cache()
            answer, r["extraction"][name] = timed(
                lambda: engine.generate(
                    [chat(EXTRACTION.format(reason=own_turn(t))) for t in texts], sampling, use_tqdm=False
                )
            )
            r["words"][name] = [label_list(o.outputs[0].text) for o in answer]
    Path(args.stage_file).write_text(json.dumps(records))


def main():
    a = arguments(__doc__)
    a.add_argument("--clips", required=True)
    a.add_argument("--model", choices=BACKBONES, required=True)
    a.add_argument("--prompt", choices=("description", "short"), default="description")
    a.add_argument("--n", type=int, default=48, help="clips")
    a.add_argument("--stage", choices=("generation", "extraction"))
    a.add_argument("--stage-file")
    args = a.parse_args()
    if args.stage:
        return generation(args) if args.stage == "generation" else extraction(args)
    with tempfile.TemporaryDirectory() as folder:
        args.stage_file = f"{folder}/records.json"
        for stage in ("generation", "extraction"):
            subprocess.run(
                [sys.executable, *sys.argv, "--stage", stage, "--stage-file", args.stage_file], check=True
            )
        records = json.loads(Path(args.stage_file).read_text())
    from balance import EmotionWheel, decoders, parse_answer

    wheel = EmotionWheel(Path(__file__).resolve().parent.parent / "data" / "external" / "wheel_mapping.npz")
    result = dict(clips=len(records), gpus=args.gpus, seconds={}, gpu_seconds={})
    for name in ("greedy", *map(str, SIZES)):
        gpu = sum(r["seconds"][name] + r["extraction"][name] for r in records) / len(records)
        decision = 0.0
        if name != "greedy":
            decision = sum(
                timed(lambda: decoders.balance([parse_answer(w) for w in r["words"][name]], wheel))[1]
                for r in records
            ) / len(records)
        label = name if name == "greedy" else f"balance, N = {name}"
        result["seconds"][label] = round(sum(r["media"] for r in records) / len(records) + gpu + decision, 3)
        result["gpu_seconds"][label] = round(args.gpus * gpu, 3)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
