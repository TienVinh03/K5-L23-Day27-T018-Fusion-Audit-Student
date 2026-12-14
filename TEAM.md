# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): T018 (theo tên repo hiện tại).
- Lớp / Level: L23 theo repo hiện tại; người dùng xác nhận coach chấp nhận tên repo này.
- Nhánh thực hiện: A; không triển khai phần mở rộng B/C.
- Repo hiện tại: https://github.com/TienVinh03/K5-L23-Day27-T018-Fusion-Audit-Student
- Repo nộp bài: https://github.com/TienVinh03/K5-L23-Day27-T018-Fusion-Audit-Student — fork public; người dùng xác nhận coach chấp nhận tên hiện tại. Mỗi thành viên tự nộp cùng URL này trên LMS theo [SUBMISSION.md](SUBMISSION.md).
- Leader: **Vũ Tiến Vinh** (`@TienVinh03`).

## Thành viên

Thông tin thành viên lấy từ danh sách nhóm. Email Khởi/Mạnh theo báo cáo đã push; email Dũng/Nam theo tác giả commit; email Vinh theo cấu hình Git của leader. Thành viên đối chiếu trước khi nộp. Dùng bí danh `P1` … `P5` khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | GitHub | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------ | ------- | ------- |
| 1 | Lê Văn Khởi | 2A202603290 | lkhoi4246@gmail.com | [@khoivancw](https://github.com/khoivancw) | P1 | Trưởng guideline: phân tích phân bố, đề xuất và chốt ngưỡng cùng leader |
| 2 | Hoàng Quốc Mạnh | 2A202603219 | hoangquocmanh2004@gmail.com | [@quocmanh0502](https://github.com/quocmanh0502) | P2 | Người chạy lệnh: môi trường, bảng health, cờ, checkpoint và holdout |
| 3 | Nguyễn Mạnh Dũng | 2A202603197 | dung28092k3@gmail.com | [@nmanhdungg](https://github.com/nmanhdungg) | P3 | Trưởng nhật ký: người duy nhất ghi audit log, quản lý quỹ lượt xem |
| 4 | Vũ Hoàng Nam | 2A202603268 | hoangnam312.dev@gmail.com | [@hoangnam312](https://github.com/hoangnam312) | P4 | Trưởng QC: nguyên nhân gốc, QC 6 và dự thảo quyết định |
| 5 | Vũ Tiến Vinh | 2A202603269 | vinhtbtb01@gmail.com | [@TienVinh03](https://github.com/TienVinh03) | P5 | Leader, điều phối: giữ mốc giờ, tích hợp bài, báo cáo nhóm và 5 slide |

## Phân công và sản phẩm bàn giao

Đây là kế hoạch công việc, chưa phải xác nhận đã thực hiện. Người phụ trách tệp nhận số liệu từ cả nhóm để tổng hợp; mỗi thành viên vẫn trực tiếp kiểm tra cờ và ghi bằng chứng cá nhân.

| Thành viên | Việc chính | Tệp / sản phẩm bàn giao | Hạn tương đối từ đầu buổi |
| --- | --- | --- | --- |
| **Khởi (P1)** | Đọc phân bố health của cả sequence 01–04; đề xuất đủ 6 ngưỡng, mỗi ngưỡng có lý do bằng số; giữ `calib_deg: 0.5`. Phân tích calibration so với đồng bộ bằng độ lệch trung vị xe đỗ / xe chạy theo camera; ghi nhận điều chỉnh ngưỡng trước khi khóa. | `ket-qua/thresholds.yaml`; chủ biên `ket-qua/check_report.md` (nhận bảng precision từ Mạnh và bằng chứng từ Dũng/Nam). | Ngưỡng trước phút 40; báo cáo kiểm tra trước phút 80. |
| **Mạnh (P2)** | Hướng dẫn cài môi trường/CVAT và nạp cuboid; chạy health 01–04 rồi bộ kiểm tra với ngưỡng của Khởi. Cập nhật `checked`/`correct` sau xác nhận thực tế; tính precision từng luật dạng đúng/đã xem; chạy checkpoint theo mốc. Sau khi Vinh khóa và push tag, chạy sequence 05 đúng một lần với ngưỡng đã khóa. | `ket-qua/track_health_01.csv` … `track_health_04.csv`; `ket-qua/flags_01.csv` … `flags_04.csv`; `ket-qua/flags_holdout.csv`; kết quả checkpoint để Vinh đối chiếu. | Health trước phút 40; flags 01–04 trước phút 80; holdout trước phút 95. |
| **Dũng (P3)** | Lập danh sách lượt cần xem từ cờ; kiểm quỹ trước khi mở; là người duy nhất ghi `audit_log.csv`. Ghi đúng người xem ở `reviewer`, đủ seq/frame/track/camera, `reason`, `finding`; đối chiếu các lượt xác nhận với flags. Cung cấp số lượt và bằng chứng cho báo cáo. | `ket-qua/audit_log.csv`; thống kê quỹ còn lại và bằng chứng xác nhận cờ chuyển cho Mạnh, Khởi, Nam. | Cập nhật ngay mỗi lượt; bản T3 trước phút 80; bổ sung holdout và chốt trước phút 135. |
| **Nam (P4)** | Tổng hợp lỗi đã xác nhận, chỉ rõ camera/track/khoảng frame và mã LBL/MDL/SNS/PRC. Lập QC cho từng camera × sequence; dự thảo Release/Hold/Rework ở phạm vi nhỏ nhất, mỗi Hold/Rework có điều kiện mở lại. Soát tính nhất quán giữa flags, log, check report và quyết định. | `ket-qua/qc6.csv`, `ket-qua/decision.md`; nội dung slide 3 và 5 chuyển cho Vinh. | Bằng chứng T3 trước phút 80; bản QC/quyết định trước phút 125 để Vinh tổng hợp, hoàn thiện trước phút 135. |
| **Vinh (P5)** | Điền thông tin nhóm, điều phối và tích hợp bài. Quản lý commit/tag `lock-d27` và push nhánh/tag sau checkpoint flags. Tổng hợp báo cáo nhóm, làm 5 slide, soát hồ sơ và hoàn tất bản nộp; nhắc từng người tự nộp LMS. | `TEAM.md`, `report/team/group_report.md`, `ket-qua/present.pdf`; tag `lock-d27`; danh sách hồ sơ cần hoàn thành. | TEAM trước phút 15; khóa ngưỡng phút 80; bản báo cáo/slide trước phút 125, hoàn thiện trước phút 135; điều phối trình bày phút 135–180. |

### Phân máy CVAT và trách nhiệm theo sequence

| Sequence | Máy CVAT / người phụ trách xem | Phạm vi |
| --- | --- | --- |
| 01 | Khởi | T1 ở frame 0, sau đó xác nhận cờ được chọn trên cả ba camera. |
| 02 | Mạnh | Xác nhận cờ được chọn trên cả ba camera. |
| 03 | Dũng | Xác nhận cờ được chọn trên cả ba camera. |
| 04 | Nam | Xác nhận cờ được chọn trên cả ba camera. |
| 05 | Mạnh | Chỉ nhận và xử lý sau tag `lock-d27`; Vinh đối chiếu ngưỡng đã khóa và kết quả. |

Mỗi sequence chỉ có một máy CVAT phụ trách; ai cần xem sequence nào thì sang máy đó. Các máy dùng tài khoản CVAT local riêng, không chia sẻ tài khoản. Mạnh hỗ trợ lệnh cho các máy; kết quả phân tích được tổng hợp về repo chung.

## Mốc làm việc chung

| Chặng | Thời gian | Người điều phối / bàn giao |
| --- | --- | --- |
| T1 · Ba nhân chứng | 0–15 phút | Vinh chốt TEAM; Mạnh hỗ trợ setup; cả nhóm xem trên máy Khởi, ghi nhận xe đỗ/xe chạy và ba nhân chứng tại frame 0, sequence 01. Chạy checkpoint `team`. |
| T2 · Health và ngưỡng | 15–40 phút | Mạnh bàn giao health 01–04 → Khởi lập ngưỡng. Chạy checkpoint `thresholds`. |
| T3 · Flags và xác nhận | 40–80 phút | Mạnh chạy flags; mỗi người xem sequence đã nhận; Dũng giữ log; Khởi tổng hợp check report. Mạnh chạy checkpoint `flags`; Vinh commit và push nhánh/tag `lock-d27` tại phút 80. |
| T4 · Holdout | 80–95 phút | Mạnh chạy 05 đúng một lần sau tag, không chỉnh ngưỡng; Dũng ghi lượt xác nhận nếu có; Nam tiếp nhận kết quả QC. Chạy checkpoint `holdout`. |
| T5 · QC và hồ sơ | 95–135 phút | Nam hoàn thiện QC/quyết định; Vinh tổng hợp báo cáo và slide; từng người tự viết báo cáo/Exit ticket. Có bản nháp chung trước phút 125 để tổng hợp; chạy checkpoint `submit`, commit và push bản cuối trước phút 135. |
| T6 · Trình bày | 135–180 phút | Nhóm trình bày 6 phút và trả lời 3 phút; từng thành viên tự nộp URL fork trên LMS theo hạn trong SUBMISSION.md. |

### Quy tắc xác nhận cờ và quỹ lượt xem

- Mỗi luật xem ít nhất 3 cờ, hoặc tất cả nếu có ít hơn; ưu tiên mẫu đáp ứng rubric trước khi mở thêm ảnh. Sequence không có cờ vẫn phải được phân tích trong `check_report.md`.
- Tối đa 30 lượt cả nhóm, 10 lượt/sequence, 3 lượt/track. Kế hoạch ban đầu: tối đa 6 lượt cho mỗi sequence 01–04 (24 lượt), giữ 6 lượt cho 05; Dũng điều chỉnh theo cờ thực tế trong các trần này.
- Lượt làm quen T1 tại frame 0, sequence 01 không tính quỹ theo `ngay-27/lab-27.md`. Sau T1, mở bộ seq/frame/camera mới phải được theo dõi; xem lại ảnh đã mở không tính thêm.
- Chưa xác nhận thì không đánh dấu cờ đã kiểm. Chưa kiểm xong tại mốc cuối: `sync_signature=chua_kiem`, quyết định Hold và nêu điều kiện kiểm thêm.
- Hồ sơ chỉ chứa số liệu, bảng, biểu đồ/sơ đồ; giữ dữ liệu và zip task ngoài Git theo RULES.md. Số liệu và mã nguồn cần được nhóm kiểm lại.

### Phân chia 5 slide

Vinh tổng hợp và xuất `ket-qua/present.pdf`; người phụ trách cung cấp số liệu và trình bày phần tương ứng. Mỗi kết luận dẫn được đến tệp/dòng bằng chứng.

| Slide | Nội dung | Người chuẩn bị / trình bày |
| --- | --- | --- |
| 1 | Ngưỡng và lý do | Khởi |
| 2 | Một cờ đúng và một cờ sai kèm số; nếu chưa tìm được cờ sai thì ghi đúng tình trạng kiểm tra | Dũng (Mạnh hỗ trợ số liệu flags) |
| 3 | Phân biệt calibration / đồng bộ bằng xe đỗ và xe chạy | Nam (Khởi hỗ trợ bảng px) |
| 4 | Kết quả sequence 05 với ngưỡng đã khóa | Mạnh |
| 5 | Quyết định và điều kiện mở lại; kết luận bàn giao | Vinh (Nam cung cấp QC/quyết định) |

### Phần mở rộng có điều kiện

Ưu tiên hoàn thành phần cốt lõi và giữ đúng mốc khóa. Nếu nhóm chốt nhánh B trước phút 80: Mạnh viết 2 luật mới theo `rule_template()`, Khởi lập tiêu chí/ngưỡng và bảng trung vị xe đỗ/xe chạy theo camera, Dũng tổ chức lượt xác nhận, Nam soát nguyên nhân, Vinh tích hợp. Chọn B thì phải đưa luật vào bản đã khóa trước holdout.

Nếu nhóm chọn làm điểm cộng CVAT: mỗi người đề xuất một vấn đề có bằng chứng từ 01–04; Vinh và Khởi chọn ít nhất 3 thẻ để mô tả, Mạnh triển khai một thẻ, Dũng đo trước/sau, Nam kiểm khả năng chạy lại; Vinh tổng hợp `ket-qua/cvat_features.md`, mã tại `ket-qua/tinh-nang/` và điều phối demo tối đa 2 phút. Đây là phần tùy chọn, chưa ghi nhận đã hoàn thành.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: track 3 (nhóm tốc độ tương đối thấp), median0.58 m/s; ghi nhận phần Khởi (P1) tại frame 0, DETAILS L/W/H=4.35/1.92/1.54 m và cuboid ôm cụm điểm.
- Xe chạy track: track 7, median13.05 m/s theo script; điểm/cuboid và ảnh3 camera đã xem tại frame 0. Phần Khởi (P1), thành viên chưa ký xác nhận.
- Đối chiếu T1: LiDAR và cuboid phù hợp ở frame 0; CVAT hiện ảnh context của 3 camera nhưng chưa có đường chiếu cuboid native, nên T1 chưa tự chứng minh cả ba nhân chứng đồng thuận. Phần xác nhận camera sau đó dùng hình chiếu từ geometry của đề trên ảnh đã ghi lượt, nêu rõ phương pháp trong check_report.md. T1 không tính quỹ theo sổ lab.

## Cá nhân

Mỗi thành viên tự tạo báo cáo từ [mẫu cá nhân](report/team/MSSV_HoTen.md), ghi đóng góp thực tế, một ngưỡng có số làm căn cứ, một cờ đã xem, một lần đổi ý và bằng chứng phân biệt calibration/đồng bộ; trả lời đủ 3 câu Exit ticket trước phút 135.

| Thành viên | Tệp báo cáo cá nhân phải tạo |
| --- | --- |
| Khởi | `report/team/2A202603290_LeVanKhoi.md` |
| Mạnh | `report/team/2A202603219_HoangQuocManh.md` |
| Dũng | `report/team/2A202603197_NguyenManhDung.md` |
| Nam | `report/team/2A202603268_VuHoangNam.md` |
| Vinh | `report/team/2A202603269_VuTienVinh.md` |

Mọi người bổ sung email của mình, kiểm lại Họ tên/MSSV/GitHub và tự nộp URL fork public chung lên LMS bằng tài khoản cá nhân. Hạn LMS áp dụng theo ca học hoặc mốc coach công bố trong [SUBMISSION.md](SUBMISSION.md).

Nguồn yêu cầu: [Sổ lệnh lab](ngay-27/lab-27.md), [rubric](RUBRIC.md), [checkpoint](CHECKPOINTS.md), [quy định](RULES.md), [hướng dẫn nộp](SUBMISSION.md).

## Trạng thái tích hợp cuối

Đã nhận commit practice của4 thành viên, P5 tích hợp tạiad65840 và push taglock-d27 trước khi đọc/chạy05. Holdout chạy1 lần,3/3 cờ đã xác nhận (2 sự kiện); tổng11 cờ/9 sự kiện,30/30 lượt,15 đơn vị QC. Ngưỡng giữ nguyên. Chi tiết bằng chứng/lệnh/hash trong ket-qua/lock_record.md và report/team/group_report.md. Các cập nhật cuối được tích hợp lên main; từng người đối chiếu nội dung/email trước trình bày T6 và tự nộp LMS.
