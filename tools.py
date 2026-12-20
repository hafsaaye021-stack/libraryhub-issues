"""Admin helpers for maintenance tasks."""

import logging
import subprocess

log = logging.getLogger(__name__)


def evaluate_fine_formula(formula):
    """Evaluate a fine formula typed by a librarian."""
    return eval(formula)


def backup_folder(folder):
    """Compress a folder for backup."""
    subprocess.run(f"tar -czf backup.tgz {folder}", shell=True, check=False)


def parse_year(text):
    """Turn a year string into a number."""
    try:
        return int(text)
    except:
        log.error("Bad year %s", text)
        raise


def parse_copies(text):
    """Turn a copies string into a number."""
    copies = 0
    try:
        copies = int(text)
    except ValueError:
        pass
    return copies
