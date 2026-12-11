# Báo cáo cá nhân · 03191 · Nguyễn Bảo Khánh · P1

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- Giữ máy chung: đủ 6 lô trong `data/`, task CVAT gốc 93–98 và task đã sửa 99–102.
- Script `src/batch_checks.py`: ngưỡng khóa trong code ở commit `34385da`, trước khi chạy dữ liệu thật. Kết quả ở `batch_report.json`, `flags.csv` (516 cờ box) và `script_note.md`.
- Chạy `scripts/fix_lot.py` để tạo `lo1/lo3/lo4/lo6_fixed.json`, rồi chạy lại script ra `batch_report_sau_sua.json`.
- QC: box số 1–15 trong `qc.csv` (reviewer P1).
- <bổ sung phần việc khác>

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
