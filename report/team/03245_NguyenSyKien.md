# Báo cáo cá nhân · 03245 · Nguyễn Sỹ Kiên · P4

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- **QC:** rút mẫu 60 box bằng `qc_sample.py draw` với seed `Nhom044` trên tệp cuối; chấm box số 46–60 (reviewer P4); tổng hợp bằng `qc_sample.py summary`.
- **Phụ trách lô theo bảng xoay vòng:** vòng 1 lo6 (đọc báo cáo script); vòng 2 lo5; vòng 3 lo3, lo4. Tôi tự mở box lô của mình: vòng 2 lo5 (`audit_log.csv` dòng 20–22), vòng 3 lo3, lo4 trên tệp đã sửa (dòng 29–32). Cột reviewer trong `audit_log.csv` và cột `rechecked` trong `fix_log.csv` ghi P3 cho mọi dòng là **lỗi khi ghi nhật ký** (ghi mã người nhập kết quả thay vì người xem). Tệp đã khóa nên nhóm không sửa. Người xem đúng theo bảng xoay vòng: P1 dòng 14–16, 23–24; P2 dòng 11–13, 17–19, 33–34; P3 dòng 2–10, 25–28, 35–36; P4 dòng 20–22, 29–32.
- **Quyết định 6 lô** trong `decision.md`: cả 6 lô Release, không làm theo gợi ý Rework của `qc_sample.py summary` vì box ma có ở cả 6 lô.

## Box tôi chấm trong QC (`qc.csv`, reviewer P4)

Tổng 15 box (lo5 4, lo6 11): E6 9, OK 4, E8 1, E3 1.

| Số | Lô | Frame | Box | Class | Mã | Mức | Ghi chú |
|---|---|---|---|---|---|---|---|
| 46 | lo5 | s02f33 | p26 | Car | OK |  |  |
| 47 | lo5 | s04f58 | p14 | Car | E6 | chinh | box trùng xe bên cạnh, lệch ~1.5 m sang dải phân cách |
| 48 | lo5 | s05f19 | p18 | Car | E8 | nhe | xe bị bụi cây che trong camera mà cờ che khuất = không |
| 49 | lo5 | s05f19 | p34 | Car | E6 | chinh | chỉ có điểm mặt đường, không có vật |
| 50 | lo6 | s01f43 | p15 | Cyclist | E6 | chinh | là tán cây, lơ lửng ~0.9 m |
| 51 | lo6 | s01f43 | p17 | Car | OK |  |  |
| 52 | lo6 | s01f43 | p29 | Car | E6 | chinh | là bụi cây dải phân cách |
| 53 | lo6 | s01f43 | p34 | Car | E3 | chinh | box ngắn 3.4 m so với xe sedan ~4.5 m |
| 54 | lo6 | s01f56 | p4 | Cyclist | E6 | chinh | là hàng rào cây |
| 55 | lo6 | s01f56 | p6 | Cyclist | E6 | chinh | là cây nhỏ trên dải phân cách |
| 56 | lo6 | s03f57 | p15 | Car | E6 | chinh | box không có điểm nào |
| 57 | lo6 | s03f57 | p17 | Cyclist | E6 | chinh | là cây trong bãi cỏ sau rào |
| 58 | lo6 | s04f47 | p9 | Car | OK |  |  |
| 59 | lo6 | s04f47 | p15 | Car | E6 | chinh | box nằm trên chính xe mình (0.9 m) |
| 60 | lo6 | s05f41 | p1 | Car | OK |  |  |

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công, nhưng box ma là phần tốn công nhất | `s05f12`: tiết kiệm 60% so với vẽ mới; vẫn còn 12 box ma phải xóa và 7 vật bị bỏ sót phải thêm (`prelabel_report.md`) | Khi chấm QC, để ý box ma (E6) và box trùng |
| Lô của tôi ở vòng 1 (lo6 · đọc báo cáo script) | L-Z: cả lô lơ lửng | Đáy − mặt đất Car +0,518 m, Cyclist +0,555 m (5 lô kia +0,079 / +0,116); 71% Car có cờ E2; script gợi ý `--dz` ≈ −0,44 | Chuyển cho P1 (vòng 2 lo6): mở 2 Car rõ để xem đáy box so với mặt đường |
| Lô của tôi ở vòng 2 (lo5) | Không có lỗi cả lô | Cờ L-Z, L-SIZE chỉ ở Pedestrian (n = 10). Tôi mở (`audit_log.csv` dòng 20–22): 634, 487 (2 Pedestrian lệch nhất) không phải người; box ngẫu nhiên 872 OK; Car và Cyclist không cờ | Không sửa lo5 |
| Lô của tôi ở vòng 3 (lo3, lo4) | Hai phép sửa đúng | Tôi mở trên tệp đã sửa (`audit_log.csv` dòng 29–32). lo3_fixed: Cyclist 861 đúng hướng; 459 không phải Cyclist. lo4_fixed: Car 626 và 447 ôm vừa xe sau ×1,17 | Rút mẫu QC trên tệp cuối |
| Một cảnh báo của script mà tôi cho là nhầm | `qc_sample.py summary` gợi ý Rework cho lo1, lo2, lo4, lo6 | Gợi ý dựa trên E6 chiếm hơn 30% mẫu của lô (lo6 7/11). Nhưng E6 có ở cả 6 lô (25/60), kể cả lo2, lo5 không sửa gì, và phép sửa không thêm box nào | Release; box ma là lỗi của model, P3 đưa vào TK-1 |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo6 `s01f43` p34, Car (QC số 53) | Sau dz −0,48, đáy box chạm mặt đường nên tôi định cho OK. Xem kỹ thì box chỉ dài 3,4 m, trong khi xe sedan dài ≈ 4,5 m (E3) | Lỗi lẻ: Car lo6 không có cờ L-SIZE |

