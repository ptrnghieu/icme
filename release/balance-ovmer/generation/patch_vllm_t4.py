"""Gemma 4 on a T4 with vLLM 0.34.

The Triton attention kernel keeps 32 x 512 x 2 bytes x 3 buffers = 98,304 bytes in shared memory, and a T4 allows
65,536 (vLLM issue 38918). Tiles of 16 rows fit. The original file is kept next to the patched one.
"""

import ast
import importlib.util
import shutil
from pathlib import Path

BEFORE = '''    """Select tile size with Gemma3-specific optimization."""
'''
AFTER = BEFORE + """    if head_size > 256 and not current_platform.has_device_capability(80):  # T4 patch
        return 16
"""


def main():
    root = importlib.util.find_spec("vllm").submodule_search_locations[0]
    path = Path(root) / "v1" / "attention" / "ops" / "triton_unified_attention.py"
    source = path.read_text()
    if "T4 patch" in source:
        print("already patched")
        return
    if source.count(BEFORE) != 1:
        raise SystemExit("unexpected vLLM version: nothing changed")
    patched = source.replace(BEFORE, AFTER)
    ast.parse(patched)
    shutil.copy(path, path.with_suffix(".py.original"))
    path.unlink()  # some installers hard-link files to a cache: write a new file
    path.write_text(patched)
    print("patched", path)


if __name__ == "__main__":
    main()
