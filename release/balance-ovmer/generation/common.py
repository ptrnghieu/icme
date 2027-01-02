"""Shared by the generation scripts: files, resuming, and the text-only LLM."""

import argparse
import json
from pathlib import Path

LLM = "Qwen/Qwen2.5-7B-Instruct"  # official extractor; also text-only USC and LLM fusion


def read(path):
    if not path or not Path(path).exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return {r["id"]: r for r in map(json.loads, f)}


class Writer:
    """Appends one JSON line per clip, so that a job can resume."""

    def __init__(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.f = open(path, "a", encoding="utf-8")

    def __call__(self, **record):
        self.f.write(json.dumps(record, ensure_ascii=False) + "\n")
        self.f.flush()


def todo(clips, out):
    done = read(out)
    left = [clips[i] for i in sorted(clips) if i not in done]
    print(f"{len(clips)} clips, {len(clips) - len(left)} done, {len(left)} to do", flush=True)
    return left


def batches(x, n):
    return (x[i : i + n] for i in range(0, len(x), n))


def arguments(description):
    a = argparse.ArgumentParser(description=description, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--out", required=True)
    a.add_argument("--gpus", type=int, default=2, help="GPUs for tensor parallelism")
    return a


def text_engine(gpus, max_model_len, memory=0.85, **extra):
    from transformers import AutoTokenizer
    from vllm import LLM as Engine

    tokenizer = AutoTokenizer.from_pretrained(LLM)
    engine = Engine(
        model=LLM,
        dtype="float16",
        tensor_parallel_size=gpus,
        seed=0,
        gpu_memory_utilization=memory,
        max_model_len=max_model_len,
        disable_custom_all_reduce=True,
        **extra,
    )
    return (
        engine,
        lambda prompt: tokenizer.apply_chat_template(
            [{"role": "user", "content": prompt}], tokenize=False, add_generation_prompt=True
        ),
        tokenizer,
    )
