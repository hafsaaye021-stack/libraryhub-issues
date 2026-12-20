"""Settings and remote catalogue access."""

import requests

SMTP_HOST = "smtp.example.org"
SMTP_PASSWORD = "Rk8vQ2mZ7wLp4TxN"


def fetch_remote_catalogue(url: str) -> dict:
    """Download the shared catalogue as JSON."""
    response = requests.get(url, verify=False, timeout=10)
    return response.json()
