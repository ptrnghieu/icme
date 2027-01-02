"""Loading of runs and references, and paired comparisons. See README for the layout of the data directory."""

import argparse
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from balance import EmotionWheel, interval, load_references, load_run

MODELS = ("omni7b", "minicpmo", "gemma4", "omni3b")
MODEL_NAMES = {
    "omni7b": "Qwen2.5-Omni-7B",
    "minicpmo": "MiniCPM-o-2.6",
    "gemma4": "Gemma 4 E4B",
    "omni3b": "Qwen2.5-Omni-3B",
    "omni7b_short": "Qwen2.5-Omni-7B, short answers",
    "minicpmo_short": "MiniCPM-o-2.6, short answers",
    "affectgpt": "AffectGPT",
    "affectgpt_rl": "AffectGPT-RL",
}
OPEN_VOCABULARY = ("MER25", "MER26", "OV")
BENCHMARKS = OPEN_VOCABULARY + ("EmoS",)
WHEEL_FILE = ROOT / "data" / "external" / "wheel_mapping.npz"
MULTIMER_FILE = ROOT / "data" / "external" / "multimer_build_ensemble.py"


def arguments(description, **extra):
    a = argparse.ArgumentParser(description=description, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument(
        "--data",
        type=Path,
        default=ROOT / "demo",
        help="directory with runs/ and references/ (default: the EmoS-MELD demo)",
    )
    a.add_argument("--out", type=Path, help="JSON file for the aggregate results")
    a.add_argument("--models", nargs="+", default=list(MODELS[:3]))
    a.add_argument("--benchmarks", nargs="+", default=list(BENCHMARKS))
    a.add_argument("--workers", type=int, default=os.cpu_count())
    for name, options in extra.items():
        a.add_argument("--" + name.replace("_", "-"), **options)
    return a.parse_args()


def wheel(level=1):
    if not WHEEL_FILE.exists():
        sys.exit("The emotion-wheel mapping is missing: run `python data/download.py` first.")
    return EmotionWheel(WHEEL_FILE, level)


def run_files(data, model, benchmark):
    return sorted((Path(data) / "runs" / model / benchmark).glob("run*.jsonl"))


def cells(args):
    """(model, benchmark) pairs that have runs."""
    found = [(m, b) for m in args.models for b in args.benchmarks if run_files(args.data, m, b)]
    if not found:
        sys.exit(f"No runs found under {args.data}/runs for {args.models} on {args.benchmarks}.")
    return found


def load_cell(data, model, benchmark, first_run_only=False):
    """Clip ids found in every run, their references, and the runs in the order of the ids."""
    references = load_references(Path(data) / "references" / f"{benchmark}.jsonl")
    files = run_files(data, model, benchmark)[: 1 if first_run_only else None]
    runs = [load_run(f, references) for f in files]
    ids = sorted(set.intersection(*[set(r) for r in runs]))
    return ids, [references[i] for i in ids], [[r[i] for i in ids] for r in runs]


def parallel(function, items, workers, initializer=None, chunk=8):
    if workers <= 1:
        if initializer:
            initializer()
        return [function(x) for x in items]
    with Pool(workers, initializer=initializer) as pool:
        return pool.map(function, items, chunksize=chunk)


def paired(a, b):
    """[difference, low, high]; the first entry of each vector is the full set."""
    d = np.asarray(a) - np.asarray(b)
    return [float(d[0]), *interval(d[1:])]


def with_full_set(weights):
    return np.vstack([np.ones(weights.shape[1]), weights])


def average(values):
    """Differences averaged over benchmarks that are resampled independently."""
    d = np.mean(values, axis=0)
    return [float(d[0]), *interval(d[1:])]


def save(result, args):
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w") as f:
            json.dump(result, f, indent=1)
        print("saved", args.out)


__all__ = [n for n in dir() if not n.startswith("_")]
