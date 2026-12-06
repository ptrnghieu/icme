"""Addendum 1 to the vLLM pre-registration: analyses that read test labels (OV-MERD+, EmoS-MELD-2), plus the same on dev.
Pre-registered in ideas/F1_vllm_prereg_2026-12-05.md section 11, committed before this script reads any test label.
Data = the vLLM run (labels_V_*, verify_V_*, direct_V_*), as v2_score.py; X samples = description + official extraction.

E1  few-shot density calibration (DECISION on the test sets, H4):
    family CD(beta) = CONSTRUCT with F_beta utility per wheel (p16_density.construct_beta; 12 candidates, up to 8 labels),
    beta in BETAS. For k_cal in (10, 20, 50): 200 random draws (seed 100 + draw) of k_cal calibration clips; beta-hat = the beta with
    the highest corpus EW-F on the calibration clips (ties: the beta closest to 1 in log scale); score CD(beta-hat) on the remaining
    clips and compare with M (dev-locked method) and A5 (U0) on the same remaining clips.
    Point estimate: mean over draws. CI: for each draw one paired bootstrap of the remaining clips (seed 7 + draw); 2.5/97.5 percentiles
    of the 200 resulting differences (split and sampling variation together).
    H4 (k_cal = 20): EmoS-MELD-2: CD(beta-hat) - M, CI lower bound > 0.  OV-MERD+: CD(beta-hat) - M, CI lower bound > -1.0.
E2  the same few-shot protocol for the Agent-MER vote rule (label kept if in >= k of the 16 samples, k = 1..16) -> CD(beta-hat) - vote(k-hat).
B   decoder family without calibration: GREEDY, TOPK, VOTE (majority), MBR (best of samples + greedy by expected utility), CONSTRUCT U0
    (A5), M, CD(1.0); EW-F, P, R, labels per set, S - S_perm (20 permutations, seed 11), oracle beta on the whole set (descriptive).
C   RQ2: subgroup 'novel' = clips whose A5 set has a 5-wheel group signature equal to no sample (label-free); A5 - MBR within each
    subgroup (paired bootstrap 2,000, seed 7), and the share of novel clips.
J   headroom: share of GT wheel-1 groups covered by the union of the 16 samples; best-single-sample oracle (per clip the sample with the
    highest sample-level EW-F against the GT; corpus EW-F of that choice).
Aggregate numbers only (MER terms).
Usage: python v3_analysis.py --set OV-MERD+|EmoS-MELD|MER2025-FG --labels L --verify V1,V2 --direct D1,D2 --mapping npz --report out.md
        [--gt_csv csv | --emos dir] [--draws 200] [--fake_gt 1]
"""
import argparse, json, os, sys, time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p16_density import Fast, construct_beta  # noqa: E402
from t3_score import Groups  # noqa: E402
from t4_score import decode_all  # noqa: E402
from v2_score import best_by_key, emos_gt  # noqa: E402

BETAS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]
KCALS = (10, 20, 50)
TAU, NPERM = 0.1, 20


def load(a, ew):
    X = {k: r for k, r in best_by_key(a.labels).items() if r.get("ds") == a.set and len(r["samples"]) >= 16}
    D = {k: r for k, r in best_by_key(a.direct).items() if r.get("ds") == a.set and len(r["samples"]) >= 16}
    pmap = {}
    for f in [p for p in a.verify.split(",") if p]:
        for l in open(f):
            r = json.loads(l)
            if r.get("ok") and r.get("ds") == a.set:
                pmap[r["key"]] = {c: p for c, p in zip(r["cands"], r["p_yes"]) if p is not None}
    keys = sorted(set(X) & set(D))
    if a.set == "EmoS-MELD":
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(a.emos)[0]); keys = [k for k in keys if k in keep]
    Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    greedy = {k: parse(X[k].get("greedy") or "") for k in keys}
    if a.fake_gt:
        rng0 = np.random.default_rng(0); gt = {k: (Xs[k][int(rng0.integers(16))] or ["happy"]) for k in keys}
    elif a.set == "EmoS-MELD":
        g = emos_gt(a.emos); gt = {k: g[k] for k in keys}
    else:
        import csv
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    return keys, Xs, X, greedy, pmap, gt


def sig(ew, L):
    return tuple(frozenset(ew.groups(L, w)) for w in WHEELS)


