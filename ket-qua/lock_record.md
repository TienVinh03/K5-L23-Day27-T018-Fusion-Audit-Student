# Hồ sơ chuẩn bị khóa ngưỡng · Vinh (P5)

Ngày: 14/12/2026 (GMT+7). **Chưa tạo/push tag `lock-d27`**, vì người dùng yêu cầu bàn giao để từng thành viên tự commit. Đây là hồ sơ chuẩn bị, không thay cho lịch sử Git.

- SHA256 bản ngưỡng practice đã đối chiếu: `303aa7fd0bf0048b42afa59852554414981fd43b714005e80024cad07804df23`.
- Ngưỡng vẫn là giá trị mặc định, bổ sung lý do từ 41 track của 01–04; calib_deg=0.5 không đổi.
- Practice có 8 cờ, xác nhận8/8,0 sai trong mẫu;23/30 lượt. Chưa có xác nhận thành viên.
- Đã nhận `day27_holdout_seq05.zip` (3,101,394 byte), SHA256 `21804093beea0e147c4a07a706ca7f20bae288dd4d7fa575ed76de1833c0792d`. Chỉ kiểm danh sách tệp; chưa giải nén/đọc nội dung/chạy sequence 05. Đang chờ tag `lock-d27`.

Sau khi thành viên đã commit/push T1–T3, Vinh pull đủ bài và chạy:

```powershell
python -m labkit --checkpoint flags
git status --short
git show HEAD:ket-qua/thresholds.yaml
git tag lock-d27
git push origin HEAD
git push origin lock-d27
```

Trước tag, kiểm tra HEAD đã chứa TEAM,4 health, ngưỡng,4 flags, audit_log và check_report. Không tag commit cũ chỉ chứa đề. Không đổi hoặc di chuyển tag đã công bố. Ghi SHA thật và thời điểm sau khi thao tác.

Chỉ sau khi coach nhận tag và phát holdout, kiểm ngưỡng working tree trùng bản tag rồi chạy đúng 1 lần:

```powershell
git diff lock-d27 -- ket-qua/thresholds.yaml
python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
python -m labkit --checkpoint holdout
```

Nếu diff không rỗng, dừng để khôi phục đúng bản đã khóa trước lần chạy, không sửa ngưỡng dựa trên 05. Bổ sung SHA tag, SHA ngưỡng, lệnh/thời điểm và kết quả lần chạy thật vào run_record.md. Tiếp tục xác nhận05 trong 7 lượt còn lại, sửa QC/báo cáo/slide4, sau đó checkpoint submit.
