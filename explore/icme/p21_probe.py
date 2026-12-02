"""P21 attentive probes for C3 (GPU or CPU): does adding a diagnosis-selected shallower layer to the last layer recover
low-intensity emotion recognition?

PRE-REGISTERED 2026-12-03 with explore/icme/p21_prereg.md. Pilot actors (p21_units.PILOT_ACTORS) are excluded everywhere.
Data: CREMA-D sentence IEO (6 classes: NEU = IEO_NEU_XX, ANG, DIS, FEA, HAP, SAD at LO/MD/HI); RAVDESS video-only speech
  (8 classes; levels normal/strong). Features: pooled token grids (32 tokens per layer) of VJ and VM from p21_extract.py.
Folds (actor-independent, 5): CREMA-D = rank of the actor id among non-pilot actors mod 5; RAVDESS = (actor - 1) mod 5.
Variants per encoder:
  last  tokens of the last layer (index 5);
  sel   last + layer l*, l* = argmax over indices 0..4 of the mean of log(s/n) over the TRAINING-fold pairs at the low level
        (CREMA-D LO, RAVDESS normal), from p21_dist.py: the layer whose embedding moves most with a weak expression relative
        to nuisance. Uses intensity metadata of training actors only, never test labels or test accuracy;
  rand  last + one fixed random layer index (numpy seed 0 draw from 0..4, one per dataset; ablation).
Probe: LayerNorm(D) on tokens (+ learned layer embedding when two layers are concatenated, 64 tokens) -> 1 learned query,
  multi-head cross-attention (16 heads) -> LayerNorm -> Linear. AdamW lr 1e-3, weight decay 0.05, 60 epochs, batch 64,
  cosine schedule, cross-entropy; seeds 0, 1, 2; test probabilities averaged over seeds.
Output: <out.jsonl> lines {ds, enc, variant, key, actor, fold, level, label, probs, layer_sel}.
Usage: python p21_probe.py <units.jsonl> <feats dir> <dist.csv> <out.jsonl> [--epochs 60] [--seeds 3]
"""
import argparse, glob, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from p21_units import PILOT_ACTORS  # noqa: E402

CLASSES = {"cremad": ["NEU", "ANG", "DIS", "FEA", "HAP", "SAD"],
           "ravdess": ["neutral", "calm", "happy", "sad", "angry", "fearful", "disgust", "surprised"]}
LOW = {"cremad": "LO", "ravdess": "normal"}


def load_tok(feats, enc):
    T = {}
    for p in sorted(glob.glob(os.path.join(feats, f"{enc}_*.npz"))):
        d = np.load(p)
        if "tok" in d.files and len(d["tok_keys"]):
            for k, t in zip(d["tok_keys"], d["tok"]):
                T[str(k)] = t
    return T


def make_probe(D, C, two):
    import torch, torch.nn as nn

    class P(nn.Module):
        def __init__(self):
            super().__init__()
            self.ln = nn.LayerNorm(D); self.q = nn.Parameter(torch.zeros(1, 1, D)); nn.init.trunc_normal_(self.q, std=0.02)
            self.lay = nn.Parameter(torch.zeros(2, 1, D)) if two else None
            self.att = nn.MultiheadAttention(D, 16, batch_first=True); self.ln2 = nn.LayerNorm(D); self.fc = nn.Linear(D, C)

        def forward(self, x):
            if self.lay is not None:
                h = x.shape[1] // 2
                x = torch.cat([x[:, :h] + self.lay[0], x[:, h:] + self.lay[1]], 1)
            x = self.ln(x)
            o, _ = self.att(self.q.expand(x.shape[0], -1, -1), x, x)
            return self.fc(self.ln2(o[:, 0]))
    return P()


