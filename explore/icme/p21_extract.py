"""P21 feature extraction (GPU; CPU for the pilot). Frozen encoders, layer-wise mean-pooled features of every unit under the
original input and four nuisance perturbations, plus pooled token grids of the video pair for the attentive probes of C3.

PRE-REGISTERED 2026-12-03 with p21_dist.py, p21_probe.py, p21_score.py and explore/icme/p21_prereg.md.

Encoders (all frozen, Hugging Face checkpoints):
  VJ   V-JEPA 2 ViT-L/16, 256 px          facebook/vjepa2-vitl-fpc64-256 (MIT)            latent prediction, video
  VM   VideoMAE ViT-L/16, 224 px          MCG-NJU/videomae-large (CC-BY-NC-4.0)            pixel reconstruction, video
  IJ   I-JEPA ViT-H/14, IN-1K, 224 px     facebook/ijepa_vith14_1k (CC-BY-NC-4.0)          latent prediction, image  } same
  MH   MAE ViT-H/14, IN-1K, 224 px        facebook/vit-mae-huge (Apache-2.0), mask_ratio 0 pixel reconstruction, image } data+arch
  CL   CLIP ViT-L/14 (per frame)          openai/clip-vit-large-patch14                    image-text contrastive (control)
Input: 16 frames spread uniformly over the clip (round(linspace(0, n-1, 16))), decoded at short side 292.
  VJ: short side 292, centre crop 256; VM, IJ, MH: short side 256, centre crop 224; ImageNet mean/std. CL: short side 224,
  centre crop 224, CLIP mean/std. Image models see the 16 frames separately; their features are averaged over frames.
Layers: 6 evenly spaced blocks, LAYERS[enc] (relative depth 1/6 ... 6/6), each passed through the model's final LayerNorm (as
  the V-JEPA repo does for its out_layers); CL: final pooled output only. Feature = mean over tokens (MH: patch tokens, no CLS).
Perturbations (on the decoded uint8 frames, before any model-specific crop): b08 brightness x0.8; b12 brightness x1.2;
  shift = 16-px horizontal translation (edge padding); zoom = central 92% crop resized back.
Units: CREMA-D sentence IEO (levels LO/MD/HI and neutral XX) and RAVDESS video-only speech clips ('02-*') -> 5 variants;
  injection units (CREMA-D): base = actor's IEO_NEU_XX 16 frames; input frames [s, s+k) replaced by the frames at the same
  positions of the actor's IEO_<emo>_HI clip (cond 'emo') or of the actor's DFA_NEU_XX clip (cond 'ctl'); k in {2,4,8,16},
  s = 8 for k = 2, 6 for 4, 4 for 8, 0 for 16 (even, so tubelets are never split) -> 1 variant.
Video pair token grids for C3: adaptive average pool of each selected layer to 8 x 2 x 2 = 32 tokens (original input only).
Output: <out>/<enc>_<chunk>.npz with keys (units in chunk order), mean [n, V, 6, D] float16, tok [n, 6, 32, D] float16 (VJ, VM).
Usage: python p21_extract.py --units units.jsonl --out DIR --encs VJ,VM [--hours H] [--tiny] [--chunk 64]
"""
import argparse, glob, json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "acl"))
NF = 16
IMNET = ((0.485, 0.456, 0.406), (0.229, 0.224, 0.225))
CLIPN = ((0.48145466, 0.4578275, 0.40821073), (0.26862954, 0.26130258, 0.27577711))
LAYERS = {"VJ": [4, 8, 12, 16, 20, 24], "VM": [4, 8, 12, 16, 20, 24], "IJ": [5, 11, 16, 21, 27, 32], "MH": [5, 11, 16, 21, 27, 32]}
HF = {"VJ": "facebook/vjepa2-vitl-fpc64-256", "VM": "MCG-NJU/videomae-large", "IJ": "facebook/ijepa_vith14_1k",
      "MH": "facebook/vit-mae-huge", "CL": "openai/clip-vit-large-patch14"}
VARIANTS = ["orig", "b08", "b12", "shift", "zoom"]
INJ_START = {2: 8, 4: 6, 8: 4, 16: 0}


def uniform_idx(n):
    return [int(round(x)) for x in np.linspace(0, n - 1, NF)]


def frames16(path):
    """16 frames spread uniformly over the REAL frames of the clip.
    Amendment 1 (2026-12-03): the registered version took n = len(fr), but decode() pads every requested index past the end of
    the stream with the last frame, so len(fr) was 10**6 and the input was [frame 0] + 15 x [last frame]. Now n is the decoded
    frame count. Pure-black frames (mean < 2, a rare CREMA-D defect: 1047_IEO_FEA_LO) are dropped before sampling."""
    from p20_probe import decode
    fr, _, n, _ = decode(path, set(range(10 ** 6)), hist=False)
    real = [fr[i] for i in range(n) if float(fr[i].mean()) >= 2.0]
    if not real:
        raise ValueError(f"no non-black frames in {path}")
    return [real[i] for i in uniform_idx(len(real))]


