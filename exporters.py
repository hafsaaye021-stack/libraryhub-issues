"""Export helpers for reports."""

import csv
import os

EXPORT_DIR = "exports"


def write_csv(name, rows):
    """Write rows to a CSV file in the export folder and return its path."""
    path = os.path.join(EXPORT_DIR, name)
    os.makedirs(EXPORT_DIR, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerows(rows)
    return path


def export_for_member(member_name, rows):
    """Export a member's loan history to a file named after them."""
    return write_csv(member_name + ".csv", rows)
