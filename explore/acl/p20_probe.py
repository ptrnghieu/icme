"""P20 probe (GPU): label-free signals from frozen video encoders, for two pre-registered questions (explore/acl/p20_prereg.md).

  Q-a  Does the PREDICTIVE DISPERSION of V-JEPA 2 (variance of the predictor's outputs for one fixed target block when the
       context is varied) track where humans disagree?             units: VEATIC segments, AFFEC and CREMA-D clips
  Q-b  Does the FUTURE-PREDICTION ERROR of V-JEPA 2 peak where the human-rated affect changes?
                                                                     units: boundaries between consecutive VEATIC segments

PRE-REGISTERED 2026-12-02 with p20_score.py and p20_prereg.md, before any model output exists. Reuses the units and human data
built by p19_data.py (items.jsonl, human.jsonl).

Models (frozen, float16 on one T4; fp32 re-run of a unit if any output is not finite):
  V-JEPA 2 ViT-L/16, 256 px (github.com/facebookresearch/vjepa2 at commit 204698b, MIT; checkpoint vitl.pt): context encoder =
    checkpoint["encoder"] (falls back to "target_encoder" if absent; recorded), target encoder = checkpoint["target_encoder"],
    predictor = checkpoint["predictor"]; architecture arguments copied from src/hub/backbones.py::_make_vjepa2_model.
    Targets are layer-normalised as in app/vjepa/train.py::forward_target.
  VideoMAE ViT-L (MCG-NJU/videomae-large, VideoMAEForPreTraining, 224 px, norm_pix_loss) = pixel-reconstruction control.
  CLIP ViT-L/14 (openai/clip-vit-large-patch14), per frame = static image-text control.
Clip = 16 frames. Token grid: V-JEPA 8 x 16 x 16 (2,048), VideoMAE 8 x 14 x 14 (1,568); flattened in (t, h, w) order.
Preprocessing: V-JEPA = short side 292, centre crop 256 (evals/video_classification_frozen/utils.py), ImageNet mean/std;
  VideoMAE = short side 256, centre crop 224, ImageNet mean/std; CLIP = short side 224, centre crop 224, CLIP mean/std.

Q-a, per unit (16 frames spread uniformly over the unit; a VEATIC unit = its 5-s segment):
  target block = temporal token positions 3 and 4 (all spatial positions); K = 8 context masks, mask k = a random half of the
  remaining tokens (numpy seed k, identical for every unit).
  D_jepa = mean over target tokens and channels of the variance over k of the predictor outputs.
  D_mae  = the same with VideoMAE: target tubes masked, visible = random half of the other tubes, variance of the
           reconstructed (normalised) pixels of the target tubes.
  motion = mean absolute difference between consecutive frames (grey, 224 crop, [0, 1]); clip_var = mean over frames of
           1 - cos(frame embedding, mean embedding). E_jepa = mean L1 error of the K predictions (descriptive).
Q-b, per boundary between VEATIC segments s and s+1 (both kept by p19_data, s >= 1): 16 frames at round(linspace(F-62, F+61))
  with F = 125 (s+1), so temporal tokens 0-3 lie before the boundary and 4-7 after it.
  e_jepa = mean L1 between the predictor's output for tokens 4-7 given tokens 0-3 and the layer-normalised target encoding.
  e_mae  = VideoMAE loss with the 4 last tube positions masked (first half visible).
  motion as above; clip_diff = 1 - cos(mean CLIP embedding of frames 0-7, of frames 8-15).
  cut_max = largest histogram distance between consecutive ORIGINAL frames within [F-62, F+61] (RGB, 16 bins per channel, frames
  scaled to 64 x 36, distance = mean over channels of half the L1 distance); cut = cut_max > 0.1.
Output lines: {key, kind, ...numbers..., sec}; one line {key: "job:<id>", done: true} closes each job (resume by job).
Usage: python p20_probe.py --items items.jsonl --human human.jsonl --out p20_gpu0.jsonl --vjepa_repo DIR --vjepa_ckpt vitl.pt
        [--shard i/n] [--hours H] [--tiny]      (--tiny: random small models, for tests)
"""
import argparse, json, math, os, sys, time
import numpy as np

