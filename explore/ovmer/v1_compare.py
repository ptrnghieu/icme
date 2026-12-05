"""Compare the vLLM smoke outputs with the transformers outputs on the same clips (label-free; no ground truth is read).
Usage: python v1_compare.py --files vllm_official.jsonl,hf_official.jsonl,vllm_direct.jsonl,hf_direct.jsonl --mapping wheel_mapping.npz
        --report v1_report.md [--examples 2]
Per file: clips ok, seconds per clip (vLLM: media + greedy + samples; transformers: the 'sec' of t1_describe), samples per clip,
generated tokens, share of samples that ended by themselves, share with an invented dialogue turn, empty samples, samples with CJK
characters; for direct prompts also labels per sample and share inside the emotion-wheel vocabulary (p13_mbr.parse).
Prompt-token parity: per clip, vLLM prompt tokens minus transformers prompt tokens (same prompt type)."""
import argparse, json, re, sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p13_mbr import parse  # noqa: E402

TURN = re.compile(r"\n\s*(Human|User|Assistant)\s*:", re.I)
CJK = re.compile(r"[㐀-鿿]")


def load(path):
    out = {}
    for l in open(path):
        r = json.loads(l)
        if r.get("ok") and r.get("samples"):
            out[r["key"]] = r
    return out


def main(a):
    ew = None
    if a.mapping and os.path.exists(a.mapping):
        from ew_metric import EW
        ew = EW(a.mapping)
    L = ["# vLLM vs transformers smoke comparison (label-free)", ""]
    L += ["| file | clips | s/clip | samples/clip | mean tokens | ended | invented turn | empty | CJK | labels/sample | in vocab |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    data = {}
    for f in a.files.split(","):
        if not os.path.exists(f):
            L.append(f"| {os.path.basename(f)} | missing | | | | | | | | | |"); continue
        R = load(f); data[os.path.basename(f)] = R
        if not R:
            L.append(f"| {os.path.basename(f)} | 0 | | | | | | | | | |"); continue
        sec = [r.get("sec_media", 0) + r.get("sec_greedy", 0) + r.get("sec_samples", 0) if r.get("engine") == "vllm" else r.get("sec", np.nan) for r in R.values()]
        S = [s for r in R.values() for s in r["samples"]]; nt = [x for r in R.values() for x in r.get("n_tok", [])]
        en = [x for r in R.values() for x in r.get("ended", [])]
        lab = [parse(s) for s in S]
        inv = np.mean([ew.in_vocab(x) for l in lab for x in l]) if ew and any(lab) else float("nan")
        L.append(f"| {os.path.basename(f)} | {len(R)} | {np.nanmean(sec):.1f} | {len(S) / len(R):.1f} | {np.mean(nt):.0f} | {100 * np.mean(en):.1f}% | "
                 f"{100 * np.mean([bool(TURN.search(s)) for s in S]):.1f}% | {100 * np.mean([not s.strip() for s in S]):.1f}% | "
                 f"{100 * np.mean([bool(CJK.search(s)) for s in S]):.1f}% | {np.mean([len(l) for l in lab]):.2f} | {100 * inv:.1f}% |")
    L += ["", "## Prompt-token parity (vLLM minus transformers, same prompt type)", ""]
    for p in ("official", "direct"):
        v, h = data.get(f"vllm_{p}.jsonl", {}), data.get(f"hf_{p}.jsonl", {})
        ks = sorted(set(v) & set(h))
        if ks:
            d = [v[k]["prompt_tokens"] - h[k]["prompt_tokens"] for k in ks]
            L.append(f"- {p}: {len(ks)} clips; difference mean {np.mean(d):+.1f}, min {min(d):+d}, max {max(d):+d}; "
                     f"transformers prompt tokens mean {np.mean([h[k]['prompt_tokens'] for k in ks]):.0f}")
    L += ["", "## Speed-up (same clips)", ""]
    for p in ("official", "direct"):
        v, h = data.get(f"vllm_{p}.jsonl", {}), data.get(f"hf_{p}.jsonl", {})
        ks = sorted(set(v) & set(h))
        if ks:
            sv = np.mean([v[k].get("sec_media", 0) + v[k].get("sec_greedy", 0) + v[k].get("sec_samples", 0) for k in ks])
            sh = np.mean([h[k]["sec"] for k in ks])
            L.append(f"- {p}: transformers {sh:.1f} s/clip, vLLM {sv:.1f} s/clip (media {np.mean([v[k].get('sec_media', 0) for k in ks]):.1f}, "
                     f"greedy {np.mean([v[k].get('sec_greedy', 0) for k in ks]):.1f}, samples {np.mean([v[k].get('sec_samples', 0) for k in ks]):.1f}) "
                     f"-> x{sh / sv:.2f}")
    text = "\n".join(L) + "\n"
    open(a.report, "w").write(text); print(text)
    if a.examples:  # printed to the notebook only (MER-derived text: never commit, never make the notebook public)
        for name, R in data.items():
            for k in sorted(R)[: a.examples]:
                print(f"--- {name} | {k} | greedy: {str(R[k].get('greedy'))[:300]!r}")
                for s in R[k]["samples"][:3]:
                    print("    sample:", repr(s[:300]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--files"); ap.add_argument("--mapping", default=""); ap.add_argument("--report"); ap.add_argument("--examples", type=int, default=2)
    main(ap.parse_args())
