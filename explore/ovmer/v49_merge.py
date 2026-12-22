"""Merge the v49 outputs (aggregate) into paper/inner_crowd/data/analyses_v49.json. AffectGPT (SFT) row: v25_trained report (2026-12-15), whose
answers are not in this container, so it has MBR and CLIP-F but no BALANCE. Usage: python v49_merge.py SP"""
import json, sys
SP = sys.argv[1]; S = ("MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"); o = {}
for bb in ("7B", "MC", "3B"):
    for s in S:
        o[f"{bb}/{s}"] = json.load(open(f"{SP}/a24/{bb}_{s}.json"))
o["trained"] = json.load(open(f"{SP}/a24/trained.json"))
o["trained"]["AffectGPT"] = dict(n=532, single=60.63, single_sd=0.74, mbr=65.60, clipf=66.03, words=dict(single=2.99, mbr=3.16, clipf=2.51), identical=0.008, new_clipf=0.233, groups=3.49, coverage=0.870, oracle_sel=82.23, oracle_con=89.54)
base = {s: o[f"7B/{s}"]["D"]["lam"]["1.0"]["ew"] for s in S}; o["transfer"] = {}
for name, key in (("BALANCE", "lam"), ("MULTIMER", "tau"), ("KOFN", "k")):  # value selected on s, applied to t, minus label-free BALANCE on t
    W = {s: o[f"7B/{s}"]["D"][key] for s in S}; best = {s: max(W[s], key=lambda v: W[s][v]["ew"]) for s in S}
    o["transfer"][name] = {s: dict(value=float(best[s]), delta={t: W[t][best[s]]["ew"] - base[t] for t in S}) for s in S}
json.dump(o, open("/home/user/icme/paper/inner_crowd/data/analyses_v49.json", "w"), separators=(",", ":"))
