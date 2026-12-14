# Báo cáo cá nhân - Hoàng Quốc Mạnh - 2A202603219

## 1. Thông tin thành viên

- Họ tên: Hoàng Quốc Mạnh
- MSSV: 2A202603219
- Email: hoangquocmanh2004@gmail.com
- Bí danh/vai trò: P2 — Người chạy lệnh.
- Trạng thái: Đã hoàn thành bộ số liệu practice và kết quả holdout theo ngưỡng khóa; dữ liệu nhập CVAT đã được đối chiếu.

## 2. Công việc hoàn thành và căn cứ

- Phụ trách 4 bảng health, 4 bảng flags practice và `flags_holdout.csv`; cập nhật checked/correct theo bằng chứng và tổng hợp precision theo luật.
- Phụ trách CLI import và xác minh 5 task CVAT: 100 frame, 51 track, 1009 keyframe khớp nguồn. Các task cũ được giữ nguyên, dữ liệu và nhãn gốc không bị sửa.
- Hoàn thành phần holdout sequence 05 sau khi tag `lock-d27` được công bố: chạy bộ kiểm tra đúng một lần với ngưỡng giữ nguyên, nhận 3 cờ thuộc 2 sự kiện và xác nhận trong 7 lượt ảnh còn lại.
- Đối chiếu các checkpoint theo chặng; cả team, thresholds, flags, holdout và submit đều trả exit 0. Tách rõ kiểm tra cấu trúc của labkit với xác nhận nội dung bằng chứng.

**Cờ tiêu biểu và căn cứ ngưỡng:** `implied_speed`, sequence 05, track 3 và 8, bước frame 14–15: tốc độ bước 94.592/90.895 m/s; hai ID đổi cụm điểm và bộ kích thước. Hai cờ thuộc cùng một ID swap `LBL`. Cờ calibration cam01/12–19 được xác nhận `SNS`; precision holdout là 3/3.

## 3. Sản phẩm và bằng chứng

- Sản phẩm phụ trách: `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv`, `ket-qua/flags_holdout.csv`, `ket-qua/track_diagnostics.csv`, `ket-qua/phan_tich_so_lieu.py`, `ket-qua/import_cvat.py`, `ket-qua/visualize_projection.py`, `ket-qua/cvat_tasks.csv`, `ket-qua/run_record.md`.
- Bằng chứng: R06–R08 cho sequence 02; R24–R30 cho sequence 05. R15/R16 thuộc phần quan sát sequence 03 của P3, được dùng để cập nhật hai cờ tốc độ trong flags_03.csv.
- Phương pháp: Các cờ camera được đối chiếu bằng LiDAR/cuboid và ảnh context trên CVAT 2.74.1, kết hợp hình chiếu từ geometry của đề trên đúng ảnh đã ghi lượt. Hình chiếu script không phải overlay native của CVAT.
- Kết quả chung: holdout đã chạy một lần sau tag, 3/3 cờ xác nhận; toàn bài 11 cờ/9 sự kiện, 30/30 lượt. Số cờ đúng không thay cho recall hoặc khẳng định đã tìm hết lỗi.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian ảnh–LiDAR vì sai lệch phụ thuộc chuyển động. SNS hoặc PRC. Kiểm cùng camera/cửa sổ trên nhiều xe và timestamp; một dấu hiệu đơn lẻ chưa loại mọi lỗi ghép detection.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Giữ05 làm kiểm tra ngoài tập dùng chọn ngưỡng, tránh sửa tham số theo kết quả kiểm tra. Tag công bố đúng commit cho phép coach đối chiếu bộ luật/ngưỡng đã có trước lần chạy. Chạy05 đúng 1 lần, không dựng lại bằng chứng khóa sau khi đã xem kết quả.
3. **implied_speed báo80 m/s ở xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt.**
   - Có thể ID chuyển sang xe khác hoặc timestamp/đơn vị thời gian sai làm dt quá nhỏ. Mở frame bị báo để đối chiếu ID với frame trước đã có, xem box bám cùng xe/cụm điểm hay nhảy sang vật khác; đọc timestamp không tốn lượt ảnh. Nếu chưa có frame trước, một ảnh đơn lẻ không đủ kết luận continuity. Hai cờ track 4/6 của 03 đã được xác nhận cùng một ID swap bằng cặp frame 11/12.
