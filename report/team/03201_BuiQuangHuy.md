# Báo cáo cá nhân · 03201 · Bùi Quang Huy · P3

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- **Mở box trên CVAT:** tôi mở cả 35/40 lượt của nhóm, ghi trong `audit_log.csv` với reviewer P3. Vòng 2 mở 23 box trên 6 task gốc (93–98). Vòng 3 mở 12 box, phần lớn trên task đã sửa 99–102. Với mỗi box tôi đối chiếu point cloud với ảnh camera và báo lại kết luận A/B/C/D kèm ghi chú.
- **Kết quả mở box được dùng để:**
  - xác nhận 4 lỗi cả lô: lo1 L-XY, lo3 L-YAW, lo4 L-SIZE, lo6 L-Z;
  - bác 3 cờ nhầm: lo2 L-SIZE, lo5 Pedestrian, và cờ L-Z Cyclist ở lo1 sau sửa;
  - làm bằng chứng cho phiếu lỗi TK-1 đến TK-4.
- **QC:** chấm box số 31–45 trong `qc.csv` (reviewer P3).
- **Tệp phụ trách theo vai:** `audit_log.csv`, `fix_log.csv`, ngân sách 40 lượt, `model_defect_report.md` và các phiếu lỗi. Các tệp này soạn trên máy chung, có Claude Code hỗ trợ trình bày từ số liệu của nhóm. Mọi kết luận về box là do tôi xem trực tiếp trên CVAT.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Sửa pre-label rẻ hơn vẽ mới nhiều, nhưng phải xóa box ma và thêm vật bị bỏ sót | Frame `s05f12`: tiết kiệm 17,4/29 công (60%). Phần công còn lại chủ yếu là 12 box ma và 7 vật model bỏ sót (`prelabel_report.md`) | Khi soát 6 lô, để ý box ma (E6) và vật bị thiếu (E5), không chỉ hướng và kích thước |
| Lô của tôi ở vòng 1 (lo5) | Cờ L-Z, L-SIZE Pedestrian của lo5 nhiều khả năng là nhầm | Pedestrian chỉ có 10 box, vừa chạm `MIN_FLAG_N`; Car (123 box) và Cyclist (49 box) của lo5 nằm trong ngưỡng ở mọi chỉ số | Mở 2 Pedestrian lệch nhất và 1 box ngẫu nhiên |
| Lô của tôi ở vòng 2 (lo3, lo4) | lo3: L-YAW trên Cyclist. lo4: L-SIZE trên Car | lo3: 2/2 Cyclist thật quay ngược so với người đạp xe trên camera (pp_id 787, 277); 3 box "Cyclist" khác không phải người đạp xe (802, 439, 957). lo4: Car 949, 823 nhỏ hơn xe thật cả dài, rộng, cao | Sửa lo3 bằng lật 180°, lo4 bằng ×1,17 giữ đáy, rồi mở lại trên tệp đã sửa |
| Lô của tôi ở vòng 3 (lo1, lo2) | lo1: phép dịch (−0,35; +0,35) đúng. lo2: không có lỗi cả lô | lo1: sau dịch, xe 632 nằm gọn trong box; 447 sai hướng và ôm thiếu, là lỗi lẻ; 870 là Cyclist bị gán Car, 986 không phải Cyclist, nên hai box này không xét được phép dịch. lo2: 3/3 Cyclist box ôm vừa | lo1 còn cờ L-Z Cyclist sau sửa: tôi mở thêm 658, 523, cả hai không phải Cyclist |
| Một cảnh báo của script mà tôi cho là nhầm | lo5 · L-Z và L-SIZE Pedestrian | Pedestrian lệch nhất 634 (7 m, đáy cao hơn đất 0,45 m) và 487 (14 m, 0,74 m) đều không phải người; box ngẫu nhiên 872 OK | Ghi vào TK-2: box nhầm class kéo lệch trung vị của class nhỏ |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 `s01f59` p21, pp_id 447 | 3,0 m, 3007 điểm; điểm lọt box tăng 0,84 → 0,98 sau dịch nên nhìn số tưởng là ổn, nhưng trên camera box quay ngược và ôm thiếu xe (E1) | Ghi vào TK-4: Car sát xe ngược hướng |

Một điều tôi vẫn còn phân vân sau khi tự đối chiếu:
- **Phép lật ở lo3.** Trước khi sửa, 2/2 Cyclist thật đều quay ngược, và sau khi lật thì pp_id 861 đúng hướng. Nhưng QC lại thấy pp_id 715 (46 m) ngược hướng sau khi lật. Như vậy 3/4 Cyclist thật khớp với phép lật: đủ để giữ phép sửa, nhưng mẫu nhỏ. Nếu còn lượt, tôi sẽ mở thêm 2–3 Cyclist rõ ở lo3_fixed.
- **Box lệch nhất thường không phải vật thật.** Ở lo6 và lo1, mấy box lệch nhất tôi mở đầu tiên đều là vật nhầm class hoặc box ma, phải mở thêm box rõ mới xác nhận được. Lần sau tôi sẽ chọn box có nhiều điểm, ở gần, thay vì box lệch nhất.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào?**

   Lỗi cả lô là cùng một sai lệch lặp lại trên cả một class (hoặc mọi class) của một lô, và lệch rõ so với các lô khác của cùng model. Vì cùng một nguyên nhân nên sửa được bằng đúng một phép biến đổi cho cả lô. Lỗi một box chỉ xảy ra ở box đó, không lặp lại, nên ghi vào phiếu lỗi chứ không sửa cả lô.

   Ví dụ **L-Z ở lo6**: trung vị (đáy box − mặt đất quanh box) của Car là +0,518 m, của Cyclist là +0,555 m. Ở 5 lô kia, con số này là +0,084 m và +0,116 m. Trước khi sửa, 71% Car lo6 có cờ E2. Người khác kiểm lại được bằng cách chạy `src/batch_checks.py` trên `data/lo6/prelabel.json`, hoặc mở Car pp_id 527, 185 trên task 98 để thấy box lơ lửng.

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

   Để xác minh trên box khác, tôi mở Car 626 và 447 trên task 101 (lo4_fixed), không trùng hai box đã dùng để chẩn đoán: cả hai ôm vừa xe.

   Nếu chỉ số đi quá đà (ví dụ Car to hơn hẳn 5 lô kia) hoặc box mở lại không khớp, tôi sẽ hoàn tác và xét lại hệ số. Có cờ mới sau sửa cũng phải mở box xem nguyên nhân trước khi quyết. Ở lo1, cờ L-Z Cyclist mới xuất hiện là do trung vị đổi khi sửa lo6, và 2/2 box mở ra không phải Cyclist, nên vẫn giữ phép dịch.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?**

   Nhóm chọn **Hold**. Lệnh rút mẫu sẽ lấy cả 7 box của lô đó và bù box từ lô khác cho đủ 60; nhóm xem hết 7 box. Lý do ghi vào `ket-qua/diagnosis.json` ở trường `qc_shortfall` của lô đó, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` vì Hold bắt buộc có nguyên nhân gốc. Quyết định và số box thực tế ghi vào `decision.md`. Lô giữ Hold đến lúc nộp, vì dưới 8 box thì mẫu quá nhỏ để Release.
