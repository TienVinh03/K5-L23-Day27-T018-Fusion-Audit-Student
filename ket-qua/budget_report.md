# Quỹ lượt xem · Dũng (P3)

Đã dùng **23/30 lượt**, còn **7 lượt** cho holdout. Đếm theo bộ `(sequence, frame, camera)` mới thực sự đã hiển thị, không đếm số lần chụp lại màn hình hoặc số cờ. T1 frame 0/sequence 01 không tính theo sổ lab. Không lưu ảnh chụp CVAT vào Git.

| Sequence | Đã dùng | Trần | Còn trong sequence |
| --- | ---: | ---: | ---: |
| 01 | 5 | 10 | 5 |
| 02 | 3 | 10 | 7 |
| 03 | 10 | 10 | 0 |
| 04 | 5 | 10 | 5 |
| 05 | 0 | 10 | Tối đa 7 theo quỹ nhóm còn lại |

Không `(sequence,track_id)` nào vượt 3 lượt. Track 2/seq 01, track 7/seq 02, track 7 và track 2/seq 03, track 5/seq 04 đều đã dùng đủ 3 lượt. `review_plan.csv` giữ 19 lượt dự kiến ban đầu và thêm R20–R23 cho 4 ảnh context tự hiển thị khi mở job; tất cả đã ghi vào audit_log. Không giấu các camera mở thêm để làm đẹp quỹ.

Các R15/R16 cùng hỗ trợ hai cờ ID4 và ID6, chỉ tiêu 2 lượt ảnh. `evidence_map.csv` nối từng dòng cờ với các lượt bằng chứng và gộp hai cờ thành một sự kiện ID swap.

`reviewer=Pn` là người phụ trách kiểm tra và xác nhận theo phân công. Dũng là người nhận bàn giao file nhật ký; từng người phải kiểm lại kết luận của mình. Nhóm chưa xác nhận bằng tài khoản cá nhân.

Các hình chiếu hỗ trợ do `visualize_projection.py` dựng lại từ geometry của đề trên đúng ảnh đã ghi lượt, giữ trong `local/projection-review/` bị Git bỏ qua. Xem lại cùng ảnh không phát sinh bộ ảnh mới; chỉ dùng ảnh và nhãn trong gói dữ liệu.