SEG, NF, K = 125, 16, 8
CUT_T = 0.1  # calibrated label-free on VEATIC videos 0 and 5 (see p20_prereg.md section 5)
IMNET = ((0.485, 0.456, 0.406), (0.229, 0.224, 0.225))
CLIPN = ((0.48145466, 0.4578275, 0.40821073), (0.26862954, 0.26130258, 0.27577711))
QA_T = (3, 4)


def uniform_idx(a, b, n=NF):
    return [int(round(x)) for x in np.linspace(a, b - 1, n)]


def boundary_idx(F):
    return [int(round(x)) for x in np.linspace(F - 62, F + 61, NF)]


def decode(path, wanted, hist=False, short=292):
    """Frames at the wanted indices (uint8 RGB, short side `short`) and, optionally, the cut distance of every frame to the
    previous one. Frames past the end of the stream are replaced by the last decoded frame (recorded)."""
    import av
    out, dist, prev, last, n = {}, [], None, None, 0
    with av.open(path) as c:
        st = c.streams.video[0]
        for i, fr in enumerate(c.decode(st)):
            n = i + 1
            if hist:
                s = fr.reformat(width=64, height=36, format="rgb24").to_ndarray()
                h = np.stack([np.histogram(s[..., ch], bins=16, range=(0, 256))[0] for ch in range(3)]).astype(np.float64)
                h /= h.sum(1, keepdims=True)
                dist.append(0.0 if prev is None else float(0.5 * np.abs(h - prev).sum(1).mean()))
                prev = h
            if i in wanted:
                w, hh = fr.width, fr.height
                sc = short / min(w, hh)
                out[i] = fr.reformat(width=int(round(w * sc / 2) * 2), height=int(round(hh * sc / 2) * 2), format="rgb24").to_ndarray()
                last = out[i]
            elif wanted and i > max(wanted) and not hist:
                break
    missing = sorted(i for i in wanted if i not in out)
    for i in missing:
        out[i] = last if last is not None else out[max(out)]
    return out, np.array(dist), n, len(missing)


