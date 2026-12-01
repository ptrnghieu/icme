"""Do description texts carry label-free signals that separate correct from wrong candidate labels beyond group frequency? (2026-12-01)

Dev only (MER2025-FG, Omni-3B S2 descriptions + their official extraction labels_S2_X0). Criterion fixed before running:
a description feature is worth a method only if it raises the out-of-fold AUROC over group frequency alone by >= +0.02.
Unit: (clip, candidate label in the 12-candidate pool); positive = the label's group is in the GT groups on >= half of the wheels.
Features per candidate, each averaged over the 5 wheels (group of the candidate on that wheel):
  group_freq        share of the 16 extracted label lists that hit the group (baseline)
  text_mention      share of the 16 descriptions whose text contains any emotion-wheel vocabulary word of the group
  conclusion        share of descriptions whose last two sentences contain a word of the group
  hedged            among descriptions mentioning the group, share where the mentioning sentence has a hedge word
  negated           among descriptions mentioning the group, share where a negation precedes the word within 3 tokens
  modal_breadth     mean number of modality cue types (face/body, voice, words/subtitle) in sentences mentioning the group
  first_pos         mean relative position of the first mention (0 = start of the description)
Aggregate numbers only; no description text is written.
Usage: python t12_desc_signals.py --desc desc_S2_*.jsonl (comma list) --labels labels_S2_X0.jsonl --gt_csv X.csv --mapping wheel_mapping.npz
"""
import argparse, collections, csv, json, os, re, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ew_metric import EW, WHEELS  # noqa: E402
from p13_mbr import parse  # noqa: E402
from t3_score import N_CAND  # noqa: E402
from t4_score import auroc, oof_logistic  # noqa: E402

HEDGE = {"might", "may", "maybe", "possibly", "perhaps", "seems", "seem", "seemingly", "could", "somewhat", "slightly", "probably",
         "likely", "appears", "suggests", "hint", "bit"}
NEG = {"not", "no", "without", "never", "nor", "n't", "neither"}
MOD = {"face": {"face", "facial", "expression", "eyes", "eye", "smile", "smiling", "frown", "frowning", "brow", "brows", "lips", "mouth",
                "gaze", "body", "posture", "gesture", "gestures", "hands", "movements", "movement", "looks", "looking"},
       "voice": {"voice", "tone", "pitch", "vocal", "speaking", "speech", "loud", "softly", "volume", "sigh", "laugh", "laughs", "crying", "audio"},
       "text": {"subtitle", "subtitles", "says", "said", "words", "saying", "sentence", "line", "dialogue", "statement", "content"}}
SPLIT = re.compile(r"(?<=[.!?])\s+")
TOK = re.compile(r"[a-z']+")


def main(a):
    ew = EW(a.mapping)
    vocab = {w.lower() for w in ew.fmt if " " not in w}
    gcache = {}

    def groups(word):
        if word not in gcache:
            gcache[word] = [ew.groups([word], w) for w in WHEELS]
        return gcache[word]

    D = {}
    for f in a.desc.split(","):
        for l in open(f):
            r = json.loads(l)
            if r.get("ok") and len(r["samples"]) >= 16 and r["key"] not in D:
                D[r["key"]] = r["samples"][:16]
    L = {}
    for l in open(a.labels):
        r = json.loads(l)
        if r.get("ok"):
            L[r["key"]] = [parse(t) for t in r["samples"][:16]]
    rows = {r["name"]: [x.strip() for x in r["openset"].split(",") if x.strip()] for r in csv.DictReader(open(a.gt_csv, encoding="utf-8"))}
    keys = sorted(k for k in D if k in L and k.split(":", 1)[1] in rows)
    F = collections.defaultdict(list); Y = []
    for k in keys:
        gt = rows[k.split(":", 1)[1]]; gg = [ew.groups(gt, w) for w in WHEELS]
        # per description: per wheel, group -> list of (sentence index, hedged, negated, modality count, relative position)
        info = []
        for d in D[k]:
            sents = SPLIT.split(d.strip().split("\nHuman:")[0]); n = max(len(sents), 1)
            hits = [collections.defaultdict(list) for _ in WHEELS]
            for si, s in enumerate(sents):
                toks = TOK.findall(s.lower()); ts = set(toks)
                hedge = bool(ts & HEDGE); mods = sum(bool(ts & v) for v in MOD.values())
                for ti, t in enumerate(toks):
                    if t in vocab:
                        neg = bool(set(toks[max(0, ti - 3):ti]) & NEG)
                        for w, gs in enumerate(groups(t)):
                            for g in gs:
                                hits[w][g].append((si, hedge, neg, mods, si / n, si >= n - 2))
            info.append(hits)
        S = L[k]; cnt = collections.Counter(x for s in S for x in set(s) if ew.in_vocab(x))
        pool = [x for x, _ in sorted(cnt.items(), key=lambda z: (-z[1], z[0]))][:N_CAND]
        ne = [s for s in S if s]
        gfreq = [collections.Counter(g for s in ne for g in ew.groups(s, w)) for w in WHEELS]
        for x in pool:
            xg = [ew.groups([x], w) for w in WHEELS]
            Y.append(int(np.mean([bool(p & q) for p, q in zip(xg, gg) if q]) >= 0.5) if any(gg) else 0)
            f = collections.defaultdict(list)
            for w in range(5):
                gsx = xg[w]
                f["group_freq"].append(max((gfreq[w][g] for g in gsx), default=0) / max(len(ne), 1))
                men = [[h for g in gsx for h in info[i][w].get(g, [])] for i in range(16)]
                withm = [m for m in men if m]
                f["text_mention"].append(len(withm) / 16)
                f["conclusion"].append(np.mean([any(h[5] for h in m) for m in men]))
                f["hedged"].append(-np.mean([np.mean([h[1] for h in m]) for m in withm]) if withm else 0.0)
                f["negated"].append(-np.mean([np.mean([h[2] for h in m]) for m in withm]) if withm else 0.0)
                f["modal_breadth"].append(np.mean([np.mean([h[3] for h in m]) for m in withm]) if withm else 0.0)
                f["first_pos"].append(-np.mean([min(h[4] for h in m) for m in withm]) if withm else -1.0)
            for n_, v in f.items():
                F[n_].append(float(np.mean(v)))
    Y = np.array(Y)
    out = [f"# Description signals (dev MER2025-FG; {len(keys)} clips; {len(Y)} candidate pairs; positive rate {Y.mean():.3f})", "",
           "| feature | AUROC alone | OOF AUROC with group_freq | gain over group_freq alone |", "|---|---|---|---|"]
    base = oof_logistic(np.column_stack([F["group_freq"]]), Y); b = auroc(Y, base)
    for n_ in F:
        X = np.column_stack([F["group_freq"]] + ([F[n_]] if n_ != "group_freq" else []))
        o = auroc(Y, oof_logistic(X, Y))
        out.append(f"| {n_} | {auroc(Y, F[n_]):.3f} | {o:.3f} | {o - b:+.3f} |")
    allx = auroc(Y, oof_logistic(np.column_stack([F[n_] for n_ in F]), Y))
    out += ["", f"- all features (OOF logistic): {allx:.3f} ({allx - b:+.3f} over group_freq alone {b:.3f})",
            f"- criterion (+0.02): {'MET' if allx - b >= 0.02 else 'NOT MET'}"]
    print("\n".join(out))
    if a.report:
        open(a.report, "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("desc", "labels", "gt_csv", "mapping", "report"):
        ap.add_argument("--" + k, default="")
    main(ap.parse_args())
