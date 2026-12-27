"""Decide access using the role and current activity status."""


def check_access(user_role, is_active):
    if user_role != "admin":
        return "denied"
    if not is_active:
        return "denied"
    return "granted"
