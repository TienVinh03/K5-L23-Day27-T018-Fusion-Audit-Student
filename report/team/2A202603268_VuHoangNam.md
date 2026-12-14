# Báo cáo cá nhân - Vũ Hoàng Nam - 2A202603268

## 1. Thông tin thành viên

- Họ tên: Vũ Hoàng Nam
- MSSV: 2A202603268
- Email: hoangnam312.dev@gmail.com
- Bí danh/vai trò: P4 — Trưởng QC.
- Trạng thái: Đã hoàn thiện 15 phiếu QC cùng quyết định và điều kiện xử lý cho từng phạm vi lỗi.

## 2. Công việc hoàn thành và căn cứ

- Tổng hợp nguyên nhân gốc theo camera/track/khoảng frame và hoàn thiện 15 dòng QC cho 5 sequence × 3 camera.
- Xác định Release/Hold/Rework ở đơn vị nhỏ nhất; mỗi Hold/Rework có điều kiện xử lý và điều kiện mở lại rõ ràng trong `decision.md`.
- Cập nhật sequence 05: calibration cam01/12–19 là `SNS`; ID swap 3/8 tại 14–15 là `LBL`, cần soát tính liên tục đến frame 19. Cả ba dòng QC Rework vì dùng chung bộ nhãn 3D có lỗi ID.
- Giữ Hold cam05/03 ở frame 10–19 vì cờ dừng không đủ chứng minh đoạn sau sạch. Không kết luận ghost chỉ từ ít điểm; kết hợp các góc 3D, chuỗi hỗ trợ LiDAR và vùng ảnh.

**Cờ tiêu biểu và căn cứ ngưỡng:** `no_support`, sequence 04, track 90, frame 4–11: 0 điểm trong cả 8 frame; Top/Side/Front trống tại frame 4 và 11, tâm hình chiếu nằm trên nền đường. Xác nhận ghost `LBL`. Ngưỡng `moving_px=6` có căn cứ từ gap ngoài cam05/03 ≤4.482 px, trong khi cam05 có 10 frame liên tiếp vượt 6.

## 3. Sản phẩm và bằng chứng

- Sản phẩm phụ trách: `ket-qua/qc6.csv`, `ket-qua/decision.md`; nội dung phân biệt calibration/đồng bộ và quyết định trong slide 3, slide 5.
- Bằng chứng: R17–R19 và R22/R23 cho sequence 04; R24/R27/R28 cho calibration và R29/R30 cho ID swap của sequence 05. Các cờ nhãn 3D dùng chung không được cộng lặp qua camera để suy tổng lỗi.
- Phương pháp: Các cờ camera được đối chiếu bằng LiDAR/cuboid và ảnh context trên CVAT 2.74.1, kết hợp hình chiếu từ geometry của đề trên đúng ảnh đã ghi lượt. Hình chiếu script không phải overlay native của CVAT.
- Kết quả chung: holdout đã chạy một lần sau tag, 3/3 cờ xác nhận; toàn bài 11 cờ/9 sự kiện, 30/30 lượt. Số cờ đúng không thay cho recall hoặc khẳng định đã tìm hết lỗi.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian ảnh–LiDAR vì sai lệch phụ thuộc chuyển động. SNS hoặc PRC. Kiểm cùng camera/cửa sổ trên nhiều xe và timestamp; một dấu hiệu đơn lẻ chưa loại mọi lỗi ghép detection.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Giữ05 làm kiểm tra ngoài tập dùng chọn ngưỡng, tránh sửa tham số theo kết quả kiểm tra. Tag công bố đúng commit cho phép coach đối chiếu bộ luật/ngưỡng đã có trước lần chạy. Chạy05 đúng 1 lần, không dựng lại bằng chứng khóa sau khi đã xem kết quả.
3. **implied_speed báo80 m/s ở xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt.**
   - Có thể ID chuyển sang xe khác hoặc timestamp/đơn vị thời gian sai làm dt quá nhỏ. Mở frame bị báo để đối chiếu ID với frame trước đã có, xem box bám cùng xe/cụm điểm hay nhảy sang vật khác; đọc timestamp không tốn lượt ảnh. Nếu chưa có frame trước, một ảnh đơn lẻ không đủ kết luận continuity. Hai cờ track 4/6 của 03 đã được xác nhận cùng một ID swap bằng cặp frame 11/12.
