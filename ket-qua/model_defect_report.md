# Báo cáo lỗi model · Nhóm <mã>

## 1. Tóm tắt

<3–5 câu: batch nào hỏng, kiểu lỗi, mức độ, đã sửa gì>

## 2. Lỗi theo class × khoảng cách × batch

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| | | | | | |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| | | |

## 4. So với Day 24

Nguồn Day 24: repo `K5-L2-DAY24-Nhom044-CuboidChain`, `ket-qua/gold_report.md`, `ket-qua/decision.md` (QC 5), `ket-qua/member_report_v1.md`. Nguồn Day 25: `batch_report.json`, `audit_log.csv`.

| Điểm yếu của nhóm ở Day 24 | Số Day 24 | Lỗi tương ứng của model hôm nay | Giống | Khác |
|---|---|---|---|---|
| **E2 · đáy box lệch mặt đất** | 3/4 lỗi chính trong mẫu QC 5 là E2 (đáy +0,34 m, −0,68 m, −0,72 m); bản v1 còn 5 cờ `R_DAY`; ở L3 vòng 1 một lượt kiểm bỏ lọt 5 E2 và gây thêm 1 | **lo6 · L-Z**: trung vị (đáy − mặt đất) Car +0,518 m, Cyclist +0,555 m, 5 lô kia +0,08 / +0,12 m; 71% Car lo6 có cờ E2 (các lô khác 12–36%) | Cùng mã E2, cùng cách đo (đáy box so với mặt đất quanh box) | Day 24: lẻ tẻ từng box, lệch cả hai chiều (chìm và lơ lửng), do thao tác tay. Day 25: cả lô lệch **một chiều, cùng khoảng ≈ +0,5 m trên mọi class**, do một phép biến đổi chung, sửa được bằng một `--dz` |
| **E1 · ngược đầu** | Bản v1 còn 10 cờ `R_NGUOC_DAU` (L1: 6, L4: 4); ở L3 vòng 1 cả 3 lượt T → K1 → K2 bỏ sót 3 ca ngược đầu, đến vòng 2 mới bắt được | **lo3 · L-YAW**: 2/2 Cyclist thật mở ra quay ngược trên camera (`s03f14` `pp_id` 787, `s03f45` `pp_id` 277); lật 180° cả 38 Cyclist đưa tỉ lệ ngược xe ego 0,294 → 0,706 (= trung vị 5 lô kia). **lo4**: Car `s04f07` `pp_id` 823 sai hướng (lỗi lẻ) | Hướng là lỗi khó thấy nhất: point cloud không cho biết đầu–đuôi, cả người gán lẫn script đều phải xem camera | Day 24 lỗi do người vẽ lật hướng từng box. Day 25 script chỉ có tín hiệu gián tiếp (Cyclist so với Car gần nhất), nên lỗi model phải xác nhận bằng mở box |

Tương ứng phụ:
- **E3 · kích thước** (Day 24: 5 cờ `R_SIZE` ở L4, ví dụ Car rộng 2,44 m). Day 25: **lo4 · L-SIZE**, Car co còn ≈ 0,86 cả 3 chiều, 0% Car nằm trong Bảng 4.3; 2/2 Car mở ra xác nhận sai kích thước.
- **E5 / E6 · thêm, xóa nhầm vật** (Day 24: một lượt kiểm xóa mất Pedestrian thật 333 điểm ở 9,6 m → Rework). Day 25: model sinh box ma có nhiều điểm (`lo3` Car `pp_id` 552 ở 11 m, 152 điểm nhưng là vật thấp; `lo4` Cyclist `pp_id` 863 là cây; T1 có box ma 106–313 điểm). Bài học giống nhau: số điểm LiDAR nhiều không chứng minh vật có thật, phải đối chiếu camera trước khi giữ hoặc xóa.

Ghi thêm: 3/5 box Cyclist mở ở lo3 không phải người đạp xe (`pp_id` 802 xe đạp không người, 439, 957): model gán nhầm class (E4), là lỗi lẻ, không phải lỗi cả lô.

## 5. Chưa xem

<Batch, class, khoảng cách hoặc kiểu lỗi nhóm chưa xem, và vì sao>
