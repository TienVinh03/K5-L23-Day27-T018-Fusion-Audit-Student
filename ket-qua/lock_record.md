# Mốc khóa ngưỡng và lần chạy holdout · Vinh (P5)

- Tag `lock-d27` đã push lên origin trước khi giải nén/đọc nội dung/chạy05.
- Commit khóa: `ad65840e858a46e1fb1b437926166ca42f848838`. Chứa đầy đủ commit P1–P4 và commit tích hợp P5.
- Bốn thành viên: Khởi `4e50674` (email cập nhật `c1cf621`), Mạnh `9b5b978`, Dũng `5a770f8`, Nam `04083db`. P5 `ad65840`.
- Ngưỡng trong tag và lúc chạy cùng SHA256 `303aa7fd0bf0048b42afa59852554414981fd43b714005e80024cad07804df23`; không thay giá trị hoặc lý do ngưỡng sau tag. Checkout được chuẩn hóa CRLF về LF để khớp byte bản đã ghi; nội dung Git không đổi.
- Dòng đầu thresholds.yaml còn ghi “CHƯA khóa tag” là chú thích của bản practice trước khi tạo tag; giữ nguyên để bảo toàn toàn bộ tệp đã khóa. Trạng thái tag thực tế nằm trong hồ sơ này và lịch sử Git.
- ZIP05 SHA256 `21804093beea0e147c4a07a706ca7f20bae288dd4d7fa575ed76de1833c0792d`, 3,101,394 byte; chỉ gồm sequence05,20 PCD,60 JPG,3 JSON. Kiểm danh sách trước giải nén.
- Bắt đầu chạy: **14/12/2026 12:11:16 GMT+7**, hoàn tất exit0. Đúng **1 lần** xuất flags; không chạy lại sau xem kết quả.

```powershell
python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
```

- Hash CSV trước điền checked/correct: `ce6487f69e9eca6cb0b5c95f2936fe99d534343726dd9d67a7030a9a00c18b9f`.
- Kết quả:3 cờ = calib_step cam01/12–19 (0.75° tương đương residual), implied_speed track3/14–15 (95m/s làm tròn) và track8/14–15 (91m/s làm tròn).
- Xác nhận3/3 qua7 lượt còn lại; hai cờ tốc độ thuộc1 ID swap. Tổngpractice+holdout11 cờ,9 sự kiện,30/30 lượt. Không suy recall.
- CVAT task52/job52:20 frame,10 track,200 keyframe đã kiểm khớp nguồn bằng SDK. Không sửa nhãn gốc.
- Tag giữ nguyên tại commit practice; các báo cáo/kết quả cuối nằm trong commit tiếp theo trên main.
