"""Builds nb45/45_01 ... 45_08: LLM fusion, USC-text and USC-self on the stored answers of Gemma 4 E4B (driver: seed_runs.py, parts G4T*, G4S*; plan:
ideas/F1_gemma4_plan_2026-12-27.md). The scripts travel inside the notebook (compressed, checked by SHA-256), so that it runs without access to the repository; rebuild after a change of code.
Usage: python make_nb45.py [OUTDIR]"""
import base64, hashlib, io, json, lzma, os, re, sys, tarfile
import make_nb42 as M

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = ["seed_runs.py", "kaggle_t1.py", "p17_prepare.py", "p18_prepare_new.py", "v2_emos_split.py", "n3_qa_inputs.py", "v4_usc.py", "v24_fusion.py", "v1_vllm_omni.py",
         "t1_extract.py", "v15_smoke_qa.py", "patch_vllm_t4.py", "g4_reference.jsonl"]  # the driver and every script it starts; their local imports are added


def bundle():
    """(base64 text, SHA-256 of the archive, file names) of the scripts, reproducible from the same sources."""
    seen, todo = set(), list(ENTRY)
    while todo:
        f = todo.pop()
        if f not in seen:
            seen.add(f)
            for m in re.findall(r"^\s*(?:from|import)\s+([\w, ]+)", open(f"{HERE}/{f}", encoding="utf-8").read(), re.M):
                todo += [n + ".py" for n in re.split(r"[ ,]+", m) if n and os.path.exists(f"{HERE}/{n}.py")]
    data = {f: open(f"{HERE}/{f}", "rb").read() for f in sorted(seen)}
    data["VERSION"] = ("bundle " + hashlib.sha256(b"".join(data.values())).hexdigest()[:10] + "\n").encode(); b = io.BytesIO()
    with tarfile.open(fileobj=b, mode="w") as t:
        for f, x in data.items():
            i = tarfile.TarInfo(f); i.size = len(x); t.addfile(i, io.BytesIO(x))
    z = lzma.compress(b.getvalue(), preset=9); return base64.b64encode(z).decode(), hashlib.sha256(z).hexdigest(), sorted(data)


def setup(part, code, sha):
    lines = "\n".join(code[i:i + 160] for i in range(0, len(code), 160))
    return (f'''# Code của phần này, nén sẵn trong notebook: không cần truy cập GitHub, không cần sửa
import base64, hashlib, io, os, shutil, sys, tarfile
WORK = '/tmp/nb42'; D = f'{{WORK}}/icme/explore/ovmer'; shutil.rmtree(f'{{WORK}}/icme', ignore_errors=True); os.makedirs(D)
z = base64.b64decode("""
{lines}
""")
assert hashlib.sha256(z).hexdigest() == '{sha}', 'notebook bị thiếu ký tự: tải lại file .ipynb'
tarfile.open(fileobj=io.BytesIO(z), mode='r:xz').extractall(D, filter='data'); print(sorted(os.listdir(D)))''',
            f'''PART = '{part}'          # mỗi notebook một phần, không cần sửa
sys.path.insert(0, D)
import seed_runs as S
J = S.start(PART)            # GPU, secret, quyền truy cập: báo lỗi ngay nếu thiếu''')


T3 = "MER2025-FG, MER2026-FG và OV-MERD+"
NB = [("45_01_gemma4_text_r1", "G4T1", f"LLM fusion và USC (LLM chỉ đọc chữ), lượt 1, {T3}", 2530, "6–8"),
      ("45_02_gemma4_usc_r1", "G4S1", f"USC (chính Gemma chọn), lượt 1, {T3}", 2530, "5–8"),
      ("45_03_gemma4_text_r2", "G4T2", f"LLM fusion và USC (LLM chỉ đọc chữ), lượt 2, {T3}", 2530, "6–8"),
      ("45_04_gemma4_usc_r2", "G4S2", f"USC (chính Gemma chọn), lượt 2, {T3}", 2530, "5–8"),
      ("45_05_gemma4_text_r3", "G4T3", f"LLM fusion và USC (LLM chỉ đọc chữ), lượt 3, {T3}", 2530, "6–8"),
      ("45_06_gemma4_usc_r3", "G4S3", f"USC (chính Gemma chọn), lượt 3, {T3}", 2530, "5–8"),
      ("45_07_gemma4_text_emos", "G4T_C", "LLM fusion và USC (LLM chỉ đọc chữ), EmoS-MELD", 1932, "4–6"),
      ("45_08_gemma4_usc_emos", "G4S_C", "USC (chính Gemma chọn), EmoS-MELD", 1932, "4–6")]


GATE = ("**Kiểm tra trước khi chạy đủ (khoảng 30 phút):** giấu một số bốn chữ số vào một câu trả lời rồi hỏi lại, và so đáp án của T4 với đáp án tính sẵn bằng một "
        "bản cài đặt khác trên cùng prompt. Đạt cả hai thì notebook tự chạy tiếp.\n\n")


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

{GATE if part.startswith("G4S") else ""}**Kết thúc:** dòng cuối là `ALL DONE` thì tải `nb42_{part}.tar.gz` ở tab Output và gửi cho Claude. Nếu là `NOT DONE`: gắn thêm output của lần chạy đó làm Input rồi chạy lại đúng notebook này, phần đã xong được giữ nguyên. Nếu là `GATE FAILED`: gửi file đó, không cần chạy lại."""


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "nb45"); os.makedirs(out, exist_ok=True)
    code, sha, files = bundle(); print(len(files), "files,", len(code), "characters,", sha[:12])
    for name, part, bench, clips, hours in NB:
        d = M.notebook((name, part, "", clips, 0, True, "")); d["cells"][0]["source"] = head(name, part, bench, clips, hours)
        a, b = setup(part, code, sha); d["cells"][1]["source"] = b; d["cells"].insert(1, {**d["cells"][1], "id": "code", "source": a})
        json.dump(d, open(f"{out}/{name}.ipynb", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(NB), "notebooks ->", out)