def train_predict(Xtr, ytr, Xte, C, two, seed, epochs, dev):
    import torch, torch.nn.functional as F
    torch.manual_seed(seed); np.random.seed(seed)
    m = make_probe(Xtr.shape[-1], C, two).to(dev)
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=0.05)
    steps = epochs * int(np.ceil(len(Xtr) / 64)); sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    Xt = torch.tensor(Xtr, dtype=torch.float32); yt = torch.tensor(ytr)
    g = torch.Generator().manual_seed(seed)
    for _ in range(epochs):
        m.train()
        for idx in torch.randperm(len(Xt), generator=g).split(64):
            loss = F.cross_entropy(m(Xt[idx].to(dev)), yt[idx].to(dev))
            opt.zero_grad(); loss.backward(); opt.step(); sch.step()
    m.eval()
    with torch.no_grad():
        return torch.softmax(m(torch.tensor(Xte, dtype=torch.float32).to(dev)), -1).cpu().numpy()


def main(a):
    import pandas as pd, torch
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    U = [json.loads(l) for l in open(a.units)]
    U = [u for u in U if u["kind"] == "clip" and u["actor"] not in PILOT_ACTORS]
    D = pd.read_csv(a.dist); D = D[(D.kind == "pair") & (~D.pilot)]
    done = set()
    if os.path.exists(a.out):
        done = {(r["ds"], r["enc"], r["variant"]) for r in map(json.loads, open(a.out))}
    rng_layer = {ds: int(np.random.default_rng(0).integers(0, 5)) for ds in CLASSES}
    for enc in ("VJ", "VM"):
        T = load_tok(a.feats, enc)
        if not T:
            continue
        for ds in ("cremad", "ravdess"):
            us = [u for u in U if u["ds"] == ds and u["key"] in T]
            if not us:
                continue
            if ds == "cremad":
                acts = sorted({u["actor"] for u in us}); fold = {x: i % 5 for i, x in enumerate(acts)}
            else:
                fold = {x: (x - 1) % 5 for x in {u["actor"] for u in us}}
            y = np.array([CLASSES[ds].index(u["emotion"]) for u in us]); f = np.array([fold[u["actor"]] for u in us])
            X = np.stack([T[u["key"]] for u in us]).astype(np.float32)  # N, 6, 32, D
            Dd = D[(D.ds == ds) & (D.enc == enc) & (D.level == LOW[ds])].copy(); Dd["L"] = np.log(Dd.s / Dd.n)
            for variant in ("last", "sel", "rand"):
                if (ds, enc, variant) in done:
                    continue
                P = np.zeros((len(us), len(CLASSES[ds]))); lsel = np.full(len(us), -1)
                for k in range(5):
                    tr, te = f != k, f == k
                    if variant == "last":
                        Xf = X[:, 5]; l = -1
                    else:
                        if variant == "sel":
                            tra = {u["actor"] for u, t in zip(us, tr) if t}
                            prof = Dd[Dd.actor.isin(tra)].groupby("layer").L.mean()
                            l = int(prof.loc[[0, 1, 2, 3, 4]].idxmax())
                        else:
                            l = rng_layer[ds]
                        Xf = np.concatenate([X[:, 5], X[:, l]], 1)
                    probs = np.mean([train_predict(Xf[tr], y[tr], Xf[te], len(CLASSES[ds]), variant != "last", s, a.epochs, dev)
                                     for s in range(a.seeds)], 0)
                    P[te] = probs; lsel[te] = l
                with open(a.out, "a") as fo:
                    for u, p, l in zip(us, P, lsel):
                        fo.write(json.dumps(dict(ds=ds, enc=enc, variant=variant, key=u["key"], actor=u["actor"], fold=int(fold[u["actor"]]),
                                                 level=u["level"], label=u["emotion"], probs=[round(float(x), 5) for x in p], layer_sel=int(l))) + "\n")
                acc = float((P.argmax(1) == y).mean()); print(f"{ds} {enc} {variant}: acc {acc:.3f}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("units", "feats", "dist", "out"):
        ap.add_argument(k)
    ap.add_argument("--epochs", type=int, default=60); ap.add_argument("--seeds", type=int, default=3)
    main(ap.parse_args())