def main(a):
    t0 = time.time(); ew = EW(a.mapping); G = Groups(ew)
    keys, Xs, X, greedy, pmap, gt = load(a, ew); n = len(keys)
    GT = [gt[k] for k in keys]; fast = Fast(ew, GT); one = np.ones(n)
    P = {"M": decode_all(Xs, keys, ew, G, "U2m3", pmap, tau=TAU), "A5": decode_all(Xs, keys, ew, G, "U0", {}),
         "GREEDY": greedy}
    for k in keys:
        d = p13_decode({"greedy": X[k].get("greedy") or "", "samples": X[k]["samples"][:16]}, ew)
        for name in ("TOPK", "VOTE", "MBR"):
            P.setdefault(name, {})[k] = d[name]
    for b in BETAS:
        P[f"CD{b}"] = {k: construct_beta(Xs[k], greedy[k], ew, fast, b) for k in keys}
    for v in range(1, 17):
        P[f"V{v}"] = {}
        for k in keys:
            cnt = {}
            for s in Xs[k]:
                for x in set(s):
                    cnt[x] = cnt.get(x, 0) + 1
            keep = [x for x, c in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if c >= v][:8]
            P[f"V{v}"][k] = keep or ([max(cnt, key=lambda x: (cnt[x], x))] if cnt else greedy[k])
    PR = {m: fast.pr([P[m][k] for k in keys]) for m in P}
    F = lambda m, w: Fast.f(PR[m], w)
    print(f"predictions ready in {time.time() - t0:.0f}s", flush=True)
    L = [f"# Addendum-1 analyses (vLLM run), {a.set}{' [TEST MODE: fake GT]' if a.fake_gt else ''}", f"clips {n}", ""]

    # ---- B: decoder family, no calibration
    prng = np.random.default_rng(11); perms = [prng.permutation(n) for _ in range(NPERM)]
    L += ["## B. Decoder family (no calibration)", "", "| row | EW-F L1 | P | R | labels per set | S - S_perm |", "|---|---|---|---|---|---|"]
    for m in ("GREEDY", "TOPK", "VOTE", "MBR", "A5", "M", "CD1.0"):
        Pm = [P[m][k] for k in keys]; Fm, Pp, Rr = ew.corpus(GT, Pm)[:3]
        sp = np.mean([Fast.f(fast.pr([Pm[i] for i in p]), one) for p in perms])
        L.append(f"| {m} | {Fm:.2f} | {Pp:.2f} | {Rr:.2f} | {np.mean([len(x) for x in Pm]):.2f} | {F(m, one) - sp:.2f} |")
    fb = {b: F(f"CD{b}", one) for b in BETAS}; bo = max(BETAS, key=lambda b: fb[b])
    L += ["", "CD(beta) on the whole set (descriptive; the oracle beta uses all labels): " + ", ".join(f"{b}: {fb[b]:.2f}" for b in BETAS),
          f"oracle beta {bo} -> {fb[bo]:.2f}; mean labels per set at the oracle beta {np.mean([len(P[f'CD{bo}'][k]) for k in keys]):.2f}", ""]

    # ---- E1 / E2: few-shot calibration
    def pick(cands, w, center):
        sc = {c: F(c, w) for c in cands}; top = max(sc.values())
        return min([c for c in cands if sc[c] >= top - 1e-9], key=center)
    L += ["## E1 / E2. Few-shot calibration on the target set", "",
          "| k_cal | CD(beta-hat) - M | CD(beta-hat) - A5 | CD(beta-hat) - vote(k-hat) | CD(beta-hat) held-out | M held-out | median beta-hat |",
          "|---|---|---|---|---|---|---|"]
    res = {}
    for kc in KCALS:
        if kc >= n:
            continue
        d_m, d_a, d_v, pt_m, pt_a, pt_v, fcd, fmm, bh = [], [], [], [], [], [], [], [], []
        for t in range(a.draws):
            r = np.random.default_rng(100 + t); cal = r.choice(n, kc, replace=False)
            wc = np.zeros(n); wc[cal] = 1; wh = 1 - wc
            b = pick([f"CD{x}" for x in BETAS], wc, lambda c: abs(np.log(float(c[2:]))))
            v = pick([f"V{x}" for x in range(1, 17)], wc, lambda c: abs(int(c[1:]) - 8))
            bh.append(float(b[2:]))
            pt_m.append(F(b, wh) - F("M", wh)); pt_a.append(F(b, wh) - F("A5", wh)); pt_v.append(F(b, wh) - F(v, wh))
            fcd.append(F(b, wh)); fmm.append(F("M", wh))
            idx = np.flatnonzero(wh); bw = np.zeros(n)
            np.add.at(bw, np.random.default_rng(7 + t).choice(idx, len(idx), replace=True), 1)
            d_m.append(F(b, bw) - F("M", bw)); d_a.append(F(b, bw) - F("A5", bw)); d_v.append(F(b, bw) - F(v, bw))
        ci = lambda x: np.percentile(x, [2.5, 97.5])
        res[kc] = (np.mean(pt_m), *ci(d_m))
        L.append(f"| {kc} | {np.mean(pt_m):+.2f} [{ci(d_m)[0]:+.2f}, {ci(d_m)[1]:+.2f}] | {np.mean(pt_a):+.2f} [{ci(d_a)[0]:+.2f}, {ci(d_a)[1]:+.2f}] | "
                 f"{np.mean(pt_v):+.2f} [{ci(d_v)[0]:+.2f}, {ci(d_v)[1]:+.2f}] | {np.mean(fcd):.2f} | {np.mean(fmm):.2f} | {np.median(bh)} |")
    if 20 in res:
        pt, lo, hi = res[20]
        if a.set == "EmoS-MELD":
            L += ["", f"**H4 (EmoS-MELD-2, k_cal = 20): CD(beta-hat) - M > 0: {'HOLDS' if lo > 0 else 'DOES NOT HOLD'}** ({pt:+.2f} [{lo:+.2f}, {hi:+.2f}])"]
        elif a.set == "OV-MERD+":
            L += ["", f"**H4 (OV-MERD+, k_cal = 20): CD(beta-hat) not worse than M by more than 1.0: {'HOLDS' if lo > -1.0 else 'DOES NOT HOLD'}** "
                      f"({pt:+.2f} [{lo:+.2f}, {hi:+.2f}])"]
        else:
            L += ["", f"(dev, no decision) k_cal = 20: CD(beta-hat) - M = {pt:+.2f} [{lo:+.2f}, {hi:+.2f}]"]

    # ---- C: RQ2 regret, novel vs non-novel clips (label-free subgroup)
    nov = np.array([all(sig(ew, P["A5"][k]) != sig(ew, s) for s in Xs[k] if s) for k in keys])
    rng = np.random.default_rng(7)
    L += ["", "## C. Constructing vs selecting a sample (RQ2)", "", f"novel clips (A5 signature equal to no sample): {100 * nov.mean():.1f}%", ""]
    for name, mask in (("all", np.ones(n, bool)), ("novel", nov), ("not novel", ~nov)):
        idx = np.flatnonzero(mask)
        if len(idx) < 10:
            continue
        w = mask.astype(float); bsd = []
        for _ in range(a.boot):
            bw = np.zeros(n); np.add.at(bw, rng.choice(idx, len(idx), replace=True), 1); bsd.append(F("A5", bw) - F("MBR", bw))
        lo, hi = np.percentile(bsd, [2.5, 97.5])
        L.append(f"- {name} ({len(idx)} clips): A5 - MBR = {F('A5', w) - F('MBR', w):+.2f} [{lo:+.2f}, {hi:+.2f}]")

    # ---- J: headroom
    cov = []; best = []
    for i, k in enumerate(keys):
        g1 = ew.groups(GT[i], "wheel1")
        if g1:
            u = set().union(*[ew.groups(s, "wheel1") for s in Xs[k] if s]) if any(Xs[k]) else set()
            cov.append(len(g1 & u) / len(g1))
        ss = [s for s in Xs[k] if s] or [greedy[k]]
        best.append(max(ss, key=lambda s: ew.sample_f(GT[i], s)))
    L += ["", "## J. Headroom", "", f"- GT wheel-1 groups covered by the union of the 16 samples: {100 * np.mean(cov):.1f}%",
          f"- best single sample per clip (oracle): EW-F {ew.corpus(GT, best)[0]:.2f}", "", f"runtime {time.time() - t0:.0f}s"]
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True, choices=["OV-MERD+", "EmoS-MELD", "MER2025-FG"])
    for k in ("labels", "verify", "direct", "gt_csv", "emos", "mapping", "report"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--draws", type=int, default=200); ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
