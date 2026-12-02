"""P21 distances (CPU): cosine distances between layer-wise mean features, the only inputs of the C1/C2 analyses.

PRE-REGISTERED 2026-12-03 with explore/icme/p21_prereg.md.
d(a, b) = 1 - cos(a, b), per encoder and selected layer (index 0..5 = relative depth 1/6..6/6; CL has one layer, index 5).
Rows written to <out.csv>:
  kind=pair: an emotional clip x of an actor with its NEUTRAL reference r (CREMA-D: the actor's IEO_NEU_XX; RAVDESS: the actor's
             neutral clip with the same statement and repetition):  s = d(r_orig, x_orig);  n = mean over the four nuisance
             variants v of d(x_orig, x_v).   (level: LO/MD/HI or normal/strong)
  kind=inj:  injection unit u of an actor: s = d(base_orig, u), base = the actor's IEO_NEU_XX clip (same 16 frames).
Usage: python -I p21_dist.py <units.jsonl> <feats dir> <out.csv>
"""
import glob, json, os, sys
import numpy as np


def load(feats, enc):
    F = {}
    for p in sorted(glob.glob(os.path.join(feats, f"{enc}_*.npz"))):
        d = np.load(p)
        for k, m in zip(d["keys"], d["mean"]):
            F[str(k)] = m.astype(np.float32)
    return F


def cosd(a, b):
    na, nb = np.linalg.norm(a, axis=-1), np.linalg.norm(b, axis=-1)
    return 1.0 - (a * b).sum(-1) / np.maximum(na * nb, 1e-12)


def main(units_p, feats, out):
    import pandas as pd
    U = [json.loads(l) for l in open(units_p)]
    rows = []
    for enc in ("VJ", "VM", "IJ", "MH", "CL"):
        F = load(feats, enc)
        if not F:
            continue
        lay = list(range(6)) if next(iter(F.values())).shape[1] == 6 else [5]
        for u in U:
            if u["kind"] == "clip":
                if u["ds"] == "cremad":
                    if u["level"] == "XX":
                        continue
                    ref = f"cremad_{u['actor']}_IEO_NEU_XX"; pair = f"{u['actor']}_{u['emotion']}"
                else:
                    if u["emotion"] == "neutral":
                        continue
                    ref = f"ravdess_02-01-01-01-{u['statement']:02d}-{u['rep']:02d}-{u['actor']:02d}"
                    pair = f"{u['actor']}_{u['emotion']}_{u['statement']}_{u['rep']}"
                if u["key"] not in F or ref not in F:
                    continue
                x, r = F[u["key"]], F[ref]
                s = cosd(r[0], x[0]); n = np.mean([cosd(x[0], x[v]) for v in range(1, 5)], 0)
                for j, l in enumerate(lay):
                    rows.append(dict(kind="pair", ds=u["ds"], enc=enc, layer=l, actor=u["actor"], pair=pair, emotion=u["emotion"],
                                     level=u["level"], pilot=bool(u.get("pilot")), s=float(s[j]), n=float(n[j])))
            else:
                base = f"cremad_{u['actor']}_IEO_NEU_XX"
                if u["key"] not in F or base not in F:
                    continue
                s = cosd(F[base][0], F[u["key"]][0])
                for j, l in enumerate(lay):
                    rows.append(dict(kind="inj", ds="cremad", enc=enc, layer=l, actor=u["actor"], pair=f"{u['actor']}_{u['emotion']}",
                                     emotion=u["emotion"], cond=u["cond"], k=u["k"], pilot=bool(u.get("pilot")), s=float(s[j]), n=np.nan))
    pd.DataFrame(rows).to_csv(out, index=False)
    print("rows", len(rows), flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:4])