def perturb(frames, v):
    if v == "orig":
        return frames
    out = []
    for f in frames:
        if v in ("b08", "b12"):
            out.append(np.clip(f.astype(np.float32) * (0.8 if v == "b08" else 1.2), 0, 255).astype(np.uint8))
        elif v == "shift":
            out.append(np.pad(f, ((0, 0), (16, 0), (0, 0)), mode="edge")[:, :f.shape[1]])
        elif v == "zoom":
            from PIL import Image
            h, w = f.shape[:2]; ch, cw = int(round(h * 0.92)), int(round(w * 0.92)); i, j = (h - ch) // 2, (w - cw) // 2
            out.append(np.asarray(Image.fromarray(f[i:i + ch, j:j + cw]).resize((w, h), Image.BILINEAR)))
    return out


class Enc:
    def __init__(self, name, dev, tiny=False):
        import torch
        self.t, self.name, self.dev = torch, name, dev
        self.dt = torch.float16 if dev == "cuda" else torch.float32
        tr = __import__("transformers")
        if tiny:
            kw = dict(hidden_size=64, num_attention_heads=4)
            if name == "VJ":
                self.m = tr.VJEPA2Model(tr.VJEPA2Config(num_hidden_layers=24, mlp_ratio=2, pred_hidden_size=32, pred_num_hidden_layers=1,
                                                        pred_num_attention_heads=4, crop_size=256, frames_per_clip=16, **kw))
            elif name == "VM":
                self.m = tr.VideoMAEModel(tr.VideoMAEConfig(num_hidden_layers=24, intermediate_size=128, use_mean_pooling=False, **kw))
            elif name == "IJ":
                self.m = tr.IJepaModel(tr.IJepaConfig(num_hidden_layers=32, intermediate_size=128, image_size=224, patch_size=14, **kw))
            elif name == "MH":
                self.m = tr.ViTMAEModel(tr.ViTMAEConfig(num_hidden_layers=32, intermediate_size=128, image_size=224, patch_size=14, mask_ratio=0.0, **kw))
            else:
                self.m = tr.CLIPVisionModel(tr.CLIPVisionConfig(num_hidden_layers=2, intermediate_size=128, image_size=224, patch_size=14, **kw))
        else:
            if name == "VJ":
                self.m = tr.VJEPA2Model.from_pretrained(HF[name])
            elif name == "VM":
                self.m = tr.VideoMAEModel.from_pretrained(HF[name])
            elif name == "IJ":
                self.m = tr.IJepaModel.from_pretrained(HF[name])
            elif name == "MH":
                self.m = tr.ViTMAEModel.from_pretrained(HF[name], mask_ratio=0.0)
            else:
                self.m = tr.CLIPVisionModel.from_pretrained(HF[name])
        self.m.to(dev).to(self.dt).eval()
        if name == "VJ":
            self.norm = self.m.encoder.layernorm
        else:
            self.norm = getattr(self.m, "layernorm", None)

    def _crop(self, frames, short, size, ms):
        t = self.t
        import torch.nn.functional as F
        x = t.from_numpy(np.stack(frames)).permute(0, 3, 1, 2).float() / 255.0
        h, w = x.shape[-2:]; sc = short / min(h, w)
        x = F.interpolate(x, size=(max(size, round(h * sc)), max(size, round(w * sc))), mode="bilinear", antialias=True, align_corners=False)
        h, w = x.shape[-2:]; i, j = (h - size) // 2, (w - size) // 2
        x = x[..., i:i + size, j:j + size]
        return (x - t.tensor(ms[0]).view(1, 3, 1, 1)) / t.tensor(ms[1]).view(1, 3, 1, 1)

    def __call__(self, frames, want_tokens=False):
        """frames: 16 uint8 arrays. Returns (mean [6 or 1, D] float32 numpy, tokens [6, 32, D] or None)."""
        t = self.t
        import torch.nn.functional as F
        with t.no_grad():
            if self.name == "VJ":
                x = self._crop(frames, 292, 256, IMNET).unsqueeze(0).to(self.dev, self.dt)
                hs = self.m(pixel_values_videos=x, skip_predictor=True, output_hidden_states=True).hidden_states
                grid = (8, 16, 16)
            elif self.name == "VM":
                x = self._crop(frames, 256, 224, IMNET).unsqueeze(0).to(self.dev, self.dt)
                hs = self.m(pixel_values=x, output_hidden_states=True).hidden_states
                grid = (8, 14, 14)
            elif self.name in ("IJ", "MH"):
                x = self._crop(frames, 256, 224, IMNET).to(self.dev, self.dt)
                hs = self.m(pixel_values=x, output_hidden_states=True).hidden_states
                grid = None
            else:
                x = self._crop(frames, 224, 224, CLIPN).to(self.dev, self.dt)
                po = self.m(pixel_values=x).pooler_output.float()
                return po.mean(0, keepdim=True).cpu().numpy(), None
            means, toks = [], []
            for l in LAYERS[self.name]:
                h = hs[l]
                h = self.norm(h) if self.norm is not None else h
                h = h.float()
                if self.name == "MH":
                    h = h[:, 1:]
                means.append(h.mean(dim=(0, 1)))
                if want_tokens and grid is not None:
                    T, H, W = grid
                    g = h[0].view(T, H, W, -1).permute(3, 0, 1, 2).unsqueeze(0)
                    toks.append(F.adaptive_avg_pool3d(g, (8, 2, 2))[0].flatten(1).T)
            mean = t.stack(means).cpu().numpy()
            if not all(np.isfinite(mean).ravel()) and self.dev == "cuda":
                self.m.float(); dt = self.dt; self.dt = t.float32
                r = self(frames, want_tokens); self.m.to(dt); self.dt = dt
                return r
            return mean, (t.stack(toks).cpu().numpy() if toks else None)


