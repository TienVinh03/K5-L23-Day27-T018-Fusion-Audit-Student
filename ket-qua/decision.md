# Quyết định bàn giao · Nam (P4)

Kết luận dựa trên 8 cờ được xác nhận bằng 23 lượt CVAT và hình chiếu offline từ chính geometry của đề. Có 7 sự kiện lỗi riêng: hai cờ implied_speed là cùng một lần ID swap. Thành viên và coach chưa ký xác nhận; chưa sửa dữ liệu gốc.

| Sequence | Đơn vị nhỏ nhất | Quyết định | Bằng chứng | Điều kiện mở lại |
| --- | --- | --- | --- | --- |
| 01 | Track 3, frame 10–19 | Rework · LBL | L=4.35 m ở frame 9, 5.44 m ở frame 10, tăng25%; cụm điểm không giãn tương ứng | Đo lại l/w/h theo điểm và thân xe; độ đổi so với 3 frame đầu không vượt 10%, size_cv không vượt 0.05; chạy lại checker và kiểm vùng sửa |
| 01 | cam03, frame 8–19 | Rework · SNS | Xe đỗ/chạy: 1.371/2.889 px trước8, 18.707/20.528 px từ 8; hình chiếu cùng lệch trái | Sửa calibration camera, giữ cuboid đúng theo LiDAR; residual tương đương≤0.5° cho cả xe đỗ/chạy, kiểm lại bước chuyển7–8 và cuối đoạn |
| 02 | cam01, cam03, cam05, frame 0–19 | Release theo mẫu kiểm | 0 cờ; 10 track; 3 ảnh tại frame 0 đã xem; median xe đỗ/chạy từng camera 1.598–3.056 px | Bàn giao cùng giới hạn lấy mẫu và nearest-neighbour; mở lại nếu có bằng chứng mới, không khẳng định đã xem mọi frame |
| 03 | Track 2, frame 6–9 | Rework · LBL | Yaw nhảy180° trong track gần tĩnh0.483 m/s, trở lại ở frame 10; box đối xứng vẫn ôm điểm | Sửa hướng nhãn theo chuỗi trước/sau và đầu xe; yaw jump≤120° nếu không có chuyển động quay tương ứng, không kết luận từ silhouette riêng lẻ |
| 03 | Cặp track 4/6, bước11→12; soát12–19 | Rework · LBL | Hai ID và bộ kích thước đổi cụm điểm của nhau; 84.458/84.444 m/s | Gán ID liên tục theo cùng vật thể; kiểm cả cặp và đoạn sau12, tốc độ bước không vượt 50 m/s; hai cờ không tính hai sự kiện |
| 03 | cam05, frame 0–9 | Rework · SNS | Frame 0: xe đỗ track 1=3.86 px, chạy track 7=18.36 px; pooled parked/moving2.078/9.586 px | Kiểm timestamp và sửa đồng bộ ảnh–LiDAR; gap moving-static≤6 px, đối chiếu nhiều tốc độ; không xoay calibration để bù xe chạy |
| 03 | cam05, frame 10–19 | Hold · SNS (cần kiểm tiếp phạm vi) | Frame 10 track 7 còn 6.25 px so với track 1=4.22 px; cờ dừng không chứng minh hết lỗi | Kiểm timestamp và toàn bộ chuỗi sau khi sửa; xác minh riêng track trước khi Release phần này |
| 04 | Track 5, frame 0–19 | Rework · LBL | Box 9.5 m, cụm điểm tập trung ở giữa, vượt dải Car3–6 m | Đo lại kích thước thực; phù hợp điểm và lớp, không chỉ cắt số về6 m để qua luật |
| 04 | Track 90, frame 4–11 | Rework · LBL | 0 điểm trong 8 frame; CVAT Top/Side/Front trống ở4 và 11; tâm hình chiếu nằm trên nền đường | Soát nguồn nhãn và che khuất; chỉ loại/sửa ghost sau đối chiếu; chạy lại no_support và kiểm các track lân cận. MDL cũng là mã được đề chấp nhận nhưng chưa xác minh nguồn prelabel |
| 05 | Cả 3 camera, chưa đọc/chạy | Hold · chua_kiem | Chưa có tag lock-d27 và chưa có đầu ra holdout | Nhận đủ commit T1–T3, Vinh push tag trước; Mạnh chạy05 đúng 1 lần bằng ngưỡng khóa, dùng≤7 lượt còn lại rồi cập nhật quyết định |

`qc6.csv` có 15 dòng camera×sequence. Cờ cuboid3D dùng chung được tính trong từng camera nhận cùng bộ nhãn, không được cộng các cột flags_confirmed qua camera để suy số lỗi. 01/cam03 và 03/cam05 thêm cờ riêng camera. `sync_signature=khong` nghĩa là không tìm chữ ký theo phép đo đã dùng, không phải chứng minh mọi timestamp đúng.

Không Hold/Rework toàn sequence khi đã chỉ ra track hoặc camera/đoạn cần sửa. Các camera trong sequence có lỗi 3D vẫn giữ quyết định theo phần nhãn chung; Release không tự bỏ qua track lỗi.
