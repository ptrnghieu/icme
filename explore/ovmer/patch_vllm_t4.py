"""Makes vLLM 0.34 run models with 512-wide attention heads (Gemma 4) on a T4.

The Triton attention kernel buffers KV tiles in shared memory: 32 rows x 512 x 2 bytes x 3 pipeline buffers = 98,304 bytes, and a T4 (compute
capability 7.5) allows 65,536, so the engine stops ("OutOfResources: shared memory", vLLM issue 38918; handled on vLLM's main branch, not in a
release up to 0.36.0). Level 1: tiles of 16 rows for heads wider than 256 on GPUs before Ampere (49,152 bytes; the change reported to work in
the issue). Level 2: also a single pipeline stage, as on the main branch. Only speed is affected: the kernel computes the same attention.
Other models (heads of 128) and newer GPUs keep the original code path.
Usage: <venv>/bin/python patch_vllm_t4.py [--level 1|2] [--check]"""
import argparse, ast, importlib.util, os, shutil

A = '''    """Select tile size with Gemma3-specific optimization."""
'''
A1 = A + '''    if head_size > 256 and not current_platform.has_device_capability(80):  # T4 patch
        return 16
'''
B = '''    # Wider KV tile for the tuned large-head path (see above). Only the 2D
'''
B2 = '''    if head_size > 256 and not current_platform.has_device_capability(80):  # T4 patch, level 2
        launch_num_stages = 1

''' + B


def target():
    root = importlib.util.find_spec("vllm").submodule_search_locations[0]
    return os.path.join(root, "v1", "attention", "ops", "triton_unified_attention.py")


def patched(src, level):
    assert "T4 patch" not in src and src.count(A) == 1 and src.count(B) == 1, "unexpected vLLM source: nothing changed"
    out = src.replace(A, A1)
    if level >= 2:
        out = out.replace(B, B2)
    ast.parse(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--level", type=int, default=1); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    p = target(); keep = p + ".original"
    if a.check:
        print("T4 patch lines:", open(p).read().count("T4 patch")); raise SystemExit
    if not os.path.exists(keep):
        shutil.copy(p, keep)
    new = patched(open(keep).read(), a.level)
    os.remove(p)  # uv hard-links packages from its cache: write a new file instead of changing the cached one
    open(p, "w").write(new); print(f"T4 patch level {a.level} applied to {p}")
