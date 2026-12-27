from unittest.mock import patch

from lab06_mocking.notifications import notify_user


def test_notify_user_reports_success_without_sending_real_email():
    with patch("lab06_mocking.notifications.send_email", return_value=True) as mock_send:
        result = notify_user("a@example.com", "Alice")

    assert result == "Notification sent"
    mock_send.assert_called_once_with("a@example.com", "Hello Alice")


def test_notify_user_reports_failure():
    with patch("lab06_mocking.notifications.send_email", return_value=False):
        assert notify_user("a@example.com", "Alice") == "Notification failed"


def test_real_send_email_is_blocked_in_the_test_environment():
    import pytest

    from lab06_mocking.notifications import send_email

    with pytest.raises(ConnectionError):
        send_email("a@example.com", "Hello")
