# Báo cáo cá nhân · 03201 · Bùi Quang Huy · P3

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- **Mở box lô của tôi theo bảng xoay vòng:** vòng 2 lo3, lo4 trên task gốc (`audit_log.csv` dòng 2–10); vòng 3 lo1 (dòng 25–28, 35–36), trên task đã sửa 99 và task gốc 93. Với mỗi box tôi đối chiếu point cloud với ảnh camera, ghi kết luận A/B/C/D kèm ghi chú.
- **Giữ nhật ký:** ghi cả 35/40 lượt mở box của nhóm vào `audit_log.csv`. Cột reviewer trong `audit_log.csv` và cột `rechecked` trong `fix_log.csv` ghi P3 cho mọi dòng là **lỗi khi ghi nhật ký** (ghi mã người nhập kết quả thay vì người xem). Tệp này thuộc phần tôi phụ trách nhưng đã khóa nên không sửa được. Người xem đúng theo bảng xoay vòng: P1 dòng 14–16, 23–24; P2 dòng 11–13, 17–19, 33–34; P3 dòng 2–10, 25–28, 35–36; P4 dòng 20–22, 29–32.
- **Từ nhật ký, tổng hợp kết quả mở box của cả nhóm để:**
  - xác nhận 4 lỗi cả lô: lo1 L-XY, lo3 L-YAW, lo4 L-SIZE, lo6 L-Z;
  - bác 3 cờ nhầm: lo2 L-SIZE, lo5 Pedestrian, và cờ L-Z Cyclist ở lo1 sau sửa;
  - làm bằng chứng cho phiếu lỗi TK-1 đến TK-4.
- **Sửa lô của tôi:** lo3, lật 180° (dyaw π) cho 38 Cyclist; lo4, nhân ×1,17 cả 3 chiều, giữ đáy, cho 135 Car (vòng 2). Ghi hai phép sửa vào `fix_log.csv`.
- **QC:** chấm box số 31–45 trong `qc.csv` (reviewer P3).
- **Tệp phụ trách theo vai:** `audit_log.csv`, `fix_log.csv`, ngân sách 40 lượt, `model_defect_report.md` và các phiếu lỗi. Các tệp này soạn trên máy chung, có Claude Code hỗ trợ trình bày từ số liệu của nhóm. Kết luận về box là do người phụ trách lô xem trực tiếp trên CVAT.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Sửa pre-label rẻ hơn vẽ mới nhiều, nhưng phải xóa box ma và thêm vật bị bỏ sót | Frame `s05f12`: tiết kiệm 17,4/29 công (60%). Phần công còn lại chủ yếu là 12 box ma và 7 vật model bỏ sót (`prelabel_report.md`) | Khi soát 6 lô, để ý box ma (E6) và vật bị thiếu (E5), không chỉ hướng và kích thước |
| Lô của tôi ở vòng 1 (lo5) | Cờ L-Z, L-SIZE Pedestrian của lo5 nhiều khả năng là nhầm | Pedestrian chỉ có 10 box, vừa chạm `MIN_FLAG_N`; Car (123 box) và Cyclist (49 box) của lo5 nằm trong ngưỡng ở mọi chỉ số | Chuyển cho P4 (vòng 2 lo5): mở 2 Pedestrian lệch nhất và 1 box ngẫu nhiên |
| Lô của tôi ở vòng 2 (lo3, lo4) | lo3: L-YAW trên Cyclist. lo4: L-SIZE trên Car | lo3: 2/2 Cyclist thật quay ngược so với người đạp xe trên camera (pp_id 787, 277); 3 box "Cyclist" khác không phải người đạp xe (802, 439, 957). lo4: Car 949, 823 nhỏ hơn xe thật cả dài, rộng, cao | Sửa lo3 bằng lật 180°, lo4 bằng ×1,17 giữ đáy, rồi P4 mở lại trên tệp đã sửa ở vòng 3 |
| Lô của tôi ở vòng 3 (lo1, lo2) | lo1: phép dịch (−0,35; +0,35) đúng. lo2: không có lỗi cả lô | lo1: sau dịch, xe 632 nằm gọn trong box; 447 sai hướng và ôm thiếu, là lỗi lẻ; 870 là Cyclist bị gán Car, 986 không phải Cyclist, nên hai box này không xét được phép dịch. lo2 không sửa nên vòng 3 không mở; ở vòng 2, P2 mở 3/3 Cyclist đều ôm vừa (dòng 17–19) | lo1 còn cờ L-Z Cyclist sau sửa: tôi mở thêm 658, 523, cả hai không phải Cyclist |
| Một cảnh báo của script mà tôi cho là nhầm | lo5 · L-Z và L-SIZE Pedestrian | Tôi nghi cờ này từ vòng 1 vì Pedestrian chỉ có 10 box. P4 mở ở vòng 2 (dòng 20–22): Pedestrian lệch nhất 634 (7 m, đáy cao hơn đất 0,45 m) và 487 (14 m, 0,74 m) đều không phải người; box ngẫu nhiên 872 OK | Ghi vào TK-2: box nhầm class kéo lệch trung vị của class nhỏ |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 `s01f59` p21, pp_id 447 | 3,0 m, 3007 điểm; điểm lọt box tăng 0,84 → 0,98 sau dịch nên nhìn số tưởng là ổn, nhưng trên camera box quay ngược và ôm thiếu xe (E1) | Ghi vào TK-4: Car sát xe ngược hướng |

