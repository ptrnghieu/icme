"""Addendum 4 (reviewer revision, 2026-12-07): set-building baselines, two-level bootstrap, additive RQ2 decomposition and
descriptive checks. Pre-registered in ideas/F1_prereg2_2026-12-06.md section 8 before this script reads any TEST label; the dev
set (MER2025-FG) is free and is used to tune the two new baselines. Data: Omni-3B vLLM run (labels_V_*), 16 samples + greedy.
Aggregate numbers only.

E11 set-building baselines on the same 16 samples (reviewer items 7-8):
  KOFN  Agent-MER self-consistent voting (Lai et al. 2025, Eq. 3): keep every word named by >= k of the 16 samples (exact word);
        when no word reaches k, the most frequent word (as VOTE). VOTE of Table 1 is k = 8. k in 1..16 tuned on dev (max EW-F).
  THR   MultiMER rule (Bao et al. 2026, released build_ensemble_v16.py): NORM_MAP normalisation, rank-decayed vote (decay 0.5,
        first 8 words of each sample, unit voter weights), keep words with score >= tau * max, size clipped to [3, 6];
        tau on the grid 0.05..1.00 (step 0.05) tuned on dev (max EW-F).
  Also (descriptive) the published settings: KOFN-pub k = 7 of 16 (Agent-MER k/N = 4/10) and THR-pub tau = 0.29 (MultiMER).
  D7  CONSTRUCT - KOFN(k_dev) and CONSTRUCT - THR(tau_dev): CI lower bound > 0 on each test set (4 comparisons; all four needed
      for 'CONSTRUCT beats the existing set-building rules'). Oracle k / tau per test set are reported as upper bounds (descriptive).
  H5  (density prediction, registered after seeing dev only) CONSTRUCT - KOFN(k_dev) and CONSTRUCT - THR(tau_dev) are larger on
      EmoS-MELD-2 (1.31 words per reference) than on OV-MERD+ (3.84), and both are larger than on dev (6.23): point estimates ordered
      dev < OV-MERD+ < EmoS-MELD-2 for each of the two rules.
E12 two-level bootstrap (reviewer item 15): each draw resamples clips (with replacement) and, independently per clip, the 16
    samples (with replacement); all sample-based decoders are recomputed; GREEDY is fixed. Mean, SD and 2.5/97.5 percentiles of
    EW-F and of CONSTRUCT - {GREEDY, MBR, KOFN, THR}; also the SD from sample resampling alone (clips fixed). Descriptive.
E13 single-level paired bootstrap (2,000 draws, seed 7) for CONSTRUCT - GREEDY and CONSTRUCT - TOPK/VOTE (reviewer item 14).
E14 RQ2 (reviewer items 17-19): hybrid prediction H = CONSTRUCT on novel clips and MBR elsewhere; EW-F(H) - EW-F(MBR) as an additive
    share of EW-F(CONSTRUCT) - EW-F(MBR); share of non-novel clips where CONSTRUCT and MBR have the same 5-wheel group signature;
    share of clips where R-hat of the installed (greedy, K=12, M=6) CONSTRUCT set is below R-hat of the MBR choice.
E15 label-free counts (reviewer item 21): words per sample (all and non-empty), words per reference; clip-ID overlap dev/OV-MERD+.
Usage: python -I v7_addendum4.py --spec spec.json --mapping npz --multimer_src build_ensemble_v16.py --sets MER2025-FG[,OV-MERD+,EmoS-MELD]
       --report out.md [--k K --tau T] [--B2 300] [--fake_gt 1]
"""
import argparse, json, os, sys, time
from collections import defaultdict
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import decode as p13_decode, parse  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from t3_score import Groups, construct_cell, util  # noqa: E402
from v2_score import best_by_key  # noqa: E402
from v4_score import gt_of  # noqa: E402

TAUS = [round(t, 2) for t in np.arange(0.05, 1.0001, 0.05)]


def kofn(S, k):
    cnt = defaultdict(int)
    for s in S:
        for x in set(s):
            cnt[x] += 1
    out = sorted([x for x, c in cnt.items() if c >= k], key=lambda x: (-cnt[x], x))
    return out or ([min(cnt, key=lambda x: (-cnt[x], x))] if cnt else [])


def rhat(Y, S, G):
    refs = [G.masks(s) for s in S if s]
    if not refs:
        return 0.0
    ym = G.masks(Y); ny = [v.bit_count() for v in ym]
    return float(np.mean([util(ym, ny, sm) for sm in refs]))


