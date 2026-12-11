# Báo cáo cá nhân · 03191 · Nguyễn Bảo Khánh · P1

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- **Giữ máy chung:** đủ 6 lô trong `data/`, tạo task CVAT gốc 93–98 và task đã sửa 99–102 để cả nhóm mở box.
- **Script `src/batch_checks.py`:** viết 5 quy tắc đo cả lô (L-Z, L-SIZE, L-XY, L-YAW, L-OTHER). Ngưỡng khóa trong code ở commit `34385da`, trước khi chạy dữ liệu thật. Mỗi cờ phải lệch cả so với mốc tuyệt đối lẫn so với trung vị 5 lô còn lại. Kết quả ở `batch_report.json`, `flags.csv` (516 cờ box) và `script_note.md`.
- **Mở box lô của tôi theo bảng xoay vòng:** vòng 2 lo6 (`audit_log.csv` dòng 14–16, 23–24). Vòng 3 lo5 không có box cần mở vì lo5 không sửa. Cột reviewer trong `audit_log.csv` và cột `rechecked` trong `fix_log.csv` ghi P3 cho mọi dòng là **lỗi khi ghi nhật ký** (ghi mã người nhập kết quả thay vì người xem). Tệp đã khóa nên nhóm không sửa. Người xem đúng theo bảng xoay vòng: P1 dòng 14–16, 23–24; P2 dòng 11–13, 17–19, 33–34; P3 dòng 2–10, 25–28, 35–36; P4 dòng 20–22, 29–32. Tôi gom kết quả mở box của cả nhóm để chạy lại script sau mỗi phép sửa.
- **Sửa lô của tôi:** lo6, hạ dz −0,48 cho cả 192 box bằng `scripts/fix_lot.py` (vòng 2).
- **Công cụ sửa và chạy lại:** giữ `fix_lot.py` trên máy chung cho các lô khác (lo1 do P2 sửa, lo3 và lo4 do P3 sửa). Sau mỗi lần sửa, chạy lại script trên cả 6 tệp cuối, ra `batch_report_sau_sua.json`.
- **QC:** chấm box số 1–15 trong `qc.csv` (reviewer P1).
- Có dùng Claude Code trên máy chung để viết script và soạn tài liệu từ số liệu nhãn. Kết luận về box là do nhóm xem trên CVAT.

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
| T1 · Frame đo mốc đối chiếu | Pre-label đáng dùng: sửa rẻ hơn vẽ mới 60% | Frame `s05f12`: công sửa 11,6 so với 29 công vẽ mới; phần còn lại phần lớn là xóa 12 box ma và thêm 7 vật bị bỏ sót (`prelabel_report.md`) | Script cần có quy tắc cho box ma, không chỉ cho hướng, kích thước, độ cao |
| Lô của tôi ở vòng 1 (lo1, lo2 · đọc báo cáo script) | lo1: L-XY thật. lo2: cờ L-SIZE nhiều khả năng nhầm | lo1: Car dịch tốt nhất (−0,35; +0,35) m, Cyclist (−0,38; +0,36), hai class cùng một vector; điểm lọt box ở vị trí gốc Car 0,73, Cyclist 0,58, trong khi lo2, lo3, lo5, lo6 là 0,99–1,00. lo2: hệ số không đều (Cyclist rộng ×1,13 nhưng cao ×0,84), lo2 không có `pp_id`/`score` | Chuyển cho P2 (vòng 2 lo1, lo2): mở 2 Car rõ của lo1 trên camera, mở 2–3 Cyclist lo2 |
| Lô của tôi ở vòng 2 (lo6) | L-Z: mọi class lơ lửng ≈ 0,5 m, sửa dz −0,48 | Đáy − mặt đất Car +0,518, Cyclist +0,555 (5 lô kia +0,079 / +0,116). Tôi mở box (dòng 14–16, 23–24): 3 box lệch nhất đều không phải vật thật (1 không phải xe, 1 không phải Cyclist, 1 đè lên xe thu dữ liệu), phải mở thêm 2 Car rõ (527, 185) mới thấy lơ lửng | Chọn −0,48, nằm giữa −0,45 (khớp đáy − mặt đất) và −0,50 (khớp đáy tham chiếu −1,74); P2 mở lại trên lo6_fixed ở vòng 3 |
| Lô của tôi ở vòng 3 (lo5) | Không có lỗi cả lô, giữ nguyên pre-label | Tôi chạy lại script sau khi sửa các lô khác: lo5 vẫn còn cờ L-Z, L-SIZE trên Pedestrian (n = 10). Không mở thêm box vì P4 đã mở ở vòng 2: 2 Pedestrian lệch nhất (634, 487) đều không phải người, box ngẫu nhiên 872 OK (dòng 20–22). Car (123 box) và Cyclist (49 box) không cờ | Không sửa; đề xuất Release (P4 quyết trong `decision.md`), box nhầm class có trong TK-2 của P3 |
| Một cảnh báo của script mà tôi cho là nhầm | lo1 · L-Z Cyclist, xuất hiện sau khi sửa | Đáy − mặt đất Cyclist +0,31 sát ngưỡng; cờ chỉ có sau khi sửa lo6 làm đổi trung vị 5 lô. Hai Cyclist đáy cao P3 mở ở vòng 3 (658, 523, dòng 25–26) không phải Cyclist; Car lo1 +0,084 bình thường | Script nên bỏ box ngoài Bảng 4.3 trước khi tính trung vị class nhỏ |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 `s01f59` p38, Car (QC số 2) | lo1 đã sửa lệch vị trí và Car lo1 không có cờ độ cao, nên tôi định cho qua. Xem kỹ thì box lơ lửng ≈ 1,1 m: xe bị xe phía trước che, chỉ thấy nóc nên model đặt box theo nóc (E2) | Lỗi lẻ, không phải L-Z: đáy − mặt đất Car lo1 +0,084 ≈ 5 lô +0,079 |

