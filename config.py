"""
Configuration module.
Loads SMTP credentials and sender info from .env file.
"""

import os
import sys
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root
_env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(_env_path)


@dataclass(frozen=True)
class SMTPConfig:
    """Immutable SMTP configuration loaded from environment variables."""

    server: str
    port: int
    sender_email: str
    sender_password: str
    sender_name: str

    @classmethod
    def from_env(cls) -> "SMTPConfig":
        """Create config from environment variables. Exits on missing keys."""
        required_vars = {
            "SMTP_SERVER": "SMTP server address",
            "SMTP_PORT": "SMTP port number",
            "SENDER_EMAIL": "Sender email address",
            "SENDER_PASSWORD": "Sender email password / app password",
            "SENDER_NAME": "Sender display name",
        }

        missing = [
            f"  - {var} ({desc})"
            for var, desc in required_vars.items()
            if not os.getenv(var)
        ]

        if missing:
            print("❌ Missing required environment variables in .env:")
            print("\n".join(missing))
            print(f"\nPlease check your .env file at: {_env_path}")
            sys.exit(1)

        return cls(
            server=os.getenv("SMTP_SERVER"),
            port=int(os.getenv("SMTP_PORT")),
            sender_email=os.getenv("SENDER_EMAIL"),
            sender_password=os.getenv("SENDER_PASSWORD"),
            sender_name=os.getenv("SENDER_NAME"),
        )
