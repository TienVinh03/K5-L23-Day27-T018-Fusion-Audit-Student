# Báo cáo nhóm · Day 27 · T018

## 1. Thông tin và trạng thái nhóm

- Nhóm T018, lớp L23 theo repo, thực hiện nhánh A. Thông tin 5 thành viên, MSSV và vai trò nằm trong TEAM.md.
- Các thành viên đã kiểm tra và thống nhất nội dung báo cáo theo phần việc phụ trách. Hồ sơ kỹ thuật, báo cáo cá nhân và báo cáo nhóm đã hoàn tất; kết quả được tích hợp trên main của fork public.
- Coach chấp nhận tên repo hiện tại và bản CVAT 2.74.1 theo xác nhận của người dùng. Giới hạn hiển thị và phương pháp đối chiếu bổ sung được nêu trong check_report.md.

## 2. Ngưỡng và kết quả practice

- Phân tích 4 sequence, 80 frame và 41 track. Giữ các ngưỡng mặc định, bổ sung căn cứ bằng số; `calib_deg=0.5` không đổi. Sequence 05 không được dùng để chọn ngưỡng.
- Practice xuất 8 cờ: sequence 01/02/03/04 lần lượt 2/0/4/2. Xác nhận 8/8, 0 sai trong mẫu; hai cờ tốc độ của track 4/6 là một ID swap, nên có 7 sự kiện riêng.
- Precision practice theo luật: `implied_speed` 2/2; `calib_step`, `moving_only`, `size_plausible`, `size_drift`, `yaw_flip`, `no_support` mỗi luật 1/1. Không suy recall hoặc độ chính xác toàn lô từ tập cờ đã xem.
- Tại T3 dùng 23 lượt ảnh, phân bố 5/3/10/5 theo sequence; dành 7 lượt cho holdout. Mỗi lượt có lý do và phát hiện, không track nào vượt 3 lượt trong cùng sequence.
- T1 tại sequence 01/frame 0: cuboid khớp cụm điểm LiDAR; ảnh 3 camera là context. Các cờ camera được đối chiếu bằng hình chiếu script từ geometry của đề, không trình bày thành overlay native của CVAT.
- Calibration cam03/01: residual pooled xe đỗ/chạy trước frame 8 là 1.371/2.889 px, từ frame 8–19 là 18.707/20.528 px. Cả hai nhóm cùng lệch, xác nhận `SNS`.
- Đồng bộ cam05/03: xe đỗ/chạy pooled 2.078/9.586 px; tại frame 0 track 1/7 là 3.86/18.36 px. Xác nhận `SNS` ở khoảng cờ 0–9; giữ Hold đoạn 10–19 đến khi đủ bằng chứng sau xử lý.
- Sequence 02 không có cờ; số đo 20 frame và mẫu 3 ảnh tại frame 0 hỗ trợ Release có giới hạn lấy mẫu. Không siết ngưỡng chỉ để tạo cờ.

## 3. Kết quả holdout sequence 05

Tag `lock-d27` trỏ tới `ad65840e858a46e1fb1b437926166ca42f848838` đã được push trước khi đọc/chạy holdout. Lần chạy duy nhất bắt đầu **14/12/2026 12:11:16 GMT+7**, exit 0, dùng ngưỡng SHA256 `303aa7fd0bf0048b42afa59852554414981fd43b714005e80024cad07804df23`. Không chạy lại bộ cờ hoặc sửa ngưỡng theo kết quả 05.

| Cờ | Phạm vi | Bằng chứng | Kết luận |
| --- | --- | --- | --- |
| calib_step | cam01, frame 12–19; 0.75° tương đương residual | R24/R27/R28; xe đỗ/chạy cùng lệch, cuboid vẫn ôm điểm | SNS |
| implied_speed | track 3, bước 14–15; 94.592 m/s | R29/R30; ID đổi cụm điểm và bộ kích thước | LBL, cùng ID swap với track 8 |
| implied_speed | track 8, bước 14–15; 90.895 m/s | Cùng R29/R30, không mở thêm ảnh | LBL, cùng ID swap với track 3 |

