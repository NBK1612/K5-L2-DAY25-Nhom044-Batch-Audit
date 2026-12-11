# Báo cáo lỗi model · Nhóm Nhom044

## 1. Tóm tắt

Bốn lô có một lỗi cả lô và đã sửa bằng một phép biến đổi:
- **lo1 · L-XY**: mọi class lệch (−0,35; +0,35) m, sửa bằng dịch dx −0,35, dy +0,35.
- **lo3 · L-YAW**: Cyclist quay ngược, sửa bằng lật 180°.
- **lo4 · L-SIZE**: Car co còn ≈ 0,86, sửa bằng ×1,17 và giữ đáy.
- **lo6 · L-Z**: mọi class lơ lửng ≈ 0,5 m, sửa bằng dz −0,48.

lo2 và lo5 không có lỗi cả lô. Các cờ ở hai lô này đều do box gán nhầm class.

Ngoài bốn lỗi riêng của từng lô, model có hai lỗi chung ở cả 6 lô. Hai lỗi này không sửa được bằng một phép biến đổi:
- **Box ma (E6):** 25/60 box QC, có ở cả 6 lô (2/10 đến 7/11 box mỗi lô).
- **Nhầm class Cyclist/Pedestrian (E4):** 14/35 box mở ra là nhầm class.

Cyclist là class yếu nhất: 27/32 box Cyclist đã xem (mở và QC) là box ma, nhầm class hoặc sai hướng. Sau khi sửa, cả 6 lô đều Release. Box ma và nhầm class ghi vào phiếu TK-1 đến TK-4.

## 2. Lỗi theo class × khoảng cách × batch

Mỗi ô ghi 3 số, cách nhau bằng dấu chấm giữa:
1. Số box pre-label gốc.
2. Số box có cờ của script, gồm E2, E3, E6 trong `flags.csv` (tổng 516 cờ).
3. Số box sai trên số box đã xem, cộng cả box mở khi chẩn đoán (`audit_log.csv`, 35 box) và box QC trên tệp cuối (`qc.csv`, 60 box).

Khoảng cách là bán kính ngang tính từ cảm biến. Có 32 box ở ngoài 50 m, không đưa vào bảng.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 29 · 10 · 4/6 | 55 · 22 · 2/3 | 57 · 24 · 4/4 | flags.csv, audit_log.csv, qc.csv |
| lo1 | Cyclist | 9 · 7 · 2/2 | 35 · 23 · 2/2 | 25 · 8 · 1/1 | như trên |
| lo1 | Pedestrian | 1 · 0 · – | 3 · 2 · – | 5 · 4 · – | như trên |
| lo2 | Car | 17 · 1 · 0/1 | 17 · 3 · – | 27 · 4 · 1/2 | như trên |
| lo2 | Cyclist | 3 · 0 · 0/2 | 16 · 5 · 2/3 | 11 · 4 · 1/1 | như trên |
| lo2 | Pedestrian | 3 · 1 · 0/1 | 5 · 0 · 0/1 | 5 · 1 · 0/1 | như trên |
| lo2 | Truck / Bus | 3 · 0 · – | 3 · 1 · 1/1 | 4 · 1 · – | như trên |
| lo3 | Car | 31 · 4 · 2/5 | 43 · 6 · – | 64 · 23 · 2/3 | như trên |
| lo3 | Cyclist | 9 · 4 · 3/3 | 15 · 5 · 4/5 | 14 · 6 · 1/2 | như trên |
| lo3 | Pedestrian | 0 · 0 · – | 3 · 1 · – | 4 · 2 · – | như trên |
| lo4 | Car | 28 · 17 · 3/5 | 51 · 24 · 1/2 | 56 · 24 · 2/4 | như trên |
| lo4 | Cyclist | 4 · 3 · – | 16 · 10 · 2/2 | 10 · 1 · 1/1 | như trên |
| lo4 | Pedestrian | 0 · 0 · – | 2 · 0 · – | 3 · 2 · – | như trên |
| lo5 | Car | 29 · 8 · 2/4 | 36 · 17 · 1/3 | 58 · 16 · 1/2 | như trên |
| lo5 | Cyclist | 4 · 3 · – | 24 · 9 · 2/2 | 21 · 6 · – | như trên |
| lo5 | Pedestrian | 2 · 2 · 2/2 | 6 · 3 · 0/1 | 2 · 2 · – | như trên |
| lo6 | Car | 32 · 29 · 5/6 | 51 · 32 · 1/3 | 45 · 32 · 2/3 | như trên |
| lo6 | Cyclist | 9 · 9 · 3/3 | 31 · 25 · 2/2 | 19 · 6 · 1/1 | như trên |
| lo6 | Pedestrian | 0 · 0 · – | 3 · 2 · – | 2 · 2 · – | như trên |
| **6 lô** | **Car** | 166 · 69 · 16/27 | 253 · 104 · 5/11 | 307 · 123 · 12/18 | như trên |
| **6 lô** | **Cyclist** | 38 · 26 · 8/10 | 137 · 77 · 14/16 | 100 · 31 · 5/6 | như trên |
| **6 lô** | **Pedestrian** | 6 · 3 · 2/3 | 22 · 8 · 0/2 | 21 · 13 · 0/1 | như trên |

