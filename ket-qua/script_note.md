# Ghi chú script · Nhóm Nhom044

Người viết: P1. Chạy `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` trên pre-label gốc, ngưỡng đúng như `audit_plan.md` mục 2 (khóa trong code ở commit `34385da`, trước khi chạy dữ liệu). Box trong bán kính 50 m. Mỗi cờ lô cần class ≥ 10 box và phải lệch cả so với mốc tuyệt đối lẫn so với trung vị 5 lô còn lại.

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Quy tắc | Ngưỡng | Lô bị cờ | Số đo chính (lô này · trung vị 5 lô kia) | Mức tin |
|---|---|---|---|---|
| `batch_rule_xy` (L-XY): phép dịch ngang làm box chứa nhiều điểm LiDAR nhất | độ lớn > 0,30 m và cách trung vị 5 lô > 0,25 m | **lo1** · Car, Cyclist (Pedestrian cùng chiều, n = 9) | Car dịch tốt nhất (−0,35; +0,35) m · (−0,07; −0,03). Cyclist (−0,38; +0,36) · (0,03; 0,04). Tỉ lệ điểm lọt box ở vị trí gốc: Car 0,73, Cyclist 0,58; lo2, lo3, lo5, lo6: 0,99–1,00 | **Cao**: ba class lệch cùng một vector |
| `batch_rule_size` (L-SIZE): trung vị l, w, h so với 5 lô kia và tỉ lệ trong Bảng 4.3 | \|tỉ số − 1\| > 10% hoặc tỉ lệ trong Bảng 4.3 thấp hơn > 25 điểm % | **lo4** · Car | l 3,54 / w 1,49 / h 1,27 m, tỉ số 0,877 / 0,855 / 0,852; trong Bảng 4.3: **0%** · 51–69% | **Cao**: cả 3 chiều co gần cùng hệ số ≈ 0,86, gợi ý `--scale-*` ≈ 1,14–1,17 |
| `batch_rule_base` (L-Z): trung vị (đáy box − mặt đất quanh box) | \|lệch\| > 0,25 m và lệch trung vị 5 lô > 0,20 m | **lo6** · Car, Cyclist (Pedestrian 0,87 m, n = 5) | Car +0,518 m · +0,079; Cyclist +0,555 · +0,116; đáy Car −1,23 m so với tham chiếu −1,74 | **Cao**: mọi class nâng cùng khoảng ≈ 0,44–0,50 m, gợi ý `--dz` ≈ −0,44 |
| `batch_rule_size` | như trên | lo2 · Cyclist, Pedestrian | Cyclist w × 1,127 nhưng h × 0,842; trong Bảng 4.3 53% · 95%. Pedestrian l × 0,819 (n = 13) | **Thấp**: xem mục 2 |
| `batch_rule_yaw` (L-YAW) | Cyclist ngược Car gần nhất cao hơn trung vị > 30 điểm %; hoặc tỉ lệ ngược xe ego lệch > 40 điểm % | lo3 · Cyclist | Tỉ lệ Cyclist ngược xe ego 0,294 · 0,706 (lệch 0,41, n = 17). Cyclist ngược Car gần nhất 0,412 · 0,20 (lệch 0,21 < 0,30) | **Thấp**: xem mục 2 |
| `batch_rule_base` + `batch_rule_size` | như trên | lo5 · Pedestrian | Đáy − mặt đất +0,494 m; l × 1,117; trong Bảng 4.3 20% (n = 10) | **Thấp**: xem mục 2 |
| `batch_rule_rates` (L-OTHER): tỉ lệ E6, box trùng | > 30% và cao hơn trung vị > 30 điểm % | không lô nào | E6 0–8,5% mỗi class có ≥ 30 box; không có box trùng | — |

Cờ từng box trong `flags.csv` (516 cờ) khớp với ba cờ lô mạnh: lo6 có 135 cờ E2 (71% Car, 68% Cyclist có E2, các lô khác 12–36% với Car); lo4 có 49 cờ E3 (36% Car, các lô khác ≤ 1,6%).

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

