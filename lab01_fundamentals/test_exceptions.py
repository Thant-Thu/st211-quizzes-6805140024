import pytest

from lab01_fundamentals.calculator import divide


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_by_zero_message_is_clear():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, 0)
