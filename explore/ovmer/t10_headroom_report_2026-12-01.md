# Headroom và lỗi theo nhóm cảm xúc của CONSTRUCT (Omni-3B, S2/X0, N = 16), 2026-12-01

Script: `explore/ovmer/t10_headroom.py`. Dòng oracle dùng GT. **Mọi quyết định chỉ dựa trên dev MER2025-FG; các số OV-MERD+ chỉ để mô tả.**

## Headroom decomposition, dev MER2025-FG (Omni-3B, S2/X0) (1000 clips; GT labels/clip 6.23)

| row | EW-F L1 | P | R | labels per set |
|---|---|---|---|---|
| CONSTRUCT-U0 | 65.05 | 72.61 | 58.91 | 2.53 |
| CONSTRUCT-U2m3 | 68.90 | 65.73 | 72.40 | 3.73 |
| ORACLE-SIZE (model order) | 68.44 | 79.69 | 59.98 | 2.56 |
| ORACLE-SIZE (freq order) | 78.50 | 76.68 | 80.41 | 5.50 |
| CARDINALITY = |GT| | 67.26 | 63.83 | 71.09 | 6.21 |
| ORACLE-RANK (model size) | 67.83 | 80.15 | 58.80 | 2.53 |
| ORACLE-SUBSET pool 12 | 87.03 | 92.42 | 82.24 | 2.67 |
| ORACLE-SUBSET full pool | 89.92 | 93.83 | 86.33 | 2.87 |
| BEST SAMPLE | 80.72 | 89.47 | 73.54 | 2.92 |

- wheel-1 GT groups covered: pool of 12 83.7%, full pool 88.4%
- mean CONSTRUCT-U0 set size 2.53

## Headroom decomposition, OV-MERD+ (descriptive only) (532 clips; GT labels/clip 3.84)

| row | EW-F L1 | P | R | labels per set |
|---|---|---|---|---|
| CONSTRUCT-U0 | 67.94 | 69.12 | 66.86 | 2.29 |
| CONSTRUCT-U2m3 | 68.26 | 61.31 | 77.09 | 3.26 |
| ORACLE-SIZE (model order) | 73.42 | 78.75 | 68.78 | 2.18 |
| ORACLE-SIZE (freq order) | 79.92 | 77.38 | 82.67 | 3.95 |
| CARDINALITY = |GT| | 65.51 | 62.80 | 68.52 | 3.83 |
| ORACLE-RANK (model size) | 74.96 | 78.94 | 71.42 | 2.29 |
| ORACLE-SUBSET pool 12 | 88.88 | 92.55 | 85.49 | 1.98 |
| ORACLE-SUBSET full pool | 90.97 | 93.95 | 88.17 | 2.08 |
| BEST SAMPLE | 85.26 | 89.76 | 81.20 | 2.44 |
| GREEDY | 59.84 | 65.05 | 55.48 | 2.18 |

- wheel-1 GT groups covered: pool of 12 88.4%, full pool 91.2%
- mean CONSTRUCT-U0 set size 2.29

## Lỗi theo nhóm wheel-1 (CONSTRUCT-U0)
- dev: *surprised* recall 0,33 (GT 335, dự đoán 154); *disgusted* precision 0,37; *mad* precision 0,49.
- OV-MERD+: *surprised* recall 0,40; *disgusted* precision 0,22; *sad* và *scared* bị dự đoán thừa (222 so với 154; 212 so với 160).
- Với ngưỡng oracle cho độ dài tiền tố, giới hạn cùng ≤ 6 nhãn: thứ tự của model và thứ tự tần suất cho dev 68,44 / 73,38 và OV 73,42 / 76,07.

## Giả thuyết "hiệu chỉnh theo nhóm rồi quyết định" (`explore/ovmer/t10_group_thresholds.py`; không gian nhóm, p(g|x) = tỉ lệ mẫu chạm nhóm g)

| | dev | OV-MERD+ (mô tả) |
|---|---|---|
| CONSTRUCT-U0 (không gian nhãn) | 65,05 | 67,94 |
| Một ngưỡng chung, chọn trên chính tập đó | 68,87 (t = 0,19) | 68,12 (t = 0,25) |
| Ngưỡng riêng từng nhóm, chọn trên chính tập đó (oracle) | 70,28 | 70,05 |
| Cross-fit 5 phần: ngưỡng chung / ngưỡng riêng từng nhóm | 68,86 / 69,60 | 67,81 / 68,29 |
| Chuyển dev → OV-MERD+: ngưỡng chung / ngưỡng riêng từng nhóm | | 68,01 / **67,60** |

AUROC của p(g|x) để nhận biết nhóm có trong GT: dev 0,76–0,81 (từng wheel), OV-MERD+ 0,80–0,82. Nhóm có trong GT mà p = 0: 13,4% (dev), 11,3% (OV).

