# Báo cáo cá nhân · 03101 · Nguyễn Xuân Anh · P2

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- **T1:** `prelabel_report.md`, đo trên frame `s05f12`. Sửa pre-label tiết kiệm 17,4/29 công (60%) so với vẽ mới.
- **T2:** `audit_plan.md` push lúc 12:02 (trước hạn 15:00), đồng bộ ngưỡng với script lúc 12:08. Thêm các dòng "thay đổi" khi đổi cách chọn box lúc 14:23 (lo3), 15:03 (lo1) và 15:28 (lo6).
- **Hướng dẫn:** mã lỗi, luật quyết định, nguyên nhân gốc trong `diagnosis.json`. Nhắc giờ, đổi vòng, theo dõi checkpoint đến `lock-d25`.
- **Phụ trách lô theo bảng xoay vòng:** vòng 1 lo3, lo4 (đọc báo cáo script); vòng 2 lo1, lo2; vòng 3 lo6. Tôi tự mở box lô của mình: vòng 2 lo1, lo2 (`audit_log.csv` dòng 11–13, 17–19), vòng 3 lo6 (dòng 33–34). Cột reviewer trong `audit_log.csv` và cột `rechecked` trong `fix_log.csv` ghi P3 cho mọi dòng là **lỗi khi ghi nhật ký** (ghi mã người nhập kết quả thay vì người xem). Tệp đã khóa nên nhóm không sửa. Người xem đúng theo bảng xoay vòng: P1 dòng 14–16, 23–24; P2 dòng 11–13, 17–19, 33–34; P3 dòng 2–10, 25–28, 35–36; P4 dòng 20–22, 29–32.
- **Sửa lô của tôi:** lo1, dịch dx −0,35, dy +0,35 cho cả 220 box (vòng 2).
- **QC:** chấm box số 16–30 trong `qc.csv` (reviewer P2).

## Box tôi chấm trong QC (`qc.csv`, reviewer P2)

Tổng 15 box (lo2 4, lo3 10, lo4 1): OK 7, E6 4, E3 1, E7 1, E1 1, E4 1.

| Số | Lô | Frame | Box | Class | Mã | Mức | Ghi chú |
|---|---|---|---|---|---|---|---|
| 16 | lo2 | s03f33 | p11 | Cyclist | E6 | chinh | là bụi cây, không có người đạp xe |
| 17 | lo2 | s03f33 | p12 | Cyclist | E3 | chinh | box dài 2.4 m so với xe máy ~1.7 m, thừa phía sau |
| 18 | lo2 | s05f28 | p16 | Car | OK |  |  |
| 19 | lo2 | s05f28 | p19 | Cyclist | E6 | chinh | là tủ điện sau bụi cây |
| 20 | lo3 | s01f33 | p2 | Cyclist | E6 | chinh | là cột barie cổng |
| 21 | lo3 | s01f33 | p22 | Car | OK |  |  |
| 22 | lo3 | s03f14 | p8 | Cyclist | OK |  |  |
| 23 | lo3 | s03f14 | p15 | Car | E6 | chinh | là hàng cây bụi ven đường |
| 24 | lo3 | s03f45 | p26 | Car | OK |  |  |
| 25 | lo3 | s03f45 | p33 | Car | E7 | chinh | đầu xe nhô ra khỏi box ~0.6 m |
| 26 | lo3 | s05f12 | p8 | Car | OK |  |  |
| 27 | lo3 | s05f24 | p19 | Car | OK |  |  |
| 28 | lo3 | s05f24 | p29 | Cyclist | E1 | nang | ngược hướng, xe máy chạy sang trái mà box quay sang phải |
| 29 | lo3 | s05f24 | p31 | Car | E4 | chinh | là người đi xe máy điện, không phải Car |
| 30 | lo4 | s02f06 | p6 | Car | OK |  |  |

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Dùng pre-label rồi sửa thì rẻ hơn vẽ mới | `s05f12`: công sửa 11,6 so với 29 công vẽ mới (tiết kiệm 60%). 10 box đầu chỉ cần sửa 1 box (hạ đáy `p10` từ −1,36 xuống −1,70 m). Phần đắt nhất là 12 box ma và 7 vật bị bỏ sót | Đưa box ma và vật bị bỏ sót vào kế hoạch soát lô (`audit_plan.md`) |
| Lô của tôi ở vòng 1 (lo3, lo4 · đọc báo cáo script) | lo4: L-SIZE Car chắc chắn. lo3: L-YAW mới là dấu hiệu, chưa phải bằng chứng | lo4: Car co cả 3 chiều (0,877 / 0,855 / 0,852), 0% Car nằm trong Bảng 4.3. lo3: tỉ lệ Cyclist ngược xe ego 0,29 so với 0,71 ở 5 lô kia, vượt ngưỡng sát nút (lệch 0,41, ngưỡng 0,40, n = 17) | Chuyển cho P3 (vòng 2 lo3): mở ít nhất 2 Cyclist thật của lo3 trên camera |
| Lô của tôi ở vòng 2 (lo1, lo2) | lo1: L-XY, dịch (−0,35; +0,35). lo2: không có lỗi cả lô | Tôi mở (`audit_log.csv` dòng 11–13, 17–19). lo1: Car 650 lệch khỏi xe (A); 293 tôi thấy như lệch hướng khác (B) vì xe quay ngược chiều, nhưng tính trên trục bản đồ thì lệch cùng vector với lô; 699 không phải Cyclist. lo2: 3/3 Cyclist box ôm vừa | Sửa lo1 bằng dịch dx −0,35, dy +0,35 cho cả 220 box. Ghi thay đổi vào `audit_plan.md` lúc 15:03: đếm 293 là box xác nhận theo trục bản đồ, chọn box ≥ 100 điểm, < 25 m |
| Lô của tôi ở vòng 3 (lo6) | Phép hạ dz −0,48 đúng | Tôi mở trên lo6_fixed (`audit_log.csv` dòng 33–34): Car 405 có đáy chạm mặt đường; Cyclist 62 không phải Cyclist nên không xét được độ cao | — |
| Một cảnh báo của script mà tôi cho là nhầm | lo2 · L-SIZE Cyclist, Pedestrian | Hệ số không đều (Cyclist rộng ×1,13 nhưng cao ×0,84; Pedestrian dài ×0,82), không giống một phép nhân đồng loạt. Mở 3/3 Cyclist box ôm vừa | Không sửa lo2; đề xuất Release (P4 quyết) |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo3 `s03f45` p33, Car (QC số 25) | Lỗi cả lô của lo3 chỉ ở Cyclist, nên Car tôi định cho qua. Xem kỹ thì đầu xe nhô ra khỏi box ≈ 0,6 m (E7) | Lỗi lẻ, ghi QC |

