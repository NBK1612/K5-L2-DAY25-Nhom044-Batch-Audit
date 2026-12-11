# TK-4 · Car ở gần xe (3–14 m) bị quay ngược đầu (E1)

- **Mã:** TK-4
- **Batch:** lo1, lo4, lo5
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** E1
- **Hiện tượng:** 4 box Car thật bị quay ngược đầu khi mở trên camera, ở lo1, lo4 và lo5. Ba box nằm sát xe thu dữ liệu (3,0 m, 3,3 m, 5,0 m), box thứ tư ở 14 m. Các box này không thuộc lô có cờ L-YAW và không phải Cyclist.
- **Bằng chứng:**
  - **`qc.csv`:** dòng 39 (lo4 `s04f07` p6, `pp_id` 156, 5,0 m) và dòng 42 (lo5 `s01f40` p5, `pp_id` 333, 3,3 m).
  - **`audit_log.csv`:** dòng 36 (lo1 `s01f59` p21, `pp_id` 447, 3,0 m, 3007 điểm) và dòng 3 (lo4 `s04f07` p22, `pp_id` 823, 14 m, kèm E3).
  - `batch_report.json` không cờ L-YAW ở lo1, lo4, lo5. Đây là lỗi lẻ, không lặp cả lô.
- **Ví dụ:**
  - lo5 `s01f40` p5, `pp_id` 333: đầu box đặt ở đuôi xe.
  - lo4 `s04f07` p6, `pp_id` 156: đầu xe MPV quay về phía xe thu dữ liệu nhưng box quay ngược lại, đáy hở ≈ 0,35 m.
- **Tác động:**
  - Ở mức nặng: xe ở gần là vật quan trọng nhất cho dự đoán quỹ đạo, và sai hướng 180° làm sai hướng di chuyển.
  - Ở cự ly này point cloud dày nhưng thường chỉ thấy một mặt xe, nên model khó phân biệt đầu và đuôi.
  - Nếu Release, mỗi box cần sửa yaw bằng tay, 0,5 công mỗi box.
- **Đề nghị:**
  1. Kiểm hướng Car gần xe bằng camera, hoặc bằng hướng của làn đường và các xe bên cạnh.
  2. Thêm loss phân biệt đầu và đuôi (direction classifier) cho Car ở cự ly < 15 m.
  3. Đánh giá riêng tỉ lệ ngược đầu theo khoảng cách.
- **Đã làm:** Không sửa. Một phép lật cho cả lô sẽ làm hỏng các Car đang đúng hướng. Đây là 4 box đơn lẻ, ghi để đội model sửa. Nhóm chưa mở hết Car trong bán kính 5 m để đếm tỉ lệ (xem mục 5 của `model_defect_report.md`).
