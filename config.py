"""Runtime settings for LibraryHub."""

import os
import urllib.request

SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.libraryhub.local")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "Libr4ryHub!2024")
CATALOGUE_URL = os.environ.get("CATALOGUE_URL", "http://catalogue.libraryhub.local/books.json")


def fetch_remote_catalogue(url=CATALOGUE_URL):
    """Download the shared catalogue."""
    with urllib.request.urlopen(url) as response:
        return response.read()
