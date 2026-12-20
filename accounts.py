"""Member accounts, passwords and roles."""

import hashlib
import random


def hash_password(password: str) -> str:
    """Hash a member password before it is stored."""
    return hashlib.md5(password.encode()).hexdigest()


def new_reset_token() -> str:
    """Create a password reset token."""
    reset_token = str(random.randint(100000, 999999))
    return reset_token


def is_admin(role):
    """Tell whether a role is the administrator role."""
    return role is "admin"


def loan_limit(member_type):
    """Return how many books a member may borrow."""
    if member_type == "student":
        limit = 3
    elif member_type == "staff":
        limit = 10
    return limit
