# Báo cáo cá nhân - Nguyễn Mạnh Dũng - 2A202603197

## 1. Thông tin thành viên

- Họ tên: Nguyễn Mạnh Dũng
- MSSV: 2A202603197
- Email: dung28092k3@gmail.com
- Bí danh/vai trò: P3 — Trưởng nhật ký.
- Trạng thái: Đã chốt nhật ký 30 lượt và liên kết đầy đủ cờ với bằng chứng; ngân sách sử dụng đúng giới hạn.

## 2. Công việc hoàn thành và căn cứ

- Tổng hợp nhận xét theo người phụ trách sequence vào `audit_log.csv`; mỗi lượt có sequence/frame/camera/track, người phụ trách, lý do và phát hiện.
- Quản lý kế hoạch xem và quỹ ảnh: practice dùng 23 lượt, holdout dùng 7; tổng 30 bộ ảnh duy nhất. Theo sequence là 5/3/10/5/7, không vượt 10 lượt/sequence hoặc 3 lượt/(sequence,track).
- Hoàn thiện `evidence_map.csv` nối 11 dòng cờ với 9 sự kiện riêng. Gộp đúng hai cặp cờ ID: track 4/6 của sequence 03 và track 3/8 của sequence 05.
- Điều chỉnh kế hoạch practice từ 19 lên 23 lượt khi 4 ảnh context tự hiện lúc mở job; ghi đủ lượt thực tế và dành đúng 7 lượt cho holdout. Sau R30 không mở thêm ảnh mới.

**Cờ tiêu biểu và căn cứ ngưỡng:** `moving_only`, sequence 03, cam05, frame 0–9: tại frame 0 xe đỗ track 1=3.86 px, xe chạy track 7=18.36 px. Kết hợp chuỗi số liệu và đối chiếu hình chiếu để xác nhận lệch đồng bộ `SNS`. Ngưỡng `no_support_frames=3` cũng có căn cứ: track 90/04 có 8 frame liên tiếp 0 điểm, trong khi 40 track practice khác không có frame dưới 10 điểm.

## 3. Sản phẩm và bằng chứng

- Sản phẩm phụ trách: `ket-qua/audit_log.csv`, `ket-qua/review_plan.csv`, `ket-qua/evidence_map.csv`, `ket-qua/budget_report.md`.
- Bằng chứng: Phần sequence 03: R09–R16 và R20/R21. Nhật ký cuối tổng hợp đủ R01–R30, gồm R24–R30 của sequence 05 do P2 phụ trách. Quỹ còn lại 0/30 lượt.
- Phương pháp: Các cờ camera được đối chiếu bằng LiDAR/cuboid và ảnh context trên CVAT 2.74.1, kết hợp hình chiếu từ geometry của đề trên đúng ảnh đã ghi lượt. Hình chiếu script không phải overlay native của CVAT.
- Kết quả chung: holdout đã chạy một lần sau tag, 3/3 cờ xác nhận; toàn bài 11 cờ/9 sự kiện, 30/30 lượt. Số cờ đúng không thay cho recall hoặc khẳng định đã tìm hết lỗi.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian ảnh–LiDAR vì sai lệch phụ thuộc chuyển động. SNS hoặc PRC. Kiểm cùng camera/cửa sổ trên nhiều xe và timestamp; một dấu hiệu đơn lẻ chưa loại mọi lỗi ghép detection.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Giữ05 làm kiểm tra ngoài tập dùng chọn ngưỡng, tránh sửa tham số theo kết quả kiểm tra. Tag công bố đúng commit cho phép coach đối chiếu bộ luật/ngưỡng đã có trước lần chạy. Chạy05 đúng 1 lần, không dựng lại bằng chứng khóa sau khi đã xem kết quả.
3. **implied_speed báo80 m/s ở xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt.**
   - Có thể ID chuyển sang xe khác hoặc timestamp/đơn vị thời gian sai làm dt quá nhỏ. Mở frame bị báo để đối chiếu ID với frame trước đã có, xem box bám cùng xe/cụm điểm hay nhảy sang vật khác; đọc timestamp không tốn lượt ảnh. Nếu chưa có frame trước, một ảnh đơn lẻ không đủ kết luận continuity. Hai cờ track 4/6 của 03 đã được xác nhận cùng một ID swap bằng cặp frame 11/12.
