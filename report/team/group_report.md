# Báo cáo nhóm · Day 25

- **Mã nhóm:** Nhom044, lớp K5-L2. Seed QC là `Nhom044`. Task CVAT gốc 93–98, task đã sửa 99–102.
- **Phân công:** xem [TEAM.md](../../TEAM.md). P1 phụ trách script, P2 hướng dẫn và kế hoạch, P3 nhật ký và báo cáo lỗi model, P4 QC và quyết định, P5 phần cuối (slide, báo cáo, nộp bài).
- **Chia lô ở T4 (bảng 4 người trong `TEAM.md`):**
  - Vòng 1 đọc báo cáo script: P1 lo1, lo2; P2 lo3, lo4; P3 lo5; P4 lo6.
  - Vòng 2 mở box và sửa: P1 lo6 (sửa dz); P2 lo1, lo2 (sửa lo1); P3 lo3, lo4 (sửa cả hai); P4 lo5.
  - Vòng 3 xác minh sau sửa: P1 lo5; P2 lo6; P3 lo1, lo2; P4 lo3, lo4.
- **Mốc:** `audit_plan.md` push lúc 12:02. Bài khóa với tag `lock-d25` lúc 16:49.
- **Công cụ AI:** Claude Code trên máy chung hỗ trợ viết script và soạn tài liệu, chỉ dùng số liệu nhãn và văn bản, không đưa ảnh hay dữ liệu VF. Mọi kết luận khi mở box và QC đều do thành viên xem trực tiếp trên CVAT. Box mở ở T4 do người phụ trách lô theo bảng xoay vòng trong `TEAM.md` xem; Người xem đúng theo bảng xoay vòng: P1 dòng 14–16, 23–24; P2 dòng 11–13, 17–19, 33–34; P3 dòng 2–10, 25–28, 35–36; P4 dòng 20–22, 29–32 (xem mục "điều nhóm bỏ sót"). QC ghi đúng người chấm ở cột `reviewer` của `qc.csv`.

## Bảng 6 lô

| Lô | Chẩn đoán ban đầu (script) | Sau khi mở box | Phép sửa giữ lại | Số đo sau sửa | QC (60 box) | Quyết định |
|---|---|---|---|---|---|---|
| lo1 | L-XY, mức tin cao | Xác nhận: 650, 293 lệch cùng vector | dx −0,35, dy +0,35, cả 220 box | Lọt box Car 0,73 -> 1,00, Cyclist 0,58 -> 1,00; hết cờ L-XY | 9 box: 2 OK, E6 5 | Release |
| lo2 | L-SIZE Cyclist, mức tin thấp | Báo nhầm: 3/3 Cyclist ôm vừa | Không sửa | — | 10 box: 5 OK, E6 4 | Release |
| lo3 | L-YAW Cyclist, mức tin thấp (sát ngưỡng) | Xác nhận: 2/2 Cyclist thật quay ngược | dyaw π, 38 Cyclist | Ngược Car gần nhất 0,41 -> 0,18; ngược xe ego 0,29 -> 0,71; hết cờ | 10 box: 5 OK, E6 2, E1 1 | Release |
| lo4 | L-SIZE Car, mức tin cao | Xác nhận: 949, 823 nhỏ hơn xe | ×1,17 cả 3 chiều, giữ đáy, 135 Car | Trong Bảng 4.3 0,00 -> 0,61; E3 Car 48 -> 1; hết cờ | 9 box: 3 OK, E6 4 | Release |
| lo5 | L-Z, L-SIZE Pedestrian, mức tin thấp | Báo nhầm: 2/2 Pedestrian lệch nhất không phải người | Không sửa | — | 11 box: 5 OK, E6 3 | Release |
| lo6 | L-Z, mức tin cao | Xác nhận: 527, 185 lơ lửng | dz −0,48, cả 192 box | Đáy − mặt đất Car +0,518 -> +0,038; E2 Car 71% -> 30%; hết cờ | 11 box: 3 OK, E6 7 | Release |