Một điều tôi vẫn còn phân vân sau khi tự đối chiếu:
- **Script bỏ sót gần hết box ma.** Quy tắc E6 của tôi dựa vào số điểm trong box (< 5 điểm), nên chỉ cờ 50/1092 box (4,6%; mỗi lô 0,7–8,2%). Trong khi đó QC thấy 25/60 box là box ma, riêng 15 box tôi chấm có 7 box ma. Box ma ở cây, bụi, rào và trên chính xe mình đều có nhiều điểm LiDAR. Điểm tin cậy tách được box ma (≤ 0,60) với box OK (≥ 0,82), nhưng 12/25 box ma không có điểm, nên chưa biết lọc bằng gì cho đủ.
- **Nguyên nhân gốc "cảm biến" P2 ghi cho lo1 và lo6.** P2 suy ra từ số liệu script của tôi: mọi class lệch cùng một vector hoặc cùng một độ cao. Nhóm chưa kiểm calib nên tôi chưa chắc.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào?**

   Lỗi cả lô là một phép biến đổi sai áp lên cả lô: mọi box của một class (hoặc mọi class) lệch theo cùng một kiểu, và lệch rõ so với các lô khác của cùng model. Lỗi một box chỉ là một box sai riêng lẻ, các box cùng class trong lô vẫn đúng.

   Ví dụ **L-XY ở lo1**: phép dịch ngang làm box chứa nhiều điểm LiDAR nhất là (−0,35; +0,35) m với Car và (−0,38; +0,36) m với Cyclist. Trung vị của 5 lô kia chỉ là (−0,07; −0,03) m với Car. Tỉ lệ điểm lọt box ở vị trí gốc của Car lo1 là 0,73, các lô khác 0,99–1,00. Người khác kiểm lại được bằng cách chạy `src/batch_checks.py data` và đọc `evidence` của `batch_rule_xy` cho lo1, hoặc mở Car pp_id 650 trên task 93.

   Ngược lại, QC số 2 (lo1 `s01f59` p38) là Car lơ lửng ≈ 1,1 m nhưng chỉ là lỗi một box: trung vị đáy − mặt đất của Car lo1 là +0,084 m, bằng các lô khác (+0,079 m), nên không phải L-Z.

2. **Sau một phép sửa, bằng chứng nào cho tôi giữ hay hoàn tác?**

   Tôi chạy lại script trên tệp đã sửa, rồi xét ba điều:
   - chỉ số lệch có về gần trung vị 5 lô không;
   - phép sửa có làm xấu chỉ số khác không;
   - box chưa dùng để chẩn đoán, mở trên tệp đã sửa, có đúng không.

   Ví dụ **lo6, dz −0,48**:
   - đáy − mặt đất của Car đổi từ +0,518 m thành +0,038 m (5 lô kia +0,08);
   - Cyclist đổi từ +0,555 thành +0,075;
   - tỉ lệ Car có cờ E2 giảm từ 71% xuống 30%, nằm trong khoảng 12–36% của các lô khác;
   - không sinh cờ mới.

   Để xác minh, P2 mở Car pp_id 405 trên task 102 (lo6_fixed) ở vòng 3, không phải hai box 527, 185 đã dùng để chẩn đoán: đáy box chạm mặt đường.

   Tôi sẽ hoàn tác nếu đáy chuyển sang âm rõ (box chìm xuống đất) hoặc tỉ lệ E2 tăng lại. Đó là dấu hiệu hạ quá tay, vì E2 bắt cả box chìm lẫn box lơ lửng.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?**

   Chọn **Hold**, không Release, vì mẫu dưới 8 box quá nhỏ để kết luận lô đạt. Lệnh `qc_sample.py draw` lấy hết 7 box của lô đó và bù box từ lô khác cho đủ 60; vẫn xem hết cả 7 box. Ghi vào `ket-qua/diagnosis.json` của lô đó hai trường: `qc_shortfall` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa") và `root_cause`, vì Hold bắt buộc có nguyên nhân gốc. Lý do và số box thực tế ghi vào `decision.md`. Giữ Hold đến lúc nộp `submit-d25`.
