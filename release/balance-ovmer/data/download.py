"""Fetch the official emotion wheels and the word normalization of MultiMER into data/external/.

Both files are pinned to a commit and checked. The MultiMER script is only parsed for its table, never run.
"""

import hashlib
import time
import urllib.error
import urllib.request
from pathlib import Path

FILES = {
    "wheel_mapping.npz": (
        "https://raw.githubusercontent.com/zeroQiaoba/AffectGPT/95b9257758df29fa6481c138252cdd317cce1735/AffectGPT-RL/emotion_wheel/wheel_mapping.npz",
        "4cb21790c3392a14fb2ace6d1b7ed63e38c708872621a1c75b8872808211427b",
    ),
    "multimer_build_ensemble.py": (
        "https://raw.githubusercontent.com/14H034160212/MultiMER/120f3cf92ae1d4fd7d7e49bf0532399527621cb3/track2/build_ensemble_v16.py",
        "9711e423684dd3e7fe9d77f964d29476e2ff915897335909786afdeeda6aeaa4",
    ),
}


def fetch(url, attempts=6):
    """Content of a URL; waits and tries again when the server is busy or limits the rate."""
    for attempt in range(attempts):
        try:
            return urllib.request.urlopen(url, timeout=60).read()
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == attempts - 1:
                raise
            time.sleep(5 * 2**attempt)


def main():
    folder = Path(__file__).resolve().parent / "external"
    folder.mkdir(exist_ok=True)
    for name, (url, digest) in FILES.items():
        path = folder / name
        if not path.exists():
            path.write_bytes(fetch(url))
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            path.unlink()
            raise SystemExit(f"{name}: unexpected content, removed; run again")
        print("ok", path)


if __name__ == "__main__":
    main()
