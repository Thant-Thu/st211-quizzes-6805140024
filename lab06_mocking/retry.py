"""Retry a flaky payment a limited number of times."""


def retry_payment(gateway, amount, attempts=3):
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    last_error = None
    for _ in range(attempts):
        try:
            return gateway.charge(amount)
        except ConnectionError as error:
            last_error = error
    raise last_error