**Cách đọc bảng:**
- **Số box đã xem bị chọn lệch.** Các box mở khi chẩn đoán được chọn vì nghi có lỗi, nên tỉ lệ lỗi trong bảng cao hơn thực tế. Muốn ước lượng không lệch thì chỉ dùng QC: 37/60 box có lỗi.
- **Lỗi E6 không phụ thuộc khoảng cách.** Tỉ lệ box ma trong QC là 7/18 box ở < 15 m, 8/18 ở 15–30 m và 10/24 ở 30–50 m.
- **Lỗi phụ thuộc class.** Trong QC, box ma chiếm 11/15 Cyclist, 13/40 Car và 0/4 Pedestrian.
- **Cờ E2 ở lo6 cao vì lỗi cả lô.** Trước khi sửa, lo6 có 29/32 Car < 15 m bị cờ, nhiều hơn hẳn 5 lô kia. Lỗi này đã sửa bằng dz.
- **Box ma theo loại vật (QC):** 14/25 là cây, bụi hoặc cỏ; 5 là rào, biển báo, cột hoặc tủ điện; 2 trùng xe bên cạnh; 2 nằm trên chính xe thu dữ liệu; 2 không có vật.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 · L-XY | cảm biến | Car, Cyclist, Pedestrian cùng lệch một vector (−0,35; +0,35) m theo trục bản đồ, ở mọi khoảng cách. Một độ lệch cứng chung cho mọi class giống ngoại tham số lidar bị lệch, không giống lỗi của mạng (lỗi của mạng thường khác nhau theo class). Chỉ lo1 bị, 5 lô kia dịch tốt nhất ≈ 0 |
| lo3 · L-YAW Cyclist | quy trình | Chỉ Cyclist, chỉ lo3. Cả 38 box lật 180° thì tỉ lệ ngược xe ego về 0,706, đúng bằng trung vị 5 lô. Đây là phép biến đổi góc theo class ở bước xuất hoặc chuyển đổi nhãn. Nếu do model thì 5 lô kia cũng sẽ bị |
| lo4 · L-SIZE Car | quy trình | Chỉ Car, chỉ lo4, cả 3 chiều co cùng một hệ số ≈ 0,86 (0,877/0,855/0,852), còn đáy vẫn khớp mặt đất. Đây là phép nhân kích thước ở bước xuất. Model thật không co đều cả 3 chiều như vậy |
| lo6 · L-Z | cảm biến | Mọi class cao hơn mặt đất ≈ 0,5 m (Car +0,518, Cyclist +0,555), ở mọi khoảng cách. Giống lệch độ cao lắp lidar hoặc lệch gốc tọa độ z. 5 lô kia +0,08 đến +0,12 m |
| 6 lô · box ma (E6) | model | 25/60 box QC, có ở cả 6 lô. Trên các box có điểm tin cậy, box ma có điểm ≤ 0,60 (trung vị 0,39, n=13), box OK có điểm ≥ 0,82 (trung vị 0,91, n=11). Model nhận cây và rào thành Cyclist hoặc Car (14/25 box ma là cây, bụi hoặc cỏ). Có 31 box nằm cách cảm biến < 2 m, tức trên chính xe thu dữ liệu; mở 3/3 box loại này đều là box ma |
| 6 lô · nhầm class Cyclist/Pedestrian (E4) | model | 14/35 box mở khi chẩn đoán là nhầm class: 10 box "Cyclist" không phải người đạp xe (lo1, lo3, lo6), 2 box "Pedestrian" ở lo5 là vật khác. QC thêm 3 box E4. Đây là lý do cờ L-Z Cyclist ở lo1 sau sửa và cờ Pedestrian ở lo5 là báo nhầm |

## 4. So với Day 24

Nguồn Day 24: repo `K5-L2-DAY24-Nhom044-CuboidChain`, `ket-qua/gold_report.md`, `ket-qua/decision.md` (QC 5), `ket-qua/member_report_v1.md`. Nguồn Day 25: `batch_report.json`, `audit_log.csv`.