class Models:
    def __init__(self, a, dev):
        import torch
        self.t, self.dev = torch, dev
        self.dt = torch.float16 if dev == "cuda" else torch.float32
        sys.path.insert(0, a.vjepa_repo)
        from src.models import predictor as vp, vision_transformer as vit
        if a.tiny:
            enc_kw = dict(patch_size=16, img_size=(256, 256), num_frames=64, tubelet_size=2, use_sdpa=True, use_SiLU=False,
                          wide_SiLU=True, uniform_power=False, use_rope=True)
            self.enc, self.tgt = vit.vit_tiny(**enc_kw), vit.vit_tiny(**enc_kw)
            pk = dict(predictor_embed_dim=96, depth=2, num_heads=4)
            self.ckpt_info = "tiny random"
        else:
            enc_kw = dict(patch_size=16, img_size=(256, 256), num_frames=64, tubelet_size=2, use_sdpa=True, use_SiLU=False,
                          wide_SiLU=True, uniform_power=False, use_rope=True)
            self.enc, self.tgt = vit.vit_large(**enc_kw), vit.vit_large(**enc_kw)
            pk = dict(predictor_embed_dim=384, depth=12, num_heads=12)
        self.pred = vp.vit_predictor(img_size=(256, 256), patch_size=16, use_mask_tokens=True, embed_dim=self.enc.embed_dim,
                                     out_embed_dim=None, num_frames=64, tubelet_size=2, num_mask_tokens=10, use_rope=True,
                                     uniform_power=False, use_sdpa=True, use_silu=False, wide_silu=True, **pk)
        if not a.tiny:
            sd = torch.load(a.vjepa_ckpt, map_location="cpu", weights_only=True)
            clean = lambda d: {k.replace("module.", "").replace("backbone.", ""): v for k, v in d.items()}  # noqa: E731
            ek = "encoder" if "encoder" in sd else "target_encoder"
            r1 = self.enc.load_state_dict(clean(sd[ek]), strict=False)
            r2 = self.tgt.load_state_dict(clean(sd["target_encoder"]), strict=False)
            r3 = self.pred.load_state_dict(clean(sd["predictor"]), strict=False)
            self.ckpt_info = (f"context encoder from '{ek}'; missing/unexpected keys: enc {len(r1.missing_keys)}/{len(r1.unexpected_keys)}, "
                              f"tgt {len(r2.missing_keys)}/{len(r2.unexpected_keys)}, pred {len(r3.missing_keys)}/{len(r3.unexpected_keys)}; "
                              f"missing enc {r1.missing_keys[:5]}, pred {r3.missing_keys[:5]}")
            del sd
        for m in (self.enc, self.tgt, self.pred):
            m.to(dev).to(self.dt).eval()
        from transformers import CLIPModel, VideoMAEConfig, VideoMAEForPreTraining, CLIPConfig
        if a.tiny:
            self.mae = VideoMAEForPreTraining(VideoMAEConfig(hidden_size=64, num_hidden_layers=2, num_attention_heads=4,
                                                             intermediate_size=128, decoder_hidden_size=64, decoder_num_hidden_layers=1,
                                                             decoder_num_attention_heads=4, decoder_intermediate_size=128, norm_pix_loss=True))
            self.clip = CLIPModel(CLIPConfig(vision_config=dict(hidden_size=64, num_hidden_layers=2, num_attention_heads=4,
                                                                intermediate_size=128, image_size=224, patch_size=14),
                                             text_config=dict(hidden_size=64, num_hidden_layers=1, num_attention_heads=4, intermediate_size=128)))
        else:
            self.mae = VideoMAEForPreTraining.from_pretrained("MCG-NJU/videomae-large")
            self.clip = CLIPModel.from_pretrained("openai/clip-vit-large-patch14")
        self.mae.to(dev).to(self.dt).eval(); self.clip.to(dev).to(self.dt).eval()
        self.gj = (8, 16, 16); self.gm = (8, 14, 14)

    # ------------------------------------------------------------------ preprocessing
    def prep(self, frames):
        t = self.t
        import torch.nn.functional as F
        x = t.from_numpy(np.stack(frames)).permute(0, 3, 1, 2).float() / 255.0  # T,3,H,W (short side 292)

        def crop(x, short, size):
            h, w = x.shape[-2:]
            sc = short / min(h, w)
            x = F.interpolate(x, size=(max(size, round(h * sc)), max(size, round(w * sc))), mode="bilinear", antialias=True, align_corners=False)
            h, w = x.shape[-2:]
            i, j = (h - size) // 2, (w - size) // 2
            return x[..., i:i + size, j:j + size]

        def norm(x, ms):
            return (x - t.tensor(ms[0]).view(1, 3, 1, 1)) / t.tensor(ms[1]).view(1, 3, 1, 1)
        vj = norm(crop(x, 292, 256), IMNET).permute(1, 0, 2, 3).unsqueeze(0)  # 1,3,T,256,256
        m224 = crop(x, 256, 224)
        mae = norm(m224, IMNET).unsqueeze(0)  # 1,T,3,224,224
        cl = norm(crop(x, 224, 224), CLIPN)  # T,3,224,224
        g = m224.mean(1)
        motion = float((g[1:] - g[:-1]).abs().mean())
        return vj, mae, cl, motion

    # ------------------------------------------------------------------ signals
    def _idx(self, grid, ts):
        T, H, W = grid
        return [t * H * W + h * W + w for t in ts for h in range(H) for w in range(W)]

    def jepa_future(self, vj):
        t = self.t
        import torch.nn.functional as F
        ctx = t.tensor([self._idx(self.gj, range(0, 4))], device=self.dev)
        tgt = t.tensor([self._idx(self.gj, range(4, 8))], device=self.dev)
        x = vj.to(self.dev, self.dt)
        with t.no_grad():
            h = self.tgt(x); h = F.layer_norm(h, (h.size(-1),))
            p = self.pred(self.enc(x, masks=[ctx]), [ctx], [tgt])
            return float((p.float() - h[:, tgt[0]].float()).abs().mean())

    def jepa_disp(self, vj):
        t = self.t
        import torch.nn.functional as F
        tgt_l = self._idx(self.gj, QA_T); rest = sorted(set(range(int(np.prod(self.gj)))) - set(tgt_l))
        tgt = t.tensor([tgt_l], device=self.dev); x = vj.to(self.dev, self.dt); P = []
        with t.no_grad():
            h = self.tgt(x); h = F.layer_norm(h, (h.size(-1),))[:, tgt[0]].float()
            for k in range(K):
                c = sorted(np.random.default_rng(k).choice(rest, len(rest) // 2, replace=False).tolist())
                ctx = t.tensor([c], device=self.dev)
                P.append(self.pred(self.enc(x, masks=[ctx]), [ctx], [tgt]).float())
        P = t.cat(P, 0)  # K, n_tgt, D
        return float(P.var(0, unbiased=False).mean()), float((P - h).abs().mean())

    def mae_future(self, mae):
        t = self.t
        n = int(np.prod(self.gm)); m = t.zeros(1, n, dtype=t.bool)
        m[0, self._idx(self.gm, range(4, 8))] = True
        with t.no_grad():
            return float(self.mae(pixel_values=mae.to(self.dev, self.dt), bool_masked_pos=m.to(self.dev)).loss.float())

    def mae_disp(self, mae):
        t = self.t
        n = int(np.prod(self.gm)); tgt_l = self._idx(self.gm, QA_T); rest = sorted(set(range(n)) - set(tgt_l)); R = []
        with t.no_grad():
            for k in range(K):
                vis = set(np.random.default_rng(k).choice(rest, len(rest) // 2, replace=False).tolist())
                masked = [i for i in range(n) if i not in vis]
                m = t.zeros(1, n, dtype=t.bool); m[0, masked] = True
                lg = self.mae(pixel_values=mae.to(self.dev, self.dt), bool_masked_pos=m.to(self.dev)).logits.float()
                pos = {j: r for r, j in enumerate(masked)}
                R.append(lg[:, [pos[j] for j in tgt_l]])
        return float(t.cat(R, 0).var(0, unbiased=False).mean())

    def clip_emb(self, cl):
        t = self.t
        with t.no_grad():
            v = self.clip.vision_model(pixel_values=cl.to(self.dev, self.dt)).pooler_output
            e = self.clip.visual_projection(v).float()
        return e / e.norm(dim=-1, keepdim=True)


def finite(rec):
    return all(math.isfinite(v) for v in rec.values() if isinstance(v, float))


def jobs_from(items, human):
    H = {h["key"]: h for h in human}
    vids = {}
    for it in items:
        if it["ds"] == "veatic" and it["key"] in H:
            _, v, s = it["key"].split("_")
            vdir = os.path.join(os.path.dirname(os.path.dirname(it["video"])), "videos")
            vids.setdefault(int(v), {"path": os.path.join(vdir, f"{v}.mp4"), "segs": []})["segs"].append(int(s))
    J = []
    for v, d in sorted(vids.items()):
        segs = sorted(d["segs"])
        J.append(dict(id=f"veatic_v{v}", kind="veatic", video=v, path=d["path"], segs=segs,
                      bounds=[s for s in segs if s + 1 in segs]))
    for it in items:
        if it["ds"] in ("affec", "cremad") and it["key"] in H:
            J.append(dict(id=it["key"], kind="clip", path=it["video"], key=it["key"], ds=it["ds"]))
    return J


def run_job(M, j):
    out = []
    if j["kind"] == "veatic":
        wanted = set()
        for s in j["segs"]:
            wanted |= set(uniform_idx(SEG * s, SEG * (s + 1)))
        for s in j["bounds"]:
            wanted |= set(boundary_idx(SEG * (s + 1)))
        fr, dist, nfr, nmiss = decode(j["path"], wanted, hist=True)
        for s in j["segs"]:
            rec = qa_unit(M, [fr[i] for i in uniform_idx(SEG * s, SEG * (s + 1))])
            seg_cut = float(dist[SEG * s + 1:SEG * (s + 1)].max()) if len(dist) > SEG * s + 1 else float("nan")
            out.append(dict(key=f"veatic_{j['video']}_{s}", kind="qa", ds="veatic", seg_cut_max=seg_cut, **rec))
        for s in j["bounds"]:
            F = SEG * (s + 1)
            rec = qb_unit(M, [fr[i] for i in boundary_idx(F)])
            w = dist[max(F - 61, 1):min(F + 62, len(dist))]
            cm = float(w.max()) if len(w) else float("nan")
            out.append(dict(key=f"veatic_{j['video']}_b{s}", kind="qb", video=j["video"], s=s, cut_max=cm, cut=bool(cm > CUT_T), **rec))
        out.append(dict(key="job:" + j["id"], done=True, n_frames=nfr, frames_past_end=nmiss))
    else:
        fr, _, nfr, _ = decode(j["path"], set(range(10 ** 6)), hist=False)
        idx = uniform_idx(0, nfr) if nfr >= NF else [min(i, nfr - 1) for i in uniform_idx(0, NF)]
        out.append(dict(key=j["key"], kind="qa", ds=j["ds"], n_frames=nfr, **qa_unit(M, [fr[i] for i in idx])))
        out.append(dict(key="job:" + j["id"], done=True))
    return out


def _with_fallback(M, fn):
    rec = fn()
    if not finite(rec) and M.dev == "cuda":
        dt = M.dt; M.dt = M.t.float32
        for m in (M.enc, M.tgt, M.pred, M.mae, M.clip):
            m.float()
        rec = fn(); rec["fp32_fallback"] = True
        M.dt = dt
        for m in (M.enc, M.tgt, M.pred, M.mae, M.clip):
            m.to(dt)
    return rec


def qa_unit(M, frames):
    def f():
        vj, mae, cl, motion = M.prep(frames)
        d, e = M.jepa_disp(vj)
        emb = M.clip_emb(cl)
        cv = float((1 - emb @ emb.mean(0) / emb.mean(0).norm()).mean())
        return dict(D_jepa=d, E_jepa=e, D_mae=M.mae_disp(mae), motion=motion, clip_var=cv)
    return _with_fallback(M, f)


def qb_unit(M, frames):
    def f():
        vj, mae, cl, motion = M.prep(frames)
        emb = M.clip_emb(cl); a, b = emb[:8].mean(0), emb[8:].mean(0)
        return dict(e_jepa=M.jepa_future(vj), e_mae=M.mae_future(mae), motion=motion,
                    clip_diff=float(1 - (a @ b) / (a.norm() * b.norm())))
    return _with_fallback(M, f)


def main(a):
    import torch
    items = [json.loads(l) for l in open(a.items)]; human = [json.loads(l) for l in open(a.human)]
    J = jobs_from(items, human)
    if a.shard:
        i, n = map(int, a.shard.split("/")); J = J[i::n]
    done = set()
    if os.path.exists(a.out):
        done = {json.loads(l)["key"][4:] for l in open(a.out) if json.loads(l)["key"].startswith("job:")}
    todo = [j for j in J if j["id"] not in done]
    print(f"jobs {len(J)} | done {len(J) - len(todo)} | to do {len(todo)}", flush=True)
    if not todo:
        return
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    M = Models(a, dev); print("models ready:", M.ckpt_info, flush=True)
    t0 = time.time(); n = 0
    with open(a.out, "a") as fo:
        for j in todo:
            if (time.time() - t0) / 3600 > a.hours:
                print("time budget reached; rerun to resume", flush=True); break
            t1 = time.time()
            try:
                recs = run_job(M, j)
            except Exception as e:  # noqa: BLE001
                print("fail", j["id"], f"{type(e).__name__}: {str(e)[:300]}", flush=True)
                fo.write(json.dumps(dict(key="err:" + j["id"], err=f"{type(e).__name__}: {str(e)[:300]}")) + "\n"); fo.flush()
                if dev == "cuda":
                    torch.cuda.empty_cache()
                continue
            for r in recs:
                r["sec"] = round(time.time() - t1, 2)
                fo.write(json.dumps(r) + "\n")
            fo.flush(); n += 1
            if n % 25 == 0 or n == len(todo):
                el = time.time() - t0; print(f"{n}/{len(todo)} jobs, {el:.0f}s", flush=True)
    print("probe finished", n, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("items", "human", "out", "vjepa_repo", "vjepa_ckpt"):
        ap.add_argument("--" + k, default="")
    ap.add_argument("--shard", default=""); ap.add_argument("--hours", type=float, default=99); ap.add_argument("--tiny", action="store_true")
    main(ap.parse_args())
