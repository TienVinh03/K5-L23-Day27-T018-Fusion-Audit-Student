# Bảng kiểm tra · Khởi (P1) chủ biên

Practice 01–04: **8/8 cờ được xác nhận, 0 sai trong mẫu**, bằng 23 lượt mở ảnh. Hai cờ tốc độ thuộc một ID swap, nên có 7 sự kiện lỗi riêng. Thành viên cần kiểm lại trước khi nhận và commit; đang chờ xác nhận của P1–P5/coach. Tag lock-d27 đã push tại `ad65840` trước lần chạy05; kết quả holdout bổ sung riêng ở mục dưới.

## Precision (đúng/đã xem cờ)

| Luật phát ra | Số cờ đã xem | Đúng/đã xem | Sai |
| --- | ---: | --- | ---: |
| calib_step | 1 | 1/1 | 0 |
| moving_only | 1 | 1/1 | 0 |
| size_plausible | 1 | 1/1 | 0 |
| size_drift | 1 | 1/1 | 0 |
| yaw_flip | 1 | 1/1 | 0 |
| implied_speed | 2 | 2/2 | 0 |
| no_support | 1 | 1/1 | 0 |

Số cờ từng sequence là 2/0/4/2. Mỗi loại dưới 3 cờ nên đã xem tất cả. `yaw_flip` do hàm size_drift của checker gốc xuất ra, không phải luật mới. Một ảnh có thể hỗ trợ nhiều cờ, không dùng23 lượt làm mẫu số precision. Chưa tìm cờ sai, slide2 ghi đúng tình trạng này. Không suy rộng8/8 thành độ chính xác toàn lô, không tính recall khi chưa có mẫu số lỗi độc lập.

## Ngưỡng từ 41 track của cả 4 sequence

| Ngưỡng | Giá trị | Căn cứ |
| --- | ---: | --- |
| calib_deg | 0.5° | Tiêu chí lô cố định, fx1000 tương đương8.727 px |
| calib_min_frames | 3 | seq 01/cam03 vượt tiêu chí liên tục12 frame 8–19, không kết luận từ một frame đơn lẻ |
| moving_px | 6 px | Ngoài seq 03/cam05, gap từng frame trong[-4.358;4.482]px; cam05/03 có 10 frame 0–9 vượt 6 |
| size_cv | 0.05 | 40/41 track≤0.0210, seq 01/track 3=0.1111 |
| yaw_jump_deg | 120° | 40/41 track không có yaw jump, track 2/03 có 180° |
| v_max_car_ms | 50 m/s | 39/41 track có max step speed≤14.067 m/s; track 4/6 của 03 đạt84.458/84.444 m/s |
| no_support_frames | 3 | 40 track không có frame dưới 10 điểm, track 90/04 có 8 frame liên tiếp0 điểm |

moving_speed_ms1 tách25 track median0–0.751 m/s khỏi16 track 6.770–13.361 m/s. Đây là vận tốc tương đối trong hệ LiDAR, chưa bù ego-motion. min_points10 thấp hơn rõ rệt mức tối thiểu336 điểm của 40 track còn lại. Giữ gate120 px và dải Car mặc định3–6 m/1.4–2.3 m/1.2–2.2 m.

size_drift kiểm độ đổi từng kích thước so với median3 frame đầu ở mức 2*size_cv=10%, không so trực tiếp CV toàn track. Health dùng tốc độ trung vị nên che bước nhảy ID: track 4/6 của 03 chỉ0.554/0.452 m/s nhưng max step khoảng84 m/s.

**Điều chỉnh:** giữ nguyên giá trị mặc định, thêm lý do bằng số và bảng camera/frame. Seq 02 không cho lý do siết ngưỡng để buộc có cờ. Chưa dùng05 để chọn ngưỡng. Hash và cách khóa trong lock_record.md.

## Xe đỗ / xe chạy theo camera (px)

Residual là khoảng cách tâm box của cuboid chiếu với detection2D gần nhất qua gate120 px. Trung vị gộp các cặp track–frame ghép được; không phải trung bình các trung vị frame. Số mẫu/cửa sổ có trong residual_summary.csv, từng frame có trong frame_residuals.csv. Detection là mô phỏng, không phải nhãn chuẩn.

