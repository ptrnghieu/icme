"""Builds nb43/43_gemma4_smoke.ipynb (driver g4_smoke.py; plan ideas/F1_gemma4_plan_2026-12-27.md). Usage: python make_nb43.py [OUTDIR]"""
import json, os, sys

HEAD = """# Notebook 43: chạy thử Gemma 4 E4B trên 2 T4

**Việc làm:** kiểm tra Gemma 4 E4B có chạy được với video, audio và phụ đề không, và nhanh cỡ nào. 40 clip OV-MERD+, không đọc nhãn, không chấm điểm. Ước lượng 1–2 giờ, phần lớn là tải model và data.

**Cài đặt trước khi chạy**
1. Accelerator: **GPU T4 ×2**. Internet: **On**.
2. Secret **HF_TOKEN** của tài khoản Hugging Face đã được duyệt `MERChallenge/MER2026` (Add-ons → Secrets). Nếu cell 1 báo file zip có mật khẩu thì thêm secret **MER2026_ZIP_PW**.
3. Không cần gắn Input.
4. Để notebook ở chế độ **private**, vì output chứa văn bản dẫn xuất từ data MER. Chạy bằng **Save Version → Save & Run All**.

**Kết thúc:** khi thấy dòng `SMOKE DONE`, tải `nb43_G4S.tar.gz` ở tab Output và gửi cho Claude, **dù đạt hay không**."""
SETUP = """import os, subprocess, sys
WORK = '/tmp/nb42'; os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {WORK}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {WORK}/icme', shell=True, check=True)
sys.path.insert(0, f'{WORK}/icme/explore/ovmer')
import g4_smoke as G
J = G.start()                # GPU, secret, quyền truy cập: báo lỗi ngay nếu thiếu"""
CELLS = [("markdown", HEAD), ("code", SETUP),
         ("code", "G.prepare(J)                 # data OV-MERD+, model, môi trường vLLM 0.34"),
         ("code", "G.step(J, G.engine)          # vá cho T4, khởi động, ba câu hỏi chữ, thử nghe và thử nhìn"),
         ("code", "G.step(J, G.answers)         # 16 câu trả lời + greedy cho 40 clip, rồi trích nhãn"),
         ("code", "G.finish(J)                  # tóm tắt sáu cổng và đóng gói nb43_G4S.tar.gz")]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "nb43"); os.makedirs(out, exist_ok=True)
    C = [{"cell_type": t, "metadata": {}, "id": f"c{i}", "source": s, **({} if t == "markdown" else {"execution_count": None, "outputs": []})} for i, (t, s) in enumerate(CELLS)]
    json.dump({"cells": C, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}},
               "nbformat": 4, "nbformat_minor": 5}, open(f"{out}/43_gemma4_smoke.ipynb", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("notebook ->", out)
