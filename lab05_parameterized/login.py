"""A deliberately simple presence check for parameterized login tests."""


def is_valid_login(username, password):
    if not username:
        return False
    return bool(password)
