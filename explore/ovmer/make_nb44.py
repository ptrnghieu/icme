"""Builds nb44/44_01 ... 44_03: Gemma 4 E4B, run 1, on the three OV-MER benchmarks (driver: seed_runs.py, parts G4_*; plan:
ideas/F1_gemma4_plan_2026-12-27.md). Usage: python make_nb44.py [OUTDIR]"""
import json, os, sys
import make_nb42 as M

NB = [("44_01_gemma4_mer25", "G4_A", "MER2025-FG", 1000, "5–9"), ("44_02_gemma4_mer26", "G4_D", "MER2026-FG", 998, "5–9"), ("44_03_gemma4_ovmerd", "G4_B", "OV-MERD+", 532, "3–5")]


def head(name, part, bench, clips, hours):
    return f"""# Notebook {name[:5]}: Gemma 4 E4B trên {bench}

**Việc làm:** sinh 16 câu trả lời + greedy cho {clips} clip → trích nhãn. Ước lượng {hours} giờ, vừa một session. Notebook không chấm điểm.

**Làm trước tiên: để notebook ở chế độ private** (nút Share → Private). Output chứa văn bản dẫn xuất từ data MER, điều khoản không cho chia sẻ.

**Cài đặt**
1. Accelerator: **GPU T4 ×2**. Internet: **On**.
2. Secret **HF_TOKEN** của tài khoản Hugging Face đã được duyệt `MERChallenge/MER2026` (Add-ons → Secrets).
3. Không cần gắn Input ở lần chạy đầu.
4. Chạy bằng **Save Version → Save & Run All**.

**Kết thúc:** dòng cuối là `ALL DONE` thì tải `nb42_{part}.tar.gz` ở tab Output và gửi cho Claude. Nếu là `NOT DONE`: gắn output của lần chạy đó làm Input rồi chạy lại đúng notebook này, phần đã xong được giữ nguyên. Nếu là `GATE FAILED`: gửi file đó, không cần chạy lại."""


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "nb44"); os.makedirs(out, exist_ok=True)
    for name, part, bench, clips, hours in NB:
        d = M.notebook((name, part, "", clips, 0, True, "")); d["cells"][0]["source"] = head(name, part, bench, clips, hours)
        json.dump(d, open(f"{out}/{name}.ipynb", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(NB), "notebooks ->", out)
