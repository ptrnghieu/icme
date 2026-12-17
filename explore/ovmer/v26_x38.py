"""Addendum 7, items 03, 09, 16 (notebook 38 outputs), Omni-7B, four sets. Scored once. Aggregate only.
  03 LLM generative fusion vs CONSTRUCT (and MBR): EW-F, paired CI, pooled Q2; words; share of fused words outside the 16 answers;
     share outside the wheel vocabulary; prompts too long; extra latency (notebook 38 timing, batch 1).
  09 source of crowd diversity: (a) current pipeline = 16 descriptions x 1 stochastic extraction; (b) 16 descriptions x greedy
     extraction; (c) the greedy description x 16 stochastic extractions. Diversity (distinct groups averaged over the five wheels, identical signatures,
     novel sets, mean pairwise distance) and MBR / CONSTRUCT EW-F per configuration.
  16 extractor cardinality: official prompt with the four-label limit (current), without the limit, with an eight-label limit on the
     same descriptions: words and groups per answer (mean over five wheels), group coverage (mean over five wheels), MBR / CONSTRUCT EW-F, best beta (diagnostic, labels).
Usage: python -I v26_x38.py --sp SCRATCHPAD --x38 DIR --out report.md --json out.json
"""
import argparse, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import parse  # noqa: E402
from p16_density import Fast, construct_beta  # noqa: E402
from t3_score import Groups, construct_cell  # noqa: E402
from v7_addendum4 import mbr_pick  # noqa: E402
from v16_tables import SETS, BETAS  # noqa: E402
from v23_baselines import load_any  # noqa: E402

TAG = {"MER2025-FG": "A", "OV-MERD+": "B", "EmoS-MELD": "C", "MER2026-FG": "D"}


def ng5(ew, Y):
    """Number of groups of a label set, averaged over the five wheels."""
    return float(np.mean([len(ew.groups(Y, w)) for w in WHEELS]))


def cov5(ew, U, g):
    """Share of the reference groups covered by the words U, averaged over the wheels on which the reference has a group."""
    v = [len(ew.groups(list(U), w) & ew.groups(g, w)) / len(ew.groups(g, w)) for w in WHEELS if ew.groups(g, w)]
    return float(np.mean(v)) if v else None


def rows(path):
    out = {}
    for l in open(path):
        r = json.loads(l)
        if r.get("ok"):
            out[r["key"]] = r
    return out


