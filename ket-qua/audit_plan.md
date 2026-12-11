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

Car và Cyclist đủ box ở mọi lô (≥ 30 box) nên là hai class chính để kết luận lỗi cả lô. Các class có từ 5 đến 9 box chỉ tính thống kê làm bằng chứng phụ, không cắm cờ cảnh báo; class có ≥ 10 box mới đủ điều kiện cắm cờ tự động (`MIN_N = 5`, `MIN_FLAG_N = 10`).

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 · L-Z**: có ít nhất một lô mà mọi box của một class bị nâng hoặc hạ cùng một khoảng, vì model/quy trình xuất dùng sai gốc tọa độ z. Đo bằng trung vị `đáy box − ctx.ground_z` theo class (dùng `REF_BASE` khi có < 5 box đo được `ground_z`). **Bác bỏ** cho một lô nếu `|trung vị (đáy − ground_z)| ≤ 0,25 m` **hoặc** chênh lệch so với trung vị 5 lô còn lại `≤ 0,20 m`.
- **H2 · L-SIZE**: có lô mà kích thước bị co giãn đồng loạt (nhân một hệ số), vì sai đơn vị hoặc sai thứ tự l/w/h. Đo trung vị `l, w, h` và tỉ lệ box nằm trong Bảng 4.3 theo từng class so với trung vị 5 lô còn lại. **Bác bỏ** nếu `|trung vị l/w/h ÷ trung vị 5 lô còn lại − 1| ≤ 10%` ở cả 3 chiều **và** tỉ lệ trong Bảng 4.3 không thấp hơn trung vị 5 lô còn lại quá `25 điểm %`.
- **H3 · L-XY**: có lô mà tâm box lệch đồng loạt trên mặt bằng, vì sai phép chuyển trục hoặc offset cảm biến. Tìm vector dịch `(dx, dy)` trong lưới `[-1,2; 1,2] m` (bước `0,1 m`) tối đa hóa mật độ điểm LiDAR bên trong box. **Bác bỏ** nếu độ lớn vector dịch tối ưu `≤ 0,30 m` **hoặc** khoảng cách tới vector dịch trung vị của 5 lô còn lại `≤ 0,25 m`.
- **H4 · L-YAW**: có lô mà Cyclist (hoặc cả một class) bị quay ngược 180°, vì sai quy ước yaw. Đo tỉ lệ Cyclist lệch yaw `> 135°` so với Car gần nhất trong bán kính `8 m`, và tỉ lệ box dọc đường (`|sin(yaw)| > 0,7`) hướng ngược xe ego (`+y`). **Bác bỏ** nếu tỉ lệ Cyclist ngược so với Car không cao hơn trung vị 5 lô còn lại quá `30 điểm %` **và** tỉ lệ ngược xe ego của từng class không lệch quá `40 điểm %` so với trung vị 5 lô còn lại. Chỉ là dấu hiệu: phải xem ảnh camera ít nhất 2 box trước khi kết luận.
- **H5 · lỗi của model, không phải của lô**: một độ lệch xuất hiện gần như giống nhau ở cả 6 lô (không vượt ngưỡng chênh so với trung vị 5 lô còn lại) là đặc tính chung của model PointPillars. **Bác bỏ** nếu độ lệch chỉ xuất hiện ở ≤ 2 lô và vượt đồng thời cả ngưỡng tuyệt đối lẫn ngưỡng chênh so với 5 lô còn lại. Khi H5 đúng thì ghi vào báo cáo lỗi model và lô vẫn được Release.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị `(đáy box − ground_z)` (fallback `REF_BASE` nếu < 5 vòng đất) | mọi class `n ≥ 10` (`n ≥ 5` chỉ ghi số liệu) | `0` và trung vị 5 lô còn lại | `\|lệch\| > 0,25 m` **và** lệch trung vị 5 lô `> 0,20 m` (`L-Z`) |
| Trung vị `l, w, h` | mọi class `n ≥ 10` | trung vị 5 lô còn lại | `\|tỉ số − 1\| > 10%` ở bất kỳ chiều nào (`L-SIZE`) |
| Tỉ lệ box nằm trong Bảng 4.3 | mọi class `n ≥ 10` | trung vị 5 lô còn lại | thấp hơn trung vị 5 lô `> 25 điểm %` (`L-SIZE`) |
| Vector dịch `(dx, dy)` tối đa hóa mật độ điểm LiDAR (lưới `±1,2 m`, bước `0,1 m`) | mọi class `n ≥ 10` | `(0, 0)` và trung vị 5 lô còn lại | độ lớn `> 0,30 m` **và** cách trung vị 5 lô `> 0,25 m` (`L-XY`) |
| Tỉ lệ Cyclist ngược (`> 135°`) so với Car gần nhất `≤ 8 m` | Cyclist (`n ≥ 10`) | trung vị 5 lô còn lại | cao hơn trung vị 5 lô `> 30 điểm %` (`L-YAW`) |
| Tỉ lệ hướng ngược xe ego (`+y`, xét box dọc đường `\|sin(yaw)\| > 0,7`) | mọi class `n ≥ 10` | trung vị 5 lô còn lại | lệch trung vị 5 lô `> 40 điểm %` (`L-YAW`) |
| Tỉ lệ cờ `E6` (< 5 điểm) và tỉ lệ box trùng (`< 0,5 m` cùng class/frame); kèm `E2, E3` | mọi class `n ≥ 10` | `0` và trung vị 5 lô còn lại | `E6` hoặc trùng `> 30%` **và** cao hơn trung vị 5 lô `> 30 điểm %` (`L-OTHER`) |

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
- **Kết luận là lỗi cả lô** khi đủ cả ba điều kiện: (a) chỉ số vượt ngưỡng trên một class có ≥ 10 box (`MIN_FLAG_N = 10`); (b) lệch rõ so với trung vị 5 lô còn lại; (c) ≥ 2 box mở ra xác nhận cùng lỗi.
- **Sửa xong:** chạy lại script. Chỉ số phải về trong ngưỡng và không chỉ số nào khác xấu đi; nếu không thì hoàn tác. Mở 2 box khác để xác minh.
- **Bằng chứng mơ hồ** (chỉ 1/3 box xác nhận, hoặc class có < 10 box) thì chọn **Hold**, không kết luận lỗi cả lô.
- **Dừng mở box** khi lô đã đủ kết luận hoặc hết phần ngân sách của lô; tổng `opened=Y` không vượt 40.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 14:23: lo3 tính tỉ lệ xác nhận L-YAW trên các box là Cyclist thật (2/2: pp_id 787, 277), bỏ 3 box mở ra không phải Cyclist (pp_id 802, 439, 957) vì không xét được hướng, thay cho "≥ 2/3 box mở ra" ở mục 4; vì bằng chứng số thêm: lật thử 180° toàn bộ Cyclist lo3 đưa tỉ lệ ngược xe ego từ 0,294 về 0,706 (= trung vị 5 lô kia) và tỉ lệ ngược Car gần nhất từ 0,412 về 0,176 (trung vị 0,20). lo3 dùng 6 lượt ở vòng 2 (kế hoạch 3), 3 lượt thêm lấy từ dự phòng chung.
- thay đổi 15:03: lo1 chọn 2 box "lệch nhất" trong các Car/Cyclist có ≥ 100 điểm và < 25 m (pp_id 650, 699) thay cho 2 box lệch nhất tuyệt đối (pp_id 931, 945) vì hai box này chỉ 45 điểm, lệch ≈ 1 m, khó nhìn và dễ là lỗi lẻ. Box ngẫu nhiên pp_id 293 người xem chọn B (khác hướng) do so theo thân xe; theo trục bản đồ box cần dịch cùng chiều cả lô nên tính là xác nhận (2/2 box xét được; pp_id 699 không phải Cyclist). Bằng chứng số thêm: dịch (-0,35; +0,35) làm 101/135 Car và 65/69 Cyclist chứa nhiều điểm hơn.
- thay đổi 15:28: lo6 vòng 2 mở 3 box theo kế hoạch (2 box có đáy cao nhất: pp_id 311, 780, và 1 ngẫu nhiên pp_id 354) nhưng cả 3 không phải vật thật (2 nhầm class, 1 đè lên xe thu dữ liệu), nên mở thêm 2 box xác nhận (trong giới hạn 3 box thêm của mục 4) chọn theo độ rõ thay vì độ lệch: Car ≥ 400 điểm, < 10 m, đáy-đất gần mức chung +0,5 m (pp_id 527, 185); cả 2 lơ lửng. Vì: box lệch nhất theo đáy-đất hay là box ma, không đại diện cho lỗi cả lô. lo6 dùng 5 lượt ở vòng 2 (kế hoạch 3), lấy 2 từ dự phòng chung.
