# Bàn giao output theo thành viên · T018

**Đã hoàn tất bản practice 01–04:**8/8 cờ được xác nhận,7 sự kiện lỗi riêng,23/30 lượt ảnh,4 task CVAT/41 track/809 keyframe đã kiểm khớp nguồn. Chưa có xác nhận thành viên. Nhận xét được gắn phần việc P1–P4 trong log.

**Còn chờ:** đã nhận ZIP holdout05, chưa đọc nội dung/chạy05, chưa có tag lock-d27. PDF5 slide là bản practice, slide4 ghi rõ đang chờ khóa tag để chạy. Nhóm chưa trình bày T6/nộp LMS. Chưa commit, tạo tag hoặc push; các thành viên tự nhận output và commit.

## Danh sách giao file

Mỗi file chỉ giao một người commit theo danh sách dưới. Thành viên nhận đúng phiên bản đã kiểm, đọc báo cáo cá nhân, bổ sung email và xác nhận nội dung thực tế trước khi commit. Hai file TEAM.md và group_report.md đã được sửa từ bản mẫu; các output còn lại được tạo trong lượt làm này.

### 1. Khởi (P1) — 5 tệp hiện có

- `ket-qua/thresholds.yaml`
- `ket-qua/check_report.md`
- `ket-qua/frame_residuals.csv`
- `ket-qua/residual_summary.csv`
- `report/team/2A202603290_LeVanKhoi.md`

Ngưỡng có lý do từ 41 track, giữ calib0.5. Check report có precision và bảng xe đỗ/chạy theo camera; đã ghi rõ cách dựng hình chiếu hỗ trợ.

### 2. Mạnh (P2) — 15 tệp hiện có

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

Có 4 health,4 flags đã điền checked/correct theo bằng chứng, CLI import và 3 bảng phân tích bổ sung. `flags_holdout.csv` chưa tồn tại: chỉ nhận thêm sau tag và lần chạy05 thật. Không commit nhãn gốc hoặc các ZIP task.

### 3. Dũng (P3) — 5 tệp hiện có

- `ket-qua/audit_log.csv`
- `ket-qua/review_plan.csv`
- `ket-qua/evidence_map.csv`
- `ket-qua/budget_report.md`
- `report/team/2A202603197_NguyenManhDung.md`

Log23 bộ ảnh thật, kế hoạch19 lượt đã cập nhật thành23 vì4 camera context mở thêm. Còn 7 lượt; seq 03 đã dùng10/10. evidence_map nối8 cờ với bằng chứng, hai cờ ID thuộc cùng một sự kiện.

### 4. Nam (P4) — 3 tệp hiện có

- `ket-qua/qc6.csv`
- `ket-qua/decision.md`
- `report/team/2A202603268_VuHoangNam.md`

QC có 15 dòng camera×sequence;05 là Hold/chua_kiem. Quyết định theo track/camera/đoạn, mọi Hold/Rework có điều kiện. Riêng03/cam05 từ 10–19 giữ Hold, không coi cờ dừng là hết lỗi.

### 5. Vinh (P5) — 8 tệp hiện có

- `TEAM.md`
- `report/team/group_report.md`
- `ket-qua/present.pdf`
- `ket-qua/present_notes.md`
- `ket-qua/tao_slide.py`
- `ket-qua/lock_record.md`
- `report/ban-giao.md`
- `report/team/2A202603269_VuTienVinh.md`

TEAM có ghi nhận T1 thật; nhóm và 5 báo cáo cá nhân đã điền theo kết quả có thật. PDF không có ảnh dữ liệu, chờ cập nhật slide4 sau holdout. lock_record là hồ sơ chuẩn bị, không thay cho tag thật.

## Trình tự commit và khóa

1. Mạnh bàn giao health và flags, Khởi bàn giao ngưỡng/check report, Dũng bàn giao log/map; Vinh nhận đủ commit TEAM và T1–T3. Các báo cáo cá nhân và tệp T5 có thể đi cùng commit của từng chủ file, nhưng bản tag phải chứa đầy đủ bằng chứng trước holdout.
2. Vinh pull đủ bài, chạy `python -m labkit --checkpoint flags`, kiểm `git show HEAD:ket-qua/thresholds.yaml` và các tệp T1–T3 trong commit. Xem lệnh tag/push trong `ket-qua/lock_record.md`. Không tag commit cũ chỉ chứa đề.
3. Chỉ sau khi tag đã push và coach cấp05, Mạnh xác minh ngưỡng trùng tag, chạy05 đúng 1 lần rồi checkpoint holdout. Dũng quản lý tối đa7 lượt còn lại.
4. Cập nhật flags_holdout, audit, precision nếu có mẫu 05, QC/decision, group report, báo cáo cá nhân có đóng góp05, slide4 và PDF. Chạy checkpoint submit rồi nhận đủ commit cuối.
5. Từng thành viên tự nộp fork public lên LMS; Vinh đối chiếu tên repo/level và hạn theo SUBMISSION.md. Chưa xác minh việc nộp.

Ví dụ nhận file và commit cho P1, chạy trên clone của chính thành viên sau khi đã nhận đúng tệp:

```powershell
git add -- ket-qua/thresholds.yaml ket-qua/check_report.md ket-qua/frame_residuals.csv ket-qua/residual_summary.csv report/team/2A202603290_LeVanKhoi.md
git commit -m "P1: thresholds and practice check report"
```

Các người còn lại dùng chính danh sách file của mình phía trên làm path cho git add, rồi commit bằng tài khoản cá nhân. Không dùng git add toàn repo khi chưa soát tệp. Không chia sẻ mật khẩu CVAT; import_cvat.py hỏi một lần qua terminal hoặc hộp thoại, không lưu mật khẩu vào tệp.

## Nhận xét trực quan và phạm vi trợ giúp

01 thuộc Khởi/P1,02 thuộc Mạnh/P2,03 thuộc Dũng/P3,04 thuộc Nam/P4;05 sẽ thuộc Mạnh/P2. Vinh/P5 tích hợp. Dũng nhận bàn giao tổng nhật ký. Các nhận xét dựa trên đối chiếu CVAT trên Chrome, số liệu/chuỗi nhãn và geometry của đề. Thành viên vẫn phải tự kiểm lại để đáp ứng phần tham gia cá nhân của lab.

CVAT 2.74.1 hiện LiDAR/cuboid/ảnh context, không thấy overlay native. Đối chiếu calibration/sync và vùng ghost bằng script dựng hình chiếu trên đúng ảnh đã ghi lượt; chỉ dùng ảnh và nhãn trong gói dữ liệu. Các ảnh/hình đối chiếu nằm trong data/ và local/ bị Git bỏ qua, không giao để commit. PDF chỉ chứa số liệu/bảng/sơ đồ.

8/8 là precision trên 8 cờ đã xem, không phải recall hay chứng minh đã tìm mọi lỗi. Sequence 02 không có cờ được Release theo số đo20 frame và mẫu 3 ảnh tại frame 0. Không tạo cờ sai, chữ ký, kết quả05 hoặc lịch sử tag để làm đủ hồ sơ.
