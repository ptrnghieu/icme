"""Write 26_fig1_frames.ipynb: four frames of the clip of Figure 2, read from the MER2026 archive without cloning any repository."""
import json, os

INTRO = """# Trích 4 frame của clip ở Hình 2
- **Accelerator: None** (không cần GPU), **Internet: On**, Add-ons → Secrets: tick **HF_TOKEN** (tài khoản đã được duyệt MER2026).
- Chạy **Run All**, khoảng vài phút. Chỉ đọc đúng một clip trong kho, không tải cả file.
- Xong thì tải **fig1_frames.tar** ở mục Output. Frame thuộc dữ liệu MER: **để notebook private**."""

CODE = r'''CLIP = 'samplenew3_00057659'
REPO, ZIP = 'MERChallenge/MER2026', 'video_7z/video_track2_train_human/video_split.zip'
OUT, TAR = '/kaggle/working/fig1_frames', '/kaggle/working/fig1_frames.tar'
import os, subprocess, tarfile, zipfile


def secret(name, required):
    try:
        from kaggle_secrets import UserSecretsClient
        return UserSecretsClient().get_secret(name)
    except Exception:
        if required:
            raise SystemExit(f'Chưa gắn secret {name}: Add-ons -> Secrets -> tick {name}, rồi chạy lại.') from None


def open_zip():
    from huggingface_hub import HfFileSystem
    return HfFileSystem(token=secret('HF_TOKEN', True)).open(f'datasets/{REPO}/{ZIP}', 'rb', block_size=2**20)


def read_clip(f):
    try:
        z = zipfile.ZipFile(f)
    except zipfile.BadZipFile:
        raise SystemExit('Không đọc được kho MER2026: HF_TOKEN sai, hoặc tài khoản chưa được duyệt dataset này.') from None
    names = [n for n in z.namelist() if os.path.splitext(os.path.basename(n))[0] == CLIP and '__MACOSX' not in n]
    assert len(names) == 1, f'tìm thấy {len(names)} file cho clip này'
    pw = None
    if z.getinfo(names[0]).flag_bits & 1:
        pw = secret('MER2026_ZIP_PW', True).encode()
    path = '/tmp/' + os.path.basename(names[0])
    open(path, 'wb').write(z.read(names[0], pwd=pw))
    return path


def frames(video):
    probe = ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video]
    length = float(subprocess.run(probe, capture_output=True, text=True, check=True).stdout)
    os.makedirs(OUT, exist_ok=True)
    seen = set()
    for i, q in enumerate((0.125, 0.375, 0.625, 0.875), 1):
        jpg = f'{OUT}/f{i}.jpg'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{q * length:.3f}', '-i', video, '-frames:v', '1',
                        '-vf', 'scale=-2:720', '-q:v', '2', jpg], check=True)
        grey = subprocess.run(['ffmpeg', '-v', 'error', '-i', jpg, '-vf', 'scale=32:18,format=gray', '-f', 'rawvideo', '-'],
                              capture_output=True, check=True).stdout
        assert len(grey) == 576 and sum(grey) / 576 > 10, f'frame {i} gần như đen'
        seen.add(grey)
        print(f'f{i}.jpg: giây {q * length:.2f} / {length:.2f}, {os.path.getsize(jpg) // 1024} KB')
    assert len(seen) > 1, 'bốn frame giống hệt nhau'
    with tarfile.open(TAR, 'w') as t:
        t.add(OUT, arcname='fig1_frames')
    print('XONG: tải', TAR)


frames(read_clip(open_zip()))'''

SHOW = """from IPython.display import Image, display
for i in range(1, 5):
    display(Image(f'{OUT}/f{i}.jpg', width=420))"""


def cell(kind, text):
    c = {"cell_type": kind, "metadata": {}, "source": text.splitlines(True)}
    return c | ({"execution_count": None, "outputs": []} if kind == "code" else {})


if __name__ == "__main__":
    nb = {"cells": [cell("markdown", INTRO), cell("code", CODE), cell("code", SHOW)], "nbformat": 4, "nbformat_minor": 4,
          "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}, "language_info": {"name": "python"}}}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "26_fig1_frames.ipynb"), "w", encoding="utf-8") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)
