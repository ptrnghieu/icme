"""Builds nb46/46_01, 46_02: LLM fusion on the stored EmoS-MELD answers of MiniCPM-o-2.6 (run 1) and Qwen2.5-Omni-7B (runs 2 and 3), the cells of the main table that
were still open (driver: seed_runs.py, parts F2_C, F1_C; same prompt and settings as the other fusion runs). Input: fusion_input_emos.zip (EmoS-MELD only).
Usage: python make_nb46.py [OUTDIR]"""
import json, os, sys
import make_nb42 as M, make_nb45 as K

NB = [("46_01_fusion_minicpmo_emos", "F2_C", "MiniCPM-o-2.6", "lượt 1", 1932, "1,5–2"),
      ("46_02_fusion_omni7b_emos", "F1_C", "Qwen2.5-Omni-7B", "lượt 2 và 3", 3864, "3–4")]


def head(name, part, model, runs, clips, hours):
    return f"""# Notebook {name[:5]}: LLM fusion trên EmoS-MELD, {model}, {runs}

**Việc làm:** Qwen2.5-7B-Instruct đọc 16 mô tả đã có của từng clip ({clips} lượt đọc) và viết một danh sách cảm xúc. Không sinh lại mô tả, không dùng video. Ước lượng {hours} giờ. Notebook không chấm điểm.

**Cài đặt**
1. Accelerator: **GPU T4 ×2**. Internet: **On**. Để notebook ở chế độ private.
2. **Add Input** → dataset private tạo từ file `fusion_input_emos.zip` (một dataset dùng chung cho cả hai notebook 46).
3. Không cần HF_TOKEN.
4. Chạy bằng **Save Version → Save & Run All**.

**Kết thúc:** dòng cuối là `ALL DONE` thì tải `nb42_{part}.tar.gz` ở tab Output và gửi cho Claude. Nếu là `NOT DONE`: gắn thêm output của lần chạy đó làm Input rồi chạy lại đúng notebook này, phần đã xong được giữ nguyên. Nếu là `GATE FAILED`: gửi file đó, không cần chạy lại."""


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "nb46"); os.makedirs(out, exist_ok=True)
    code, sha, files = K.bundle(); print(len(files), "files,", len(code), "characters,", sha[:12])
    for name, part, model, runs, clips, hours in NB:
        d = M.notebook((name, part, "", clips, 0, True, "")); d["cells"][0]["source"] = head(name, part, model, runs, clips, hours)
        a, b = K.setup(part, code, sha); d["cells"][1]["source"] = b; d["cells"].insert(1, {**d["cells"][1], "id": "code", "source": a})
        json.dump(d, open(f"{out}/{name}.ipynb", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(NB), "notebooks ->", out)
