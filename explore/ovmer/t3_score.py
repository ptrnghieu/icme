"""Tuning tier 3: score every decoding configuration on the dev set MER2025-FG and choose ONE configuration by fixed rules.

PRE-REGISTERED 2026-11-29, before any tier-2 label exists. At registration the only MER2025-FG data seen were the tier-1
descriptions, inspected for structure only (t1_inspect.py); no label was extracted from them and no dev score was computed.
The dev ground truth (AffectGPT-RL/dataset/mer2025ov1000-emotion.csv) is read for the first time when this script runs.
OV-MERD+ and EmoS-MELD are not used here.

Inputs (tier 2, explore/ovmer/14_t2_extract.ipynb): labels_<S>_<X>.jsonl for
  S in {S0, S1, S2} (sampling: t1_describe.CFGS; S0 = P17 as it ran, 32 samples + greedy; S1, S2: 16 samples);
  X0 (official extraction: one draw, temperature 0.7) for every S; X1 (greedy extraction) and X2 (4 draws) for S0 and S1.
Optional: --oov_map JSON {out-of-vocabulary word: in-vocabulary word}, built WITHOUT ground truth by t3_oov_map.py and committed
before this script is run (if absent, knob O is reported as not run).

Decoder (one cell = one value of every knob):
  S  sampling configuration;            X  extraction (X0 / X1 / X2);
  O  O0 raw labels / O1 out-of-vocabulary labels mapped by the frozen map;
  W  W0 every sample weight 1 / W2 sample weight = mean per-clip EW-F agreement with the other samples (floor 0.05);
     W1 (drop samples that did not end) is NOT run: 99.96% of tier-1 samples ended (t1 reports, 2026-11-29);
  U  U0 per-clip EW-F against each sample (CONSTRUCT as frozen 2026-11-23);
     U1 corpus-linearised utility a*P + b*R, a = Rbar^2/(Pbar+Rbar)^2, b = Pbar^2/(Pbar+Rbar)^2, where Pbar and Rbar are the expected
        corpus precision and recall of the current decoded sets under the samples (no label; 3 fixed-point iterations from U0);
     U2m2 / U2m3 references = unions of 2 / 3 consecutive samples (cyclic), utility as U0;
  N  first N samples, N in {4, 8, 16} for every S and also 32 for S0 (curve; decision below).
  Fixed in every cell: pool = 12 in-vocabulary labels ranked by sample count; greedy addition; at most 6 labels (tier-0/P17
  diagnostics: greedy search reaches the exhaustive optimum in 97.0% of clips; the pool cap and the 6-label cap change R-hat by
  <= 0.0008); X2 references = every draw with weight 1/K.

Primary metric: corpus EW-F level 1 (ew_metric, identical to the official code) on the clips present in every input file.
Statistics: paired bootstrap over clips, 2,000 draws (seed 7), the same draws for every comparison; 95% percentile CI.
MDE, reported before the decisions: 2.8 x bootstrap SE of (a) CONSTRUCT - MBR on S0/X0 and (b) S1 - S0 under the reference cell.

DECISION RULES (sequential; each step keeps the choices made before it):
  reference cell = S0 (first 16 samples), X0, O0, W0, U0, N = 16  (= CONSTRUCT as in P17).
  1. S: among S1, S2, take the best; adopt it if Delta vs S0 has CI lower bound > 0, else keep S0.
  2. X: among X1, X2 (only if the chosen S has them), take the best; adopt if CI lower bound > 0 vs X0.
  3. O: adopt O1 if CI lower bound > 0 vs O0 (only if the map exists).
  4. W: adopt W2 if CI lower bound > 0 vs W0.
  5. U: among U1, U2m2, U2m3, take the best; adopt if CI lower bound > 0 vs U0.
  6. N: keep N = 16, unless the chosen S is S0 and N = 32 - N = 16 has CI lower bound > 0 AND point gain >= 0.5 (32 samples cost 2x).
     Also report the smallest N whose CI lower bound vs N = 16 is > -0.3 (cost-saving option, not adopted automatically).
  Interaction check: the best cell of the full grid (N = 16) is reported; if it beats the sequential choice with CI lower bound > 0,
  it replaces the sequential choice (stated in the report).
  Mechanism check (label-free, reported for every cell): mean number of labels per decoded set.
  Ablation for the paper: from the chosen cell, revert one knob at a time to the reference value; Delta and CI each.
  Winner's curse: the dev score of the chosen cell is optimistic and is NOT a reported result; results come from the single
  scoring on OV-MERD+ and EmoS-MELD after the 7B transfer check.
Comparators (S0, X0, N = 16; reported, not part of the decision): GREEDY, TOPK, MBR (p13_mbr.decode) and the cross-fitted
  CONSTRUCT-D, Agent-MER vote and MultiMER rule (p17_score.families / crossfit, 5 folds x 5 repetitions).

Aggregate scores only (MER terms).
Usage: python t3_score.py --labels_dir DIR --gt_csv mer2025ov1000-emotion.csv --mapping wheel_mapping.npz
        --multimer_src MultiMER/track2/build_ensemble_v16.py --report t3_report.md [--oov_map map.json] [--boot 2000]
        [--fake_gt 1]  (test mode: the ground truth is replaced by one sample per clip; never used for decisions)
"""
import argparse, csv, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import parse, decode  # noqa: E402
from p16_density import Fast  # noqa: E402

