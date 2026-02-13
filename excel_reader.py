"""
Excel reader module.
Reads guest information from the input Excel file.
"""

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import List

import openpyxl

logger = logging.getLogger(__name__)


@dataclass
class Guest:
    """Represents a wedding guest parsed from the Excel file."""

    name: str
    email: str
    invitation_link: str
    row_number: int  # Original Excel row for traceability

    def __str__(self) -> str:
        return f"Guest(name='{self.name}', email='{self.email}', row={self.row_number})"


def read_guests(filepath: str | Path) -> List[Guest]:
    """
    Read guest list from an Excel file.

    Expected columns (1-indexed):
        B (2) - Tên khách mời (Guest name)
        C (3) - Email
        J (10) - Link thiệp mời (Invitation link)

    Guests start from row 2 (row 1 is the header).
    Rows with missing name, email, or invitation link are skipped with a warning.

    Args:
        filepath: Path to the .xlsx file.

    Returns:
        List of Guest objects with valid data.

    Raises:
        FileNotFoundError: If the Excel file does not exist.
        ValueError: If the file contains no valid guests.
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"Excel file not found: {filepath}")

    logger.info("Reading guest list from: %s", filepath)

    wb = openpyxl.load_workbook(filepath, read_only=True, data_only=True)
    ws = wb.active

    guests: List[Guest] = []
    skipped = 0

    for row_num in range(2, ws.max_row + 1):
        name = ws.cell(row=row_num, column=2).value  # Column B
        email = ws.cell(row=row_num, column=3).value  # Column C
        invitation_link = ws.cell(row=row_num, column=10).value  # Column J

        # Validate required fields
        if not name or not email or not invitation_link:
            missing_fields = []
            if not name:
                missing_fields.append("name")
            if not email:
                missing_fields.append("email")
            if not invitation_link:
                missing_fields.append("invitation_link")
            logger.warning(
                "Row %d: Skipped — missing fields: %s",
                row_num,
                ", ".join(missing_fields),
            )
            skipped += 1
            continue

        guests.append(
            Guest(
                name=str(name).strip(),
                email=str(email).strip(),
                invitation_link=str(invitation_link).strip(),
                row_number=row_num,
            )
        )

    wb.close()

    logger.info(
        "Loaded %d guest(s), skipped %d row(s).", len(guests), skipped
    )

    if not guests:
        raise ValueError(
            f"No valid guests found in '{filepath}'. "
            "Please check columns B (name), C (email), J (invitation link)."
        )

    return guests
