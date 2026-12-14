# Báo cáo cá nhân - Nguyễn Mạnh Dũng - 2A202603197

## 1. Thông tin thành viên

- Họ tên: Nguyễn Mạnh Dũng
- MSSV: 2A202603197
- Email: dung28092k3@gmail.com (theo tác giả commit; thành viên đối chiếu).
- Bí danh/vai trò: P3, Trưởng nhật ký.
- Trạng thái: bản bàn giao theo TEAM.md. Thành viên cần đọc, kiểm lại và xác nhận nội dung trước commit.

## 2. Phần việc và căn cứ

- Ngưỡng dùng trong phần bàn giao: no_support_frames=3; track 90/04 có 8 frame liên tiếp0 điểm,40 track khác không có frame dưới 10 điểm.
- Cờ dùng làm ví dụ để thành viên kiểm lại: moving_only, sequence 03/frame 0–9/cam05, đúng: frame 0 xe đỗ track 1=3.86 px, chạy track 7=18.36 px, SNS.
- Điều chỉnh có căn cứ trong bản phân tích: Kế hoạch19 lượt tăng thành23 vì4 ảnh context tự hiện khi mở job; ghi đầy đủ, giảm quỹ holdout còn 7.
- Dấu hiệu phân biệt calibration/sync: calibration làm cả xe đỗ/chạy cùng lệch, như01/cam03 từ 8 có 18.707/20.528 px; sync giữ xe đỗ gần khớp, xe chạy lệch hơn, như03/cam05 có 2.078/9.586 px. So cùng camera/cửa sổ và nêu số mẫu, không chỉ nhìn một box.

## 3. Bằng chứng và việc còn lại

- Tệp nhận bàn giao: audit_log.csv; review_plan.csv; evidence_map.csv; budget_report.md.
- Nhật ký/map bằng chứng: R09–R16 và R20/R21; nhận tổng nhật ký23 lượt; xem ket-qua/evidence_map.csv để nối dòng cờ.
- reviewer Pn chỉ người phụ trách kiểm tra và xác nhận theo phân công. Hai cờ camera dùng CVAT context kết hợp hình chiếu geometry của đề, không có overlay native trên CVAT 2.74.1.
- Holdout05 đã chạy1 lần sau tag lock-d27/ad65840:3 cờ/2 sự kiện, xác nhận3/3 trong7 lượt; quỹ cuối30/30. Chưa ghi nhận trình bày T6 hay nộp LMS.

## 4. Exit ticket (bản trả lời để thành viên kiểm lại)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian ảnh–LiDAR vì sai lệch phụ thuộc chuyển động. SNS hoặc PRC. Kiểm cùng camera/cửa sổ trên nhiều xe và timestamp; một dấu hiệu đơn lẻ chưa loại mọi lỗi ghép detection.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Giữ05 làm kiểm tra ngoài tập dùng chọn ngưỡng, tránh sửa tham số theo kết quả kiểm tra. Tag công bố đúng commit cho phép coach kiểm lại bộ luật/ngưỡng đã có trước lần chạy. Chạy05 đúng 1 lần, không dựng lại bằng chứng khóa sau khi đã xem kết quả.
3. **implied_speed báo80 m/s ở xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt.**
   - Có thể ID chuyển sang xe khác hoặc timestamp/đơn vị thời gian sai làm dt quá nhỏ. Mở frame bị báo để đối chiếu ID với frame trước đã có, xem box bám cùng xe/cụm điểm hay nhảy sang vật khác; đọc timestamp không tốn lượt ảnh. Nếu chưa có frame trước, một ảnh đơn lẻ không đủ kết luận continuity. Hai cờ track 4/6 của 03 đã được xác nhận cùng một ID swap bằng cặp frame 11/12.
