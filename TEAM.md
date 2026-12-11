# TEAM · Day 25

- Mã nhóm: Nhom044 (task CVAT `D25-NHOM044-lo1` … `lo6`, seed QC `--group Nhom044`)
- Lớp: K5-L2
- Máy chung: máy của P1 (giữ đủ 6 lô trong `data/` và 6 task CVAT 87–92)

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03191 | Nguyễn Bảo Khánh | P1 | Phụ trách script: `batch_checks.py`, `fix_lot.py`, `batch_report*.json`, `script_note.md`; giữ máy chung |
| 03101 | Nguyễn Xuân Anh | P2 | Phụ trách hướng dẫn: `prelabel_report.md`, `audit_plan.md`, mã lỗi, luật quyết định, nguyên nhân gốc, `diagnosis.json`; nhắc giờ, đổi vòng, checkpoint tới `lock-d25` |
| 03201 | Bùi Quang Huy | P3 | Phụ trách nhật ký: `audit_log.csv`, `fix_log.csv`, ngân sách 40 lượt, `model_defect_report.md`, phiếu lỗi |
| 03245 | Nguyễn Sỹ Kiên | P4 | Phụ trách QC: rút mẫu và chấm ≥ 60 box, `qc.csv`, `decision.md` |
| 03103 | Lê Ngọc Dũng | P5 | Bước cuối (T7–T8, sau `lock-d25`): "điều tôi bỏ sót", `present.pdf`, `verdict_revised.json` nếu đổi, `group_report.md`, gom báo cáo cá nhân, tag `submit-d25` |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P2 · Nguyễn Xuân Anh |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P1 · Nguyễn Bảo Khánh |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Bùi Quang Huy |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Nguyễn Sỹ Kiên |
| Thành viên thứ 5: bước cuối T7–T8, slide, báo cáo nhóm, `submit-d25` | P5 · Lê Ngọc Dũng |

**Nhóm dùng bảng 4 người ở trên cho P1–P4 ở T4.** P5 không giữ lô ở T4, chỉ làm bước cuối sau `lock-d25`. Cả 6 task CVAT (87–92) nằm trên máy P1, nên ai làm lô nào thì mở task đó trên máy P1 (ngồi cùng máy, hoặc đăng nhập CVAT của máy P1 qua mạng LAN nếu được).

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
