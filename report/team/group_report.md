# Báo cáo nhóm · Day27 · T018

## 1. Thông tin nhóm

- Nhóm T018, lớp L23 theo repo. Nhánh A. Danh sách5 thành viên/MSSV và phân công trong TEAM.md.
- Bản bàn giao practice 01–04 dùng dữ liệu coach cấp. Thành viên nhận đúng tệp theo report/ban-giao.md, kiểm lại và tự commit. Thành viên còn chờ xác nhận nội dung.
- Coach được người dùng xác nhận cho dùng CVAT hiện có 2.74.1. Khả năng hiển thị thực tế và cách đối chiếu bổ sung được ghi trong check_report.md.

## 2. Ngưỡng và kết quả practice

- 4 sequence,80 frame,41 track. Ngưỡng giữ giá trị mặc định và bổ sung căn cứ41 track, calib_deg0.5 không đổi. Ngưỡng đã khóa tại tag lock-d27/ad65840 trước holdout; hash ở ket-qua/lock_record.md.
- Có 8 cờ:01=2,02=0,03=4,04=2. xác nhận8/8,0 sai trong mẫu. Hai cờ tốc độ thuộc cùng một ID swap, nên có 7 sự kiện riêng. Precision theo luật là 1/1, riêng implied_speed2/2; không suy recall hay độ chính xác toàn lô.
- Tại mốc practice T3: dùng23/30, còn7. Từng sequence5/3/10/5, không track nào quá3. Nhật ký và nguồn nhận xét theo chủ task có trong audit_log.csv, review_plan.csv, evidence_map.csv và budget_report.md.
- T1: đã quan sát sequence 01/frame 0, cuboid ôm các cụm điểm; ảnh3 camera chỉ là context. Hình chiếu script hỗ trợ phân biệt calibration và đồng bộ, không trình bày thành overlay native của CVAT.
- Cam03/01: pooled xe đỗ/chạy1.371/2.889 px trước8 và 18.707/20.528 px từ 8–19, xác nhận calibration SNS.
- Cam05/03: pooled xe đỗ/chạy2.078/9.586 px, frame 0 cặp track 1/7=3.86/18.36 px, xác nhận đồng bộ SNS ở khoảng cờ 0–9. Đoạn10–19 còn cần kiểm riêng.
- Chi tiết7 họ cờ phát ra, phương pháp/giới hạn và số px: ket-qua/check_report.md. Chưa tìm cờ sai, slide2 ghi đúng tình trạng này.

## 3. Sequence kiểm tra05

Tag `lock-d27` tại `ad65840e858a46e1fb1b437926166ca42f848838` đã push trước đọc/chạy05. Lần chạy duy nhất bắt đầu 14/12/2026 12:11:16 GMT+7, exit0, giữ ngưỡng SHA256 `303aa7fd0bf0048b42afa59852554414981fd43b714005e80024cad07804df23`.

- 3 cờ,3/3 xác nhận,0 sai trong mẫu;2 sự kiện riêng: calibration cam01/12–19 (SNS) và ID swap3/8 tại14–15 (LBL, hai cờ tốc độ95/91m/s làm tròn).
- Cam01 xe đỗ/chạy trước12:2.311/2.082px, sau12:13.399/12.407px. Cả hai hình chiếu dời trái, cuboid vẫn ôm điểm. R24/R27/R28.
- ID3/8 đổi màu Instance giữa hai cụm điểm và đổi bộ kích thước, R29/R30; tốc độ bước94.592/90.895m/s, không dùng median để bỏ sót bước nhảy.
- Đã dùng7 lượt05, tổng30/30, còn0; max3/(seq,track). Tổng5 sequence/100 frame/51 track,11 cờ/9 sự kiện. Precision tập cờ11/11; không suy recall.
- CVAT task52/job52 có20 frame/10 track/200 keyframe đã kiểm. Phương pháp camera là CVAT context kết hợp geometry của đề; không trình bày thành overlay native.

## 4. Quyết định và điều kiện

- Seq 01: Rework track 3 frame 10–19 (LBL), cam03 frame 8–19 (SNS).
- Seq 02: Release3 camera theo phép đo20 frame và mẫu 3 ảnh/frame 0, cùng giới hạn lấy mẫu/ghép detection.
- Seq 03: Rework yaw track 2 frame 6–9 và ID4/6 tại 11–12 (LBL), cam05 frame 0–9 (SNS). Hold cam05 frame 10–19 đến khi kiểm timestamp và chạy lại sau sửa.
- Seq 04: Rework kích thước track 5 frame 0–19 và ghost track 90 frame 4–11 (LBL).
- Seq05: Rework calibration cam01/12–19 (SNS) và ID3/8 tại14–15, soát tiếp15–19 (LBL). Cả3 dòng QC Rework do nhãn3D dùng chung; cam03/cam05 không có chữ ký calib/sync theo số đo và mẫu frame11.

qc6.csv có 15 dòng. Cờ 3D dùng chung lặp trong các camera nhận cùng bộ nhãn, không cộng số cờ qua camera để suy tổng lỗi. Mọi Hold/Rework có điều kiện trong ket-qua/decision.md; không sửa cuboid đúng để bù calibration/sync.

## 5. Đóng góp và hồ sơ

| Người nhận | Phần bàn giao |
| --- | --- |
| Khởi P1 | thresholds, check_report, bảng residual và căn cứ ngưỡng |
| Mạnh P2 | 4 health,4 flags, chẩn đoán track, CLI import và kiểm5 task/51 track/1009 keyframe; holdout3 cờ/2 sự kiện đã chạy một lần |
| Dũng P3 | audit và kế hoạch cuối30 lượt, quỹ còn0, map11 cờ–9 sự kiện |
| Nam P4 | QC15 dòng,9 sự kiện lỗi và quyết định theo đơn vị nhỏ nhất, điều kiện mở lại |
| Vinh P5 | TEAM/T1, báo cáo này,5 slide PDF, hướng dẫn nhận file và khóa tag |

5 báo cáo cá nhân có đủ câu trả lời Exit ticket ở report/team/<MSSV>_<HoTen>.md. Đây là bản bàn giao, email có trong TEAM.md (một số lấy theo tác giả commit), từng người đối chiếu/xác nhận nội dung trước nộp. Chưa ghi nhận trình bày T6 hoặc nộp LMS. Không triển khai phần cộng điểm CVAT/B/C.

Bản PDF hiện là bản tổng hợp practice+holdout; việc trình bày và nộp LMS do thành viên thực hiện. Đã có kết quả05 thật và tag công bố. Các commit cuối được tích hợp trên main; chưa ghi nhận trình bày T6 hoặc nộp LMS.

Bảng quỹ23/30 ở mục practice là trạng thái T3. Quỹ cuối sau05 là30/30, không mở thêm ảnh. Báo cáo01–04 và lịch sử commit thành viên được giữ; P5 tích hợp kết quả cuối theo ủy quyền.
