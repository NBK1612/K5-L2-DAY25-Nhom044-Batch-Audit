# Báo cáo cá nhân · 03201 · Bùi Quang Huy · P3

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- Mở box trên CVAT: cả 35/40 lượt trong `audit_log.csv` (reviewer P3), gồm vòng 2 (23 box) và vòng 3 (12 box, phần lớn trên task đã sửa 99–102).
- Kết quả mở box dùng để xác nhận 4 lỗi cả lô (lo1, lo3, lo4, lo6), bác 3 cờ nhầm (lo2, lo5, cờ L-Z Cyclist ở lo1 sau sửa) và làm bằng chứng cho phiếu lỗi TK-1 đến TK-4.
- QC: box số 31–45 trong `qc.csv` (reviewer P3).
- <bổ sung phần việc khác>

## Phiếu cá nhân

Các dòng vòng 2, vòng 3, cảnh báo nhầm và box phải sửa chép từ những gì P3 đã xem và ghi trong `audit_log.csv`. P3 cần kiểm lại và viết lại bằng lời của mình.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 | | | |
| Lô của tôi ở vòng 2 (lo3, lo4) | lo3: L-YAW trên Cyclist. lo4: L-SIZE trên Car | lo3: 2/2 Cyclist thật quay ngược trên camera (pp_id 787, 277); 3 box "Cyclist" khác không phải người đạp xe. lo4: Car 949, 823 nhỏ hơn xe thật cả dài, rộng, cao | Mở lại trên tệp đã sửa |
| Lô của tôi ở vòng 3 (lo1, lo2) | lo1: phép dịch đúng. lo2: không có lỗi cả lô | lo1: 632 nằm gọn trong box sau dịch; 447 sai hướng và ôm thiếu, là lỗi lẻ; 870, 986 không phải Cyclist nên không xét được. lo2: 3/3 Cyclist box ôm vừa | |
| Một cảnh báo của script mà tôi cho là nhầm | lo5 · L-Z, L-SIZE Pedestrian | 634, 487 (2 Pedestrian lệch nhất) không phải người | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 `s01f59` p21, pp_id 447 | 3,0 m, 3007 điểm, điểm lọt box tăng 0,84 -> 0,98 sau dịch, nhưng box sai hướng và ôm thiếu xe (E1) | Ghi vào TK-4 |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: <viết sau T7>

## Exit ticket

Mỗi người tự trả lời bằng lời của mình, mỗi câu có số đo để người khác kiểm lại được.

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

   <trả lời>

2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

   <trả lời>

3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

   <trả lời>
