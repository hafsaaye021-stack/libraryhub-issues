"""Member accounts, passwords and roles."""

import hashlib
import secrets


def hash_password(password: str) -> str:
    """Hash a member password before it is stored."""
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 200_000)
    return f"{salt}${digest.hex()}"


def new_reset_token() -> str:
    """Create a password reset token."""
    reset_token = secrets.token_urlsafe(32)
    return reset_token


def is_admin(role):
    """Tell whether a role is the administrator role."""
    return role == "admin"


def loan_limit(member_type):
    """Return how many books a member may borrow."""
    if member_type == "student":
        limit = 3
    elif member_type == "staff":
        limit = 10
    else:
        limit = 1
    return limit
