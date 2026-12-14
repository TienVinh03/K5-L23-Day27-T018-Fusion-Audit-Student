# Báo cáo nhóm · Day27 · T018

## 1. Thông tin nhóm

- Nhóm T018, lớp L23 theo repo. Nhánh A. Danh sách5 thành viên/MSSV và phân công trong TEAM.md.
- Bản bàn giao practice 01–04 dùng dữ liệu coach cấp. Thành viên nhận đúng tệp theo report/ban-giao.md, kiểm lại và tự commit. Thành viên còn chờ xác nhận nội dung.
- Coach được người dùng xác nhận cho dùng CVAT hiện có 2.74.1. Khả năng hiển thị thực tế và cách đối chiếu bổ sung được ghi trong check_report.md.

## 2. Ngưỡng và kết quả practice

- 4 sequence,80 frame,41 track. Ngưỡng giữ giá trị mặc định và bổ sung căn cứ41 track, calib_deg0.5 không đổi. Bản ngưỡng chưa khóa, hash ở ket-qua/lock_record.md.
- Có 8 cờ:01=2,02=0,03=4,04=2. xác nhận8/8,0 sai trong mẫu. Hai cờ tốc độ thuộc cùng một ID swap, nên có 7 sự kiện riêng. Precision theo luật là 1/1, riêng implied_speed2/2; không suy recall hay độ chính xác toàn lô.
- Quỹ đã dùng23/30, còn 7. Từng sequence 5/3/10/5, không track nào quá3. Nhật ký và nguồn nhận xét theo chủ task có trong audit_log.csv, review_plan.csv, evidence_map.csv và budget_report.md.
- T1: đã quan sát sequence 01/frame 0, cuboid ôm các cụm điểm; ảnh3 camera chỉ là context. Hình chiếu script hỗ trợ phân biệt calibration và đồng bộ, không trình bày thành overlay native của CVAT.
- Cam03/01: pooled xe đỗ/chạy1.371/2.889 px trước8 và 18.707/20.528 px từ 8–19, xác nhận calibration SNS.
- Cam05/03: pooled xe đỗ/chạy2.078/9.586 px, frame 0 cặp track 1/7=3.86/18.36 px, xác nhận đồng bộ SNS ở khoảng cờ 0–9. Đoạn10–19 còn cần kiểm riêng.
- Chi tiết7 họ cờ phát ra, phương pháp/giới hạn và số px: ket-qua/check_report.md. Chưa tìm cờ sai, slide2 ghi đúng tình trạng này.

## 3. Sequence kiểm tra05

**Đã nhận ZIP holdout, chưa đọc nội dung/chạy05; chờ khóa tag.** Chưa có tag lock-d27 do người dùng giữ việc commit cho thành viên. Không tạo flags_holdout.csv rỗng hoặc bịa kết quả.

Vinh nhận đủ commit T1–T3 và push tag; sau khi coach phát05, Mạnh chạy đúng 1 lần với ngưỡng trùng bản tag, ghi bằng chứng rồi checkpoint holdout. Nhóm dùng tối đa7 lượt còn lại để xác nhận. Sau đó cập nhật QC/decision, mục này và slide4. Hiện phần05 của QC là Hold/chua_kiem.

## 4. Quyết định và điều kiện

- Seq 01: Rework track 3 frame 10–19 (LBL), cam03 frame 8–19 (SNS).
- Seq 02: Release3 camera theo phép đo20 frame và mẫu 3 ảnh/frame 0, cùng giới hạn lấy mẫu/ghép detection.
- Seq 03: Rework yaw track 2 frame 6–9 và ID4/6 tại 11–12 (LBL), cam05 frame 0–9 (SNS). Hold cam05 frame 10–19 đến khi kiểm timestamp và chạy lại sau sửa.
- Seq 04: Rework kích thước track 5 frame 0–19 và ghost track 90 frame 4–11 (LBL).
- Seq 05: Hold cả 3 camera/chua_kiem đến khi khóa tag, nhận dữ liệu và chạy thật.

qc6.csv có 15 dòng. Cờ 3D dùng chung lặp trong các camera nhận cùng bộ nhãn, không cộng số cờ qua camera để suy tổng lỗi. Mọi Hold/Rework có điều kiện trong ket-qua/decision.md; không sửa cuboid đúng để bù calibration/sync.

## 5. Đóng góp và hồ sơ

| Người nhận | Phần bàn giao |
| --- | --- |
| Khởi P1 | thresholds, check_report, bảng residual và căn cứ ngưỡng |
| Mạnh P2 | 4 health,4 flags, chẩn đoán track, CLI import và kiểm lại41 track/809 keyframe; holdout chờ |
| Dũng P3 | audit23 lượt, kế hoạch đã cập nhật, quỹ7 lượt còn lại, map cờ–bằng chứng |
| Nam P4 | QC15 dòng,7 sự kiện lỗi và quyết định theo đơn vị nhỏ nhất, điều kiện mở lại |
| Vinh P5 | TEAM/T1, báo cáo này,5 slide PDF, hướng dẫn nhận file và khóa tag |

5 báo cáo cá nhân có đủ câu trả lời Exit ticket ở report/team/<MSSV>_<HoTen>.md. Đây là bản bàn giao, email chưa được cung cấp và từng người còn phải kiểm/xác nhận đóng góp của mình. Chưa ghi nhận trình bày T6 hoặc nộp LMS. Không triển khai phần cộng điểm CVAT/B/C.

Bản PDF hiện là bản practice chờ holdout; chưa phải hồ sơ nộp hoàn tất. Checkpoint flags qua cấu trúc, submit còn thiếu kết quả05 thật. Chưa commit/tag/push/nộp LMS.
