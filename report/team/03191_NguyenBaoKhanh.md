# Báo cáo cá nhân · 03191 · Nguyễn Bảo Khánh · P1

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- Giữ máy chung: đủ 6 lô trong `data/`, task CVAT gốc 93–98 và task đã sửa 99–102.
- Script `src/batch_checks.py`: ngưỡng khóa trong code ở commit `34385da`, trước khi chạy dữ liệu thật. Kết quả ở `batch_report.json`, `flags.csv` (516 cờ box) và `script_note.md`.
- Chạy `scripts/fix_lot.py` để tạo `lo1/lo3/lo4/lo6_fixed.json`, rồi chạy lại script ra `batch_report_sau_sua.json`.
- QC: box số 1–15 trong `qc.csv` (reviewer P1).
- <bổ sung phần việc khác>

## Box tôi chấm trong QC (`qc.csv`, reviewer P1)

Tổng 15 box (lo1 9, lo2 6): E6 7, OK 6, E2 1, E4 1.

| Số | Lô | Frame | Box | Class | Mã | Mức | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | lo1 | s01f29 | p16 | Cyclist | E6 | chinh | box ma ở hàng cây bụi, không có người đạp xe |
| 2 | lo1 | s01f59 | p38 | Car | E2 | chinh | lơ lửng ~1.1 m, xe bị xe phía trước che chỉ thấy nóc |
| 3 | lo1 | s03f21 | p9 | Car | E6 | chinh | là biển báo trên cột, không phải xe |
| 4 | lo1 | s03f21 | p11 | Car | OK |  | đáy hở ~0.3 m sát ngưỡng |
| 5 | lo1 | s03f21 | p16 | Car | E6 | chinh | là hàng rào trắng |
| 6 | lo1 | s03f49 | p15 | Car | E4 | chinh | là người đi xe máy (Cyclist), không phải Car |
| 7 | lo1 | s03f49 | p19 | Car | E6 | chinh | box nằm trên chính xe mình (1 m) |
| 8 | lo1 | s04f15 | p19 | Car | E6 | chinh | chỉ là bãi cỏ sau rào, đáy chìm ~0.8 m |
| 9 | lo1 | s05f39 | p29 | Car | OK |  |  |
| 10 | lo2 | s01f05 | p17 | Pedestrian | OK |  | camera bị xe sát bên che nên chỉ xét được bằng LiDAR |
| 11 | lo2 | s01f05 | p24 | Car | OK |  |  |
| 12 | lo2 | s01f44 | p24 | Car | E6 | chinh | trùng với xe phía trước, lùi ~2 m |
| 13 | lo2 | s02f22 | p6 | Pedestrian | OK |  |  |
| 14 | lo2 | s03f33 | p3 | Truck | E6 | chinh | là bụi cây trong dải cỏ, không có Truck |
| 15 | lo2 | s03f33 | p10 | Pedestrian | OK |  |  |

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 | | | |
| Lô của tôi ở vòng 2 | | | |
| Lô của tôi ở vòng 3 | | | |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: <viết sau T7>

## Exit ticket

Mỗi người tự trả lời bằng lời của mình, mỗi câu có số đo để người khác kiểm lại được.

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

   <trả lời>

2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

   <trả lời>

3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

   <trả lời>
