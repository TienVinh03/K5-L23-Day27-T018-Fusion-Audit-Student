# Nhật ký chạy số liệu · Mạnh (P2)

Ngày thực hiện: 14/12/2026 (GMT+7). Nhật ký lệnh và kết quả theo phần việc trong TEAM.md; chờ thành viên kiểm tra và xác nhận.

## Đầu vào

- ZIP: `C:/Users/vinht/Downloads/day27_practice.zip`, 12,347,178 byte.
- SHA256 ZIP: `e9658dbe3b1be48026c7af204320ba160a3138e49269f185fd0f313a2ee53c99`.
- Đã liệt kê 332 mục trước khi giải nén; không có đường dẫn thoát thư mục hoặc thư mục `coach/`.
- Giải nén vào `data/` (bị Git bỏ qua). Có đúng sequence 01–04, mỗi sequence 20 frame, 20 PCD và 60 JPG thuộc cam01/cam03/cam05.
- Số track: 10, 10, 10, 11; tổng 41. Chưa có sequence 05 trong gói.

## Lệnh đã chạy và kết quả

| Lệnh | Kết quả thực tế |
| --- | --- |
| `python check_setup.py` | Exit 0 cho Python và các script; không kiểm dữ liệu/CVAT ở lần này |
| `python -m labkit --checkpoint team` | Lần chuẩn bị: exit0 về cấu trúc TEAM, khi đó chưa quan sát T1; ghi nhận thực tế đã bổ sung sau lượt xem Chrome |
| `python -m labkit --health sequence_01` tới `sequence_04` | Exit 0; đã ghi đủ 4 bảng health |
| `python ket-qua/phan_tich_so_lieu.py` | Exit 0; tạo frame_residuals, residual_summary và track_diagnostics; chỉ đọc 01–04 |
| `python scripts/fusion_checks_l2.py --seq data/sequence_0N --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_0N.csv` với N=1..4 | Exit 0 từng sequence; số cờ lần lượt 2, 0, 4, 2 |
| `python -m labkit --checkpoint thresholds` | Exit 0 về cấu trúc và lý do ngưỡng |
| `python -m labkit --checkpoint flags` | Lần đầu exit0 dù checked/correct trống và log chỉ header; sau xác nhận đã chạy lại exit0 với23 lượt và8 cờ có bằng chứng, xem mục kết quả bên dưới |
| `python scripts/build_cvat_task.py --seq data/sequence_0N --out <temp>/seq 0N.zip` với N=1..4 | Exit 0; đủ 4 ZIP task ngoài repo, mỗi ZIP 20 frame × 3 camera |

Các ZIP task ở thư mục tạm `T018-d27-cvat-abqawqxa` thuộc Windows Temp. Đường dẫn đầy đủ được lưu riêng tại `local/cvat_zip_dir.txt`, không commit.

## CVAT tìm thấy trên máy

Đọc nhãn compose của các container đang chạy, không thay đổi cấu hình:

- Cổng `http://localhost:8080`: container `cvat_server`, image `cvat/server:v2.74.1`; thư mục compose trong WSL là `/home/tienvinh/cvat-day2`. Có compose gốc và `components/serverless/docker-compose.serverless.yml`.
- Cổng `http://localhost:8081`: stack `cvat 281`, image `cvat/server:v2.81.0`; thư mục Windows `E:/AI20K/Lab8/K5-L23-Day08-2A202603269-VuTienVinhAI-Assisted-Labeling/work/cvat-2.81.0`.
- Docker CLI có tại `C:/Users/vinht/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe`; lệnh `docker` chưa nằm trong PATH của phiên làm việc.
- Người dùng xác nhận đã hỏi coach và được dùng bản CVAT hiện tại, nên không nâng cấp. Kiểm tra thực tế thấy LiDAR/cuboid và ảnh context, chưa có overlay native. Phần hình chiếu bổ sung dựng bằng geometry của đề trên đúng ảnh đã ghi lượt, nêu rõ trong check_report.md.
- Đã chuyển sang tab Chrome của người dùng đang đăng nhập. Import thực hiện bằng CLI qua cvat-sdk2.85 trong .venv; task01 đã có nhãn được kiểm tra qua nhánh chỉ đọc. Đã kiểm sau import toàn bộ tọa độ/loại cuboid/track_id/frame/outside marker.

## Kết quả import và kiểm tra nội dung đã hoàn tất