**Không làm theo gợi ý Rework của `qc_sample.py summary`.** Lệnh gợi ý Rework cho lo1, lo2, lo4, lo6 vì box ma (E6) chiếm hơn 30% mẫu QC của lô. Nhóm vẫn chọn Release:
- Box ma có ở cả 6 lô (25/60 box), kể cả hai lô không sửa. Đây là lỗi của model, nên lô vẫn Release và lỗi được ghi vào phiếu lỗi.
- Phép sửa của nhóm không thêm box nào.

Lý do đầy đủ ở [`decision.md`](../../ket-qua/decision.md).

## Dẫn chứng

| Chặng | Tệp |
|---|---|
| T1: pre-label tiết kiệm 60% công | [`prelabel_report.md`](../../ket-qua/prelabel_report.md) |
| T2: kế hoạch và ngưỡng, khóa trước khi chạy dữ liệu | [`audit_plan.md`](../../ket-qua/audit_plan.md) |
| T3: script và cờ | [`src/batch_checks.py`](../../src/batch_checks.py), [`batch_report.json`](../../ket-qua/batch_report.json), [`flags.csv`](../../ket-qua/flags.csv), [`script_note.md`](../../ket-qua/script_note.md) |
| T4: mở box (35/40) và sửa | [`audit_log.csv`](../../ket-qua/audit_log.csv), [`fix_log.csv`](../../ket-qua/fix_log.csv), `lo1/lo3/lo4/lo6_fixed.json`, [`batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json) |
| T5: báo cáo lỗi model | [`model_defect_report.md`](../../ket-qua/model_defect_report.md), phiếu [TK-1](../../ket-qua/tickets/TK-1.md) (box ma), [TK-2](../../ket-qua/tickets/TK-2.md) (nhầm class), [TK-3](../../ket-qua/tickets/TK-3.md) (box trên xe thu dữ liệu), [TK-4](../../ket-qua/tickets/TK-4.md) (Car gần xe ngược hướng) |
| T6: QC và quyết định | [`qc.csv`](../../ket-qua/qc.csv), [`decision.md`](../../ket-qua/decision.md), [`diagnosis.json`](../../ket-qua/diagnosis.json) |
| T8: slide | [`present.pdf`](../../ket-qua/present.pdf) |

## Kết luận sau phản biện và điều nhóm bỏ sót

**Nhóm tự thấy trước khi Coach công bố đáp án:**
- QC thấy 1 Cyclist ở lo3 ngược hướng sau khi lật (pp_id 715, 46 m). Tính cả box này, 3/4 Cyclist thật đã xem khớp với phép lật; nhóm chưa xem thêm.
- Box ma (25/60) và box trên xe thu dữ liệu (31 box < 2 m) còn nguyên trong tệp cuối. Ngưỡng điểm 0,6 mới kiểm trên 24 box; 12/25 box ma không có điểm.
- **Lỗi ghi nhật ký:** cột reviewer trong `audit_log.csv` và cột `rechecked` trong `fix_log.csv` ghi P3 cho mọi dòng, vì đã ghi mã người nhập kết quả thay vì người xem, trái với `TEAM.md` ("dùng đúng mã này trong mọi nhật ký"). Hai tệp đã khóa ở `lock-d25` nên nhóm không sửa. Người xem đúng: P1 dòng 14–16, 23–24; P2 dòng 11–13, 17–19, 33–34; P3 dòng 2–10, 25–28, 35–36; P4 dòng 20–22, 29–32.
- Chưa kiểm lỗi thiếu box (E5), box ngoài 50 m, các class Pedestrian, Truck, Bus và tỉ lệ E1 của Car gần xe.

**So với đáp án của Coach (T7):** <P5 điền: lô nào đúng hoặc sai, sai chỗ nào>

**Sau phản biện (T8):** <P5 điền: giữ hay đổi quyết định, kèm số liệu. Nếu đổi thì ghi vào `ket-qua/verdict_revised.json`>
