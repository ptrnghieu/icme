"""Gemma 4 E4B, scored with the code of Table 1 (v92_minicpm_runs.cell: same decoders, constants N, K, M, lambda and clip bootstrap).
Three OV-MER benchmarks with three runs each (seeds 1000, 2000, 3000) and EmoS-MELD with one run (two halves joined). LLM-based decoders (USC, USC-text, fusion) enter when the outputs of notebooks 45 are given.
Rules fixed before output: ideas/F1_gemma4_plan_2026-12-27.md. Aggregate output only.
Usage: python -I v96_gemma_runs.py spec G4DIR SPEC.json [LLMDIR] | cell SPEC.json INDEX OUTDIR | join OUTDIR OUT.json"""
import glob, json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP = "/tmp/claude-0/s/963531029021/scratchpad"
IT = {"MER2025-FG": f"{SP}/up_161a7eab/results-4/items_v27_A.jsonl", "OV-MERD+": f"{SP}/arch1224/results-4/items_MCr2_AB_all.jsonl",
      "MER2026-FG": f"{SP}/arch1224/results/items_MCr2_D_all.jsonl", "EmoS-MELD": f"{SP}/up_209613b9/results-2/items_v27_C.jsonl"}
LAB = {("MER2025-FG", 1): "results/labels_G4_A_G4r1", ("MER2025-FG", 2): "results-2/labels_G4r2_A_G4r2", ("MER2025-FG", 3): "results-3/labels_G4r3_A_G4r3",
       ("MER2026-FG", 1): "results-4/labels_G4_D_G4r1", ("MER2026-FG", 2): "results-5/labels_G4r2_D_G4r2", ("MER2026-FG", 3): "results-6/labels_G4r3_D_G4r3",
       ("OV-MERD+", 1): "results-7/labels_G4_B_G4r1", ("OV-MERD+", 2): "results-8/labels_G4r23_B_G4r2", ("OV-MERD+", 3): "results-8/labels_G4r23_B_G4r3",
       ("EmoS-MELD", 1): "results-9/labels_G4_C1_G4r1,results-10/labels_G4_C2_G4r1"}
LLMD = {"USC": "usc_self", "USCT": "usc_text", "FUSE": "fuse"}  # notebooks 45: usc_self_G4S*, usc_text_G4T* and fuse_G4T*
FREE = ["GREEDY", "TOPK", "VOTE", "GROUP-TOPK", "GROUP-MAJ", "MBR", "CLIP-F", "BALANCE"]
TUNED = ["KOFN*", "THR*", "CFB", "BALANCE-lambda*"]


def join(OD, OUT):
    out = {}
    for ds in IT:
        rs = [r for d, r in LAB if d == ds]; Z = [np.load(f"{OD}/{ds}__{r}.npz", allow_pickle=False) for r in rs]; M = [json.loads(str(z["meta"])) for z in Z]
        assert all(list(z["keys"]) == list(Z[0]["keys"]) for z in Z)
        o = dict(n=M[0]["n"], n_runs=len(rs), runs=M, mean={}, sd={}, words={}, ci={}, llm_runs={})
        for m in FREE + TUNED:
            v = [x["ewf"][m] for x in M]; o["mean"][m] = float(np.mean(v)); o["sd"][m] = float(np.std(v, ddof=1)) if len(v) > 1 else None; o["words"][m] = float(np.mean([x["words"][m] for x in M]))
        for a, b in [("BALANCE", x) for x in FREE[:-1] + TUNED] + [("BALANCE-lambda*", x) for x in TUNED[:-1]]:
            d = np.mean([z[a] - z[b] for z in Z], axis=0); o["ci"][f"{a}-{b}"] = [o["mean"][a] - o["mean"][b], *map(float, np.percentile(d, [2.5, 97.5]))]
        for m in LLMD:  # mean over the runs that were completed
            i = [j for j, x in enumerate(M) if m in x["ewf"]]
            if i:
                v = [M[j]["ewf"][m] for j in i]; o["llm_runs"][m] = len(i); o["mean"][m] = float(np.mean(v)); o["sd"][m] = float(np.std(v, ddof=1)) if len(v) > 1 else None
                o["words"][m] = float(np.mean([M[j]["words"][m] for j in i])); d = np.mean([Z[j]["BALANCE"] - Z[j][m] for j in i], axis=0)
                o["ci"][f"BALANCE-{m}"] = [float(np.mean([M[j]["ewf"]["BALANCE"] - M[j]["ewf"][m] for j in i])), *map(float, np.percentile(d, [2.5, 97.5]))]
        for m in ("GREEDY", "MBR", "CLIP-F", "BALANCE"): o["ci"][m] = [o["mean"][m], *map(float, np.percentile(np.mean([z[m] for z in Z], axis=0), [2.5, 97.5]))]
        out[ds] = o
    json.dump(out, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "spec":
        S = [dict(ds=d, run=r, items=IT[d], labels=",".join(f"{sys.argv[2]}/{x}.jsonl" for x in f.split(","))) for (d, r), f in LAB.items()]
        for s in S if len(sys.argv) > 4 else []:  # spec G4DIR SPEC.json LLMDIR: outputs of notebooks 45, any folder depth
            t = "_C" if s["ds"] == "EmoS-MELD" else str(s["run"])
            for q, p in (("usc_self", "G4S"), ("usc_text", "G4T"), ("fuse", "G4T")):
                f = sorted(glob.glob(f"{sys.argv[4]}/**/{q}_{p}{t}_G4r{s['run']}.jsonl", recursive=True))
                if f: s[q] = f[0]
        json.dump(S, open(sys.argv[3], "w"), indent=1)
    elif sys.argv[1] == "join": join(sys.argv[2], sys.argv[3])
    else:
        import v92_minicpm_runs as R
        R.cell(sys.argv[2], int(sys.argv[3]), sys.argv[4])
