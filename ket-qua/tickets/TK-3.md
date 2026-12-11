# TK-3 · Box Car nằm trên chính xe thu dữ liệu (< 2 m từ cảm biến)

- **Mã:** TK-3
- **Batch:** lo1, lo2, lo3, lo4, lo5, lo6 (lỗi chung của model)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** 31 box có tâm cách cảm biến < 2 m theo phương ngang, tức đè lên chính xe thu dữ liệu: lo1 6, lo2 1, lo3 7, lo4 5, lo5 5, lo6 7. Trong đó 30 box gán Car và 1 box gán Truck. Mở 3/3 box loại này đều là box ma; xe thu dữ liệu không được gán nhãn.
- **Bằng chứng:**
  - **`qc.csv`:** dòng 8 (lo1 `s03f49` p19, `pp_id` 790, 1,0 m) và dòng 60 (lo6 `s04f47` p15, `pp_id` 110, 0,9 m, điểm 0,39).
  - **`audit_log.csv`:** dòng 16 (lo6 `s02f34` p18, `pp_id` 354, 0,4 m).
  - Khoảng cách tính bằng √(x² + y²) trên tệp cuối của từng lô.
- **Ví dụ:** lo6 `s02f34` p18, `pp_id` 354: tâm box cách cảm biến 0,4 m, đè lên xe mình. Camera không thấy xe nào khác ở vị trí đó.
- **Tác động:**
  - 31 box ma có ở mọi lô, gần như mỗi frame có xe đỗ gần có thể sinh một box.
  - Box ở 0,3–1,5 m có rất nhiều điểm LiDAR (điểm phản xạ từ thân xe mình), nên script cờ E6 theo số điểm không bắt được.
  - Nếu Release, người gán nhãn phải xóa thủ công. Nếu dùng nhãn này để huấn luyện, model sẽ học cách nhận xe mình là một vật.
- **Đề nghị:**
  1. Lọc các điểm LiDAR rơi vào khối xe thu dữ liệu (ego mask) trước khi đưa vào PointPillars.
  2. Hoặc bỏ mọi box có tâm cách cảm biến < 2 m sau khi suy luận.

  Cả hai cách đều là luật hình học đơn giản, không cần mở box.
- **Đã làm:** Nhóm chưa xóa các box này trong `lo<n>_fixed.json`, vì quy tắc là một phép sửa cho mỗi lô và lỗi này có ở cả 6 lô. Nhóm đề xuất đội model áp bộ lọc 2 m cho mọi lô.
