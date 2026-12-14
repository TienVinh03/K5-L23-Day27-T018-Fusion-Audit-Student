# Quyết định bàn giao · Nam (P4)

Kết luận cuối: practice8/8 và holdout3/3 cờ đã xác nhận, tổng11 cờ/9 sự kiện riêng, dùng30/30 lượt. Hai cặp implied_speed ở03 và05 là hai lần ID swap riêng, mỗi lần gồm hai cờ. Hình chiếu bổ sung dùng chính geometry của đề trên ảnh đã ghi lượt. Thành viên và coach chưa ký xác nhận; chưa sửa dữ liệu gốc.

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
| 05 | cam01 frame12–19 | Rework · SNS | Xe đỗ/chạy cùng lệch; 3D vẫn ôm điểm; R24/R27/R28 | Sửa calibration cam01, kiểm lại cả xe đỗ và chạy; không sửa cuboid đúng để bù lệch camera |
| 05 | ID3/8 tại14–15, soát tiếp15–19; bộ nhãn dùng cả3 camera | Rework · LBL | Màu Instance đổi cụm điểm, kích thước đổi theo; R29/R30 | Sửa liên kết ID, soát tính liên tục tới cuối sequence và kiểm lại sau sửa |

`qc6.csv` có 15 dòng camera×sequence. Cờ cuboid3D dùng chung được tính trong từng camera nhận cùng bộ nhãn, không được cộng các cột flags_confirmed qua camera để suy số lỗi. 01/cam03 và 03/cam05 thêm cờ riêng camera. `sync_signature=khong` nghĩa là không tìm chữ ký theo phép đo đã dùng, không phải chứng minh mọi timestamp đúng.

Không Hold/Rework toàn sequence khi đã chỉ ra track hoặc camera/đoạn cần sửa. Các camera trong sequence có lỗi 3D vẫn giữ quyết định theo phần nhãn chung; Release không tự bỏ qua track lỗi.

## Holdout và phạm vi Release camera

Cam01/05 trước12 không có chữ ký calibration theo phép đo; từ12–19 là SNS. Cam03/cam05 của sequence05 không có chữ ký calib/sync theo số đo20 frame và mẫu ảnh frame11, nhưng quyết định QC cả hai vẫn Rework vì nhận chung bộ nhãn3D có ID swap. Đây là Release ở thành phần camera có giới hạn lấy mẫu, không phải Release toàn sequence. Cả5 sequence:01 Rework,02 Release có giới hạn,03 Rework/Hold,04 Rework,05 Rework. Hết quỹ ảnh; các điều kiện sau sửa do bên nhận thực hiện.