| Seq | Camera | Xe đỗ | Xe chạy | Chạy − đỗ |
| --- | --- | ---: | ---: | ---: |
| 01 | cam01 | 2.411 | 2.014 | -0.396 |
| 01 | cam03 | 15.845 | 13.277 | -2.568 |
| 01 | cam05 | 2.445 | 2.152 | -0.293 |
| 02 | cam01 | 1.697 | 2.311 | 0.614 |
| 02 | cam03 | 1.598 | 3.056 | 1.458 |
| 02 | cam05 | 2.066 | 2.496 | 0.43 |
| 03 | cam01 | 2.192 | 1.709 | -0.483 |
| 03 | cam03 | 2.051 | 2.225 | 0.175 |
| 03 | cam05 | 2.078 | 9.586 | 7.508 |
| 04 | cam01 | 2.583 | 2.087 | -0.496 |
| 04 | cam03 | 1.795 | 2.919 | 1.124 |
| 04 | cam05 | 3.083 | 2.306 | -0.777 |

### Calibration01/cam03 và đồng bộ03/cam05

- 01/cam03: trước frame 8, pooled xe đỗ/chạy1.371/2.889 px; từ 8–19 là 18.707/20.528 px. Cả hai nhóm cùng tăng. Hình chiếu hỗ trợ cho track 2/7: frame 7=0.79/3.03 px, frame 8=15.79/23.64 px, frame 19=15.95/22.45 px. Cả hai hình chiếu dời trái khỏi thân xe sau8, cuboid vẫn ôm điểm LiDAR. Xác nhận SNS từ 8. Giá trị cờ 1.10° là góc tương đương từ residual, không phải đo trực tiếp giá camera.
- 03/cam05: pooled xe đỗ/chạy2.078/9.586 px. Cặp track 1/7 ở frame 0=3.86/18.36 px, frame 9=3.54/9.42 px. Xe đỗ gần khớp, hình chiếu xe chạy dời phải/xuống so với thân xe. Xác nhận SNS cho cờ 0–9 (PRC cũng được đề chấp nhận). Ở frame 10, cặp này còn 4.22/6.25 px; không coi checker ngừng báo là hết lỗi. Giữ Hold đoạn10–19 để kiểm timestamp và chạy lại sau sửa.

## Cuboid, ID và nguyên nhân

| Cờ | Bằng chứng trực quan và số liệu | Kết luận |
| --- | --- | --- |
| 01/track 3,10–19 | DETAILS L4.35 m ở9,5.44 m ở10; W/H1.92/1.54 m giữ nguyên. Box Top/Side dài ra, cụm điểm không giãn tương ứng | size drift25%, LBL |
| 03/track 2,6–9 | Box vẫn ôm điểm, L/W/H4.29/1.87/1.49 m không đổi; chuỗi yaw nhảy180° rồi trở lại ở10 | Lỗi hướng nhãn LBL qua chuỗi trước/sau; không kết luận chỉ từ silhouette đối xứng |
| 03/track 4 và 6,11–12 | Tại 11 ID4 có 4.42/1.93/1.46 m; ở12 bộ này gắn ID6, ID4 nhận4.48/1.85/1.49 m. Hai màu ID đổi cụm điểm của nhau | Một ID swap LBL, hai cờ implied_speed |
| 04/track 5,0–19 | DETAILS9.50/1.77/1.50 m; box dài vượt cụm điểm ở giữa | size_plausible LBL, không chỉ dựa vào dải Car |
| 04/track 90,4–11 | CVAT local object11 có track_id90. Top/Side/Front trống tại 4 và 11,0 điểm trong 8 frame. Tâm hình chiếu là nền đường, chỉ mép gần xe bên cạnh | Ghost LBL; MDL là mã được chấp nhận nhưng chưa biết nguồn prelabel |

Ứng viên detection gần track 90 hơn157 px, ngoài gate120, không coi là residual hợp lệ. Không gọi ghost chỉ vì ít điểm: đã kết hợp vùng ảnh, các góc3D và chuỗi nhiều frame.

## Sequence 02 không có cờ

10 track, size_cv0, yaw jump0; median xe đỗ/chạy theo camera 1.598–3.056 px. Mẫu frame 0 trên 3 camera đã mở, cuboid ôm điểm, không thấy box trống hoặc kích thước bất thường trong mẫu. Release theo phép đo20 frame và mẫu đã xem, không khẳng định đã xem mọi ảnh hoặc biết toàn bộ lỗi. Không chỉnh ngưỡng để tạo cờ.

## Phương pháp, quỹ và giới hạn tại T3 (practice)

