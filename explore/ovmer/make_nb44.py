"""Builds nb44/44_01 ... 44_10: Gemma 4 E4B on the three OV-MER benchmarks, runs 1 to 3, and on EmoS-MELD, run 1 (driver: seed_runs.py, parts G4*; plan:
ideas/F1_gemma4_plan_2026-12-27.md). Usage: python make_nb44.py [OUTDIR]"""
import json, os, sys
import make_nb42 as M

NB = [("44_01_gemma4_mer25", "G4_A", "MER2025-FG", 1000, "5–9"), ("44_02_gemma4_mer26", "G4_D", "MER2026-FG", 998, "5–9"), ("44_03_gemma4_ovmerd", "G4_B", "OV-MERD+", 532, "3–5"),
      ("44_04_gemma4_r2_mer25", "G4r2_A", "MER2025-FG, lượt 2 (seed 2000)", 1000, "5–9"), ("44_05_gemma4_r2_mer26", "G4r2_D", "MER2026-FG, lượt 2 (seed 2000)", 998, "5–9"),
      ("44_06_gemma4_r3_mer25", "G4r3_A", "MER2025-FG, lượt 3 (seed 3000)", 1000, "5–9"), ("44_07_gemma4_r3_mer26", "G4r3_D", "MER2026-FG, lượt 3 (seed 3000)", 998, "5–9"),
      ("44_08_gemma4_r2r3_ovmerd", "G4r23_B", "OV-MERD+, lượt 2 và 3 (seed 2000, 3000)", 1064, "5–9"),
      ("44_09_gemma4_emos_1", "G4_C1", "EmoS-MELD, nửa 1", 966, "5–9"), ("44_10_gemma4_emos_2", "G4_C2", "EmoS-MELD, nửa 2", 966, "5–9")]


def head(name, part, bench, clips, hours):
    if part.startswith("G4_C"):
        return f"""# Notebook {name[:5]}: Gemma 4 E4B trên {bench}

**Việc làm:** sinh 16 câu trả lời + greedy cho {clips} clip → trích nhãn (một lượt, seed 1000). Ước lượng {hours} giờ, vừa một session. Notebook không chấm điểm. Hai nửa 44_09 và 44_10 độc lập, chạy cái nào trước cũng được.

**Cài đặt**
1. Accelerator: **GPU T4 ×2**. Internet: **On**.
2. Không cần HF_TOKEN và không dùng data MER: notebook tự tải MELD và nhãn EmoS.
3. Không cần gắn Input ở lần chạy đầu.
4. Để notebook ở chế độ **private** (bài đang ở giai đoạn ẩn danh). Chạy bằng **Save Version → Save & Run All**.

**Kết thúc:** dòng cuối là `ALL DONE` thì tải `nb42_{part}.tar.gz` ở tab Output và gửi cho Claude. Nếu là `NOT DONE`: gắn output của lần chạy đó làm Input rồi chạy lại đúng notebook này, phần đã xong được giữ nguyên. Nếu là `GATE FAILED`: gửi file đó, không cần chạy lại."""
    return f"""# Notebook {name[:5]}: Gemma 4 E4B trên {bench}

**Việc làm:** sinh 16 câu trả lời + greedy cho {clips} {'lượt ' if part == 'G4r23_B' else ''}clip → trích nhãn. Ước lượng {hours} giờ, vừa một session. Notebook không chấm điểm.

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
