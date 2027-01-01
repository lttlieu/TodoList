TÀI LIỆU HƯỚNG DẪN DỰ ÁN TODOLIST
(Django + PostgreSQL Neon + HTML/CSS)

────────────────────────────────────────────

PHẦN 1. GIỚI THIỆU DỰ ÁN

1.1. Mục tiêu
Xây dựng ứng dụng web quản lý công việc (TodoList) dạng Dashboard, sử dụng Django làm backend, PostgreSQL làm cơ sở dữ liệu, HTML/CSS làm giao diện.

1.2. Tính năng chính
- Dashboard tổng quan: thống kê tổng công việc, đang làm, đã hoàn thành, quá hạn.
- Biểu đồ trạng thái công việc.
- Tiến độ theo dự án.
- Danh sách việc sắp đến hạn.
- Quản lý công việc: thêm, sửa, xóa, đánh dấu hoàn thành.
- Quản lý dự án và thành viên.
- Trang quản trị Django Admin.

1.3. Công nghệ sử dụng
- Backend: Python 3.12+, Django 6.x.
- Database: PostgreSQL trên nền tảng Neon.tech (dùng chung cho cả nhóm).
- Driver: psycopg[binary].
- Frontend: HTML5, CSS3.
- Quản lý mã nguồn: Git + GitHub.

────────────────────────────────────────────

PHẦN 2. YÊU CẦU HỆ THỐNG

- Python 3.12 trở lên.
- Git.
- Tài khoản GitHub.
- Chuỗi kết nối Neon.tech (do nhóm trưởng cung cấp riêng).

────────────────────────────────────────────

PHẦN 3. HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY DỰ ÁN

Bước 1. Clone mã nguồn từ GitHub
Mở Terminal, gõ:
    git clone https://github.com/lttlieu/TodoList.git
    cd TodoList

Bước 2. Tạo môi trường ảo
Windows (PowerShell):
    python -m venv .venv
    .venv\Scripts\activate

Khi kích hoạt thành công, đầu dòng lệnh sẽ có (.venv).

Bước 3. Cài đặt thư viện
    pip install -r requirements.txt

Nếu chưa có requirements.txt, cài thủ công:
    pip install django "psycopg[binary]" python-dotenv dj-database-url

Bước 4. Cấu hình database Neon.tech
Tạo file .env ở thư mục gốc với nội dung:
    DATABASE_URL=postgresql://todo_db_owner:npg_iNhqEAWl9aL2@ep-cool-waterfall-br4ul62j-pooler.c-6.ap-southeast-1.aws.neon.tech/todo_db?sslmode=require&channel_binding=require

Lưu ý: KHÔNG đẩy file .env lên GitHub.

Bước 5. Chạy migration
    python manage.py migrate

Nếu thấy các dòng "Applying ... OK" là kết nối database thành công.

Bước 6. Khởi động server
    python manage.py runserver

Mở trình duyệt truy cập:
- Giao diện chính: http://127.0.0.1:8000/
- Trang quản trị: http://127.0.0.1:8000/admin/

────────────────────────────────────────────

PHẦN 4. CẤU HÌNH settings.py

Trong file TodoProject/settings.py, phần DATABASES viết như sau:

import os
from pathlib import Path
from dotenv import load_dotenv
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DATABASES = {
    'default': dj_database_url.config(
        conn_max_age=300,
        conn_health_checks=True,
        disable_server_side_cursors=True,
    )
}

Giải thích: các tham số conn_max_age và conn_health_checks giúp tránh lỗi khi Neon tự động tạm dừng compute sau 5 phút không hoạt động.

────────────────────────────────────────────

PHẦN 5. CẤU TRÚC THƯ MỤC DỰ ÁN

TodoList/
├── manage.py
├── requirements.txt
├── .gitignore
├── .env                    (không đẩy lên GitHub)
├── TodoProject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── Task/
    ├── models.py
    ├── views.py
    ├── admin.py
    ├── urls.py
    ├── migrations/
    ├── templates/Task/
    │   ├── tong-quan.html
    │   ├── viec-cua-toi.html
    │   ├── hom-nay.html
    │   ├── lich.html
    │   ├── du-an.html
    │   └── thanh-vien.html
    └── static/Task/
        └── style.css

────────────────────────────────────────────

PHẦN 6. QUY TRÌNH LÀM VIỆC NHÓM VỚI GIT

6.1. Lấy code mới nhất
    git pull origin main

6.2. Tạo nhánh mới để làm việc
    git checkout -b ten-nhanh

6.3. Đẩy thay đổi lên GitHub
    git add .
    git commit -m "Mô tả thay đổi"
    git push -u origin ten-nhanh

6.4. Quy ước đặt tên nhánh
- feature/ten-chuc-nang  (thêm tính năng mới)
- fix/ten-loi            (sửa lỗi)
- docs/ten-tai-lieu      (cập nhật tài liệu)

────────────────────────────────────────────

PHẦN 7. XỬ LÝ LỖI THƯỜNG GẶP

Lỗi: python is not recognized
Nguyên nhân: Python chưa có trong PATH.
Cách sửa: Cài lại Python, tích "Add python.exe to PATH".

Lỗi: running scripts is disabled
Nguyên nhân: PowerShell chặn script.
Cách sửa: Chạy Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

Lỗi: ModuleNotFoundError: django
Nguyên nhân: Chưa kích hoạt .venv.
Cách sửa: Chạy .venv\Scripts\activate

Lỗi: DATABASE_URL is not set
Nguyên nhân: Thiếu file .env.
Cách sửa: Tạo .env với chuỗi kết nối Neon.

Lỗi: connection timeout
Nguyên nhân: Neon đang tạm dừng compute.
Cách sửa: Thử lại, lần đầu kết nối chậm ~800ms.

Lỗi: TemplateDoesNotExist
Nguyên nhân: Sai cấu trúc thư mục templates.
Cách sửa: Kiểm tra Task/templates/Task/tong-quan.html

Lỗi: Giao diện mất màu
Nguyên nhân: Chưa load static.
Cách sửa: Thêm {% load static %} đầu file HTML.

────────────────────────────────────────────

PHẦN 8. BẢO MẬT

- KHÔNG đẩy file .env lên GitHub (đã có trong .gitignore).
- KHÔNG đẩy thư mục .venv/ lên GitHub.
- KHÔNG ghi cứng mật khẩu database trong settings.py.
- 
