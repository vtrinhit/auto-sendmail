<div align="center">

# ✉️ AutoSendMail

**Bulk Wedding Invitation Email Sender**

Send bulk wedding invitation emails with a beautiful HTML template, reading guest lists from Excel and delivering via SMTP.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[🇻🇳 Tiếng Việt](README.vi.md)

</div>

---

## ✨ Features

- 📧 **Bulk email sending** — send to your entire guest list from an Excel file
- 🎨 **Premium HTML template** — elegant Navy & Gold design, fully responsive
- 🔒 **Secure** — credentials stored in `.env`, guest data git-ignored
- 🧪 **Dry-run mode** — preview all emails without actually sending
- 📝 **Detailed logging** — console + file output with summary report
- ⏱️ **Anti-spam** — configurable delay between emails to avoid spam filters
- ✅ **Validation** — automatically skips rows with missing data, with clear warnings

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/vtrinhit/auto-sendmail.git
cd auto-sendmail

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure `.env`

Create a `.env` file in the project root:

```env
SMTP_SERVER=smtp.office365.com
SMTP_PORT=587
SENDER_EMAIL=your-email@example.com
SENDER_PASSWORD=your-app-password
SENDER_NAME=Your Name
```

> [!WARNING]
> Use an **App Password** instead of your account password.
> The `.env` file is git-ignored — credentials will never be committed.

### 3. Create `input.xlsx`

> [!IMPORTANT]
> `input.xlsx` contains personal guest information and is git-ignored.
> You must create this file yourself after cloning.

Create an Excel file in the project root with this structure:

| Column | Content           | Required |
|--------|-------------------|----------|
| B      | Guest name        | ✅       |
| C      | Guest email       | ✅       |
| J      | Invitation link   | ✅       |

- **Row 1:** Header (automatically skipped)
- **Row 2+:** Guest data
- Rows missing name, email, or link are automatically skipped with a warning

### 4. Run

```bash
# ✅ Always preview before sending
python mail.py --dry-run

# 📧 Send emails to all guests
python mail.py
```

---

## 📖 Advanced Usage

```bash
# Use a different Excel file
python mail.py --file path/to/guests.xlsx

# Custom delay between emails (default: 2 seconds)
python mail.py --delay 5

# Enable debug mode (verbose output)
python mail.py --verbose

# Combine multiple options
python mail.py --file guests.xlsx --delay 3 --verbose
```

### CLI Options

| Option              | Default       | Description                              |
|---------------------|---------------|------------------------------------------|
| `-f`, `--file`      | `input.xlsx`  | Path to the Excel file with guest data   |
| `--dry-run`         | `false`       | Preview emails without sending           |
| `-d`, `--delay`     | `2.0`         | Delay (seconds) between each email       |
| `-v`, `--verbose`   | `false`       | Enable debug logging                     |

---

## 📁 Project Structure

```
AutoSendMail/
├── .env                  # 🔒 SMTP credentials (git-ignored)
├── .gitignore            # Git ignore rules
├── requirements.txt      # Python dependencies
├── config.py             # Load & validate environment variables
├── excel_reader.py       # Read & validate guest list from Excel
├── email_template.py     # HTML email template (Navy & Gold)
├── mail.py               # 🚀 Entry point — CLI & bulk sender
├── input.xlsx            # 📋 Guest list (git-ignored, create your own)
├── logs/                 # 📝 Log files (git-ignored)
├── README.md             # 🇬🇧 English docs (this file)
└── README.vi.md          # 🇻🇳 Vietnamese docs
```

---

## 📝 Logging

Each run creates a log file at:

```
logs/send_mail_YYYYMMDD_HHMMSS.log
```

Contains per-email details (success/failure), specific errors, and a final summary.

---

## 🛡️ Security

| File          | Status         | Reason                                  |
|---------------|----------------|-----------------------------------------|
| `.env`        | 🔒 Git-ignored | Contains SMTP password                  |
| `input.xlsx`  | 🔒 Git-ignored | Contains guest personal information     |
| `logs/`       | 🔒 Git-ignored | May contain email addresses in logs     |

---

## 📋 System Requirements

- **Python** 3.10+
- **Dependencies:** `openpyxl`, `python-dotenv`
- **SMTP:** Office365 / Outlook account with App Password

---

<div align="center">

**Made with ❤️ for wedding invitations**

</div>
