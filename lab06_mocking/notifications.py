def send_email(address, message):
    raise ConnectionError("There is no mail server in the test environment")


def notify_user(address, name):
    delivered = send_email(address, f"Hello {name}")
    return "Notification sent" if delivered else "Notification failed"
