"""Builds nb45/45_01 ... 45_08: LLM fusion, USC-text and USC-self on the stored answers of Gemma 4 E4B (driver: seed_runs.py, parts G4T*, G4S*; plan:
ideas/F1_gemma4_plan_2026-12-27.md). Usage: python make_nb45.py [OUTDIR]"""
import json, os, sys
import make_nb42 as M

T3 = "MER2025-FG, MER2026-FG và OV-MERD+"
NB = [("45_01_gemma4_text_r1", "G4T1", f"LLM fusion và USC (LLM chỉ đọc chữ), lượt 1, {T3}", 2530, "6–8"),
      ("45_02_gemma4_usc_r1", "G4S1", f"USC (chính Gemma chọn), lượt 1, {T3}", 2530, "5–8"),
      ("45_03_gemma4_text_r2", "G4T2", f"LLM fusion và USC (LLM chỉ đọc chữ), lượt 2, {T3}", 2530, "6–8"),
      ("45_04_gemma4_usc_r2", "G4S2", f"USC (chính Gemma chọn), lượt 2, {T3}", 2530, "5–8"),
      ("45_05_gemma4_text_r3", "G4T3", f"LLM fusion và USC (LLM chỉ đọc chữ), lượt 3, {T3}", 2530, "6–8"),
      ("45_06_gemma4_usc_r3", "G4S3", f"USC (chính Gemma chọn), lượt 3, {T3}", 2530, "5–8"),
      ("45_07_gemma4_text_emos", "G4T_C", "LLM fusion và USC (LLM chỉ đọc chữ), EmoS-MELD", 1932, "4–6"),
      ("45_08_gemma4_usc_emos", "G4S_C", "USC (chính Gemma chọn), EmoS-MELD", 1932, "4–6")]


def head(name, part, bench, clips, hours):
    tok = part in ("G4S1", "G4S2", "G4S3")
    return f"""# Notebook {name[:5]}: Gemma 4 E4B, {bench}

**Việc làm:** dùng lại 16 câu trả lời đã sinh của {clips} clip, không sinh lại. Ước lượng {hours} giờ, vừa một session. Notebook không chấm điểm. Tám notebook 45 độc lập với nhau, chạy cái nào trước cũng được.

**Làm trước tiên: để notebook ở chế độ private** (nút Share → Private). Input và output chứa văn bản dẫn xuất từ data MER, điều khoản không cho chia sẻ.

**Cài đặt**
1. Accelerator: **GPU T4 ×2**. Internet: **On**.
2. **Add Input** → dataset private tạo từ file `fusion_input_gemma.zip` (Claude gửi riêng; một dataset dùng chung cho cả tám notebook).
3. {"Secret **HF_TOKEN** của tài khoản Hugging Face đã được duyệt `MERChallenge/MER2026` (Add-ons → Secrets)." if tok else "Không cần HF_TOKEN."}
4. Chạy bằng **Save Version → Save & Run All**.

**Kết thúc:** dòng cuối là `ALL DONE` thì tải `nb42_{part}.tar.gz` ở tab Output và gửi cho Claude. Nếu là `NOT DONE`: gắn thêm output của lần chạy đó làm Input rồi chạy lại đúng notebook này, phần đã xong được giữ nguyên. Nếu là `GATE FAILED`: gửi file đó, không cần chạy lại."""


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "nb45"); os.makedirs(out, exist_ok=True)
    for name, part, bench, clips, hours in NB:
        d = M.notebook((name, part, "", clips, 0, True, "")); d["cells"][0]["source"] = head(name, part, bench, clips, hours)
        json.dump(d, open(f"{out}/{name}.ipynb", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(NB), "notebooks ->", out)