Một điều tôi vẫn còn phân vân sau khi tự đối chiếu:
- **Phép lật ở lo3.** Trước khi sửa, 2/2 Cyclist thật tôi mở đều quay ngược. Sau khi tôi lật, P4 mở pp_id 861 thấy đúng hướng, nhưng QC của P2 thấy pp_id 715 (46 m) ngược hướng. Như vậy 3/4 Cyclist thật khớp với phép lật: đủ để giữ phép sửa, nhưng mẫu nhỏ. Nếu còn lượt, nên để P4 (xác minh lo3 ở vòng 3) mở thêm 2–3 Cyclist rõ ở lo3_fixed.
- **Box lệch nhất thường không phải vật thật.** Ở lo3 (vòng 2) có 4/6 box tôi mở là vật nhầm class hoặc box ma, ở lo1 (vòng 3) cũng 4/6, nên phải mở thêm box rõ mới xác nhận được. Lần sau tôi sẽ chọn box có nhiều điểm, ở gần, thay vì box lệch nhất.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào?**

   Lỗi cả lô là cùng một sai lệch lặp lại trên cả một class (hoặc mọi class) của một lô, và lệch rõ so với các lô khác của cùng model. Vì cùng một nguyên nhân nên sửa được bằng đúng một phép biến đổi cho cả lô. Lỗi một box chỉ xảy ra ở box đó, không lặp lại, nên ghi vào phiếu lỗi chứ không sửa cả lô.

   Ví dụ **L-Z ở lo6**: trung vị (đáy box − mặt đất quanh box) của Car là +0,518 m, của Cyclist là +0,555 m. Ở 5 lô kia, con số này là +0,079 m và +0,116 m. Trước khi sửa, 71% Car lo6 có cờ E2. Người khác kiểm lại được bằng cách chạy `src/batch_checks.py` trên `data/lo6/prelabel.json`, hoặc mở Car pp_id 527, 185 trên task 98 để thấy box lơ lửng.

   Ngược lại, Car pp_id 447 ở lo1 quay ngược đầu (E1) là lỗi một box: lo1 không có cờ L-YAW, và trong các box khác của lo1 tôi mở, không box nào bị ngược hướng như vậy.

2. **Sau một phép sửa, bằng chứng nào cho tôi giữ hay hoàn tác?**

   Tôi giữ phép sửa khi đủ cả ba điều:
   - chỉ số bị lệch quay về gần trung vị các lô khác, không vượt sang phía bên kia;
   - các chỉ số khác không xấu đi và không sinh cờ mới do chính phép sửa;
   - box mở lại trên tệp đã sửa thì ôm đúng vật.

   Ví dụ **lo4, Car ×1,17, giữ đáy**:
   - tỉ lệ Car nằm trong Bảng 4.3 tăng từ 0,00 lên 0,61 (5 lô kia 0,57);
   - số Car có cờ E3 giảm từ 48 xuống 1;
   - đáy − mặt đất gần như không đổi (+0,091 → +0,094), không sinh cờ mới.

   Để xác minh trên box khác, P4 mở Car 626 và 447 trên task 101 (lo4_fixed) ở vòng 3, không trùng hai box đã dùng để chẩn đoán: cả hai ôm vừa xe.

   Nếu chỉ số đi quá đà (ví dụ Car to hơn hẳn 5 lô kia) hoặc box mở lại không khớp, tôi sẽ hoàn tác và xét lại hệ số. Có cờ mới sau sửa cũng phải mở box xem nguyên nhân trước khi quyết. Ở lo1, cờ L-Z Cyclist mới xuất hiện là do trung vị đổi khi sửa lo6, và 2/2 box tôi mở ra không phải Cyclist, nên vẫn giữ phép dịch của P2.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?**

   Nhóm chọn **Hold**. Lệnh rút mẫu sẽ lấy cả 7 box của lô đó và bù box từ lô khác cho đủ 60; nhóm xem hết 7 box. Lý do ghi vào `ket-qua/diagnosis.json` ở trường `qc_shortfall` của lô đó, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` vì Hold bắt buộc có nguyên nhân gốc. Quyết định và số box thực tế ghi vào `decision.md`. Lô giữ Hold đến lúc nộp, vì dưới 8 box thì mẫu quá nhỏ để Release.