| Điểm yếu của nhóm ở Day 24 | Số Day 24 | Lỗi tương ứng của model hôm nay | Giống | Khác |
|---|---|---|---|---|
| **E2 · đáy box lệch mặt đất** | 3/4 lỗi chính trong mẫu QC 5 là E2 (đáy +0,34 m, −0,68 m, −0,72 m); bản v1 còn 5 cờ `R_DAY`; ở L3 vòng 1 một lượt kiểm bỏ lọt 5 E2 và gây thêm 1 | **lo6 · L-Z**: trung vị (đáy − mặt đất) Car +0,518 m, Cyclist +0,555 m, 5 lô kia +0,08 / +0,12 m; 71% Car lo6 có cờ E2 (các lô khác 12–36%) | Cùng mã E2, cùng cách đo (đáy box so với mặt đất quanh box) | Day 24: lẻ tẻ từng box, lệch cả hai chiều (chìm và lơ lửng), do thao tác tay. Day 25: cả lô lệch **một chiều, cùng khoảng ≈ +0,5 m trên mọi class**, do một phép biến đổi chung, sửa được bằng một `--dz` |
| **E1 · ngược đầu** | Bản v1 còn 10 cờ `R_NGUOC_DAU` (L1: 6, L4: 4); ở L3 vòng 1 cả 3 lượt T → K1 → K2 bỏ sót 3 ca ngược đầu, đến vòng 2 mới bắt được | **lo3 · L-YAW**: 2/2 Cyclist thật mở ra quay ngược trên camera (`s03f14` `pp_id` 787, `s03f45` `pp_id` 277); lật 180° cả 38 Cyclist đưa tỉ lệ ngược xe ego 0,294 → 0,706 (= trung vị 5 lô kia). **lo4**: Car `s04f07` `pp_id` 823 sai hướng (lỗi lẻ) | Hướng là lỗi khó thấy nhất: point cloud không cho biết đầu–đuôi, cả người gán lẫn script đều phải xem camera | Day 24 lỗi do người vẽ lật hướng từng box. Day 25 script chỉ có tín hiệu gián tiếp (Cyclist so với Car gần nhất), nên lỗi model phải xác nhận bằng mở box |

Tương ứng phụ:
- **E3 · kích thước** (Day 24: 5 cờ `R_SIZE` ở L4, ví dụ Car rộng 2,44 m). Day 25: **lo4 · L-SIZE**, Car co còn ≈ 0,86 cả 3 chiều, 0% Car nằm trong Bảng 4.3; 2/2 Car mở ra xác nhận sai kích thước.
- **E5 / E6 · thêm, xóa nhầm vật** (Day 24: một lượt kiểm xóa mất Pedestrian thật 333 điểm ở 9,6 m → Rework). Day 25: model sinh box ma có nhiều điểm (`lo3` Car `pp_id` 552 ở 11 m, 152 điểm nhưng là vật thấp; `lo4` Cyclist `pp_id` 863 là cây; T1 có box ma 106–313 điểm). Bài học giống nhau: số điểm LiDAR nhiều không chứng minh vật có thật, phải đối chiếu camera trước khi giữ hoặc xóa.

Ghi thêm: 3/5 box Cyclist mở ở lo3 không phải người đạp xe (`pp_id` 802 xe đạp không người, 439, 957): model gán nhầm class (E4). Đây không phải lỗi cả lô của riêng lo3, mà là lỗi chung của model ở cả 6 lô (xem TK-2).

## 5. Chưa xem

- **Pedestrian, Truck, Bus:** có ít box (Pedestrian 49, Truck 8, Bus 2 trong bán kính 50 m của 6 lô). Mới xem 6 Pedestrian và 1 Truck, chưa xem Bus nào. Không đủ để kết luận lỗi cả lô trên các class này, nên script đặt `MIN_FLAG_N=10` và không cờ chúng.
- **Box ngoài 50 m (32 box):** QC chỉ lấy trong 50 m, nhóm cũng không mở box nào ở ngoài khoảng này.
- **Lỗi thiếu box (E5):** script và QC chỉ xem box đã có, nên nhóm không đếm được vật thật mà model bỏ sót.
- **Cờ che khuất (E8):** script không kiểm. Chỉ biết từ QC: 2/60 box sai (lo4, lo5).
- **Ngưỡng điểm 0,6 cho box ma:** mới kiểm trên 24 box QC có điểm. Lo2 không có box nào có điểm, các lô khác cũng có 40–60% box không có điểm (12/25 box ma không có điểm). Chưa biết lọc theo ngưỡng này có xóa nhầm bao nhiêu vật thật trong 295 box có điểm ≤ 0,6.
- **Cyclist ở lo3 sau khi lật:** QC thấy 1 Cyclist thật bị ngược hướng (pp_id 715, 46 m). Trước khi lật, 2/2 Cyclist mở ra quay ngược; sau khi lật, pp_id 861 đúng hướng. Như vậy 3/4 box nhất quán với phép lật. Nhóm chưa xem thêm vì đã gần hết ngân sách mở box (35/40).
- **E1 ở box Car sát xe:** có 3 box ở 3,0–5,0 m (lo1, lo4, lo5). Nhóm chưa mở hết các Car trong bán kính 5 m để đếm tỉ lệ.