def main(a):
    ew = EW(f"{a.sp}/deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz"); G = Groups(ew)
    a4 = json.load(open(f"{a.sp}/a4/spec7b_full.json")); spec_mc = json.load(open(f"{a.sp}/spec_v20b.json"))
    sig = lambda Y: tuple(G.masks(Y))  # noqa: E731
    L = ["# Addendum 7, items 03, 09, 16 (notebook 38; v26_x38.py; Omni-7B; aggregate only)", ""]
    out, BSQ = {}, {}
    t = json.load(open(f"{a.x38}/x38_fuse_time.json"))
    for ds in SETS:
        keys0, X, Xs, GT0 = load_any("7B", ds, a.sp, spec_mc, a4); gtd = dict(zip(keys0, GT0)); s = TAG[ds]
        F = rows(f"{a.x38}/x38_fuse_{s}.jsonl"); cfg = {"rl (current, max 4)": None}
        for name, f in (("old (no limit)", "old"), ("max8", "max8"), ("greedyX", "greedyX"), ("k16", "k16")):
            cfg[name] = rows(f"{a.x38}/x38_{f}_{s}.jsonl")
        keys = [k for k in keys0 if k in F and all(k in v for v in cfg.values() if v is not None)]
        miss = len(keys0) - len(keys); GT = [gtd[k] for k in keys]; n = len(keys); fast = Fast(ew, GT); one = np.ones(n)
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(2000)]

        def crowd(name):
            if cfg[name] is None:
                return {k: Xs[k] for k in keys}, {k: parse(X[k].get("greedy") or "") for k in keys}
            R = cfg[name]
            if name == "k16":
                return {k: [parse(x) for x in R[k]["samples_k"][0][:16]] for k in keys}, {k: [] for k in keys}
            return {k: [parse(x) for x in R[k]["samples"][:16]] for k in keys}, {k: parse(R[k].get("greedy") or "") for k in keys}
        res = {"n": n, "missing": miss, "configs": {}}
        PRC = {}
        for name in cfg:
            S, Gr = crowd(name)
            C = [construct_cell(S[k], [], G, ew) for k in keys]; M = [mbr_pick(S[k], Gr[k], G) for k in keys]
            PRC[name] = fast.pr(C)
            sigs = [[sig(x) for x in S[k] if x] for k in keys]
            div = []
            for ss in sigs:
                d = [1 - sum((p & q).bit_count() for p, q in zip(ss[i], ss[j])) / max(sum((p | q).bit_count() for p, q in zip(ss[i], ss[j])), 1)
                     for i in range(len(ss)) for j in range(i + 1, len(ss))]
                div.append(float(np.mean(d)) if d else 0.0)
            ans = [x for k in keys for x in S[k] if x]
            r = dict(construct=Fast.f(PRC[name], one), mbr=Fast.f(fast.pr(M), one),
                     words_answer=float(np.mean([len(x) for x in ans])), groups_answer=float(np.mean([ng5(ew, x) for x in ans])),
                     union_groups=float(np.mean([ng5(ew, [w for x in S[k] for w in x]) for k in keys])),
                     identical=float(np.mean([len(set(ss)) == 1 and len(ss) == 16 for ss in sigs])),
                     novel=float(np.mean([all(sig(c) != q for q in ss) for c, ss in zip(C, sigs)])), diversity=float(np.mean(div)),
                     coverage=float(np.mean([c for c in (cov5(ew, [w for x in S[k] for w in x], g) for k, g in zip(keys, GT)) if c is not None])),
                     construct_words=float(np.mean([len(c) for c in C])))
            if name in ("rl (current, max 4)", "old (no limit)", "max8"):
                eb = {b: ew.corpus(GT, [construct_beta(S[k], [], ew, fast, b, n_cand=12, kmax=6) for k in keys])[0] for b in BETAS}
                bb = max(eb, key=eb.get); r.update(beta_best=bb, ew_beta_best=eb[bb])
            res["configs"][name] = r
        # item 03: fusion
        Fu = [parse(F[k]["labels"]) for k in keys]; PRF = fast.pr(Fu)
        cur = {k: set(w for x in Xs[k] for w in x) for k in keys}
        fw = [w for k, y in zip(keys, Fu) for w in y]
        oop = float(np.mean([w not in cur[k] for k, y in zip(keys, Fu) for w in y])) if fw else 0.0
        oov = float(np.mean([not ew.in_vocab(w) for w in fw])) if fw else 0.0
        BSC = np.array([Fast.f(PRC["rl (current, max 4)"], w) for w in BW]); BSF = np.array([Fast.f(PRF, w) for w in BW])
        d = BSC - BSF; BSQ[ds] = d
        res["fusion"] = dict(ew=Fast.f(PRF, one), words=float(np.mean([len(y) for y in Fu])), empty=float(np.mean([not y for y in Fu])),
                             out_of_pool=oop, out_of_vocab=oov, too_long=int(sum(F[k].get("too_long", False) for k in keys)),
                             c_minus_f=(res["configs"]["rl (current, max 4)"]["construct"] - Fast.f(PRF, one), *map(float, np.percentile(d, [2.5, 97.5]))))
        out[ds] = res; fu = res["fusion"]
        L += [f"## {ds} ({n} clips; {miss} without every file)", "",
              f"- 03 fusion: EW-F {fu['ew']:.2f} ({fu['words']:.2f} words; empty {100 * fu['empty']:.1f}%; words outside the 16 answers "
              f"{100 * fu['out_of_pool']:.1f}%; outside the wheel vocabulary {100 * fu['out_of_vocab']:.1f}%; too long {fu['too_long']}); "
              f"CONSTRUCT - fusion {fu['c_minus_f'][0]:+.2f} [{fu['c_minus_f'][1]:+.2f}, {fu['c_minus_f'][2]:+.2f}]", "",
              "| configuration | CONSTRUCT | MBR | words/answer | groups/answer (mean over 5 wheels) | union groups (mean over 5 wheels) | identical | novel | diversity | coverage | best beta (EW-F) |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for name, r in res["configs"].items():
            bb = f"{r['beta_best']} ({r['ew_beta_best']:.2f})" if "beta_best" in r else ""
            L.append(f"| {name} | {r['construct']:.2f} | {r['mbr']:.2f} | {r['words_answer']:.2f} | {r['groups_answer']:.2f} | {r['union_groups']:.2f} | "
                     f"{100 * r['identical']:.1f}% | {100 * r['novel']:.1f}% | {r['diversity']:.3f} | {100 * r['coverage']:.1f}% | {bb} |")
        L.append(""); print("\n".join(L[-12:]), flush=True)
    pd_ = np.mean([BSQ[ds] for ds in SETS], 0); pt = float(np.mean([out[ds]["fusion"]["c_minus_f"][0] for ds in SETS]))
    lo, hi = map(float, np.percentile(pd_, [2.5, 97.5]))
    out["Q2"] = dict(pooled=(pt, lo, hi), holds=lo > 0); out["fusion_latency_s"] = t["mean_s"]
    L += ["## Q2 (item 03): CONSTRUCT - fusion, pooled over the four sets", "",
          f"- {pt:+.2f} [{lo:+.2f}, {hi:+.2f}] -> {'HOLDS' if lo > 0 else 'NOT MET'}",
          f"- fusion latency (one extra LLM call per clip, batch 1, 2 T4): {t['mean_s']:.2f} s/clip over {t['n']} OV-MERD+ clips"]
    print("\n".join(L[-4:]))
    open(a.out, "w").write("\n".join(L) + "\n"); json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp"); ap.add_argument("--x38"); ap.add_argument("--out"); ap.add_argument("--json")
    main(ap.parse_args())
