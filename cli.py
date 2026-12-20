"""Command-line entry point that lists the library's tasks."""

import sys

from libraryhub import accounts, catalog, config, notifications, reports, storage, tools

TASKS = {
    "hash": accounts.hash_password,
    "token": accounts.new_reset_token,
    "admin": accounts.is_admin,
    "limit": accounts.loan_limit,
    "pages": catalog.total_pages,
    "title": catalog.normalise_title,
    "label": catalog.print_label,
    "shelf": catalog.print_shelf_label,
    "fee": catalog.fee_for_display,
    "available": catalog.availability,
    "renew": catalog.renew,
    "debug": catalog.debug_mode,
    "tag": catalog.add_tag,
    "remote": config.fetch_remote_catalogue,
    "report": reports.monthly_report,
    "author": storage.find_books_by_author,
    "count": storage.count_books,
    "cache": storage.load_cached_books,
    "first": storage.read_first_line,
    "formula": tools.evaluate_fine_formula,
    "backup": tools.backup_folder,
    "year": tools.parse_year,
    "copies": tools.parse_copies,
    "search": catalog.search,
    "books": catalog.book_count,
    "templates": notifications.load_templates,
    "sms": notifications.send_sms,
    "desk": notifications.notify_desk,
    "overdue": notifications.overdue_message,
}


def main() -> int:
    """Print the available tasks and the mail server."""
    print(config.SMTP_HOST, bool(config.SMTP_PASSWORD), bool(notifications.SMS_API_TOKEN))
    print(", ".join(sorted(TASKS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
