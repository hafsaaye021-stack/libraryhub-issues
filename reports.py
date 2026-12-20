"""Monthly reports."""

from libraryhub.exporters import write_csv


def monthly_report(rows):
    """Write the monthly loans report."""
    return write_csv("monthly.csv", rows)
