# Đo độ trễ đầu-cuối từ video thô (notebook 41), 17/12/2026

**Vì sao.** User chỉ ra bảng latency hiện tại không công bằng ở khâu đầu vào. AffectGPT-RL được đo trên mặt người đã cắt sẵn bằng OpenFace, và bước cắt đó không được tính giờ (`v13_report_2026-12-10.md`: "not included: OpenFace face extraction"). Trong khi đó CONSTRUCT đọc thẳng từ mp4. Yêu cầu: đo như khi đưa vào một video hoàn toàn mới.

**Thiết kế.** Thí nghiệm mô tả, không đọc nhãn.
- Cùng một phiên Kaggle (2 T4, 4 vCPU), cùng 48 clip OV-MERD+ như notebook 30–35 (seed 0).
- Mỗi lần gọi một clip; bỏ một clip warm-up.
- Cả hai hệ chạy eager. Phụ đề cho sẵn ở cả hai.

| Khâu | AffectGPT-RL | CONSTRUCT (Qwen2.5-Omni-7B, prompt khớp AffectGPT-RL) |
|---|---|---|
| Tiền xử lý từ mp4 | ffmpeg `-ar 16000 -ac 1` (MERTools `func_split_audio_from_video_16k`); OpenFace 2.2 `FeatureExtraction -f <mp4> -out_dir <dir>`, gom ảnh mặt đã căn chỉnh thành `.npy`, xóa thư mục tạm (MERTools `extract_openface.py`, chế độ `videoOne`) | đọc frame và audio từ mp4 (qwen-omni-utils, ffmpeg) |
| Model | code suy luận chính thức (transformers, fp16, chia 2 GPU), đọc file vừa tạo | vLLM 0.34, tensor parallel 2, prefix cache xóa trước mỗi lần gọi |
| Sinh | 1 câu trả lời | N = 8 và 16 câu (và greedy) |
| Trích nhãn | extractor chính thức, 1 mô tả | extractor chính thức, N mô tả |
| Quyết định | không có | CONSTRUCT (CPU) |

**Kiểm tra không dùng nhãn.**
- Với mỗi clip: số frame mặt mới tạo so với file mặt phát hành, và độ lệch pixel trung bình trên các frame chung.
- Số clip phải dùng lại file phát hành vì OpenFace không thấy mặt hoặc video không có audio.

**Cài OpenFace.** `explore/ovmer/v29_openface_setup.sh`:
- Commit 3d4b5cf của repo chính thức; 4 file CE-CLM patch experts có kiểm sha256.
- dlib 19.24 (bản hệ thống nếu ≥ 19.13, không thì build từ mã nguồn).
- Đã chạy thử trong container (Ubuntu 24.04, dlib build từ mã nguồn, 132 giây). Trên một clip CREMA-D 82 frame (480×360), OpenFace cho 82 ảnh mặt 112×112 trong 1,98 giây.
- Chế độ video thô của `v13_agrl_timing.py` đã chạy thử trên CPU với model nhỏ: một clip có mặt người thật (dùng file mới) và một clip tổng hợp không có audio (dùng lại audio phát hành).

**Báo cáo.** Bảng tách theo khâu cho cả hai hệ, gồm tổng độ trễ, GPU-giây và phần thời gian CPU của tiền xử lý.
