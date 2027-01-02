"""Universal Self-Consistency: an LLM selects the most consistent of the 16 descriptions.

--selector backbone  the sampling model, with the clip (USC in Table 1)
--selector text      Qwen2.5-7B-Instruct, text only (USC with a dagger)
"""

from backbones import BACKBONES, load_backbone
from common import LLM, Writer, arguments, batches, read, todo
from prompts import usc_choice, usc_prompt


def main():
    a = arguments(__doc__)
    a.add_argument("--selector", choices=("backbone", "text"), required=True)
    a.add_argument("--model", choices=BACKBONES)
    a.add_argument("--clips", required=True)
    a.add_argument("--descriptions", required=True)
    a.add_argument("--batch", type=int, default=4)
    a.add_argument("--max-model-len", type=int, default=24576)
    args = a.parse_args()
    about, clips = read(args.clips), todo(read(args.descriptions), args.out)
    if not clips:
        return
    from vllm import LLM as Engine, SamplingParams

    common = dict(
        dtype="half",
        max_model_len=args.max_model_len,
        gpu_memory_utilization=0.95,
        enforce_eager=True,
        seed=0,
        tensor_parallel_size=args.gpus,
        disable_custom_all_reduce=True,
    )
    if args.selector == "backbone":
        backbone = load_backbone(args.model)
        engine, stop = (
            Engine(model=backbone.model, max_num_seqs=16, **common, **backbone.engine()),
            backbone.stop_ids(),
        )

        def request(c):
            return backbone.request(about[c["id"]], usc_prompt(about[c["id"]]["subtitle"], c["samples"]))

    else:
        from transformers import AutoTokenizer

        tokenizer = AutoTokenizer.from_pretrained(LLM)
        engine, stop = Engine(model=LLM, **common), [
            tokenizer.convert_tokens_to_ids(t) for t in ("<|im_end|>", "<|endoftext|>")
        ]

        def request(c):
            text = usc_prompt(about[c["id"]]["subtitle"], c["samples"])
            return {
                "prompt": tokenizer.apply_chat_template(
                    [{"role": "user", "content": text}], tokenize=False, add_generation_prompt=True
                )
            }

    sampling, write, count = (
        SamplingParams(n=1, temperature=0.0, max_tokens=32, stop_token_ids=stop),
        Writer(args.out),
        0,
    )

    def run(batch):
        for c, o in zip(batch, engine.generate([request(c) for c in batch], sampling, use_tqdm=False)):
            write(
                id=c["id"],
                choice=usc_choice(o.outputs[0].text, len(c["samples"])),
                raw=o.outputs[0].text[:200],
            )

    for batch in batches(clips, args.batch):
        try:
            run(batch)
        except Exception:
            for c in batch:
                try:
                    run([c])
                except Exception as e:
                    if "maximum" not in str(e).lower():
                        raise
                    write(id=c["id"], choice=0, raw="")  # prompt longer than the context: Response 0
        count += len(batch)
        print(f"{count}/{len(clips)}", flush=True)


if __name__ == "__main__":
    main()
