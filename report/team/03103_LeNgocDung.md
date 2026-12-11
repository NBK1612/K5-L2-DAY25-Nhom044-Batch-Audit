# Báo cáo cá nhân · 03103 · Lê Ngọc Dũng · P5

Nhóm Nhom044 · Day 25 · vai trò trong [TEAM.md](../../TEAM.md)

## Phần việc

- **Bước cuối (T7–T8, sau `lock-d25`):** dựng `ket-qua/present.pdf` (5 slide) từ `audit_log.csv`, `script_note.md`, `decision.md` và `qc.csv`; ghi "điều tôi bỏ sót" ở slide 4.
- **Báo cáo:** viết `report/team/group_report.md`, gom báo cáo cá nhân, chuẩn bị câu trả lời phản biện, chạy `labkit --checkpoint submit` và tag `submit-d25`.
- **`verdict_revised.json`:** không cần, vì nhóm không đổi quyết định sau khóa bài.
- Không phụ trách lô ở T4 (bảng xoay vòng chỉ chia cho P1–P4). Tôi đọc lại kết quả các vòng khi làm slide.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Sửa pre-label rẻ hơn vẽ mới | `s05f12`: tiết kiệm 17,4/29 công (60%) (`prelabel_report.md`) | Đưa số này vào slide 2 |
| Lô của tôi ở vòng 1 | Không phụ trách lô; đọc lại `script_note.md` khi làm slide 3 | Script cờ mạnh 3 lô (lo1, lo4, lo6) và cờ yếu 3 lô (lo2, lo3, lo5) | — |
| Lô của tôi ở vòng 2 | Không phụ trách lô; đọc lại `audit_log.csv` khi làm slide 2 | 23 box mở ở vòng 2, nhiều nhất ở lo3 (6) và lo6 (5), vì box lệch nhất hay là vật nhầm class | — |
| Lô của tôi ở vòng 3 | Không phụ trách lô; đọc lại `batch_report_sau_sua.json` | Hết cờ ở lo3, lo4, lo6, hết L-XY ở lo1; 12 box mở ở vòng 3 | — |
| Một cảnh báo của script mà tôi cho là nhầm | lo3 · L-YAW: lúc đầu tôi nghĩ là nhầm, hóa ra đúng | `script_note.md` xếp cờ này mức tin thấp vì vượt ngưỡng sát nút (0,41 so với 0,40). Nhưng 2/2 Cyclist thật P3 mở ở vòng 2 đều quay ngược, và lật xong tỉ lệ ngược xe ego khớp trung vị 5 lô (0,706) | Đưa lên slide 3: mức tin của script đoán đúng 5/6 cờ, sai ở lo3 |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo4 `s04f07` p22, Car, pp_id 823 (`audit_log.csv` dòng 3) | P3 mở box này ở vòng 2 để xác nhận L-SIZE; đã sửa kích thước bằng ×1,17 nên tôi tưởng là xong. Nhưng ghi chú cho thấy box còn sai hướng (E1), phép co giãn không sửa được | P3 đã đưa box này vào TK-4 cùng các Car ngược hướng khác |

Một điều tôi vẫn còn phân vân sau khi tự đối chiếu:
- **Hai lỗi chung của model (box ma 25/60, nhầm class 14/35) còn nguyên trong tệp cuối của cả 6 lô.** Theo luật thì lô vẫn Release và lỗi được ghi phiếu, nhưng người dùng nhãn sau này vẫn phải xóa gần 40% box. Tôi chưa chắc Coach có coi đây là "lỗi lẻ mà model nào cũng có" hay không.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào?**

   Có ba mức cần phân biệt:
   - **Lỗi cả lô:** chỉ một lô lệch theo cùng một kiểu trên cả class, sửa bằng một phép biến đổi.
   - **Lỗi của model:** có ở mọi lô, không làm lô hỏng.
   - **Lỗi một box:** một box lẻ.

   Ví dụ **L-Z ở lo6**: 71% Car lo6 có cờ E2 (đáy lệch mặt đất > 0,3 m), các lô khác 12–36%; trung vị đáy − mặt đất Car +0,518 m so với +0,079 m. Đó là lỗi cả lô.

   Box ma thì khác: QC thấy 25/60 box, có ở cả 6 lô (từ 2/10 đến 7/11), nên là lỗi của model chứ không phải lỗi cả lô của lô nào.

   Người khác kiểm lại được bằng `flags.csv`, đếm cờ E2 của Car theo lô, và `qc.csv`, đếm mã E6 theo lô.

2. **Sau một phép sửa, bằng chứng nào cho tôi giữ hay hoàn tác?**

   Giữ khi chỉ số lỗi về mức của các lô khác và không chỉ số nào khác xấu đi. Muốn biết phép sửa có gây hại không thì phải xem cả các chỉ số không nhắm tới.

   Ví dụ **lo4, ×1,17 cho Car, giữ đáy**:
   - tỉ lệ Car trong Bảng 4.3 đổi từ 0,00 thành 0,61 (các lô khác 0,57);
   - đáy − mặt đất gần như không đổi (+0,091 → +0,094), nhờ giữ đáy;
   - cờ L-XY sát ngưỡng trước đó (dịch −0,30; −0,12) cũng mất, dịch còn (0,00; 0,00). Box nhỏ trước kia nằm lọt nhiều vị trí trong xe, nên mới sinh ra cờ L-XY giả.

   Để xác minh trên box khác, P4 mở Car 626 và 447 trên task 101 ở vòng 3: cả hai ôm vừa xe. Nếu đáy bị đẩy lên khỏi mặt đất, hoặc Car vượt Bảng 4.3 ở phía trên, thì nên hoàn tác.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?**

   Nhóm chọn **Hold** vì mẫu dưới 8 box quá nhỏ để Release. Ghi trong `ket-qua/diagnosis.json` của lô đó: `qc_shortfall` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa") và `root_cause`, vì thiếu nguyên nhân gốc thì lô Hold chỉ được nửa điểm. Quyết định và số box ghi vào `decision.md`. Lệnh rút mẫu lấy hết 7 box và bù từ lô khác cho đủ 60. Giữ Hold đến `submit-d25`.