N_CAND, K_MAX = 12, 6


class Groups:
    """Level-1 group of a label on each wheel, as a bitmask per wheel (one bit per group)."""

    def __init__(self, ew):
        self.ew = ew; self.idx = [{} for _ in WHEELS]; self.cache = {}

    def mask(self, label):
        if label not in self.cache:
            m = []
            for w, wh in enumerate(WHEELS):
                b = 0
                for g in self.ew.groups([label], wh):
                    b |= 1 << self.idx[w].setdefault(g, len(self.idx[w]))
                m.append(b)
            self.cache[label] = tuple(m)
        return self.cache[label]

    def masks(self, labels):
        out = [0] * len(WHEELS)
        for x in labels:
            for w, b in enumerate(self.mask(x)):
                out[w] |= b
        return out


def util(ym, ny, sm, a=None, b=None):
    """Per-clip utility of a candidate (wheel masks ym, group counts ny) against one reference (masks sm): mean over the wheels where
    the reference has groups; a reference with no group on any wheel scores 0. Same arithmetic as ew_metric.sample_f (np.mean),
    so that exact ties break as in the frozen CONSTRUCT."""
    fs = []
    for w in range(len(sm)):
        s = sm[w]
        if not s:
            continue
        i = (ym[w] & s).bit_count() if ny[w] else 0
        if not i:
            fs.append(0.0)
        else:
            fs.append((2 * i / (ny[w] + s.bit_count())) if a is None else (a * i / ny[w] + b * i / s.bit_count()))
    return float(np.mean(fs)) if fs else 0.0


def construct_cell(samples, greedy, G, ew, weights=None, refs=None, a=None, b=None, bonus=None):
    """CONSTRUCT with optional sample weights, custom references (list of (masks, weight)) and linearised utility (a, b).
    bonus (tier 4): {label: value} added to the objective for every label in the set (objective = R-hat + sum of bonuses).
    With weights=None, refs=None, a=None, bonus=None it reproduces p13_mbr.construct exactly (checked by the test mode)."""
    cnt = {}
    for s, wt in zip(samples, weights or [1.0] * len(samples)):
        for x in set(s):
            cnt[x] = cnt.get(x, 0) + wt
    for x in greedy:
        cnt.setdefault(x, 0)
    cands = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) if ew.in_vocab(x)][:N_CAND]
    if refs is None:
        refs = [(G.masks(s), wt) for s, wt in zip(samples, weights or [1.0] * len(samples)) if s]
    if not refs:
        return cands[:1] if cands else list(greedy)
    uniform = len({wt for _, wt in refs}) == 1
    cm = {x: G.mask(x) for x in cands}
    cur, cur_m, best = [], [0] * len(WHEELS), -1.0
    while len(cur) < K_MAX:
        gain = None
        for x in cands:
            if x in cur:
                continue
            ym = [c | m for c, m in zip(cur_m, cm[x])]; ny = [v.bit_count() for v in ym]
            us = [util(ym, ny, sm, a, b) for sm, _ in refs]
            u = float(np.mean(us)) if uniform else float(np.average(us, weights=[wt for _, wt in refs]))
            if bonus:
                u += sum(bonus.get(y, 0.0) for y in cur) + bonus.get(x, 0.0)
            if gain is None or u > gain[0]:
                gain = (u, x, ym)
        if gain is None or gain[0] <= best:
            break
        best, x, cur_m = gain; cur.append(x)
    return cur or (cands[:1] if cands else list(greedy))