- Holdout xác nhận 3/3 cờ, 0 sai trong mẫu, tương ứng 2 sự kiện riêng. Giá trị tốc độ trong CSV làm tròn lần lượt 95/91 m/s.
- Cam01 trước frame 12: xe đỗ/chạy 2.311/2.082 px; từ frame 12–19: 13.399/12.407 px. Hình chiếu cả hai dời trái; đây là chữ ký calibration, không phải moving_only.
- Dùng 7 lượt holdout, chốt tổng **30/30 lượt**, theo sequence **5/3/10/5/7**; tối đa 3 lượt/(sequence,track). Sau R30 không mở thêm bộ ảnh mới.
- Tổng 5 sequence, 100 frame, 51 track; CVAT có 5 task, 1009 keyframe đã xác minh khớp nhãn nguồn. Không sửa dữ liệu gốc.
- Toàn bài **11/11 cờ đã xem, 9 sự kiện riêng**. Chưa tìm thấy cờ sai, slide 2 ghi rõ kết quả này. Không báo recall khi chưa có mẫu số lỗi độc lập.

## 4. QC, quyết định và điều kiện

| Sequence | Quyết định theo phạm vi |
| --- | --- |
| 01 | Rework track 3/frame 10–19 (LBL) và cam03/frame 8–19 (SNS). |
| 02 | Release 3 camera theo phép đo 20 frame và mẫu đã xem, kèm giới hạn lấy mẫu/ghép detection. |
| 03 | Rework yaw track 2/frame 6–9 và ID4/6 tại 11–12 (LBL); Rework cam05/0–9 (SNS), Hold cam05/10–19. |
| 04 | Rework kích thước track 5/frame 0–19 và ghost track 90/frame 4–11 (LBL). |
| 05 | Rework calibration cam01/12–19 (SNS), sửa ID3/8 tại 14–15 và soát tiếp 15–19 (LBL). |

`qc6.csv` có 15 dòng camera × sequence. Các camera nhận chung nhãn 3D vẫn Rework khi nhãn có ID swap, dù riêng camera không có chữ ký calib/sync bất thường theo số đo và mẫu. Không cộng cờ 3D lặp qua camera để suy tổng lỗi. Mỗi Hold/Rework có điều kiện mở lại trong decision.md; không sửa cuboid đúng để bù sai lệch calibration hoặc đồng bộ.

## 5. Công việc của từng thành viên

| Thành viên | Công việc hoàn thành |
| --- | --- |
| Khởi — P1 | Phân tích phân bố 41 track practice, lập căn cứ ngưỡng, chủ biên check_report và bảng residual theo camera/frame. |
| Mạnh — P2 | Hoàn thiện 4 health, 4 flags practice và flags_holdout; phụ trách CLI import, xác minh 5 task/51 track/1009 keyframe, checkpoint và lần chạy holdout bằng ngưỡng khóa. |
| Dũng — P3 | Chốt audit/review_plan 30 lượt, quản lý ngân sách đúng trần và nối 11 cờ với 9 sự kiện trong evidence_map. |
| Nam — P4 | Hoàn thiện QC 15 dòng, mã nguyên nhân và quyết định ở đơn vị nhỏ nhất, nêu điều kiện cho mọi Hold/Rework. |
| Vinh — P5 | Tích hợp các commit thành viên, công bố tag khóa, tổng hợp báo cáo nhóm/cá nhân, PDF 5 slide và xác minh bản cuối trên main. |

## 6. Hồ sơ và kiểm tra cuối

- Có đủ 5 báo cáo cá nhân đúng MSSV/họ tên, thông tin email và 3 câu Exit ticket; các thành viên đã xác nhận nội dung của mình.
- Các checkpoint `team`, `thresholds`, `flags`, `holdout`, `submit` đều exit 0. Labkit kiểm cấu trúc; kết luận nội dung dựa trên số liệu và bằng chứng đã ghi.
- PDF 5 trang đã được render và xem lại, chỉ chứa bảng/số liệu; ảnh, PCD, ZIP dữ liệu và hình đối chiếu không được đưa vào Git. Fork truy cập được không cần đăng nhập; tag khóa giữ nguyên tại commit practice.
- Nhánh A; không triển khai phần cộng điểm CVAT/B/C. Phần trình bày T6 và nộp LMS thực hiện theo lịch lớp; chưa ghi nhận hoàn tất hai bước này trong hồ sơ.