Một điều tôi vẫn còn phân vân sau khi tự đối chiếu:
- **Release cho lo6.** Tỉ lệ box ma của lo6 cao nhất (7/11), lo3 chỉ 2/10. Luật nói lỗi các lô khác cùng model cũng có thì lô vẫn Release, nhưng lo6 có cao hơn hẳn không? Mẫu 9–11 box mỗi lô quá nhỏ để so; tỉ lệ box ma script đo trên Car lo6 sau sửa là 4,7%, so với 2,9–3,5% ở các lô khác. Tôi giữ Release, nhưng đây là điểm dễ bị hỏi nhất.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào?**

   Lỗi cả lô là cả một class trong lô sai theo cùng một kiểu, đo được bằng một số tổng hợp lệch xa các lô khác. Lỗi một box chỉ là một trường hợp, số tổng hợp của class không đổi.

   Ví dụ **L-SIZE ở lo4, class Car**:
   - trung vị dài / rộng / cao là 3,54 / 1,49 / 1,27 m, bằng 0,877 / 0,855 / 0,852 lần trung vị 5 lô kia;
   - 0% Car lo4 nằm trong Bảng 4.3, các lô khác 51–69%;
   - 2/2 Car P3 mở ở vòng 2 (949, 823) đều nhỏ hơn xe thật.

   Người khác kiểm lại được bằng `evidence` của `batch_rule_size` trong `batch_report.json`.

   Ngược lại, QC số 53 (lo6, Car dài 3,4 m so với xe 4,5 m) là lỗi một box: Car lo6 không bị cờ L-SIZE.

2. **Sau một phép sửa, bằng chứng nào cho tôi giữ hay hoàn tác?**

   Ở vòng 3, tôi xác minh lại phép sửa của người khác trên tệp đã sửa. Tôi giữ phép sửa khi chỉ số lệch về đúng mức các lô khác và box tôi mở trên tệp đã sửa thì đúng. Hoàn tác khi có nhiều box bị phép sửa làm sai hơn số box được sửa đúng.

   Ví dụ **lo3, P3 lật 180° cho 38 Cyclist**:
   - tỉ lệ Cyclist ngược xe ego đổi từ 0,294 thành 0,706, đúng bằng trung vị 5 lô (0,706);
   - tỉ lệ ngược Car gần nhất đổi từ 0,412 thành 0,176 (5 lô 0,20);
   - lo3 hết cờ.

   Để xác minh trên box khác, tôi mở Cyclist 861 trên task 100 (lo3_fixed), không trùng 787, 277 mà P3 dùng để chẩn đoán: box đúng hướng người đạp xe. Box 459 tôi mở không phải Cyclist nên không xét được.

   QC của P2 thấy thêm pp_id 715 vẫn ngược sau khi lật. Như vậy 3/4 Cyclist thật đã xem khớp với phép lật, nên giữ. Nếu số Cyclist bị ngược sau khi lật nhiều hơn số Cyclist được sửa đúng thì tôi sẽ đề nghị hoàn tác.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?**

   Chọn **Hold**. Lệnh `qc_sample.py draw` sẽ lấy hết 7 box của lô đó và bù từ lô khác cho đủ 60; người chấm xem hết 7 box. Ghi `qc_shortfall` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa") và `root_cause` cho lô đó trong `ket-qua/diagnosis.json`. Ghi quyết định và lý do vào `decision.md`. Không đổi sang Release trước lúc nộp.