def agreement_weights(samples, G):
    ne = [i for i, s in enumerate(samples) if s]; w = [0.0] * len(samples)
    M = {i: G.masks(samples[i]) for i in ne}
    for i in ne:
        mi = M[i]; ni = [v.bit_count() for v in mi]
        v = [0.5 * (util(mi, ni, M[j]) + util(M[j], [x.bit_count() for x in M[j]], mi)) for j in ne if j != i]
        w[i] = max(float(np.mean(v)) if v else 0.0, 0.05)
    return w


def expected_pr(Y, refs, G):
    """Expected per-clip precision and recall of the set Y under the references (mean over valid wheels; no label)."""
    ym = G.masks(Y); ny = [v.bit_count() for v in ym]; P = R = 0.0; tw = 0.0
    for sm, wt in refs:
        p = r = 0.0; nv = 0
        for w in range(len(sm)):
            if not sm[w]:
                continue
            nv += 1
            if ny[w]:
                i = (ym[w] & sm[w]).bit_count(); p += i / ny[w]; r += i / sm[w].bit_count()
        if nv:
            P += wt * p / nv; R += wt * r / nv
        tw += wt
    return (P / tw, R / tw) if tw else (0.0, 0.0)


def load_labels(path, omap, nS):
    out = {}
    for l in open(path):
        r = json.loads(l)
        if not r.get("ok"):
            continue
        fix = (lambda xs: [omap.get(x, x) for x in xs]) if omap else (lambda xs: xs)
        if "samples_k" in r:
            S = [[fix(parse(t)) for t in ks] for ks in r["samples_k"][:nS]]  # per description: K draws
        else:
            S = [[fix(parse(t))] for t in r["samples"][:nS]]
        out[r["key"]] = dict(S=S, greedy=fix(parse(r["greedy"])) if r.get("greedy") else [])
    return out


def decode_set(recs, keys, ew, G, W, U):
    """Decode every clip for one (W, U) setting. recs[key]['S'] = per description a list of K label lists."""
    flat = {k: [x for ks in recs[k]["S"] for x in ks] for k in keys}
    kw = {k: [1.0 / len(ks) for ks in recs[k]["S"] for _ in ks] for k in keys}  # X2: each draw weighs 1/K
    wts = {}
    for k in keys:
        w = kw[k]
        if W == "W2":
            aw = agreement_weights(flat[k], G); w = [a * b for a, b in zip(aw, w)]
        wts[k] = w

    def refs_of(k):
        S, w = flat[k], wts[k]
        if U.startswith("U2"):
            # union of m samples from m DIFFERENT descriptions (cyclic). With X2 (K draws per description) the unions are formed per
            # draw index j: draw j of descriptions t, t+1, ..., t+m-1. Fixed 2026-11-30 AFTER the main tier-3 run had shown its
            # X2 x U2 cells: the first version took m consecutive flat references, i.e. m draws of the SAME description under X2.
            # For X0 and X1 (K = 1) both versions give identical references (checked).
            m = int(U[-1]); D = recs[k]["S"]; pos, i = [], 0
            for ks in D:
                pos.append(list(range(i, i + len(ks)))); i += len(ks)
            out = []
            for j in range(max((len(ks) for ks in D), default=0)):
                ne = [pos[d][j] for d in range(len(D)) if j < len(pos[d]) and S[pos[d][j]]]
                for t in range(len(ne)):
                    idx = [ne[(t + q) % len(ne)] for q in range(m)]
                    out.append((G.masks([x for ii in idx for x in S[ii]]), float(np.mean([w[ii] for ii in idx]))))
            return out
        return [(G.masks(s), wt) for s, wt in zip(S, w) if s]

    out = {k: construct_cell(flat[k], recs[k]["greedy"], G, ew, wts[k], refs_of(k)) for k in keys}
    if U == "U1":
        for _ in range(3):
            pr = [expected_pr(out[k], refs_of(k), G) for k in keys]
            Pb, Rb = float(np.mean([p for p, _ in pr])), float(np.mean([r for _, r in pr]))
            a, b = Rb ** 2 / (Pb + Rb) ** 2, Pb ** 2 / (Pb + Rb) ** 2
            out = {k: construct_cell(flat[k], recs[k]["greedy"], G, ew, wts[k], refs_of(k), a, b) for k in keys}
    return out