**Kết luận:**
- Ngưỡng riêng từng nhóm chỉ thêm +0,5–0,7 trong cùng tập (cross-fit), dưới MDE khoảng 1,0, và **làm tệ hơn khi chuyển dev → test** (67,60 so với 68,01 của ngưỡng chung).
- Như vậy sai lệch theo nhóm phụ thuộc vào từng tập. Hướng "hiệu chỉnh theo nhóm" **ĐÃ LOẠI**.
- Một ngưỡng chung trên tần suất nhóm cho điểm bằng CONSTRUCT-U2m3 (68,87 so với 68,90 trên dev). Mọi luật quyết định chỉ dựa trên tần suất mẫu đều dừng ở khoảng 68–70.
- Trần 87–89 đòi hỏi thông tin theo từng clip mà tần suất mẫu không chứa (AUROC khoảng 0,8; 11–13% nhóm đúng không xuất hiện trong mẫu nào). Điểm nghẽn là **chất lượng bằng chứng của model**, không phải bộ giải mã.

## Tín hiệu không dùng nhãn nào tách được nhãn đúng khỏi nhãn sai? (`explore/ovmer/t11_signals.py`, chỉ dev)

Đơn vị là cặp (clip, nhãn ứng viên trong kho 12): 11.664 cặp, 51,8% là nhãn đúng.

| Tín hiệu | AUROC |
|---|---|
| Tần suất của chính nhãn (cái mà vote và self-consistency dùng) | 0,615 |
| **Tần suất của nhóm wheel chứa nhãn (trung bình 5 wheel)** | **0,837** |
| Vị trí trong danh sách; tỉ lệ đứng đầu | 0,523; 0,573 |
| P(yes) tự kiểm chứng | 0,587 |
| Độ dài danh sách; độ phân tán của clip | ≤ 0,513 |
| Logistic OOF: tần suất + nhóm / + mọi tín hiệu | 0,838 / 0,839 |

**Kết luận:**
- Gần như toàn bộ thông tin phân biệt nằm ở tần suất **cấp nhóm**. Các tín hiệu khác không thêm gì (0,838 → 0,839), kể cả tự kiểm chứng.
- CONSTRUCT đã dùng tần suất cấp nhóm thông qua utility. **Đính chính (2026-12-01, sau câu hỏi của user):** kết luận đúng chỉ là *trong 6 tín hiệu thống kê đã thử, chỉ tần suất cấp nhóm có ích*. Không được viết "đã khai thác hết thông tin trong mẫu".
  - Phân biệt hai loại thông tin: **độ phủ** (nhãn đúng có trong mẫu: có, trần chọn tập con 87–89) và **khả năng nhận ra** (mẫu cho biết nhãn nào đúng mà không cần GT: AUROC tốt nhất 0,84 trong các tín hiệu đã thử).
  - Chưa kiểm tra: nội dung lời mô tả (lý do theo từng modality), cấu trúc đồng xuất hiện giữa các nhóm, bộ chấm điểm học trên tập khác có nhãn.
- Tần suất ở cấp nhãn (0,62) yếu hơn hẳn cấp nhóm (0,84). Điều này giải thích vì sao bỏ phiếu khớp chính xác (Agent-MER) yếu, và vì sao MultiMER phải viết tay 211 luật gộp từ đồng nghĩa (bỏ chúng đi mất 3,83 EW-F1).

## Tín hiệu từ lời mô tả (`explore/ovmer/t12_desc_signals.py`, chỉ dev; tiêu chí +0,02 AUROC đặt trước, commit trước khi chạy)

| Đặc trưng | AUROC riêng | AUROC OOF khi thêm vào tần suất nhóm | Tăng so với tần suất nhóm |
|---|---|---|---|
| tần suất nhóm (gốc) | 0,837 | 0,837 | – |
| có nhắc từ cùng nhóm trong lời mô tả | 0,803 | 0,840 | +0,003 |
| có nhắc trong 2 câu cuối (phần kết luận) | 0,747 | 0,838 | +0,001 |
| câu nhắc có từ rào đón (hedge) | 0,298 (ngược chiều) | 0,839 | +0,002 |
| câu nhắc có phủ định | 0,455 | 0,837 | +0,000 |
| số loại manh mối modality trong câu nhắc | 0,709 | 0,842 | +0,005 |
| vị trí nhắc đầu tiên | 0,781 | 0,842 | +0,005 |
| **mọi đặc trưng** | | **0,842** | **+0,005 → KHÔNG ĐẠT** |

Các đặc trưng rút từ lời mô tả không thêm thông tin nào ngoài tần suất nhóm. HyDRA (2603.16463, Phụ lục G) cũng tự nêu: "backbone perception as an upstream bottleneck".
