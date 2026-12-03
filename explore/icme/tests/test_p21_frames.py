"""Regression test for P21 amendment 1: frames16 must return 16 distinct frames spread over the whole clip.
Synthetic clip: frame i is a flat image whose grey level encodes i; two leading and two trailing frames are pure black.
Run: python -I explore/icme/tests/test_p21_frames.py <scratch dir>"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "acl"))


def make_clip(path, n=76, black=2):
    import av
    with av.open(path, "w") as c:
        try:
            s = c.add_stream("libx264", rate=30); s.options = {"crf": "0", "preset": "ultrafast"}
        except Exception:  # noqa: BLE001  (FFmpeg build without libx264)
            s = c.add_stream("mpeg4", rate=30); s.options = {"qscale": "1"}
        s.width, s.height, s.pix_fmt = 64, 48, "yuv420p"
        for i in range(n):
            v = 0 if (i < black or i >= n - black) else 20 + 3 * (i - black)
            fr = av.VideoFrame.from_ndarray(np.full((48, 64, 3), v, np.uint8), format="rgb24")
            for p in s.encode(fr):
                c.mux(p)
        for p in s.encode():
            c.mux(p)


def main(tmp):
    from p21_extract import frames16, NF
    os.makedirs(tmp, exist_ok=True); p = os.path.join(tmp, "synthetic.mp4"); make_clip(p)
    fr = frames16(p)
    lv = [round(float(f.mean())) for f in fr]
    assert len(fr) == NF, len(fr)
    assert min(lv) >= 18, f"black frame kept: {lv}"
    assert len(set(lv)) == NF, f"repeated frames: {lv}"
    assert lv == sorted(lv), f"not in temporal order: {lv}"
    assert lv[0] <= 23 and lv[-1] >= 230, f"does not span the clip: {lv}"
    print("ok", lv)


if __name__ == "__main__":
    main(sys.argv[1])