- CVAT 8080 bản2.74.1 được người dùng xác nhận coach cho dùng. CLI nhập/đọc lại task48–51, xác minh41 track/809 keyframe khớp nguồn. Không sửa nhãn gốc.
- CVAT hiển thị LiDAR/cuboid/ảnh context, chưa thấy overlay native. Hai cờ camera và vùng ghost bổ sung bằng visualize_projection.py dùng day27_geometry.py của đề trên đúng ảnh đã ghi lượt. Ghi rõ là hình chiếu script hỗ trợ, không phải tính năng native của bản CVAT này.
- nearest-neighbour có thể ghép nhầm khi gần nhau/che khuất; đã đối chiếu hình chiếu với thân xe trong ảnh, không chỉ với detection mô phỏng. Không có ground truth, không dùng nguồn sạch bên ngoài.
- audit_log23/30 lượt, seq 01/02/03/04 là 5/3/10/5; không track nào vượt 3. Bốn ảnh context tự hiện ngoài kế hoạch được ghi đầy đủ. Xem lại ảnh đã mở không tốn thêm.
- evidence_map nối8 dòng cờ với lượt xem, gộp hai cờ ID. reviewer Pn chỉ người phụ trách xác nhận; member_confirmation đang pending. Các thành viên cần kiểm lại trước khi nhận kết quả.
- Ảnh gốc và hình đối chiếu ở data/ và local/ bị Git bỏ qua. PDF chỉ dùng bảng/sơ đồ/số tổng hợp. Nhánh A, không thêm luật B/C.
- Tại mốc T3 chưa chạy holdout. Trạng thái cuối đã có tag và kết quả05; xem mục holdout bên dưới. Quỹ cuối là30/30, tổng11 cờ/9 sự kiện.

## Holdout sequence05 · chạy một lần sau tag

Ngưỡng từ tag `lock-d27` (ad65840), không điều chỉnh theo05. Có20 frame/10 track. Lệnh xuất cờ chạy đúng1 lần, exit0; chi tiết hash/thời gian trong lock_record.md. Kết quả3/3 đã kiểm,0 sai trong mẫu; chỉ2 sự kiện riêng.

| Cờ | Khoảng/đối tượng | Bằng chứng | Kết luận |
| --- | --- | --- | --- |
| calib_step | cam01/12–19,0.75° tương đương | R24/R27/R28; cuboid ôm điểm; hình chiếu xe đỗ/chạy cùng dời trái từ12 | SNS, Rework calibration |
| implied_speed | track3,14–15,95m/s làm tròn | R29/R30; màu Instance và bộ kích thước đổi sang cụm xe kia | LBL, cùng ID swap với track8 |
| implied_speed | track8,14–15,91m/s làm tròn | Cùng R29/R30, không mở ảnh thêm | LBL, cùng ID swap với track3 |

Tốc độ bước chính xác track3/8 là94.592/90.895m/s, trong khi median toàn track0.658/6.178m/s; median không đủ phát hiện bước đổi ID. Trước15 kích thước track3=4.4024/1.7982/1.5241m, track8=4.3123/1.7987/1.5251m; từ15 hai bộ đổi theo ID. Cả hai vẫn ôm điểm, nên không sửa kích thước để chữa liên kết ID.

| Camera/cửa sổ | Xe đỗ n, median px | Xe chạy n, median px | Gap px |
| --- | --- | --- | --- |
| cam01/0–11 | 72;2.311 | 45;2.082 | -0.229 |
| cam01/12–19 | 48;13.399 | 24;12.407 | -0.992 |
| cam03/0–19 | 85;2.290 | 64;2.622 | 0.332 |
| cam05/0–19 | 100;2.179 | 63;2.087 | -0.092 |

Theo từng track2 đỗ/track7 chạy tại cam01: frame11=2.55/2.82px,12=19.33/10.87px,19=18.30/9.37px. Hình chiếu geometry trên đúng ba ảnh đã ghi lượt cho thấy cả hai lệch trái từ12, trong khi Top/Side/Front CVAT vẫn khớp điểm. Đây là chữ ký calibration; không phải moving_only. Chỉ dùng matching gate120 và detection mô phỏng của đề, không coi detection là ground truth. `0.75°` là góc tương đương từ residual, không phải đo vật lý trực tiếp giá camera.

Precision theo tập cờ: practice8/8, holdout3/3; gộp11/11. calib_step2/2, implied_speed4/4, moving_only/size_plausible/size_drift/yaw_flip/no_support mỗi luật1/1. Có9 sự kiện riêng. Chưa tìm thấy cờ sai, không tạo ví dụ sai để đủ slide; không suy recall hoặc khẳng định sạch toàn lô.

Quỹ cuối30/30, theo sequence5/3/10/5/7; tối đa3/(seq,track). Cam03/cam05 của05 có số đo trong ngưỡng và mẫu ảnh frame11; QC vẫn Rework do bộ nhãn dùng chung có ID swap. Không còn quỹ mở ảnh mới. Member confirmation vẫn do thành viên xác nhận, không thay bằng kết quả checkpoint.
