# Kế hoạch kiểm định · Nhóm Nhom044

Dữ liệu tại thời điểm lập kế hoạch (chỉ xem số box theo class, `check_setup.py --counts`), mỗi lô 6 frame:

| Lô | Car | Cyclist | Pedestrian | Truck | Bus | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 128 | 59 | 5 | 0 | 0 | 192 |

Car và Cyclist đủ box ở mọi lô nên là hai class chính để kết luận lỗi cả lô. Pedestrian, Truck, Bus có dưới 15 box mỗi lô: chỉ dùng làm tín hiệu phụ, không kết luận lỗi cả lô từ riêng các class này.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 · L-Z**: có ít nhất một lô mà mọi box bị nâng hoặc hạ cùng một khoảng, vì model/quy trình xuất dùng sai gốc tọa độ z. Đo bằng trung vị `đáy box − ctx.ground_z` theo class. **Bác bỏ** cho một lô nếu trung vị đó của Car nằm trong ±0,15 m **và** trung vị đáy Car lệch ≤ 0,25 m so với −1,74 m.
- **H2 · L-SIZE**: có lô mà kích thước bị co giãn đồng loạt (nhân một hệ số), vì sai đơn vị hoặc sai thứ tự l/w/h. Đo trung vị l, w, h của Car so với 4,42 × 1,80 × 1,55 m và tỉ lệ box trong Bảng 4.3. **Bác bỏ** nếu tỉ lệ Car trong Bảng 4.3 ≥ 80% **và** trung vị mỗi chiều lệch ≤ 10% so với Car điển hình.
- **H3 · L-XY**: có lô mà tâm box lệch đồng loạt trên mặt bằng, vì sai phép chuyển trục hoặc offset cảm biến. Đo vector `tâm box − tâm điểm LiDAR trong box` (tính trong khung xy của frame) trên Car có ≥ 30 điểm. **Bác bỏ** nếu độ lớn trung vị của vector ≤ 0,15 m, hoặc nếu hướng lệch không nhất quán (|trung vị dx| và |trung vị dy| đều ≤ 0,15 m).
- **H4 · L-YAW**: có lô mà Cyclist (hoặc cả class) bị quay ngược 180°, vì sai quy ước yaw. Đo tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m. **Bác bỏ** nếu tỉ lệ đó ≤ 25% **hoặc** không cao hơn trung vị của 6 lô ít nhất 20 điểm phần trăm. Chỉ là dấu hiệu: phải xem ảnh camera ít nhất 2 box trước khi kết luận.
- **H5 · lỗi của model, không phải của lô**: một độ lệch xuất hiện gần như giống nhau ở cả 6 lô (chênh giữa các lô ≤ 0,1 m hoặc ≤ 5%) là đặc tính của model PointPillars. **Bác bỏ** nếu độ lệch chỉ xuất hiện ở ≤ 2 lô. Khi H5 đúng thì ghi vào báo cáo lỗi model và lô vẫn được Release.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Cyclist (Ped/Truck/Bus nếu n ≥ 5) | đáy tham chiếu trong README | \|lệch\| > 0,25 m |
| Trung vị (đáy box − `ground_z`) | Car, Cyclist | 0 và trung vị 6 lô | \|lệch\| > 0,20 m |
| Trung vị l, w, h | Car, Cyclist | 4,42 × 1,80 × 1,55 (Car); Bảng 4.3 | lệch > 15% ở một chiều |
| Tỉ lệ box nằm trong Bảng 4.3 | mọi class n ≥ 5 | các lô khác | < 70% hoặc thấp hơn trung vị 6 lô > 20 điểm % |
| Trung vị dx, dy (tâm box − tâm điểm trong box) | Car có ≥ 30 điểm | 0 và các lô khác | độ lớn > 0,30 m |
| Tỉ lệ Cyclist ngược (> 135°) so với Car gần nhất ≤ 8 m | Cyclist | trung vị 6 lô | > 25% và cao hơn trung vị ≥ 20 điểm % |
| Tỉ lệ box có cờ E2 / E3 / E6 | mọi class | trung vị 6 lô | gấp ≥ 2 lần trung vị và ≥ 20% |

Mọi chỉ số được tính cho cả 6 lô rồi so chéo: lô nào lệch rõ hơn hẳn các lô còn lại mới bị nghi lỗi cả lô (xem H5).

## 3. Ngân sách 40 lần mở box

T1 dùng frame Day 24 của nhóm, không thuộc 6 lô, nên chưa tốn lượt nào.

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | 0 | 18 | 12 | 10 | **40** |

Dự phòng là quỹ chung: lô nào bị script cảnh báo thì được lấy thêm tối đa 3 lượt để xác nhận. Lô không bị cảnh báo thì nhả dự phòng cho lô khác.

Cách rút box:
- **Vòng 2:** lô bị cảnh báo thì mở 2 box có độ lệch lớn nhất theo chỉ số đã cảnh báo, cộng 1 box ngẫu nhiên. Lô không bị cảnh báo thì mở 3 box ngẫu nhiên. Box ngẫu nhiên rút trong các Car/Cyclist trong bán kính 30 m, có ≥ 30 điểm LiDAR, bằng `random.Random("Nhom044-lo<n>")`.
- **Vòng 3 (sau sửa):** mở lại 2 box **khác** các box đã mở ở vòng 2, một box gần (< 20 m) và một box xa (20–50 m).
- Box nghi lỗi hướng (L-YAW) phải xem ảnh camera.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** mở tối đa 3 box (2 box lệch nhất + 1 ngẫu nhiên), xem góc nhìn bên và ảnh camera để xác nhận trước khi sửa cả batch. Sửa khi ≥ 2/3 box mở ra cùng một lỗi và cùng chiều lệch.
- **Coi batch không có lỗi cả lô** khi không chỉ số nào vượt ngưỡng ở mục 2, hoặc độ lệch giống các lô khác (H5). Vẫn mở 3 box ngẫu nhiên để tránh bỏ sót.
- **Kết luận là lỗi cả lô** khi đủ cả ba điều kiện: (a) chỉ số vượt ngưỡng trên một class có ≥ 30 box; (b) lệch rõ so với trung vị 5 lô còn lại; (c) ≥ 2 box mở ra xác nhận cùng lỗi.
- **Sửa xong:** chạy lại script. Chỉ số phải về trong ngưỡng và không chỉ số nào khác xấu đi; nếu không thì hoàn tác. Mở 2 box khác để xác minh.
- **Bằng chứng mơ hồ** (chỉ 1/3 box xác nhận, hoặc class có < 30 box) thì chọn **Hold**, không kết luận lỗi cả lô.
- **Dừng mở box** khi lô đã đủ kết luận hoặc hết phần ngân sách của lô; tổng `opened=Y` không vượt 40.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

-