Một điều tôi vẫn còn phân vân sau khi tự đối chiếu:
- **QC số 28 (lo3 `s05f24` p29, pp_id 715, 46 m).** Box này là một Cyclist thật, nhưng vẫn ngược hướng sau khi P3 lật cả 38 Cyclist của lo3: xe máy chạy sang trái mà box quay sang phải. Tính cả box này thì 3/4 Cyclist thật đã xem khớp với phép lật. Vẫn đủ để giữ phép sửa, nhưng có thể không phải mọi Cyclist của lo3 đều bị lật lúc đầu. Nên mở thêm vài Cyclist rõ trên lo3_fixed (phần xác minh lo3 của P4) trước khi khẳng định.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào?**

   Lỗi cả lô lặp lại trên cả một class của một lô và làm class đó khác hẳn các lô cùng model. Lỗi một box chỉ là một box sai, các box khác cùng class vẫn đúng.

   Ví dụ **L-YAW ở lo3, class Cyclist**:
   - tỉ lệ Cyclist quay ngược so với Car gần nhất (trong 8 m) là 0,41, trung vị 5 lô kia 0,20;
   - tỉ lệ Cyclist quay ngược xe thu dữ liệu là 0,29, trong khi 5 lô kia 0,71;
   - P3 mở 2/2 Cyclist thật ở vòng 2 (pp_id 787, 277), đều thấy box quay ngược so với người đạp xe trên camera.

   Người khác kiểm lại được bằng `evidence` của `batch_rule_yaw` trong `batch_report.json`.

   Ngược lại, QC số 25 (lo3, Car đầu xe nhô khỏi box 0,6 m, E7) là lỗi một box: Car lo3 không bị cờ lỗi cả lô, và trong 7 Car lo3 của QC không box nào khác lệch tâm.

2. **Sau một phép sửa, bằng chứng nào cho tôi giữ hay hoàn tác?**

   Tôi giữ phép sửa khi đủ ba điều:
   - chạy lại script thì chỉ số chính về mức các lô khác;
   - phép sửa không sinh cờ mới;
   - box mở trên tệp đã sửa (do người xác minh ở vòng 3 mở) thì đúng.

   Ví dụ **lo1, phép dịch (−0,35; +0,35) tôi áp cho cả 220 box ở vòng 2**:
   - tỉ lệ điểm lọt box Car đổi từ 0,73 thành 1,00, Cyclist từ 0,58 thành 1,00 (lo2, lo3, lo5, lo6: 0,99–1,00);
   - phép dịch tốt nhất còn lại (−0,03; −0,03), gần 0;
   - tỉ lệ box ma theo script ở Car giảm từ 8,5% xuống 3,5%.

   Để xác minh trên box khác, P3 mở Car 632 trên task 99 (lo1_fixed) ở vòng 3, không trùng 650, 293 tôi dùng để chẩn đoán: điểm lọt box từ 0,70 lên 1,00, đám điểm nằm gọn trong box.

   Sau sửa có cờ mới L-Z Cyclist. P3 mở 658, 523, cả hai không phải Cyclist, nên cờ do nhầm class, không phải do phép dịch, và tôi vẫn giữ. Tôi sẽ hoàn tác nếu box mở lại bị lệch sang phía ngược lại, hoặc phép dịch tốt nhất sau sửa chuyển sang phía bên kia: đó là dấu hiệu dịch quá tay.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?**

   Nhóm chọn **Hold**. Lý do ghi ở `ket-qua/diagnosis.json` trong trường `qc_shortfall` của lô đó (ví dụ "Còn 7 box trong bán kính 50 m sau sửa"), kèm `root_cause` vì Hold cần nguyên nhân gốc. `decision.md` ghi số box thực tế. Vẫn xem hết 7 box mà lệnh rút mẫu lấy, phần còn lại bù từ lô khác cho đủ 60. Lô giữ Hold đến lúc nộp.