def mbr_pick(S, greedy, G):
    cands = S + [greedy]; refs = [G.masks(s) for s in S if s]
    best, out = -2.0, cands[0]
    for c in cands:
        if not c:
            u = -1.0
        else:
            ym = G.masks(c); ny = [v.bit_count() for v in ym]
            u = float(np.mean([util(ym, ny, sm) for sm in refs])) if refs else 0.0
        if u > best:
            best, out = u, c
    return out


def load_set(ds, spec, ew, fake):
    s = spec[ds]
    X = {k: r for k, r in best_by_key(s["labels"]).items() if r.get("ds") == ds and len(r["samples"]) >= 16}
    keys = sorted(X)
    if ds == "EmoS-MELD" and not fake:
        from v2_emos_split import emos2_keys
        keep = set(emos2_keys(spec["emos"])[0]); keys = [k for k in keys if k in keep]
    Xs = {k: [parse(t) for t in X[k]["samples"][:16]] for k in keys}
    Gr = {k: parse(X[k].get("greedy") or "") for k in keys}
    gt = gt_of(ds, keys, spec, Xs, fake)
    return keys, Xs, Gr, [gt[k] for k in keys]


def decoders(S, greedy, G, ew, NM, k, tau):
    cnt = defaultdict(int)
    for s in S:
        for x in set(s):
            cnt[x] += 1
    rank = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0]))]
    kk = int(round(np.median([len(s) for s in S if s]))) if any(S) else 1
    SN = [[y for y in (mm_normalize(x, NM) for x in s) if y] for s in S]
    return {"CONSTRUCT": construct_cell(S, [], G, ew), "MBR": mbr_pick(S, greedy, G), "TOPK": rank[:kk], "VOTE": kofn(S, len(S) / 2)[:6],
            "KOFN": kofn(S, k), "THR": multimer_rule(SN, tau),
            "KOFN-pub": kofn(S, 7), "THR-pub": multimer_rule(SN, 0.29)}


def ci(x):
    return np.percentile(x, [2.5, 97.5])


