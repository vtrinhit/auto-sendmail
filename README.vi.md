<div align="center">

# ✉️ AutoSendMail

**Bulk Wedding Invitation Email Sender**

Gửi email mời đám cưới hàng loạt với template HTML đẹp mắt, đọc danh sách khách mời từ Excel, gửi qua SMTP.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[🇬🇧 English](README.md)

</div>

---

## ✨ Tính năng

- 📧 **Gửi email hàng loạt** — gửi đến toàn bộ danh sách khách mời từ file Excel
- 🎨 **Template HTML premium** — thiết kế Navy & Gold sang trọng, responsive
- 🔒 **Bảo mật** — credentials lưu trong `.env`, dữ liệu khách mời git-ignored
- 🧪 **Dry-run mode** — preview toàn bộ email mà không gửi thật
- 📝 **Logging chi tiết** — ghi log ra console + file, kèm tổng kết cuối mỗi lần chạy
- ⏱️ **Anti-spam** — tùy chỉnh delay giữa các email để tránh bị đánh dấu spam
- ✅ **Validation** — tự động bỏ qua hàng thiếu dữ liệu, log cảnh báo rõ ràng

---

## 🚀 Bắt đầu nhanh

### 1. Clone & Cài đặt

```bash
git clone <repo-url>
cd AutoSendMail

# Tạo virtual environment (khuyến nghị)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# Cài dependencies
pip install -r requirements.txt
```

### 2. Cấu hình `.env`

Tạo file `.env` tại thư mục gốc:

```env
SMTP_SERVER=smtp.office365.com
SMTP_PORT=587
SENDER_EMAIL=your-email@example.com
SENDER_PASSWORD=your-app-password
SENDER_NAME=Tên của bạn
```

> [!WARNING]
> Sử dụng **App Password** thay vì mật khẩu tài khoản chính.
> File `.env` đã được thêm vào `.gitignore` — không bao giờ commit credentials.

### 3. Tạo file `input.xlsx`

> [!IMPORTANT]
> File `input.xlsx` chứa thông tin cá nhân khách mời nên đã được thêm vào `.gitignore`.
> Sau khi clone repo, bạn cần tự tạo file này.

Tạo file Excel tại thư mục gốc với cấu trúc:

| Cột | Nội dung           | Bắt buộc |
|-----|--------------------|----------|
| B   | Tên khách mời       | ✅       |
| C   | Email khách mời     | ✅       |
| J   | Link thiệp mời     | ✅       |

- **Row 1:** Header (tự động bỏ qua)
- **Row 2+:** Dữ liệu khách mời
- Các row thiếu tên, email hoặc link sẽ tự động bỏ qua kèm log cảnh báo

### 4. Chạy

```bash
# ✅ Luôn preview trước khi gửi thật
python mail.py --dry-run

# 📧 Gửi email cho tất cả khách mời
python mail.py
```

---

## 📖 Sử dụng nâng cao

```bash
# Dùng file Excel khác
python mail.py --file path/to/guests.xlsx

# Tùy chỉnh delay giữa mỗi email (mặc định: 2 giây)
python mail.py --delay 5

# Bật chế độ debug (hiện thêm thông tin chi tiết)
python mail.py --verbose

# Kết hợp nhiều tùy chọn
python mail.py --file guests.xlsx --delay 3 --verbose
```

### CLI Options

| Option              | Mặc định      | Mô tả                                      |
|---------------------|---------------|---------------------------------------------|
| `-f`, `--file`      | `input.xlsx`  | Đường dẫn file Excel danh sách khách mời     |
| `--dry-run`         | `false`       | Preview email mà không gửi thật              |
| `-d`, `--delay`     | `2.0`         | Delay (giây) giữa mỗi email                 |
| `-v`, `--verbose`   | `false`       | Bật chế độ debug logging                     |

---

## 📁 Cấu trúc dự án

```
AutoSendMail/
├── .env                  # 🔒 SMTP credentials (git-ignored)
├── .gitignore            # Git ignore rules
├── requirements.txt      # Python dependencies
├── config.py             # Load & validate biến môi trường
├── excel_reader.py       # Đọc & validate danh sách khách mời
├── email_template.py     # Template HTML email (Navy & Gold)
├── mail.py               # 🚀 Entry point — CLI & bulk send
├── input.xlsx            # 📋 Danh sách khách mời (git-ignored, tự tạo)
├── logs/                 # 📝 Log files (git-ignored)
└── README.md
```

---

## 📝 Logging

Mỗi lần chạy tạo file log tại:

```
logs/send_mail_YYYYMMDD_HHMMSS.log
```

Chứa chi tiết từng email: thành công / thất bại, lỗi cụ thể, và tổng kết cuối.

---

## 🛡️ Bảo mật

| File          | Trạng thái     | Lý do                                |
|---------------|----------------|--------------------------------------|
| `.env`        | 🔒 Git-ignored | Chứa mật khẩu SMTP                   |
| `input.xlsx`  | 🔒 Git-ignored | Chứa thông tin cá nhân khách mời      |
| `logs/`       | 🔒 Git-ignored | Có thể chứa email addresses trong log |

---

## 📋 Yêu cầu hệ thống

- **Python** 3.10+
- **Dependencies:** `openpyxl`, `python-dotenv`
- **SMTP:** Tài khoản Office365 / Outlook với App Password

---

<div align="center">

**Made with ❤️ for wedding invitations**

</div>
