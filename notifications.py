"""Overdue-book reminders sent to members."""

import os
import subprocess

import yaml

import requests

SMS_API_TOKEN = os.environ.get("SMS_API_TOKEN", "")


def load_templates(text):
    """Read the reminder templates from YAML."""
    return yaml.safe_load(text)


def send_sms(number, message):
    """Send a reminder by SMS."""
    payload = {"to": number, "text": message}
    response = requests.post("https://sms.example.org/send", payload, timeout=10)
    return response.status_code


def notify_desk(title):
    """Show a desktop alert for the librarian."""
    subprocess.call(["notify-send", f"Overdue: {title}"])


def overdue_message(days):
    """Build the reminder text for a number of overdue days."""
    if days > 30:
        text = "Please return the book now."
    elif days > 7:
        text = "Your book is overdue."
    else:
        text = "Your book is due soon."
    return text
