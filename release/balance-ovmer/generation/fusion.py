"""LLM fusion: one list of emotion words written by Qwen2.5-7B-Instruct from the 16 descriptions.

python generation/fusion.py --descriptions $W/descriptions.jsonl --out $W/fusion.jsonl
"""

from common import Writer, arguments, batches, read, text_engine, todo
from prompts import fusion_prompt, label_list

MAX_MODEL_LEN, MAX_TOKENS = 12288, 128


def main():
    a = arguments(__doc__)
    a.add_argument("--descriptions", required=True)
    a.add_argument("--batch", type=int, default=64)
    args = a.parse_args()
    clips = todo(read(args.descriptions), args.out)
    if not clips:
        return
    from vllm import SamplingParams

    engine, chat, tokenizer = text_engine(args.gpus, MAX_MODEL_LEN)
    sampling, write = SamplingParams(temperature=0.0, max_tokens=MAX_TOKENS), Writer(args.out)
    for batch in batches(clips, args.batch):
        prompts = {c["id"]: chat(fusion_prompt(c["samples"])) for c in batch}
        fits = [
            i for i, p in prompts.items() if len(tokenizer(p).input_ids) <= MAX_MODEL_LEN - MAX_TOKENS - 2
        ]
        words = dict(
            zip(
                fits,
                (
                    label_list(o.outputs[0].text)
                    for o in engine.generate([prompts[i] for i in fits], sampling)
                ),
            )
        )
        for i in prompts:
            write(id=i, words=words.get(i, ""))


if __name__ == "__main__":
    main()
