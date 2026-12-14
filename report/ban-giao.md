# Bàn giao cuối · T018

Đã tích hợp commit4 thành viên và phần P5. Tag `lock-d27` tại `ad65840e858a46e1fb1b437926166ca42f848838` đã push trước lần chạy05. Practice8/8 và holdout3/3 đã xác nhận:11 cờ/9 sự kiện,30/30 lượt ảnh,15 đơn vị QC. Ngưỡng giữ nguyên. Không sửa nhãn/dữ liệu gốc.

Đợt practice36 file đã được từng thành viên commit; P5 tích hợp bộ cập nhật cuối theo ủy quyền. Thêm flags_holdout.csv thật, tổng37 output dưới đây, mỗi file giữ một người phụ trách. Không cần dùng lại các ZIP practice cũ để chép đè bản cuối. Các thành viên cập nhật main rồi kiểm báo cáo/email của mình trước nộp.

## Danh sách file theo người phụ trách

### 1. Khởi (P1) — 5 tệp

- `ket-qua/thresholds.yaml`
- `ket-qua/check_report.md`
- `ket-qua/frame_residuals.csv`
- `ket-qua/residual_summary.csv`
- `report/team/2A202603290_LeVanKhoi.md`

### 2. Mạnh (P2) — 16 tệp

- `ket-qua/track_health_01.csv`
- `ket-qua/track_health_02.csv`
- `ket-qua/track_health_03.csv`
- `ket-qua/track_health_04.csv`
- `ket-qua/flags_01.csv`
- `ket-qua/flags_02.csv`
- `ket-qua/flags_03.csv`
- `ket-qua/flags_04.csv`
- `ket-qua/track_diagnostics.csv`
- `ket-qua/phan_tich_so_lieu.py`
- `ket-qua/import_cvat.py`
- `ket-qua/visualize_projection.py`
- `ket-qua/cvat_tasks.csv`
- `ket-qua/run_record.md`
- `report/team/2A202603219_HoangQuocManh.md`
- `ket-qua/flags_holdout.csv`

### 3. Dũng (P3) — 5 tệp

- `ket-qua/audit_log.csv`
- `ket-qua/review_plan.csv`
- `ket-qua/evidence_map.csv`
- `ket-qua/budget_report.md`
- `report/team/2A202603197_NguyenManhDung.md`

### 4. Nam (P4) — 3 tệp

- `ket-qua/qc6.csv`
- `ket-qua/decision.md`
- `report/team/2A202603268_VuHoangNam.md`

### 5. Vinh (P5) — 8 tệp

- `TEAM.md`
- `report/team/group_report.md`
- `ket-qua/present.pdf`
- `ket-qua/present_notes.md`
- `ket-qua/tao_slide.py`
- `ket-qua/lock_record.md`
- `report/ban-giao.md`
- `report/team/2A202603269_VuTienVinh.md`

## Kết quả và việc còn lại

- Practice01: Rework kích thước track3 và calibration cam03;02 Release có giới hạn;03 Rework yaw/ID và sync, Hold cam05/10–19;04 Rework kích thước/ghost.
- Holdout05: Rework calibration cam01/12–19 và ID3/8 tại14–15, soát tiếp15–19. Ba cờ tương ứng2 sự kiện riêng, không cộng lặp lỗi cuboid qua camera.
- Bản ngưỡng khóa, thời gian/lệnh chạy1 lần, ZIP/CSV hash: ket-qua/lock_record.md. Log30 lượt; không còn quỹ mở ảnh mới. CVAT task48–52 có51 track/1009 keyframe khớp nguồn.
- Giữ tag tại commit practice; kết quả cuối lên main bằng commit tiếp theo. Chạy checkpoint submit và kiểm PDF trước push.
- Thành viên đối chiếu email/nhận xét cá nhân, chuẩn bị trình bày T6 và tự nộp URL fork trên LMS theo SUBMISSION.md. Chưa ghi nhận T6/LMS hoàn tất; checkpoint chỉ soát cấu trúc.

Nhận xét được gắn phần việc P1–P4;05 thuộc Mạnh/P2, Vinh/P5 tích hợp. Các cờ camera dùng CVAT LiDAR/context kết hợp hình chiếu geometry của đề trên đúng ảnh đã ghi lượt, không có overlay native trong CVAT2.74.1. Ảnh/PCD/ZIP dữ liệu và hình đối chiếu giữ ngoài Git; PDF chỉ chứa bảng/số liệu.
