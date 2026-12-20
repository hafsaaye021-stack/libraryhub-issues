"""Small admin console for librarians."""

import os
import requests

ADMIN_PASSWORD = "admin123"
DEBUG = True


def login(password):
    """Check the admin password."""
    return password == ADMIN_PASSWORD


def run_maintenance(command):
    """Run a maintenance command typed by the admin."""
    os.system("sh -c '" + command + "'")


def import_catalogue(url):
    """Import a catalogue from a URL given by the admin."""
    data = requests.get(url, verify=False).json()
    return data


def view_log(name):
    """Return the contents of a log file."""
    return open("/var/log/libraryhub/" + name).read()