def main(a):
    ew = EW(a.mapping); G = Groups(ew)
    omap = json.load(open(a.oov_map)) if a.oov_map and os.path.exists(a.oov_map) else None
    files = {}
    for S in ("S0", "S1", "S2"):
        for X in ("X0", "X1", "X2"):
            p = os.path.join(a.labels_dir, f"labels_{S}_{X}.jsonl")
            if os.path.exists(p):
                files[(S, X)] = p
    assert ("S0", "X0") in files, "labels_S0_X0.jsonl is required"
    keysets = [set(json.loads(l)["key"] for l in open(p)) for p in files.values()]
    keys = sorted(set.intersection(*keysets))
    if a.fake_gt:  # test mode only: the GT of each clip is one of its own samples (no dev label is read)
        rr = load_labels(files[("S0", "X0")], None, 32); rng = np.random.default_rng(0)
        gt = {k: rr[k]["S"][int(rng.integers(len(rr[k]["S"])))][0] or ["happy"] for k in keys}
    else:
        rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
        gt = {k: rows[k.split(":", 1)[1]] for k in keys}
    gts = [gt[k] for k in keys]; n = len(keys); fast = Fast(ew, gts)
    rng = np.random.default_rng(7); BW = [np.bincount(rng.integers(0, n, n), minlength=n).astype(float) for _ in range(a.boot)]
    one = np.ones(n)
    L = [f"# Tier 3 (dev MER2025-FG): decoding configurations{' [TEST MODE: fake GT]' if a.fake_gt else ''}",
         f"clips in every input: {n}; inputs: {', '.join(f'{s}/{x}' for s, x in files)}; OOV map: {'yes' if omap else 'not run'}", ""]
    cache = {}

    def cell(S, X, O, W, U, N=16):
        key = (S, X, O, W, U, N)
        if key not in cache:
            recs = load_labels(files[(S, X)], omap if O == "O1" else None, N)
            dec = decode_set(recs, keys, ew, G, W, U)
            prm = fast.pr([dec[k] for k in keys])
            cache[key] = dict(prm=prm, f=Fast.f(prm, one), bs=np.array([Fast.f(prm, w) for w in BW]),
                              size=float(np.mean([len(dec[k]) for k in keys])))
            print(f"  cell {key}: {cache[key]['f']:.2f}", flush=True)
        return cache[key]

    def delta(c1, c0):
        d = c1["bs"] - c0["bs"]; return c1["f"] - c0["f"], float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)), float(d.std())

    # comparators and MDE
    ref = cell("S0", "X0", "O0", "W0", "U0")
    R0 = [json.loads(l) for l in open(files[("S0", "X0")])]; R0 = {r["key"]: r for r in R0}
    D = [decode(R0[k], ew, R0[k]["samples"][:16]) for k in keys]
    comp = {m: fast.pr([d[m] for d in D]) for m in ("GREEDY", "TOPK", "MBR", "CONSTRUCT")}
    cons_chk = Fast.f(comp["CONSTRUCT"], one)
    mbr = dict(f=Fast.f(comp["MBR"], one), bs=np.array([Fast.f(comp["MBR"], w) for w in BW]))
    s1ref = cell("S1", "X0", "O0", "W0", "U0") if ("S1", "X0") in files else None
    se_a = delta(ref, mbr)[3]; se_b = delta(s1ref, ref)[3] if s1ref else float("nan")
    L += ["## Power", f"- SE of CONSTRUCT - MBR (S0/X0): {se_a:.3f} -> MDE {2.8 * se_a:.2f}",
          f"- SE of S1 - S0 (reference cell): {se_b:.3f} -> MDE {2.8 * se_b:.2f}",
          f"- check: reference cell {ref['f']:.2f} = p13_mbr CONSTRUCT {cons_chk:.2f}", ""]
    L += ["## Comparators (S0, X0, N = 16)", "| decoder | EW-F L1 |", "|---|---|"]
    for m, prm in comp.items():
        L.append(f"| {m} | {Fast.f(prm, one):.2f} |")
    if a.multimer_src and os.path.exists(a.multimer_src):
        from p14_prior_aggregators import load_norm_map
        from p17_score import families, crossfit, score
        RR = [dict(R0[k], samples=R0[k]["samples"][:16]) for k in keys]
        fam = families(RR, ew, load_norm_map(a.multimer_src), fast); cf, _ = crossfit(fam, n, 5)
        for m in ("CONSTRUCT-D", "Agent-MER vote", "MultiMER rule"):
            L.append(f"| {m} (cross-fitted) | {score(cf[m], one):.2f} |")
    L.append("")

    # sequential decisions
    choice = dict(S="S0", X="X0", O="O0", W="W0", U="U0"); log = ["## Sequential decisions"]

    def step(knob, options):
        base = cell(**choice)
        best = None
        for o in options:
            c = dict(choice, **{knob: o})
            if (c["S"], c["X"]) not in files or (o == "O1" and not omap):
                continue
            d = delta(cell(**c), base)
            log.append(f"- {knob}: {o} - {choice[knob]} = {d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}]")
            if best is None or d[0] > best[1][0]:
                best = (o, d)
        if best and best[1][1] > 0:
            log.append(f"  -> adopt {knob} = {best[0]}"); choice[knob] = best[0]
        else:
            log.append(f"  -> keep {knob} = {choice[knob]}")

    step("S", ["S1", "S2"]); step("X", ["X1", "X2"]); step("O", ["O1"]); step("W", ["W2"]); step("U", ["U1", "U2m2", "U2m3"])
    Ns = [4, 8, 16] + ([32] if choice["S"] == "S0" else [])
    c16 = cell(**choice); N_choice = 16; small = None
    for N in Ns:
        if N == 16:
            continue
        d = delta(cell(**choice, N=N), c16); log.append(f"- N: {N} - 16 = {d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}]")
        if N == 32 and d[1] > 0 and d[0] >= 0.5:
            N_choice = 32
        if N < 16 and d[1] > -0.3 and small is None:
            small = N
    log.append(f"  -> N = {N_choice}; smallest non-inferior N (margin 0.3): {small or 16}")
    L += log + [""]

    # interaction check over the full grid (N = 16)
    grid = []
    for (S, X) in files:
        for O in (["O0", "O1"] if omap else ["O0"]):
            for W in ("W0", "W2"):
                for U in ("U0", "U1", "U2m2", "U2m3"):
                    grid.append(((S, X, O, W, U), cell(S, X, O, W, U)))
    seq = cell(**choice); bk, bc = max(grid, key=lambda z: z[1]["f"]); d = delta(bc, seq)
    L += ["## Interaction check (full grid, N = 16)", f"- sequential choice {tuple(choice.values())}: {seq['f']:.2f}",
          f"- best cell {bk}: {bc['f']:.2f}; best - sequential = {d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}]"]
    if d[1] > 0:
        choice = dict(zip(("S", "X", "O", "W", "U"), bk)); L.append("  -> the best cell replaces the sequential choice")
    final = cell(**choice, N=N_choice)
    L += ["", f"## Chosen configuration: {choice}, N = {N_choice} (dev {final['f']:.2f}; optimistic, not a result)", "",
          "## Ablation (revert one knob to the reference)", "| knob | chosen | reference | chosen - reverted [95% CI] |", "|---|---|---|---|"]
    refv = dict(S="S0", X="X0", O="O0", W="W0", U="U0")
    for kn in ("S", "X", "O", "W", "U"):
        if choice[kn] != refv[kn]:
            alt = dict(choice, **{kn: refv[kn]})
            if (alt["S"], alt["X"]) in files:
                d = delta(cell(**choice), cell(**alt))
                L.append(f"| {kn} | {choice[kn]} | {refv[kn]} | {d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}] |")
    L += ["", "## All cells (N = 16): EW-F and mean labels per decoded set", "| cell | EW-F | labels/set |", "|---|---|---|"]
    for k, c in sorted(grid, key=lambda z: -z[1]["f"]):
        L.append(f"| {'/'.join(k)} | {c['f']:.2f} | {c['size']:.2f} |")
    open(a.report, "w").write("\n".join(L) + "\n"); print("\n".join(L[:40]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("labels_dir", "gt_csv", "mapping", "multimer_src", "report", "oov_map"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--fake_gt", type=int, default=0)
    main(ap.parse_args())
