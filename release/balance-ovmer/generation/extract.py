"""Step 2: emotion words of every description, with the official extraction prompt.

python generation/extract.py --descriptions $W/descriptions.jsonl --out $W/words.jsonl
"""

from common import Writer, arguments, batches, read, text_engine, todo
from prompts import EXTRACTION, label_list, own_turn


def main():
    a = arguments(__doc__)
    a.add_argument("--descriptions", required=True)
    a.add_argument("--batch", type=int, default=50, help="clips per call")
    args = a.parse_args()
    clips = todo(read(args.descriptions), args.out)
    if not clips:
        return
    from vllm import SamplingParams

    engine, chat, _ = text_engine(args.gpus, 4096, enforce_eager=True)
    sampling, write = SamplingParams(
        temperature=0.7, top_p=0.8, repetition_penalty=1.05, max_tokens=512, seed=0
    ), Writer(args.out)
    for batch in batches(clips, args.batch):
        texts = [[c["greedy"], *c["samples"]] for c in batch]
        outputs = iter(
            engine.generate(
                [chat(EXTRACTION.format(reason=own_turn(t))) for group in texts for t in group], sampling
            )
        )
        for c, group in zip(batch, texts):
            words = [label_list(next(outputs).outputs[0].text) for _ in group]
            write(id=c["id"], greedy=words[0], samples=words[1:])


if __name__ == "__main__":
    main()
