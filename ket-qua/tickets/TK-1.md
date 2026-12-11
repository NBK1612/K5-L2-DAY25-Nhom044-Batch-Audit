# TK-1 · Box ma (E6) ở cả 6 lô, chủ yếu là cây và bụi, điểm tin cậy thấp

- **Mã:** TK-1
- **Batch:** lo1, lo2, lo3, lo4, lo5, lo6 (lỗi chung của model)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** 25/60 box QC là box ma, không có vật thật. Tỉ lệ theo lô: lo1 5/9, lo2 4/10, lo3 2/10, lo4 4/9, lo5 3/11, lo6 7/11. Tỉ lệ gần như không đổi theo khoảng cách (7/18 box ở < 15 m, 8/18 ở 15–30 m, 10/24 ở 30–50 m).
- **Bằng chứng:**
  - **`qc.csv`:** các dòng E6 là 2, 4, 6, 8, 9, 13, 15, 17, 20, 21, 24, 32, 35, 36, 38, 41, 48, 50, 51, 53, 55, 56, 57, 58, 60.
  - **`audit_log.csv`:** dòng 4 (lo4 `pp_id` 863 là cây), dòng 7 (lo3 `pp_id` 552), dòng 16.
  - **Loại vật trên camera:** 14/25 là cây, bụi hoặc cỏ; 5 là rào, biển báo, cột barie hoặc tủ điện; 2 là box trùng xe bên cạnh; 2 nằm trên chính xe thu dữ liệu (xem TK-3); 2 không có vật.
  - **Điểm tin cậy:** 13 box ma có điểm, tất cả ≤ 0,60 (trung vị 0,39). 11 box OK có điểm, tất cả ≥ 0,82 (trung vị 0,91).
- **Ví dụ:**
  - lo6 `s01f43` p15, `pp_id` 780, Cyclist, 13 m, điểm 0,37: tán cây, box lơ lửng ≈ 0,9 m.
  - lo4 `s03f52` p28, `pp_id` 989, Car, 31 m, điểm 0,35: bụi cây trên dải phân cách.
  - lo1 `s03f21` p9, `pp_id` 766, Car, 35 m, điểm 0,55: biển báo trên cột.
- **Tác động:**
  - Nếu Release mà không lọc, khoảng 40% box (ước theo QC) là box ma. Người gán nhãn phải xóa từng box; mỗi box xóa tốn 0,3 công.
  - Cyclist bị nặng nhất: 11/15 Cyclist trong QC là box ma. Car là 13/40, Pedestrian là 0/4.
  - Script cờ E6 dựa trên số điểm trong box chỉ bắt được 2–5% box. Box ma ở cây và bụi có nhiều điểm LiDAR nên lọt qua.
- **Đề nghị:**
  1. Xuất `pp_score` cho mọi box. Hiện lo2 không có box nào có điểm, các lô khác có 40–60% box thiếu điểm.
  2. Đặt ngưỡng điểm cho mỗi class, thử từ 0,6. Ngưỡng này cần kiểm thêm: có 295 box điểm ≤ 0,6 trong 6 lô, chưa biết bao nhiêu box trong đó là vật thật.
  3. Bổ sung mẫu âm là cây, bụi và rào khi huấn luyện, nhất là cho Cyclist.
- **Đã làm:** Nhóm không xóa box ma trong các tệp `lo<n>_fixed.json`. Phép sửa của nhóm chỉ dịch, lật hoặc co giãn box, và xóa theo điểm khi chưa kiểm ngưỡng có thể làm mất vật thật. Box ma còn nguyên ở cả 6 lô. Quyết định vẫn là Release vì đây là lỗi của model, không phải lỗi cả lô (xem `decision.md`).
