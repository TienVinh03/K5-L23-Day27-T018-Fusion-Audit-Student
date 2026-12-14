# Ghi chú 5 slide cuối · Vinh (P5)

PDF tổng hợp practice và holdout thật, không chứa ảnh dữ liệu. Mỗi người đối chiếu phần của mình trước trình bày; chưa ghi nhận T6 đã diễn ra.

1. **Khởi:** ngưỡng từ41 track practice, calib0.5 cố định. Taglock-d27/ad65840 được công bố trước05. Giữ nguyên ngưỡng sau tag.
2. **Dũng, Mạnh hỗ trợ:** practice8/8 cờ,23 lượt; chưa tìm thấy cờ sai. Holdout3/3 bổ sung ở slide4. Tổng11 cờ/9 sự kiện, không suy recall. Hai cặp ID ở03/05 mỗi cặp là1 sự kiện.
3. **Nam, Khởi hỗ trợ:** calib01/cam03 xe đỗ/chạy cùng tăng; sync03/cam05 xe chạy lệch hơn. Hình chiếu geometry trên ảnh đã ghi lượt, không phải overlay native. Đoạn03/cam05/10–19 vẫn Hold.
4. **Mạnh:**05 chạy đúng1 lần sau tag,3 cờ/2 sự kiện. Cam01/12–19 calibration SNS: pooled xe đỗ/chạy2.311/2.082→13.399/12.407px. ID3/8 tại14–15 swap LBL, tốc độ bước94.592/90.895m/s. R24–R30 dùng7 lượt, quỹ cuối30/30. Nêu hash/thời gian trong lock_record.md, không nói đã chạy lại sau sửa.
5. **Vinh, Nam hỗ trợ:**05 Rework calibration cam01 và ID3/8 trong bộ nhãn3D chung. Cam03/cam05 không có chữ ký camera bất thường theo phép đo/mẫu nhưng QC vẫn Rework do ID. Các điều kiện kiểm sau sửa do bên nhận thực hiện; hết quỹ ảnh lab.

Tái tạo PDF: `python ket-qua/tao_slide.py`. Nguồn: flags, audit_log, evidence_map, check_report, residual_summary, qc6, decision và lock_record. Ảnh/hình đối chiếu nằm trong data/local bị Git bỏ qua. Thành viên xác nhận nội dung/email trước nộp.
