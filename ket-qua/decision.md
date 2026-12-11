# Quyết định cho 6 batch · Nhóm Nhom044

Seed QC: `random.seed("Nhom044")` · lệnh: `python scripts/qc_sample.py draw data --group Nhom044 --fixed ket-qua` · số box: 60 (lo1 9, lo2 10, lo3 10, lo4 9, lo5 11, lo6 11), rút trên tệp đã sửa của lo1, lo3, lo4, lo6.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY, đã sửa dx -0,35, dy +0,35 | 7 (E6 5, E2 1, E4 1) | 0 | cảm biến | Lọt box Car 0,73 -> 1,00, Cyclist 0,58 -> 1,00; hết cờ L-XY. Cờ L-Z Cyclist sau sửa do box nhầm class (2/2 mở ra không phải Cyclist) |
| lo2 | Release | L-NONE | 5 (E6 4, E3 1) | 0 | — | Cờ L-SIZE Cyclist là báo nhầm: 3/3 Cyclist mở ra box ôm vừa |
| lo3 | Release | L-YAW Cyclist, đã sửa dyaw π | 4 (E6 2, E4 1, E7 1) | 1 (E1) | quy trình | Cyclist ngược Car 0,41 -> 0,18; ngược ego 0,29 -> 0,71 (5 lô 0,71); 2/2 Cyclist thật quay ngược trước sửa, sau sửa pp_id 861 đúng hướng |
| lo4 | Release | L-SIZE Car, đã sửa ×1,17 giữ đáy | 4 (E6 4) | 1 (E1) | quy trình | Car trong Bảng 4.3 0,00 -> 0,61 (5 lô 0,57); E3 Car 48 -> 1; 2/2 Car mở ra vừa box sau sửa |
| lo5 | Release | L-NONE | 4 (E6 3, E4 1) | 1 (E1) | — | Cờ Pedestrian (n=10) do box nhầm class: 2/2 Pedestrian lệch nhất không phải người, box ngẫu nhiên OK |
| lo6 | Release | L-Z, đã sửa dz -0,48 | 8 (E6 7, E3 1) | 0 | cảm biến | Car đáy-đất +0,518 -> +0,038; E2 Car 71% -> 30%; hết cờ L-Z; pp_id 405 đáy chạm đường |

Luật quyết định nhóm dùng: giữ luật trong README, xét theo thứ tự từ trên xuống.

**1. Không phép sửa nào làm lô tệ hơn.** Sau sửa, `batch_report_sau_sua.json` hết cờ ở lo3, lo4, lo6 và hết cờ L-XY ở lo1. Mỗi lô đã sửa có ít nhất 1 box mở lại trên tệp đã sửa và thấy đúng (lo1 pp_id 632, lo3 pp_id 861, lo4 pp_id 626 và 447, lo6 pp_id 405).

**2. Ba cờ còn lại sau sửa đều đã mở box và là báo nhầm, nên không chọn Hold.**
- lo1 L-Z Cyclist (đáy-đất +0,31): 2/2 Cyclist đáy cao mở ra không phải Cyclist (pp_id 658, 523). Cờ này mới xuất hiện vì trung vị 5 lô đổi sau khi sửa lo6, không phải do phép dịch.
- lo2 L-SIZE Cyclist: 3/3 box mở ra ôm vừa.
- lo5 L-Z và L-SIZE Pedestrian: 2/2 box lệch nhất là vật khác gán nhầm Pedestrian.

Các cờ này dựa trên box nhầm class, không phải một độ lệch lặp trên cả class.

**3. Không làm theo gợi ý Rework của `qc_sample.py summary` cho lo1, lo2, lo4, lo6.** Lệnh gợi ý Rework vì box ma (E6, mức `chinh`) chiếm hơn 30% mẫu của lô: lo1 5/9, lo2 4/10, lo4 4/9, lo6 7/11. Nhóm vẫn chọn Release vì 3 lý do:
- **E6 có ở cả 6 lô** (25/60 box; lo3 2/10, lo5 3/11), kể cả lo2 và lo5 là hai lô nhóm không sửa gì. Đây là dòng "các lô khác của cùng model cũng lệch y như vậy": lỗi của model, lô vẫn Release, ghi vào `model_defect_report.md` và phiếu lỗi.
- **Box ma không do phép sửa của nhóm tạo ra.** Phép sửa chỉ dịch, lật hoặc co giãn box sẵn có, không thêm box. Tỉ lệ box ma script đo trên Car sau sửa sát trung vị 5 lô: lo1 3,5%, lo4 2,2%, lo6 4,7%, trong khi trung vị 5 lô còn lại là 2,9–3,5%.
- **Box ma có dấu hiệu chung của model:**
  - Trên các box QC có điểm tin cậy, box ma có điểm ≤ 0,60 (trung vị 0,39), box OK có điểm ≥ 0,82 (trung vị 0,91).
  - Nhiều box ma nằm ngay trên xe thu dữ liệu (0,4–1 m) hoặc ở hàng cây bụi.

  Đề xuất sửa ở model là lọc box có điểm ≤ 0,6 và box trong bán kính 1 m quanh xe, không phải sửa từng lô.

**4. Lỗi `nang` trong mẫu là lỗi lẻ.** Có 3 box E1 (lo3, lo4, lo5), mỗi lô 1 box, không lặp trong một lô. Các lỗi này ghi vào phiếu lỗi, không đổi quyết định.

Không lô nào có dưới 8 box QC, nên không có `qc_shortfall`. Nhóm đã mở 35/40 box (lo1 9, lo2 3, lo3 8, lo4 5, lo5 3, lo6 7), tất cả ghi trong `audit_log.csv`.
