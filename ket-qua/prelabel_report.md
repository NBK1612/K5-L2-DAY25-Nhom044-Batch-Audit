# Pre-label có tiết kiệm công không · Nhóm Nhom044

Frame Day 24 đã đo: `s05f12` · bản CSV sau khi sửa: `local/t1_final.csv` · bản chuẩn Day 24 v1: `local/day24_v1.csv` (từ `r2_L5_T.csv`) · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s05f12`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 33 | 1 | 0 | 0 | 0,5 |
| pre-label → Day 24 v1 | 20 | 2 | 12 | 7 | 11,6 |
| bản bạn sửa → Day 24 v1 | 21 | 1 | 12 | 7 | 11,1 |

Vẽ mới toàn bộ tốn 1 × 29 = 29,0 (theo chuẩn Day 24 v1). Sửa pre-label cả frame so với Day 24 v1 tiết kiệm được **17,4 công (60,0%)**. Riêng trên **10 box đầu (`pp_id` 0–9)** xử lý trong CVAT (Task #46 / Job #60): giữ 9 box (`pp_id` 0–8), sửa 1 box (`pp_id=9` / `p10` hạ đáy từ `-1,36 m` xuống `-1,70 m` với `z=-0,823`, `h=1,75`), tốn **0,5 công** (tiết kiệm **95,0%** so với vẽ mới 10 box); sau khi sửa `p10`, phần công còn lệch so với Day 24 v1 giảm từ `11,6` xuống `11,1` (chủ yếu còn 12 box ma ở `pp_id >= 14`, 1 box `p19` cần sửa và 7 vật model bỏ sót gồm 5 Cyclist, 1 Truck, 1 Car).

Một lỗi `checks.py` bắt được: `E2` (lệch đáy mặt đất `R_DAY`) ở `p10` (`pp_id=9`, Car 11,7 m — cần sửa kích thước/độ cao) và `p15, p16, p19, p20, p22`, cùng `E1` (`R_NGUOC_DAU`) ở `p22, p23` (tổng 8 cờ trên 34 box). · Một lỗi nó bỏ sót: `E5` (7 vật có thật bị model bỏ sót, gồm 5 Cyclist, 1 Truck, 1 Car) và các box ma `E6` có nhiều điểm LiDAR (`p21, p24, p25, p26` có 106–313 điểm, score 0,61–0,65 nên không dính ngưỡng < 5 điểm).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s05f12 | p3 (`pp_id=2`) | Car | 0,94 | Gần (10,6 m), 1511 điểm LiDAR, không dính cờ `checks.py`, khớp Day 24 v1 (`KEEP`). |
| s05f12 | p1 (`pp_id=0`) | Car | 0,97 | Score cao nhất frame, 16,1 m, 592 điểm, khớp hình khối xe rõ và giữ nguyên ở Day 24 v1. |
| s05f12 | p4 (`pp_id=3`) | Car | 0,94 | Khoảng cách gần (15,6 m), 793 điểm, đáy và kích thước nằm chuẩn Bảng 4.3, giữ nguyên ở v1. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s05f12 | p10 (`pp_id=9`) | Car | 0,87 | Tuy gần (11,7 m) và score cao nhưng bị `checks.py` cắm cờ `E2/R_DAY` (đáy lệch mặt đất > 0,3 m), phải sửa chiều cao/tâm ở v1 (`dlwh=0,31 m`). |
| s05f12 | p22 (`pp_id=21`) | Car | 0,62 | Score thấp (0,62), dính đồng thời 2 cờ `E2/R_DAY` và `E1/R_NGUOC_DAU`, là box ma phải xóa ở v1. |
| s05f12 | p25 (`pp_id=24`) | Car | 0,61 | Score thấp (0,61) ở 18,3 m, tuy có 313 điểm nên thoát `checks.py` nhưng là box ma (xóa ở v1). |

Tôi tin model ở class `Car` cự ly gần (< 20 m) có `pp_score >= 0,90` và điểm LiDAR dày vì nhóm box `p1–p4` đều khớp chuẩn không cần sửa; nhưng không tin các box có `pp_score < 0,70` (rất nhiều box ma như `p20–p26`) hoặc class nhỏ/bị che như `Cyclist`, `Truck` (bị bỏ sót 7 vật trên frame `s05f12`).
