# Báo cáo cá nhân - Hoàng Quốc Mạnh - 2A202603219

## 1. Thông tin thành viên

- Họ tên: Hoàng Quốc Mạnh
- MSSV: 2A202603219
- Email: hoangquocmanh2004@gmail.com
- Bí danh/vai trò: P2, Người chạy lệnh.
- Trạng thái: bản bàn giao theo TEAM.md. Thành viên cần đọc, kiểm lại và xác nhận nội dung trước commit.

## 2. Phần việc và căn cứ

- Ngưỡng dùng trong phần bàn giao: v_max_car_ms=50;39/41 track có max step≤14.067 m/s, track 4/6 của 03≈84 m/s.
- Cờ dùng làm ví dụ để thành viên kiểm lại: implied_speed, sequence 03/track 4/bước11–12/cam01, đúng: ID4/6 đổi cụm điểm và bộ kích thước, LBL.
- Điều chỉnh có căn cứ trong bản phân tích: Health median0.554/0.452 m/s không đủ loại lỗi ID; cần max step84.458/84.444 m/s. Import chuyển sang CLI và kiểm lại đủ keyframe.
- Dấu hiệu phân biệt calibration/sync: calibration làm cả xe đỗ/chạy cùng lệch, như01/cam03 từ 8 có 18.707/20.528 px; sync giữ xe đỗ gần khớp, xe chạy lệch hơn, như03/cam05 có 2.078/9.586 px. So cùng camera/cửa sổ và nêu số mẫu, không chỉ nhìn một box.

## 3. Bằng chứng và việc còn lại

- Tệp nhận bàn giao: track_health_01..04.csv; flags_01..04.csv; track_diagnostics.csv; phan_tich_so_lieu.py; import_cvat.py; visualize_projection.py; cvat_tasks.csv; run_record.md.
- Nhật ký/map bằng chứng: R15/R16 do P3 quan sát, P2 nhận kết quả để đối chiếu flags; seq 02 R06–R08; xem ket-qua/evidence_map.csv để nối dòng cờ.
- reviewer Pn chỉ người phụ trách kiểm tra và xác nhận theo phân công. Hai cờ camera dùng CVAT context kết hợp hình chiếu geometry của đề, không có overlay native trên CVAT 2.74.1.
- Holdout05 đã chạy1 lần sau tag lock-d27/ad65840:3 cờ/2 sự kiện, xác nhận3/3 trong7 lượt; quỹ cuối30/30. Chưa ghi nhận trình bày T6 hay nộp LMS.

## 4. Exit ticket (bản trả lời để thành viên kiểm lại)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian ảnh–LiDAR vì sai lệch phụ thuộc chuyển động. SNS hoặc PRC. Kiểm cùng camera/cửa sổ trên nhiều xe và timestamp; một dấu hiệu đơn lẻ chưa loại mọi lỗi ghép detection.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Giữ05 làm kiểm tra ngoài tập dùng chọn ngưỡng, tránh sửa tham số theo kết quả kiểm tra. Tag công bố đúng commit cho phép coach kiểm lại bộ luật/ngưỡng đã có trước lần chạy. Chạy05 đúng 1 lần, không dựng lại bằng chứng khóa sau khi đã xem kết quả.
3. **implied_speed báo80 m/s ở xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt.**
   - Có thể ID chuyển sang xe khác hoặc timestamp/đơn vị thời gian sai làm dt quá nhỏ. Mở frame bị báo để đối chiếu ID với frame trước đã có, xem box bám cùng xe/cụm điểm hay nhảy sang vật khác; đọc timestamp không tốn lượt ảnh. Nếu chưa có frame trước, một ảnh đơn lẻ không đủ kết luận continuity. Hai cờ track 4/6 của 03 đã được xác nhận cùng một ID swap bằng cặp frame 11/12.
