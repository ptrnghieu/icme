"""Step 1: 16 sampled descriptions and one greedy description per clip.

    python generation/sample.py --model omni7b --clips data/clips/EmoS.jsonl --seed 1000 --out $W/descriptions.jsonl

The three runs use seeds 1000, 2000 and 3000.
"""

from backbones import BACKBONES, SMALLER_FRAMES, load_backbone
from common import Writer, arguments, batches, read, todo
from prompts import user_prompt


def main():
    a = arguments(__doc__)
    a.add_argument("--clips", required=True)
    a.add_argument("--model", choices=BACKBONES, required=True)
    a.add_argument("--seed", type=int, default=1000)
    a.add_argument("--samples", type=int, default=16)
    a.add_argument("--prompt", choices=("description", "short"), default="description")
    a.add_argument("--modalities", choices=("avt", "at", "vt"), default="avt")
    a.add_argument("--batch", type=int, default=4, help="clips per call")
    a.add_argument("--max-model-len", type=int, default=16384)
    a.add_argument("--max-num-seqs", type=int, default=64)
    args = a.parse_args()
    clips = todo(read(args.clips), args.out)
    if not clips:
        return

    from vllm import LLM, SamplingParams

    backbone = load_backbone(args.model, args.modalities)
    engine = LLM(
        model=backbone.model,
        dtype="half",
        max_model_len=args.max_model_len,
        max_num_seqs=args.max_num_seqs,
        gpu_memory_utilization=0.90,
        enforce_eager=True,
        seed=0,
        tensor_parallel_size=args.gpus,
        disable_custom_all_reduce=True,
        **backbone.engine(),
    )
    stop = dict(max_tokens=backbone.max_tokens, stop_token_ids=backbone.stop_ids())
    sampled = SamplingParams(n=args.samples, temperature=1.0, top_p=1.0, min_p=0.05, seed=args.seed, **stop)
    greedy = SamplingParams(n=1, temperature=0.0, **stop)
    write = Writer(args.out)

    def run(batch, max_pixels=None):
        requests = [
            backbone.request(c, user_prompt(args.prompt, c["subtitle"], args.modalities), max_pixels)
            for c in batch
        ]
        one, many = engine.generate(requests, greedy, use_tqdm=False), engine.generate(
            requests, sampled, use_tqdm=False
        )
        for c, g, s in zip(batch, one, many):
            write(
                id=c["id"],
                greedy=g.outputs[0].text,
                samples=[o.text for o in s.outputs],
                seed=args.seed,
                max_pixels=max_pixels,
            )

    count = 0
    for batch in batches(clips, args.batch):
        try:
            run(batch)
        except Exception as e:
            # some prompt does not fit: clip by clip, with smaller frames if needed
            print("batch failed:", type(e).__name__, str(e)[:200], flush=True)
            for c in batch:
                for max_pixels in SMALLER_FRAMES:
                    try:
                        run([c], max_pixels)
                        break
                    except Exception as e2:
                        print(
                            "clip failed:", c["id"], max_pixels, type(e2).__name__, str(e2)[:200], flush=True
                        )
        count += len(batch)
        print(f"{count}/{len(clips)}", flush=True)


if __name__ == "__main__":
    main()
