# Giao practice · Vũ Hoàng Nam (P4)

- MSSV: 2A202603268. Đóng gói: 14/12/2026 11:28 GMT+7.
- Repo nhóm: https://github.com/TienVinh03/K5-L23-Day27-T018-Fusion-Audit-Student.git
- Nhánh làm việc: `main`. Dùng tài khoản GitHub cá nhân đã có quyền push repo nhóm.
- Có 3 output trong `files/`; danh sách và SHA256 nằm ở hai tệp đi kèm.
- Đây là bản practice 01–04. Đã nhận ZIP holdout nhưng chưa đọc nội dung/chạy05; cần Vinh push `lock-d27` trước. Báo cáo/PDF/QC sẽ được cập nhật ở đợt cuối sau holdout.

## 1. Chuẩn bị clone và giải nén

Giải nén gói này ra ngoài clone Git, ví dụ `C:\Users\ten-ban\Downloads\T018_D27_Practice_P4_2A202603268_VuHoangNam`. Không chép cả ZIP hoặc thư mục bọc vào repo.

Khuyến nghị dùng clone mới trong thư mục riêng để tránh lẫn với hồ sơ đang chuẩn bị. Riêng Vinh nên giữ nguyên thư mục làm bài hiện tại đang có đủ 36 file và dùng một clone mới để tích hợp/push. Mở PowerShell tại thư mục cha muốn đặt clone, rồi chạy nếu chưa có clone:

```powershell
git clone https://github.com/TienVinh03/K5-L23-Day27-T018-Fusion-Audit-Student.git
Set-Location 'K5-L23-Day27-T018-Fusion-Audit-Student'
```

Nếu đã có clone, mở PowerShell tại gốc clone của chính bạn. Nhóm push lần lượt theo thứ tự P1 → P2 → P3 → P4 → P5. Người sau bắt đầu khi người trước đã push xong.

Kiểm tên và email tác giả trước khi commit:

```powershell
git config user.name
git config user.email
```

Nếu chưa đúng tài khoản của bạn, đặt `git config user.name 'Họ tên của bạn'` và `git config user.email 'Email GitHub của bạn'` trong clone này.

## 2. Cập nhật repo rồi chép đúng file được giao

Chạy khối dưới ở gốc clone. Thay đường dẫn `$goiPractice` bằng thư mục đã giải nén có chứa `files/` và `FILES_SHA256.csv`. Giữ cùng cửa sổ PowerShell cho các bước tiếp theo.

```powershell
if ((git branch --show-current) -ne 'main') { throw 'Hãy chuyển về nhánh main trước.' }
$thayDoiPractice = @(git status --porcelain)
if ($LASTEXITCODE -ne 0) { throw 'Chưa đứng trong clone Git hợp lệ.' }
if ($thayDoiPractice.Count -gt 0) { throw 'Clone còn thay đổi. Lưu công việc riêng trước khi nhận gói.' }
git pull --ff-only origin main
if ($LASTEXITCODE -ne 0) { throw 'Pull chưa thành công; dừng trước khi chép file.' }

$goiPractice = (Resolve-Path 'C:\Users\ten-ban\Downloads\T018_D27_Practice_P4_2A202603268_VuHoangNam').Path
$tepDuocGiao = @(
    'ket-qua/qc6.csv'
    'ket-qua/decision.md'
    'report/team/2A202603268_VuHoangNam.md'
)
$bangBamPractice = Import-Csv -LiteralPath (Join-Path $goiPractice 'FILES_SHA256.csv')
foreach ($tepPractice in $tepDuocGiao) {
    $nguonPractice = Join-Path (Join-Path $goiPractice 'files') $tepPractice
    $bamMongDoi = @($bangBamPractice | Where-Object { $_.path -eq $tepPractice })
    if ($bamMongDoi.Count -ne 1) { throw "Danh sách hash không hợp lệ: $tepPractice" }
    $bamThucTe = (Get-FileHash -LiteralPath $nguonPractice -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($bamThucTe -ne $bamMongDoi[0].sha256) { throw "File không khớp gói: $tepPractice" }
}
foreach ($tepPractice in $tepDuocGiao) {
    $nguonPractice = Join-Path (Join-Path $goiPractice 'files') $tepPractice
    $dichPractice = Join-Path (Get-Location).Path $tepPractice
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dichPractice) | Out-Null
    Copy-Item -LiteralPath $nguonPractice -Destination $dichPractice
}
git status --short
```

## 3. Kiểm tra báo cáo cá nhân

Mở `report/team/2A202603268_VuHoangNam.md`; bổ sung email, đọc và kiểm lại nội dung phần việc của mình trước khi xác nhận/commit. Gửi email cho Vinh để Vinh bổ sung vào TEAM.md. Chỉ sửa các file mình phụ trách. Giữ nguyên ngưỡng practice đã chốt; chưa chạy checker trên sequence05.

## 4. Commit và push

Chạy trong cùng cửa sổ PowerShell sau khi hoàn tất bước 3. Chỉ stage danh sách được giao:

```powershell
git add -- @tepDuocGiao
if ($LASTEXITCODE -ne 0) { throw 'Stage thất bại.' }
$tepDaStagePractice = @(git diff --cached --name-only)
$tepNgoaiPractice = @($tepDaStagePractice | Where-Object { $_ -notin $tepDuocGiao })
if ($tepNgoaiPractice.Count -gt 0) { throw 'Có file ngoài phần việc đang được stage; kiểm tra lại trước commit.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Cần sửa lỗi whitespace trước commit.' }
git diff --cached --stat
git commit -m 'P4: practice QC and decisions'
if ($LASTEXITCODE -ne 0) { throw 'Commit chưa thành công; dừng và kiểm tra thông báo.' }
git pull --rebase origin main
if ($LASTEXITCODE -ne 0) { throw 'Có xung đột khi cập nhật main; xử lý trước khi push.' }
git push origin HEAD:main
if ($LASTEXITCODE -ne 0) { throw 'Push chưa thành công; giữ commit và báo Vinh để phối hợp.' }
git log -1 --format='%h %an <%ae> %s'
```

Gửi SHA commit và email cho Vinh sau khi push thành công. Không force push, không tạo/di chuyển tag thay leader. Chưa coi bản practice là bản nộp cuối.