def main(a):
    ew = EW(a.mapping); G = Groups(ew); NM = load_norm_map(a.multimer_src); spec = json.load(open(a.spec))
    sets = a.sets.split(","); L = ["# Addendum 4 (reviewer revision): set-building baselines, two-level bootstrap, RQ2 decomposition",
                                   f"NORM_MAP rules: {len(NM)}; sets: {sets}{'  [TEST MODE: fake GT]' if a.fake_gt else ''}", ""]
    data = {ds: load_set(ds, spec, ew, a.fake_gt) for ds in sets}
    # ---- tuning on dev (free) ----
    k_dev, tau_dev = a.k, a.tau
    if "MER2025-FG" in data and (k_dev is None or tau_dev is None):
        keys, Xs, Gr, GT = data["MER2025-FG"]
        ks = {k: ew.corpus(GT, [kofn(Xs[q], k) for q in keys])[0] for k in range(1, 17)}
        SNd = {q: [[y for y in (mm_normalize(x, NM) for x in s) if y] for s in Xs[q]] for q in keys}
        ts = {t: ew.corpus(GT, [multimer_rule(SNd[q], t) for q in keys])[0] for t in TAUS}
        k_dev, tau_dev = max(ks, key=ks.get), max(ts, key=ts.get)
        L += ["## Dev tuning (MER2025-FG)", "k: " + ", ".join(f"{k}:{v:.2f}" for k, v in ks.items()),
              "tau: " + ", ".join(f"{t}:{v:.2f}" for t, v in ts.items()), f"**k_dev = {k_dev}, tau_dev = {tau_dev}**", ""]
    L.append(f"Fixed for all sets: k = {k_dev}, tau = {tau_dev}"); print("\n".join(L), flush=True)
    dec = {}
    if "MER2025-FG" in data and "OV-MERD+" in data:
        ov = {k.split(":", 1)[1] for k in data["OV-MERD+"][0]}; dv = {k.split(":", 1)[1] for k in data["MER2025-FG"][0]}
        L.append(f"Clip-name overlap dev / OV-MERD+: {len(ov & dv)} of {len(dv)} / {len(ov)}")
    for ds in sets:
        t0 = time.time(); keys, Xs, Gr, GT = data[ds]; n = len(keys); fast = Fast(ew, GT); one = np.ones(n)
        P = {m: [] for m in ("CONSTRUCT", "MBR", "TOPK", "VOTE", "KOFN", "THR", "KOFN-pub", "THR-pub")}
        for q in keys:
            d = decoders(Xs[q], Gr[q], G, ew, NM, k_dev, tau_dev)
            for m in P:
                P[m].append(d[m])
        P["GREEDY"] = [Gr[q] for q in keys]
        PR = {m: fast.pr(P[m]) for m in P}; pt = {m: Fast.f(PR[m], one) for m in P}
        L += ["", f"## {ds} ({n} clips)", "", "| decoder | EW-F | words per set |", "|---|---|---|"]
        for m in ("GREEDY", "TOPK", "VOTE", "MBR", "KOFN", "THR", "KOFN-pub", "THR-pub", "CONSTRUCT"):
            L.append(f"| {m} | {pt[m]:.2f} | {np.mean([len(x) for x in P[m]]):.2f} |")
        # E15 label-free
        ws = [len(s) for q in keys for s in Xs[q]]; wne = [w for w in ws if w]
        L += ["", f"- words per sample: {np.mean(ws):.2f} (non-empty samples {np.mean(wne):.2f}; empty {100 * np.mean(np.array(ws) == 0):.1f}%); "
              f"words per reference {np.mean([len(g) for g in GT]):.2f}"]
        # E13 single-level bootstrap
        rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
        BS = {m: np.array([Fast.f(PR[m], w) for w in BW]) for m in P}
        L += ["", "Single-level paired bootstrap over clips (2,000, seed 7): CONSTRUCT - row"]
        for m in ("GREEDY", "TOPK", "VOTE", "MBR", "KOFN", "THR", "KOFN-pub", "THR-pub"):
            lo, hi = ci(BS["CONSTRUCT"] - BS[m]); L.append(f"- CONSTRUCT - {m} = {pt['CONSTRUCT'] - pt[m]:+.2f} [{lo:+.2f}, {hi:+.2f}]")
        dec[ds] = {m: (pt["CONSTRUCT"] - pt[m], *ci(BS["CONSTRUCT"] - BS[m])) for m in ("KOFN", "THR")}
        if ds != "MER2025-FG":  # oracle k / tau on this set (upper bound, descriptive)
            ks = {k: ew.corpus(GT, [kofn(Xs[q], k) for q in keys])[0] for k in range(1, 17)}
            SNt = {q: [[y for y in (mm_normalize(x, NM) for x in s) if y] for s in Xs[q]] for q in keys}
            ts = {t: ew.corpus(GT, [multimer_rule(SNt[q], t) for q in keys])[0] for t in TAUS}
            ko, to = max(ks, key=ks.get), max(ts, key=ts.get)
            L.append(f"- oracle on this set (upper bound): KOFN k={ko} {ks[ko]:.2f}; THR tau={to} {ts[to]:.2f}; "
                     f"CONSTRUCT - oracle KOFN {pt['CONSTRUCT'] - ks[ko]:+.2f}, - oracle THR {pt['CONSTRUCT'] - ts[to]:+.2f}")
        # E14 RQ2
        sig = lambda Y: tuple(frozenset(ew.groups(Y, w)) for w in WHEELS)
        nov = np.array([all(sig(c) != sig(x) for x in Xs[q] if x) for q, c in zip(keys, P["CONSTRUCT"])], float)
        H = [c if v else m for c, m, v in zip(P["CONSTRUCT"], P["MBR"], nov)]; fH = Fast.f(fast.pr(H), one)
        same = np.mean([sig(c) == sig(m) for c, m, v in zip(P["CONSTRUCT"], P["MBR"], nov) if not v])
        rc = np.array([rhat(c, Xs[q], G) for q, c in zip(keys, P["CONSTRUCT"])]); rm = np.array([rhat(m, Xs[q], G) for q, m in zip(keys, P["MBR"])])
        tot = pt["CONSTRUCT"] - pt["MBR"]
        L += ["", f"RQ2: novel clips {100 * nov.mean():.1f}%; hybrid (CONSTRUCT on novel, MBR elsewhere) - MBR = {fH - pt['MBR']:+.2f} "
              f"of CONSTRUCT - MBR = {tot:+.2f} ({100 * (fH - pt['MBR']) / tot if tot else float('nan'):.0f}%); "
              f"non-novel clips with the same 5-wheel signature as MBR: {100 * same:.1f}%; "
              f"R-hat(CONSTRUCT) < R-hat(MBR): {100 * np.mean(rc < rm - 1e-12):.1f}% of clips (mean shortfall there "
              f"{np.mean((rm - rc)[rc < rm - 1e-12]) if np.any(rc < rm - 1e-12) else 0:.4f})"]
        # E12 two-level bootstrap
        rng2 = np.random.default_rng(13); rows = ("CONSTRUCT", "MBR", "KOFN", "THR", "GREEDY")
        F2 = {m: [] for m in rows}; F1s = {m: [] for m in rows}
        for b in range(a.B2):
            idx = {q: rng2.integers(0, 16, 16) for q in keys}
            Pb = {m: [] for m in rows}
            for q in keys:
                Sb = [Xs[q][i] for i in idx[q]]; d = decoders(Sb, Gr[q], G, ew, NM, k_dev, tau_dev)
                for m in rows[:-1]:
                    Pb[m].append(d[m])
            Pb["GREEDY"] = P["GREEDY"]; w = np.bincount(rng2.integers(0, n, n), minlength=n).astype(float)
            for m in rows:
                pr = fast.pr(Pb[m]); F2[m].append(Fast.f(pr, w)); F1s[m].append(Fast.f(pr, one))
        F2 = {m: np.array(v) for m, v in F2.items()}; F1s = {m: np.array(v) for m, v in F1s.items()}
        L += ["", f"Two-level bootstrap ({a.B2} draws, seed 13: clips and, per clip, the 16 samples): mean +- SD [2.5, 97.5]; "
              "SD from sample resampling alone in parentheses"]
        for m in rows:
            lo, hi = ci(F2[m]); L.append(f"- {m}: {F2[m].mean():.2f} +- {F2[m].std():.2f} [{lo:.2f}, {hi:.2f}] (samples only SD {F1s[m].std():.2f})")
        for m in rows[1:]:
            dd = F2["CONSTRUCT"] - F2[m]; lo, hi = ci(dd); ds_ = F1s["CONSTRUCT"] - F1s[m]
            L.append(f"- CONSTRUCT - {m}: {dd.mean():+.2f} +- {dd.std():.2f} [{lo:+.2f}, {hi:+.2f}] (samples only SD {ds_.std():.2f}; "
                     f"share of draws > 0: {100 * np.mean(dd > 0):.1f}%)")
        L.append(f"(time {time.time() - t0:.0f}s)"); print("\n".join(L[-30:]), flush=True)
        dec.setdefault("_pt", {})[ds] = {m: pt["CONSTRUCT"] - pt[m] for m in ("KOFN", "THR")}
    if all(t in dec for t in ("OV-MERD+", "EmoS-MELD")):
        ok = all(dec[t][m][1] > 0 for t in ("OV-MERD+", "EmoS-MELD") for m in ("KOFN", "THR"))
        L += ["", f"- **D7: CONSTRUCT beats both set-building rules on both test sets: {'HOLDS' if ok else 'DOES NOT HOLD'}** ("
              + "; ".join(f"{t} {m} {dec[t][m][0]:+.2f} [{dec[t][m][1]:+.2f}, {dec[t][m][2]:+.2f}]" for t in ("OV-MERD+", "EmoS-MELD") for m in ("KOFN", "THR")) + ")"]
        pp = dec["_pt"]
        if "MER2025-FG" in pp:
            h5 = all(pp["MER2025-FG"][m] < pp["OV-MERD+"][m] < pp["EmoS-MELD"][m] for m in ("KOFN", "THR"))
            L.append(f"- **H5 (gap grows as references get sparser): {'HOLDS' if h5 else 'DOES NOT HOLD'}** ("
                     + "; ".join(f"{m}: dev {pp['MER2025-FG'][m]:+.2f}, OV {pp['OV-MERD+'][m]:+.2f}, EmoS {pp['EmoS-MELD'][m]:+.2f}" for m in ("KOFN", "THR")) + ")")
    open(a.report, "w").write("\n".join(L) + "\n"); print(L[-1])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("spec", "mapping", "multimer_src", "sets", "report"):
        ap.add_argument("--" + x)
    ap.add_argument("--k", type=int); ap.add_argument("--tau", type=float); ap.add_argument("--B2", type=int, default=300)
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
