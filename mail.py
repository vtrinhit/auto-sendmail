"""
Bulk Wedding Invitation Email Sender.

Reads guest information from an Excel file and sends personalized
wedding invitation emails via SMTP.

Usage:
    python mail.py                          # Send to all guests
    python mail.py --dry-run                # Preview without sending
    python mail.py --file guests.xlsx       # Use a custom Excel file
    python mail.py --delay 5                # 5 second delay between emails
"""

import argparse
import logging
import smtplib
import sys
import time
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
from pathlib import Path

from config import SMTPConfig
from email_template import get_subject, render_email
from excel_reader import Guest, read_guests

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / f"send_mail_{datetime.now():%Y%m%d_%H%M%S}.log"


def _setup_logging(verbose: bool = False) -> None:
    """Configure root logger with console + file handlers."""
    level = logging.DEBUG if verbose else logging.INFO
    fmt = "%(asctime)s | %(levelname)-7s | %(message)s"
    datefmt = "%Y-%m-%d %H:%M:%S"

    # File handler — always DEBUG for full traceability
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(fmt, datefmt))

    # Console handler — respects verbosity flag
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(logging.Formatter(fmt, datefmt))

    logging.basicConfig(level=logging.DEBUG, handlers=[file_handler, console_handler])


logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Email sending
# ---------------------------------------------------------------------------


def _build_message(config: SMTPConfig, guest: Guest) -> MIMEMultipart:
    """Build a MIME email message for a single guest."""
    msg = MIMEMultipart("alternative")
    msg["From"] = formataddr((config.sender_name, config.sender_email))
    msg["To"] = guest.email
    msg["Subject"] = get_subject()

    html_body = render_email(
        guest_name=guest.name,
        invitation_link=guest.invitation_link,
    )
    msg.attach(MIMEText(html_body, "html", "utf-8"))
    return msg


def _send_single_email(
    server: smtplib.SMTP,
    config: SMTPConfig,
    guest: Guest,
    dry_run: bool = False,
) -> bool:
    """
    Send one email. Returns True on success, False on failure.
    In dry-run mode, logs the email content without sending.
    """
    try:
        msg = _build_message(config, guest)

        if dry_run:
            logger.info(
                "  [DRY-RUN] Would send to: %s <%s>", guest.name, guest.email
            )
            logger.debug("  Subject: %s", msg["Subject"])
            return True

        server.sendmail(config.sender_email, guest.email, msg.as_string())
        logger.info("  ✅ Sent to: %s <%s>", guest.name, guest.email)
        return True

    except smtplib.SMTPRecipientsRefused as e:
        logger.error("  ❌ Recipient refused: %s — %s", guest.email, e)
        return False
    except smtplib.SMTPException as e:
        logger.error("  ❌ SMTP error for %s: %s", guest.email, e)
        return False
    except Exception as e:
        logger.error("  ❌ Unexpected error for %s: %s", guest.email, e)
        return False


def send_bulk_emails(
    excel_path: str,
    dry_run: bool = False,
    delay: float = 2.0,
) -> None:
    """
    Main workflow: read guests → connect SMTP → send emails.

    Args:
        excel_path: Path to the Excel file with guest data.
        dry_run: If True, preview emails without sending.
        delay: Seconds to wait between each email (avoids spam triggers).
    """
    # 1. Load configuration
    config = SMTPConfig.from_env()
    logger.info("Loaded SMTP config — server: %s, sender: %s", config.server, config.sender_email)

    # 2. Read guests
    guests = read_guests(excel_path)
    logger.info("Found %d guest(s) to email.\n", len(guests))

    if dry_run:
        logger.info("🔍 DRY-RUN MODE — no emails will actually be sent.\n")

    # 3. Connect to SMTP (skip connection in dry-run)
    server = None
    if not dry_run:
        try:
            logger.info("Connecting to SMTP server %s:%d ...", config.server, config.port)
            server = smtplib.SMTP(config.server, config.port, timeout=30)
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(config.sender_email, config.sender_password)
            logger.info("SMTP connection established.\n")
        except Exception as e:
            logger.critical("Failed to connect to SMTP server: %s", e)
            sys.exit(1)

    # 4. Send emails
    success_count = 0
    fail_count = 0

    for i, guest in enumerate(guests, start=1):
        logger.info("[%d/%d] Processing: %s", i, len(guests), guest)
        sent = _send_single_email(server, config, guest, dry_run=dry_run)
        if sent:
            success_count += 1
        else:
            fail_count += 1

        # Delay between emails (skip on last or on dry-run)
        if i < len(guests) and not dry_run:
            logger.debug("  Waiting %.1fs before next email...", delay)
            time.sleep(delay)

    # 5. Cleanup
    if server:
        server.quit()
        logger.info("\nSMTP connection closed.")

    # 6. Summary
    logger.info("\n" + "=" * 50)
    logger.info("📊 SUMMARY")
    logger.info("=" * 50)
    logger.info("  Total guests : %d", len(guests))
    logger.info("  ✅ Success   : %d", success_count)
    logger.info("  ❌ Failed    : %d", fail_count)
    if not dry_run:
        logger.info("  📄 Log file  : %s", LOG_FILE)
    logger.info("=" * 50)

    if fail_count > 0:
        sys.exit(1)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Send bulk wedding invitation emails.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python mail.py --dry-run            Preview all emails without sending
  python mail.py                      Send emails to all guests in input.xlsx
  python mail.py -f guests.xlsx -d 5  Use custom file with 5s delay
        """,
    )
    parser.add_argument(
        "-f", "--file",
        default="input.xlsx",
        help="Path to the Excel file with guest data (default: input.xlsx)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview emails without actually sending them",
    )
    parser.add_argument(
        "-d", "--delay",
        type=float,
        default=2.0,
        help="Delay in seconds between each email (default: 2.0)",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose/debug logging output",
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    _setup_logging(verbose=args.verbose)

    logger.info("🚀 Wedding Invitation Email Sender")
    logger.info("=" * 50)

    send_bulk_emails(
        excel_path=args.file,
        dry_run=args.dry_run,
        delay=args.delay,
    )


if __name__ == "__main__":
    main()