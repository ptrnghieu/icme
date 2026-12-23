"""Builds the parallel notebooks nb42/42_01 ... 42_11 (driver: seed_runs.py; plan: ideas/F1_seed_runs_plan_2026-12-23.md).
Each notebook only names its part; all logic is in seed_runs.py, which the notebook clones from main.
Usage: python make_nb42.py [OUTDIR]"""
import json, os, sys

NB = [  # file, part, what it runs, clips, estimated hours, HF_TOKEN with MER access, input to attach on the first run
    ("42_01_minicpmo_r2_mer25_ov", "MCr2_AB", "MiniCPM-o-2.6, lượt 2 (seed 2000), MER2025-FG + OV-MERD+", 1532, 9.2, True, ""),
    ("42_02_minicpmo_r2_mer26", "MCr2_D", "MiniCPM-o-2.6, lượt 2 (seed 2000), MER2026-FG", 998, 6.2, True, ""),
    ("42_03_minicpmo_r2_emos_1", "MCr2_C1", "MiniCPM-o-2.6, lượt 2 (seed 2000), EmoS-MELD nửa 1", 966, 7.4, False, ""),
    ("42_04_minicpmo_r2_emos_2", "MCr2_C2", "MiniCPM-o-2.6, lượt 2 (seed 2000), EmoS-MELD nửa 2", 966, 7.4, False, ""),
    ("42_05_minicpmo_r3_mer25_ov", "MCr3_AB", "MiniCPM-o-2.6, lượt 3 (seed 3000), MER2025-FG + OV-MERD+", 1532, 9.2, True, ""),
    ("42_06_minicpmo_r3_mer26", "MCr3_D", "MiniCPM-o-2.6, lượt 3 (seed 3000), MER2026-FG", 998, 6.2, True, ""),
    ("42_07_minicpmo_r3_emos_1", "MCr3_C1", "MiniCPM-o-2.6, lượt 3 (seed 3000), EmoS-MELD nửa 1", 966, 7.4, False, ""),
    ("42_08_minicpmo_r3_emos_2", "MCr3_C2", "MiniCPM-o-2.6, lượt 3 (seed 3000), EmoS-MELD nửa 2", 966, 7.4, False, ""),
    ("42_09_table2_omni7b", "T2", "Qwen2.5-Omni-7B, A+T và V+T, lượt 2 và 3, OV-MERD+ (Bảng 2)", 2128, 7.9, True, ""),
    ("42_10_fusion_omni7b", "F1", "LLM fusion trên mô tả đã có của Qwen2.5-Omni-7B, lượt 2 và 3, 4 benchmark", 8924, 6.3, False, "fusion_input_42_10.zip"),
    ("42_11_fusion_minicpmo", "F2", "LLM fusion trên mô tả đã có của MiniCPM-o-2.6, lượt 1, 4 benchmark", 4462, 3.3, False, "fusion_input_42_11.zip")]


def cells(name, part, what, clips, hours, mer, inp):
    steps = {True: "sinh 16 câu trả lời + greedy → trích nhãn → USC-text → USC-self → LLM fusion", False: "sinh 16 câu trả lời + greedy → trích nhãn"}
    do = "LLM fusion (chỉ văn bản)" if part[0] == "F" else steps[part.startswith("MC")]
    head = f"""# Notebook {name[:5]}: {what}

**Việc làm:** {do}. {f"{clips:,}".replace(",", ".")} lượt clip, ước lượng {str(hours).replace('.', ',')} giờ, vừa một session. Notebook không chấm điểm.

**Cài đặt trước khi chạy**
1. Accelerator: **GPU T4 ×2**. Internet: **On**.
2. {"Secret **HF_TOKEN** của tài khoản Hugging Face đã được duyệt `MERChallenge/MER2026` (Add-ons → Secrets). Nếu cell 1 báo file zip có mật khẩu thì thêm secret **MER2026_ZIP_PW**." if mer else
         "Không cần HF_TOKEN. File input chứa mô tả sinh từ video MER, nên chỉ dùng trên tài khoản của người đã được duyệt data MER." if inp else
         "Không cần HF_TOKEN và không đụng tới data MER, nên chạy ở tài khoản nào cũng được."}
{f"3. Tải `{inp}` lên Kaggle thành **private dataset** rồi gắn vào notebook (Add Input)." if inp else "3. Không cần gắn Input ở lần chạy đầu."}
4. Để notebook ở chế độ **private**{", vì output chứa văn bản dẫn xuất từ data MER" if mer or inp else ""}. Chạy bằng **Save Version → Save & Run All**.

**Kết thúc:** dòng cuối là `ALL DONE` thì tải `nb42_{part}.tar.gz` ở tab Output và gửi cho Claude. Nếu là `NOT DONE`: gắn output của lần chạy đó làm Input rồi chạy lại đúng notebook này, phần đã xong được giữ nguyên."""
    setup = f"""PART = '{part}'          # mỗi notebook một phần, không cần sửa
import os, subprocess, sys
WORK = '/tmp/nb42'; os.makedirs(WORK, exist_ok=True)
subprocess.run(f'rm -rf {{WORK}}/icme && git clone -q --depth 1 -b main https://github.com/ptrnghieu/icme.git {{WORK}}/icme', shell=True, check=True)
sys.path.insert(0, f'{{WORK}}/icme/explore/ovmer')
import seed_runs as S
J = S.start(PART)            # GPU, secret, quyền truy cập: báo lỗi ngay nếu thiếu"""
    return [("markdown", head), ("code", setup),
            ("code", "S.prepare(J)                 # dữ liệu (đối chiếu với lượt 1), model, môi trường vLLM 0.34"),
            ("code", "S.gate(J)                    # cổng QA: input, smoke, số token so với lượt 1; trượt thì không chạy tiếp"),
            ("code", "S.run(J)                     # chạy đủ, tự lưu sau mỗi bước, tự dừng trước giới hạn session"),
            ("code", "S.finish(J)                  # đếm output và đóng gói nb42_<PART>.tar.gz")]


def notebook(row):
    C = []
    for i, (t, src) in enumerate(cells(*row)):
        c = {"cell_type": t, "metadata": {}, "id": f"c{i}", "source": src}
        C.append(c if t == "markdown" else {**c, "execution_count": None, "outputs": []})
    return {"cells": C, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                                     "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "nb42")
    os.makedirs(out, exist_ok=True)
    for row in NB:
        json.dump(notebook(row), open(f"{out}/{row[0]}.ipynb", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(NB), "notebooks ->", out, "| total estimate", round(sum(r[4] for r in NB), 1), "h")
