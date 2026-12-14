# Ghi chú 5 slide · Vinh (P5) tổng hợp

PDF là bản practice chờ holdout, không có ảnh dữ liệu/CVAT. Nội dung lấy từ kết quả thật; các thành viên kiểm lại trước trình bày. Chưa ghi nhận T6 đã diễn ra.

1. **Khởi:** giải thích căn cứ ngưỡng từ 41 track; calib0.5 là tiêu chí cố định, không tối ưu theo05. Nguồn thresholds.yaml,4 health và track_diagnostics.csv. size_cv trong luật là nửa mức đổi kích thước so với3 frame đầu.
2. **Dũng, Mạnh hỗ trợ:** trình bày8/8 cờ theo mẫu đã xem và 23 lượt. Cờ đúng ví dụ drift track 3/01, R04/R05. Chưa có cờ sai, nói đúng là chưa tìm thấy thay vì tạo ví dụ. Hai cờ ID4/6 là một sự kiện, nguồn evidence_map.csv và flags03 dòng4–5.
3. **Nam, Khởi hỗ trợ:** cam03/01 cả xe đỗ/chạy cùng tăng sau8; cam05/03 xe chạy lệch hơn. Nguồn check_report.md, frame_residuals.csv, residual_summary.csv, R01–R03 và R09–R11. Ghi rõ hình chiếu geometry offline hỗ trợ vì bản CVAT hiện tại chỉ có ảnh context; không tuyên bố overlay native. Đoạn10–19 cam05 vẫn Hold.
4. **Mạnh:** đã nhận ZIP05, chưa đọc nội dung/chạy; chờ khóa tag. Vinh phải nhận đủ commit và push lock-d27 trước. Sau khi tag được push, chỉ chạy đúng 1 lần bằng ngưỡng khóa, cập nhật slide4 và báo cáo bằng số thật; còn 7 lượt. Nguồn lock_record.md và run_record.md.
5. **Vinh, Nam hỗ trợ:** quyết định theo track/camera/đoạn, giữ điều kiện kiểm lại. Nguồn qc6.csv và decision.md. Cờ 3D dùng chung lặp ở các camera trong QC, không cộng qua camera để suy số lỗi riêng.

Nguồn nhận xét: đối chiếu CVAT trên Chrome theo task P1–P4, dựng hình chiếu bằng geometry của đề trên đúng ảnh đã ghi lượt. Phân công P1–P4 và trạng thái chờ xác nhận được giữ trong log/map. Mỗi người cần tự kiểm lại phần của mình, bổ sung email và xác nhận báo cáo cá nhân trước commit/nộp.

Tái tạo PDF: `python ket-qua/tao_slide.py`. Sau khi cập nhật holdout, sửa nội dung slide4, kiểm lại số quỹ/QC rồi xuất lại. Không tự tạo kết quả05 để lấp slide.
