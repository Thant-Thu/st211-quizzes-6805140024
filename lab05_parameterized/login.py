def is_valid_login(username, password):
    """A login is valid only when both fields are non-empty."""
    return bool(username) and bool(password)
