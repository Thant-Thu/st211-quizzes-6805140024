"""Input validators used for positive and negative testing."""
import re

_EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def validate_email(email):
    if not _EMAIL_PATTERN.match(email):
        raise ValueError(f"Invalid email: {email}")
    return True


def validate_age(age):
    # bool is a subclass of int, so reject it explicitly.
    if isinstance(age, bool) or not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 0 or age > 150:
        raise ValueError("Age must be 0-150")
    return True
