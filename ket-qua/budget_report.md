# Ngân sách ảnh cuối · Dũng (P3)

| Sequence | Lượt đã xem | Trần sequence |
| --- | ---: | ---: |
| 01 | 5 | 10 |
| 02 | 3 | 10 |
| 03 | 10 | 10 |
| 04 | 5 | 10 |
| 05 | 7 | 10 |
| **Tổng** | **30** | **30 cả nhóm** |

30 bộ `(seq, frame, cam)` duy nhất, không trùng; tối đa 3 lượt/(seq,track). T1/frame0/01 không tính quỹ. Quỹ còn lại **0**. Không mở thêm ảnh sau R30.

Holdout: R24–R26 là cam01/cam03/cam05 tại frame11; các camera phụ được đóng trước khi đổi frame. R27 cam01/12, R28 cam01/19, R29 cam01/14, R30 cam01/15. R24/R27/R28 dùng track2 (đúng trần3); R29/R30 cùng theo dõi cặp ID3/8, dùng lại cùng hai ảnh cho hai cờ.

Xem lại ảnh đã ghi lượt để dựng hình chiếu geometry không tạo bộ ảnh mới. Ảnh gốc và hình đối chiếu chỉ ở `data/` và `local/`, bị Git bỏ qua. `review_plan.csv` có30 dòng viewed, `audit_log.csv` có30 dòng finding. `evidence_map.csv` nối11 cờ với9 sự kiện riêng; hai cặp cờ ID của03 và05 được gộp đúng.

`reviewer=Pn` chỉ người phụ trách kiểm tra/xác nhận theo phân công. Thành viên đối chiếu nội dung trước khi nộp; trạng thái xác nhận riêng được giữ trong evidence_map.