- Lệnh: `.venv/Scripts/python.exe ket-qua/import_cvat.py --password-gui`. Mật khẩu chỉ nhập trong hộp thoại trên máy, không lưu tệp. SDK cảnh báo khác minor version2.85/2.74; các thao tác dùng đã được kiểm lại trên server thực tế.
- Task48/seq 01:20 frame,10 track,200 keyframe. Task49/seq 02:20/10/200. Task50/seq 03:20/10/200. Task51/seq 04:20/11/209. Tổng80 frame,41 track,809 keyframe khớp nhãn nguồn, gồm marker outside sau frame 11 của track 90. Bảng kết quả: cvat_tasks.csv.
- Giao diện Chrome đã được dùng để xem T1 và 23 lượt chính thức. Hai cờ camera/vùng ghost bổ sung hình chiếu geometry của đề trên các ảnh đã ghi lượt, giữ ở local/ và không commit.
- Practice 8/8 cờ được xác nhận,0 sai trong mẫu;7 sự kiện riêng vì hai cờ ID cùng một lần swap. checked/correct được cập nhật theo evidence_map, không suy từ checkpoint cấu trúc.
- `python -m labkit --checkpoint flags` sau xác nhận: exit0. Quỹ5/3/10/5, tổng23/30, max3/(seq,track).
- Đã tạo qc6.csv15 dòng, quyết định có điều kiện, báo cáo nhóm và 5 cá nhân, present.pdf5 trang. Đã render/đọc lại PDF, không chứa ảnh camera.
- Các báo cáo/email/chữ ký của thành viên còn cần người nhận kiểm lại. Chưa coi đây là hồ sơ đã được coach duyệt.

## Trạng thái trước holdout (lưu lịch sử)

Chưa commit/push, chưa tạo tag `lock-d27`, đã nhận ZIP holdout nhưng chưa đọc nội dung/chạy. Kiểm tra cuối: `python -m labkit --checkpoint submit` trả exit1, lỗi duy nhất là thiếu `flags_holdout.csv`; các hồ sơ còn lại đã có. Không tạo flags_holdout rỗng để thay lần chạy thật. Người dùng giữ việc giao file cho thành viên tự commit.

Đối chiếu bổ sung: 8 dòng cờ khớp evidence_map và 7 sự kiện; audit/review_plan có cùng23 bộ ảnh duy nhất, không vượt quỹ;15 QC có điều kiện;5 báo cáo cá nhân đủ3 câu Exit ticket;36 tệp có người nhận riêng. Toàn bộ dữ liệu practice vẫn giống từng byte trong ZIP ban đầu. Python của các helper biên dịch được, Git diff không có lỗi whitespace. PDF cuối đã render5 trang, kiểm chữ tiếng Việt/bố cục và không có ảnh camera. Phần email/chữ ký cá nhân và05 vẫn chưa hoàn tất.

## Holdout và tích hợp cuối

- Đã nhận đủ commit của4 thành viên, fast-forward lên04083db; giữ cập nhật email Khởi/Mạnh. P5 commitad65840 và push main, tạo/push taglock-d27. Remote xác minh tag trỏ `ad65840e858a46e1fb1b437926166ca42f848838` trước khi giải nén05.
- Ngưỡng trong tag/lúc chạy SHA256 `303aa7fd0bf0048b42afa59852554414981fd43b714005e80024cad07804df23`. Giữ nguyên giá trị và nội dung; chỉ chuẩn hóa line ending checkout để khớp bản LF gốc.
- ZIP05 SHA256 `21804093beea0e147c4a07a706ca7f20bae288dd4d7fa575ed76de1833c0792d`;20 frame/10 track. Bắt đầu **14/12/2026 12:11:16 GMT+7**. Lệnh fusion_checks_l2 xuất flags_holdout.csv đúng1 lần, exit0,3 cờ. Không chạy lại sau đó.
- `python -m labkit --checkpoint holdout`: exit0. Bản CSV thô trước review được lưu local; hash `ce6487f69e9eca6cb0b5c95f2936fe99d534343726dd9d67a7030a9a00c18b9f`. Chỉ điền checked/correct sau đối chiếu, không thay cờ/value/khoảng.
- CLI import `.venv/Scripts/python.exe ket-qua/import_cvat.py --sequences 5 --password-gui`: task52/job52,20 frame/10 track/200 keyframe khớp nhãn gốc; các task48–51 không thay. Tổng100 frame/51 track/1009 keyframe.
- Đã xem7 bộ ảnh05 theo R24–R30; đối chiếu calibration bằng hình chiếu script trên ba ảnh cam01/11,12,19 đã ghi lượt. Xác nhận3/3,2 sự kiện; tổng11/11 cờ,9 sự kiện,30/30 lượt. Không thêm dữ liệu/ảnh vào Git.
- `python ket-qua/phan_tich_so_lieu.py --holdout`: chỉ bổ sung số đo vào3 bảng, không chạy lại luật xuất cờ. Các số liệu01–04 giữ nguyên.
- Đã cập nhật QC15 dòng, quyết định05, báo cáo nhóm/cá nhân, ghi chú và PDF5 slide. `python -m labkit --checkpoint submit`: exit0 sau khi điền root cause chính đúng schema QC. PDF cuối5 trang đã render/đọc lại, chữ trong biên trang, không nhúng ảnh. Kiểm đối chiếu11 cờ/9 sự kiện,30 lượt,15 QC,37 output và hai gói dữ liệu gốc đều đạt; các helper biên dịch được, git diff --check không có lỗi.
