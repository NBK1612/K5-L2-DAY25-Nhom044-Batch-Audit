# TK-2 · Gán nhầm class Cyclist/Pedestrian (E4), làm script báo nhầm lỗi cả lô

- **Mã:** TK-2
- **Batch:** lo1, lo3, lo5, lo6 khi mở box; lo1, lo3, lo5 trong QC (lỗi chung của model)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E4
- **Hiện tượng:** 14/35 box mở khi chẩn đoán là nhầm class:
  - 10 box gán Cyclist nhưng không phải người đạp xe (lo1 4, lo3 4, lo6 2).
  - 2 box gán Pedestrian ở lo5 là vật khác.
  - 1 Cyclist thật ở lo1 bị gán Car.
  - 1 vật ở lo6 không phải xe bị gán Car.

  QC thêm 3 box E4 trên 60 box.
- **Bằng chứng:**
  - **`audit_log.csv`:** các dòng E4 là 5, 8, 10, 12, 14, 15, 20, 21, 25, 26, 27, 28, 29, 34.
  - **`qc.csv`:** dòng 7 (lo1 Car là người đi xe máy), 30 (lo3 Car là người đi xe máy điện), 45 (lo5 Cyclist là người đứng).
  - **Cờ báo nhầm:** `batch_report_sau_sua.json` còn cờ L-Z Cyclist ở lo1 (đáy-đất +0,31) và L-Z, L-SIZE Pedestrian ở lo5 (đáy-đất +0,49, n=10). Mở các box lệch nhất của hai cờ này, 4/4 box là nhầm class.
- **Ví dụ:**
  - lo3 `s01f33` p23, `pp_id` 802: xe đạp dựng không có người bị gán Cyclist.
  - lo5 `s01f40` p29, `pp_id` 634, 7 m: không phải người nhưng gán Pedestrian, đáy cao hơn đất 0,45 m.
  - lo1 `s01f59` p14, `pp_id` 870: Cyclist thật bị gán Car, box cỡ Car không ôm vật.
- **Tác động:**
  - Cyclist là class kém tin cậy nhất: 27/32 box Cyclist đã xem (mở và QC) bị sai, gồm box ma, nhầm class hoặc sai hướng.
  - Box nhầm class làm lệch trung vị của class (đáy, kích thước, hướng). Vì vậy script cờ L-Z hoặc L-SIZE sai ở lo1 và lo5, và nhóm phải mở box mới phân xử được.
  - Nếu Release mà không sửa, người gán nhãn phải đổi class hoặc xóa từng box.
- **Đề nghị:**
  1. Tách lớp người đi xe máy hoặc định nghĩa rõ người đi xe máy thuộc Cyclist hay Car.
  2. Thêm mẫu âm (xe đạp không người, cột, cây non) cho Cyclist và Pedestrian.
  3. Dùng hình học để kiểm Cyclist: một box Cyclist có đáy cao hơn mặt đất > 0,3 m hoặc kích thước ngoài Bảng 4.3 thì nên hạ điểm.
- **Đã làm:** Nhóm không đổi class trong tệp đã sửa. Một phép biến đổi cho cả lô không sửa được lỗi từng box. Nhóm đã dùng kết quả mở box để không chọn Hold vì cờ báo nhầm (xem `decision.md`) và ghi vào `script_note.md`.