def build_inputs(u, cache):
    """Frames for every variant of a unit (cached decoding per source clip)."""
    def fr(p):
        if p not in cache:
            cache[p] = frames16(p)
        return cache[p]
    if u["kind"] == "clip":
        f = fr(u["path"])
        return [perturb(f, v) for v in VARIANTS]
    base, src = fr(u["base"]), fr(u["src"]); k = u["k"]; s = INJ_START[k]
    return [[src[i] if s <= i < s + k else base[i] for i in range(NF)]]


def main(a):
    import torch
    units = [json.loads(l) for l in open(a.units)]
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    if dev == "cpu":
        torch.set_num_threads(max(1, os.cpu_count() or 1))
    os.makedirs(a.out, exist_ok=True)
    chunks = [units[i:i + a.chunk] for i in range(0, len(units), a.chunk)]
    t0 = time.time()
    for name in a.encs.split(","):
        todo = [c for c in range(len(chunks)) if not os.path.exists(f"{a.out}/{name}_{c:04d}.npz")]
        print(f"{name}: chunks {len(chunks)}, to do {len(todo)}", flush=True)
        if not todo:
            continue
        E = Enc(name, dev, a.tiny); cache = {}
        for c in todo:
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached; rerun to resume", flush=True); return
            keys, means, toks = [], [], []
            for u in chunks[c]:
                try:
                    vs = build_inputs(u, cache)
                except Exception as e:  # noqa: BLE001
                    print("skip", u["key"], f"{type(e).__name__}: {str(e)[:200]}", flush=True); continue
                mv, tk = [], None
                for j, fr in enumerate(vs):
                    m, tt = E(fr, want_tokens=(j == 0 and u["kind"] == "clip" and name in ("VJ", "VM")))
                    mv.append(m); tk = tt if tt is not None else tk
                keys.append(u["key"]); means.append(np.stack(mv)); toks.append(tk)
            pad = max(m.shape[0] for m in means) if means else 0
            M = np.stack([np.concatenate([m, np.full((pad - m.shape[0],) + m.shape[1:], np.nan, np.float32)]) for m in means]).astype(np.float16)
            out = dict(keys=np.array(keys), mean=M)
            if name in ("VJ", "VM"):
                ok = [i for i, x in enumerate(toks) if x is not None]
                out["tok_keys"] = np.array([keys[i] for i in ok])
                out["tok"] = np.stack([toks[i] for i in ok]).astype(np.float16) if ok else np.zeros((0,), np.float16)
            np.savez(f"{a.out}/{name}_{c:04d}.npz.tmp.npz", **out)
            os.replace(f"{a.out}/{name}_{c:04d}.npz.tmp.npz", f"{a.out}/{name}_{c:04d}.npz")
            if len(cache) > 400:
                cache.clear()
            print(f"{name}: chunk {c + 1}/{len(chunks)} done, {time.time() - t0:.0f}s", flush=True)
        del E
        if dev == "cuda":
            torch.cuda.empty_cache()
    print("extract finished", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--units"); ap.add_argument("--out"); ap.add_argument("--encs", default="VJ,VM,IJ,MH,CL")
    ap.add_argument("--hours", type=float, default=99); ap.add_argument("--tiny", action="store_true"); ap.add_argument("--chunk", type=int, default=64)
    main(ap.parse_args())
