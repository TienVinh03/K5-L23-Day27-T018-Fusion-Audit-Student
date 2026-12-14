# Báo cáo cá nhân - Vũ Tiến Vinh - 2A202603269

## 1. Thông tin thành viên

- Họ tên: Vũ Tiến Vinh
- MSSV: 2A202603269
- Email: vinhtbtb01@gmail.com
- Bí danh/vai trò: P5, Leader, điều phối.
- Trạng thái: bản bàn giao theo TEAM.md. Thành viên cần đọc, kiểm lại và xác nhận nội dung trước commit.

## 2. Phần việc và căn cứ

- Ngưỡng dùng trong phần bàn giao: calib_min_frames=3; cam03/01 vượt 0.5° trong 12 frame 8–19; calib_deg0.5 giữ nguyên.
- Cờ dùng làm ví dụ để thành viên kiểm lại: calib_step, sequence 01/cam03/frame 8–19, đúng: xe đỗ/chạy cùng lệch sau8 trong khi cuboid ôm LiDAR, SNS.
- Điều chỉnh có căn cứ trong bản phân tích: Checkpoint flags qua cấu trúc khi log còn trống không nghĩa là đã xác nhận nội dung; chỉ chốt bản practice sau23 lượt và 8 cờ có bằng chứng.
- Dấu hiệu phân biệt calibration/sync: calibration làm cả xe đỗ/chạy cùng lệch, như01/cam03 từ 8 có 18.707/20.528 px; sync giữ xe đỗ gần khớp, xe chạy lệch hơn, như03/cam05 có 2.078/9.586 px. So cùng camera/cửa sổ và nêu số mẫu, không chỉ nhìn một box.

## 3. Bằng chứng và việc còn lại

- Tệp nhận bàn giao: TEAM.md; group_report.md; present.pdf; present_notes.md; tao_slide.py; lock_record.md; report/ban-giao.md.
- Nhật ký/map bằng chứng: R01–R03 từ phần P1; P5 tích hợp và phải kiểm lại trước khóa tag; xem ket-qua/evidence_map.csv để nối dòng cờ.
- reviewer Pn chỉ người phụ trách kiểm tra và xác nhận theo phân công. Hai cờ camera dùng CVAT context kết hợp hình chiếu geometry của đề, không có overlay native trên CVAT 2.74.1.
- Holdout05 đã chạy1 lần sau tag lock-d27/ad65840:3 cờ/2 sự kiện, xác nhận3/3 trong7 lượt; quỹ cuối30/30. Chưa ghi nhận trình bày T6 hay nộp LMS.

## 4. Exit ticket (bản trả lời để thành viên kiểm lại)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian ảnh–LiDAR vì sai lệch phụ thuộc chuyển động. SNS hoặc PRC. Kiểm cùng camera/cửa sổ trên nhiều xe và timestamp; một dấu hiệu đơn lẻ chưa loại mọi lỗi ghép detection.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Giữ05 làm kiểm tra ngoài tập dùng chọn ngưỡng, tránh sửa tham số theo kết quả kiểm tra. Tag công bố đúng commit cho phép coach kiểm lại bộ luật/ngưỡng đã có trước lần chạy. Chạy05 đúng 1 lần, không dựng lại bằng chứng khóa sau khi đã xem kết quả.
3. **implied_speed báo80 m/s ở xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt.**
   - Có thể ID chuyển sang xe khác hoặc timestamp/đơn vị thời gian sai làm dt quá nhỏ. Mở frame bị báo để đối chiếu ID với frame trước đã có, xem box bám cùng xe/cụm điểm hay nhảy sang vật khác; đọc timestamp không tốn lượt ảnh. Nếu chưa có frame trước, một ảnh đơn lẻ không đủ kết luận continuity. Hai cờ track 4/6 của 03 đã được xác nhận cùng một ID swap bằng cặp frame 11/12.

## 5. Tích hợp cuối của P5

Đã nhận commit của P1–P4, đối chiếu và giữ các cập nhật cá nhân. Commit practicead65840, push main và taglock-d27 trước holdout. Tích hợp3 cờ05 đã xác nhận, chốt30/30 lượt, QC15 dòng và PDF5 slide. Ngưỡng giữ nguyên SHA256 trong lock_record.md. Nộp LMS và trình bày T6 còn do thành viên thực hiện; không thay lịch sử Git bằng ghi nhận báo cáo.
