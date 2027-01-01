# TodoList

Ứng dụng web quản lý công việc dạng Dashboard, viết bằng Django, dùng PostgreSQL trên Neon.tech, giao diện HTML/CSS.

Làm lần lượt từ Bước 1. Mỗi bước kiểm tra ra đúng kết quả rồi mới sang bước sau. Hướng dẫn dành cho Windows.

## Bước 1. Cài Python

1. Vào https://www.python.org/downloads/ và tải bản mới nhất (từ 3.12 trở lên).
2. Mở file vừa tải. Nếu có ô **Add python.exe to PATH** thì tích vào, rồi bấm **Install Now**.
3. Đóng hết cửa sổ PowerShell, mở lại (bấm phím Windows, gõ `PowerShell`, Enter).
4. Kiểm tra:

```powershell
python --version
```

Kết quả đúng có dạng `Python 3.x.x`.

## Bước 2. Cài Git

1. Vào https://git-scm.com/downloads/win và tải bản cho Windows.
2. Mở file, bấm **Next** giữ nguyên mặc định đến khi xong.
3. Mở lại PowerShell và kiểm tra:

```powershell
git --version
```

4. Khai báo tên và email (dùng email GitHub):

```powershell
git config --global user.name "Ten cua ban"
git config --global user.email "email@cua-ban.com"
```

## Bước 3. Cài VS Code

1. Tải tại https://code.visualstudio.com/ và cài, nên tích **Add to PATH** và **Open with Code**.
2. Mở VS Code, nhấn `Ctrl+Shift+X`, cài tiện ích **Python** của Microsoft.

## Bước 4. Tạo tài khoản GitHub

1. Đăng ký tại https://github.com/.
2. Gửi tên tài khoản cho chủ repo để được thêm làm collaborator (**Settings → Collaborators → Add people**).
3. Mở email mời và bấm chấp nhận.

## Bước 5. Lấy project về

Chọn thư mục muốn lưu, ví dụ Desktop:

```powershell
cd $HOME\Desktop
git clone https://github.com/lttlieu/TodoList.git
cd TodoList
code .
```

VS Code mở project. Nếu lệnh `code` không chạy thì dùng **File → Open Folder** và chọn `TodoList`. Từ đây gõ lệnh trong Terminal của VS Code (`` Ctrl+` ``). Nếu Desktop bị đồng bộ OneDrive thì dùng đường dẫn thư mục Desktop thật trên máy.

## Bước 6. Tạo môi trường ảo

Môi trường ảo giữ thư viện của project tách riêng.

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Đúng là khi đầu dòng lệnh có `(.venv)`. Nếu báo `running scripts is disabled`, chạy lệnh sau, chọn `Y`, rồi kích hoạt lại:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Bước 7. Cài thư viện

Đảm bảo đang có `(.venv)`:

```powershell
pip install django "psycopg[binary]" python-dotenv dj-database-url
```

| Thư viện | Tác dụng |
|---|---|
| django | Framework web |
| psycopg | Kết nối PostgreSQL |
| python-dotenv | Đọc file `.env` |
| dj-database-url | Chuyển chuỗi kết nối thành cấu hình Django |

## Bước 8. Lấy chuỗi kết nối Neon

**Thành viên:** xin nhóm trưởng chuỗi kết nối (gửi riêng), rồi sang Bước 9. Không cần tạo database mới.

**Nhóm trưởng:**

1. Đăng nhập https://neon.tech (có thể dùng tài khoản GitHub).
2. Mở project của nhóm. Chỉ khi chưa có mới bấm **New Project**, chọn vùng Singapore.
3. Bấm **Connect**, chọn đúng database `todo_db`, rồi sao chép chuỗi bắt đầu bằng `postgresql://`.
4. Nếu mật khẩu từng bị lộ, đặt lại mật khẩu của role trước khi sao chép.

## Bước 9. Tạo file .env

1. Trong VS Code, chuột phải vùng trống ở danh sách file → **New File**.
2. Đặt tên đúng là `.env`, nằm cùng cấp với `manage.py` (không nằm trong `Task` hay `TodoProject`).
3. Dán một dòng, không có khoảng trắng quanh dấu `=`, rồi lưu (`Ctrl+S`):

```
DATABASE_URL=postgresql://USER:PASSWORD@HOST/todo_db?sslmode=require
```

Thay phần sau dấu `=` bằng chuỗi thật. **Không đưa chuỗi thật vào README, code hay ảnh chụp.**

## Bước 10. Tạo bảng trong database

```powershell
python manage.py migrate
```

Thấy `OK` hoặc `No migrations to apply` là kết nối được.

## Bước 11. Chạy web

```powershell
python manage.py runserver
```

Mở trình duyệt vào http://127.0.0.1:8000/. Giữ Terminal đang chạy; nhấn `Ctrl+C` để tắt.

**Những lần sau** chỉ cần mở project rồi chạy:

```powershell
git pull origin main
.venv\Scripts\activate
python manage.py migrate
python manage.py runserver
```

## Các trang

| Đường dẫn | Trang |
|---|---|
| `/` | Tổng quan |
| `/viec-cua-toi/` | Việc của tôi |
| `/hom-nay/` | Hôm nay |
| `/lich/` | Lịch |
| `/du-an/` | Dự án |
| `/chi-tiet-du-an/` | Chi tiết dự án |
| `/thanh-vien/` | Thành viên |
| `/cai-dat/` | Cài đặt |
| `/ho-tro/` | Hỗ trợ |
| `/admin/` | Quản trị Django |

## Quản lý công việc

Tạo tài khoản quản trị (database dùng chung nên mỗi người chỉ tạo một lần):

```powershell
python manage.py createsuperuser
```

Đăng nhập tại `/admin/`, chọn **Cong viecs** để thêm, sửa, xóa hoặc tích **Da xong**.

**Lưu ý:** các trang giao diện hiện dùng dữ liệu mẫu viết sẵn, chưa lấy từ database. Cả nhóm dùng chung database, nên sửa hoặc xóa sẽ ảnh hưởng mọi người.

## Cấu trúc thư mục

```
TodoList/
├── manage.py
├── .env               (tự tạo, không đẩy lên GitHub)
├── TodoProject/       cấu hình: settings.py, urls.py
└── Task/
    ├── models.py      model CongViec
    ├── views.py       mỗi trang một hàm
    ├── urls.py        đường dẫn các trang
    ├── admin.py       đăng ký model vào Admin
    ├── migrations/    thay đổi cấu trúc database
    ├── templates/Task/    file HTML
    └── static/Task/       file CSS
```

## Làm việc nhóm với Git

```powershell
git switch main
git pull origin main
git switch -c feature/ten-chuc-nang
# sửa code
git add .
git status
git commit -m "Mo ta thay doi"
git push -u origin feature/ten-chuc-nang
```

Kiểm tra `git status` trước khi commit, rồi tạo Pull Request trên GitHub. Nếu sửa `models.py`, chạy `python manage.py makemigrations` và commit cả file migration.

## Lỗi thường gặp

| Lỗi | Cách sửa |
|---|---|
| `python is not recognized` | Cài lại Python, tích Add python.exe to PATH |
| `running scripts is disabled` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| `No module named ...` | Kích hoạt `.venv`, cài lại thư viện |
| `settings.DATABASES is improperly configured` | Kiểm tra file `.env` |
| `password authentication failed` | Xin lại chuỗi kết nối mới |
| `connection timeout` | Đợi vài giây rồi chạy lại |
