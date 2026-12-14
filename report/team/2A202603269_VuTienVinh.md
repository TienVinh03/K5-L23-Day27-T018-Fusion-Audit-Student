# Báo cáo cá nhân - Vũ Tiến Vinh - 2A202603269

## 1. Thông tin thành viên

- Họ tên: Vũ Tiến Vinh
- MSSV: 2A202603269
- Email: vinhtbtb01@gmail.com
- Bí danh/vai trò: P5 — Leader, điều phối.
- Trạng thái: Đã tích hợp đủ phần việc của nhóm, công bố tag khóa và hoàn thành báo cáo cùng bộ slide cuối.

## 2. Công việc hoàn thành và căn cứ

- Hoàn thiện TEAM.md, tổng hợp phần việc và các commit của P1–P4, giữ các cập nhật cá nhân; tích hợp phần practice tại commit `ad65840`.
- Push `lock-d27` tại `ad65840e858a46e1fb1b437926166ca42f848838` trước khi đọc/chạy holdout. Đối chiếu ngưỡng trong tag và lúc chạy bằng SHA256; không thay ngưỡng sau khóa.
- Tổng hợp kết quả cuối: practice 8/8 và holdout 3/3 cờ đã xác nhận, 9 sự kiện riêng, 30/30 lượt, 15 dòng QC. Hoàn thiện báo cáo nhóm, hồ sơ cá nhân, ghi chú thuyết trình và PDF 5 slide.
- Tích hợp kết quả cuối lên main, xác minh main/tag trên GitHub và checkpoint submit đạt. Repo là fork public, truy cập được khi không đăng nhập; tên hiện tại được coach chấp nhận theo xác nhận của người dùng.

**Cờ tiêu biểu và căn cứ ngưỡng:** `calib_step`, sequence 01, cam03, frame 8–19: xe đỗ/chạy cùng tăng residual trong khi cuboid vẫn ôm điểm LiDAR, xác nhận `SNS`. `calib_min_frames=3` giữ yêu cầu kéo dài nhiều frame; `calib_deg=0.5` không đổi. Chỉ chốt practice sau khi 8 cờ có bằng chứng, không dùng checkpoint cấu trúc để thay xác nhận nội dung.

## 3. Sản phẩm và bằng chứng

- Sản phẩm phụ trách: `TEAM.md`, `report/team/group_report.md`, `ket-qua/present.pdf`, `ket-qua/present_notes.md`, `ket-qua/tao_slide.py`, `ket-qua/lock_record.md`, `report/ban-giao.md`.
- Bằng chứng: Tag khóa `ad65840`; kết quả holdout tại `flags_holdout.csv`; thời gian/lệnh/hash trong `lock_record.md`. Các kết luận slide trỏ về flags, R01–R30 và evidence_map; ngưỡng cố định SHA256 `303aa7fd0bf0048b42afa59852554414981fd43b714005e80024cad07804df23`.
- Phương pháp: Các cờ camera được đối chiếu bằng LiDAR/cuboid và ảnh context trên CVAT 2.74.1, kết hợp hình chiếu từ geometry của đề trên đúng ảnh đã ghi lượt. Hình chiếu script không phải overlay native của CVAT.
- Kết quả chung: holdout đã chạy một lần sau tag, 3/3 cờ xác nhận; toàn bài 11 cờ/9 sự kiện, 30/30 lượt. Số cờ đúng không thay cho recall hoặc khẳng định đã tìm hết lỗi.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian ảnh–LiDAR vì sai lệch phụ thuộc chuyển động. SNS hoặc PRC. Kiểm cùng camera/cửa sổ trên nhiều xe và timestamp; một dấu hiệu đơn lẻ chưa loại mọi lỗi ghép detection.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Giữ05 làm kiểm tra ngoài tập dùng chọn ngưỡng, tránh sửa tham số theo kết quả kiểm tra. Tag công bố đúng commit cho phép coach đối chiếu bộ luật/ngưỡng đã có trước lần chạy. Chạy05 đúng 1 lần, không dựng lại bằng chứng khóa sau khi đã xem kết quả.
3. **implied_speed báo80 m/s ở xe con: hai nguyên nhân và một lượt mở ảnh để phân biệt.**
   - Có thể ID chuyển sang xe khác hoặc timestamp/đơn vị thời gian sai làm dt quá nhỏ. Mở frame bị báo để đối chiếu ID với frame trước đã có, xem box bám cùng xe/cụm điểm hay nhảy sang vật khác; đọc timestamp không tốn lượt ảnh. Nếu chưa có frame trước, một ảnh đơn lẻ không đủ kết luận continuity. Hai cờ track 4/6 của 03 đã được xác nhận cùng một ID swap bằng cặp frame 11/12.