Chưa mở box nên chưa khẳng định được; dưới đây là các cờ nhóm **nghi là nhầm** và lý do bằng số, sẽ xác nhận ở T4.

- **lo2 · L-SIZE**: hệ số co giãn không đều (Cyclist rộng ra 12,7% nhưng thấp đi 15,8%; Pedestrian ngắn đi 18%), không giống một phép nhân đồng loạt. lo2 khác các lô khác ngay từ dữ liệu: không có `pp_id`, `score`, `warn`, là lô duy nhất có Truck và Bus, chỉ 61 Car trong 50 m (các lô khác 123–141). Nhiều khả năng pre-label lô này đến từ model hoặc quy trình khác, nên kích thước khác là đặc tính chứ không phải một phép co giãn bị cài. Car của lo2 không bị cờ (tỉ số 1,09 / 1,06 / 1,04).
- **lo3 · L-YAW**: cờ chỉ đến từ chỉ số "ngược xe ego" và vượt ngưỡng sát nút (0,41 so với 0,40, n = 17). Chỉ số này phụ thuộc cảnh: trong 5 lô kia, Cyclist ngược xe ego dao động 0,50–0,87. Chỉ số chính "Cyclist ngược Car gần nhất" của lo3 cao nhất trong 6 lô (0,41), nhưng chỉ hơn trung vị 0,21, chưa tới ngưỡng 0,30. Đây là dấu hiệu cần xem camera ít nhất 2 box, chưa phải bằng chứng.
- **lo5 · L-Z và L-SIZE trên Pedestrian**: class chỉ có 10 box, vừa chạm `MIN_FLAG_N`. Car (123) và Cyclist (49) của lo5 nằm trong ngưỡng ở mọi chỉ số. Theo kế hoạch mục 4, bằng chứng chỉ trên class nhỏ là mơ hồ.

Sát ngưỡng nhưng không cờ:
- lo4 · Car · L-XY: dịch (−0,30; −0,12), cách trung vị 0,247 m (ngưỡng 0,25). Nhiều khả năng là hệ quả của box bị thu nhỏ (box nhỏ nằm lọt nhiều vị trí trong vật). Chạy lại sau khi sửa L-SIZE.
- lo1 và lo4 · Cyclist · đáy cao hơn mặt đất 0,21 m (ngưỡng 0,25; lo2/lo3/lo5: 0,03–0,12). Car cùng lô bình thường, nên có thể Cyclist đi trên vỉa hè hoặc đoạn đường cao hơn. Cần xem góc nhìn bên.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Car bị lật hướng cả lô**: tỉ lệ Car ngược xe ego ở mọi lô là 0,45–0,54, gần 0,5, nên lật 180° (p → 1 − p) gần như không đổi chỉ số này. Chỉ còn tín hiệu gián tiếp qua "Cyclist ngược Car gần nhất". Bù: ở vòng 2, mở ít nhất 1 Car gần có ảnh camera rõ đầu xe ở mỗi lô.
- **Box ma có nhiều điểm** (T1 thấy box ma 106–313 điểm) và **vật bị bỏ sót (E5)**: `rule_points` chỉ bắt box < 5 điểm, script không thấy vật không có box. Bù: khi mở box xem cả vùng xung quanh, ghi E5/E6 vào phiếu lỗi.
- **Sai class (E4)** và **đánh dấu che khuất sai (E8)**: chưa có quy tắc. Bù: khi mở box, đối chiếu ảnh camera.
- **Lỗi lặp ở ≥ 3 lô**: so với trung vị 5 lô kia sẽ bỏ sót nếu nửa số lô cùng lệch. Bù: đọc cả số tuyệt đối (so với mặt đất, Bảng 4.3), không chỉ cờ.
- **lo2 không có `pp_id`, `score`**: không lọc được theo độ tin cậy, phải tìm box trong CVAT theo frame và vị trí.
- **Class nhỏ** (Pedestrian 5–14, Truck 8, Bus 2 trong 50 m): chỉ ghi số liệu. Kết luận lỗi cả lô dựa trên Car và Cyclist.
